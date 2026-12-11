#!/usr/bin/env python3
"""Render manually verified paper-figure crops and provenance from a catalog.

Requires Pillow and pypdfium2. No network unless --download is explicit.
Source PDFs stay outside the skill; their SHA-256 must match the catalog.
"""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import tempfile
import urllib.request

import pypdfium2 as pdfium
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic_bytes(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(data)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def read_pdf(record, cache, download):
    path = cache / (record['id'] + '.pdf')
    if not path.exists():
        if not download:
            raise FileNotFoundError(f'{path}: provide this PDF or use --download')
        req = urllib.request.Request(record['pdf_url'], headers={'User-Agent': 'RecsysFigureAtlas/1.0'})
        with urllib.request.urlopen(req, timeout=60) as response:
            data = response.read(50_000_001)
        if len(data) > 50_000_000 or not data.startswith(b'%PDF'):
            raise ValueError(f'{record["id"]}: invalid/oversized PDF')
        if digest(data) != record['pdf_sha256']:
            raise ValueError(f'{record["id"]}: downloaded PDF hash changed; re-verify version and crop')
        atomic_bytes(path, data)
    data = path.read_bytes()
    if digest(data) != record['pdf_sha256']:
        raise ValueError(f'{record["id"]}: local PDF hash differs from catalog')
    return data


def render(record, data, refs):
    doc = pdfium.PdfDocument(data)
    try:
        page = doc[record['pdf_page'] - 1]
        width, height = page.get_size()
        x0, y0, x1, y1 = record['crop_points']
        if not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height):
            raise ValueError(f'{record["id"]}: crop outside page')
        bitmap = page.render(scale=record['dpi'] / 72, crop=(x0, height-y1, width-x1, y0))
        im = bitmap.to_pil().convert('RGB')
        target = refs / record['image']
        target.parent.mkdir(parents=True, exist_ok=True)
        im.save(target, dpi=(record['dpi'], record['dpi']))
        result = dict(id=record['id'], image=record['image'], sha256=digest(target.read_bytes()),
                      width_px=im.width, height_px=im.height, source_pdf_sha256=record['pdf_sha256'])
        bitmap.close()
        page.close()
        return result
    finally:
        doc.close()


def previews(records, refs):
    font = ImageFont.load_default(size=24)
    small = ImageFont.load_default(size=18)
    groups = {v: [r for r in records if r['venue'] == v] for v in sorted({r['venue'] for r in records})}
    groups['architectures'] = [r for r in records if r['role'] == 'primary']
    groups['mechanisms'] = [r for r in records if r['role'] == 'mechanism']
    groups['generative'] = [r for r in records if 'generative' in r['tags']]
    groups['llm-rl'] = [r for r in records if any(t in r['tags'] for t in ['rl', 'gflownet'])]
    for venue, subset in groups.items():
        cell_w, cell_h = 1000, 660
        canvas = Image.new('RGB', (cell_w*2, cell_h*math.ceil(len(subset)/2)+80), '#f0f3f7')
        draw = ImageDraw.Draw(canvas)
        draw.text((28, 22), f'{venue} | Recommendation method figures | source-paper crops', font=font, fill='#183149')
        for i, r in enumerate(subset):
            x=(i%2)*cell_w; y=(i//2)*cell_h+80
            draw.rounded_rectangle((x+15,y+10,x+985,y+645),radius=12,fill='white')
            draw.text((x+35,y+30),f'{r["id"]} | {r["venue"]} {r["year"]} | Fig. {r["figure_number"]}',font=font,fill='#183149')
            im=Image.open(refs/r['image']).convert('RGB')
            im.thumbnail((920,500))
            canvas.paste(im,(x+40+(920-im.width)//2,y+85+(500-im.height)//2))
            draw.text((x+35,y+610),' / '.join(r['tags'][:3]),font=small,fill='#52606d')
        (refs/'previews').mkdir(exist_ok=True)
        canvas.save(refs/'previews'/f'{venue.lower()}.jpg',quality=92)


def write_index(records, refs):
    lines=['# 推荐方法图参考库：按任务选择构图','',
           f'{len(records)} 篇论文/技术报告。主架构参考与局部机制参考分开索引，不固定一种画风，也不代表性能或引用量排名。',
           '原图从已核验 PDF 裁切，未改色、未重排；外部图注移除，图内子图、标签、图例保留。',
           '预览用于选图，随后打开独立 PNG；科学结构需以用户自己的方法为准。', '',
           '预览：[主架构](previews/architectures.jpg) · [局部机制](previews/mechanisms.jpg) · [生成式](previews/generative.jpg) · [LLM 与强化学习](previews/llm-rl.jpg)', '',
           '| 编号 | 方法 | 会议 | 原图 / PDF 页 | 结构标签 |','|---|---|---|---|---|']
    for r in records:
        lines.append(f'| {r["id"][:2]} | [{r["model"]}]({r["image"]}) | {r["venue"]} {r["year"]} | Fig. {r["figure_number"]} / p. {r["pdf_page"]} | {", ".join(r["tags"])} |')
    for r in records:
        lines += ['',f'## {r["id"]} · {r["title"]}','',
                  f'- 来源：[论文]({r["paper_url"]}) · [DOI / 会议记录]({r["venue_evidence"]}) · [源 PDF]({r["pdf_url"]}) · [独立裁图]({r["image"]})',
                  f'- 作者：{r["authors"]}；发表记录：{r["venue"]} {r["year"]}；原图 Fig. {r["figure_number"]}；PDF 第 {r["pdf_page"]} 页（从 1 起始）。',
                  f'- 版本：{r["pdf_version"]}；核验日期：{r["accessed"]}。',
                  f'- 用途：{r["role"]}；结构：{r["structure"]}',f'- 可借鉴：{r["borrow"]}',
                  f'- 易误读：{r["caution"]}',f'- 不适用：{r["unsuitable"]}']
    lines += ['', '## 来源与权利', '',
              '源 PDF 与发表记录分别核验：预印本图版本可能早于正式发表年，arXiv 技术报告不冒充会议论文。图号/页码对应所链接的源 PDF，方法页及裁图经目视检查。版本、哈希与坐标见 [catalog.json](catalog.json)。',
              '论文图属于原作者/权利人，未宣称由项目 MIT 许可覆盖；见 [第三方说明](../THIRD_PARTY_NOTICES.md)。',
              '这些是论文/报告的参考图，不是本 Skill 独立生成效果或实验复现。']
    atomic_bytes(refs/'README.md', ('\n'.join(lines)+'\n').encode())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--pdf-dir',type=Path,required=True)
    p.add_argument('--download',action='store_true')
    p.add_argument('--only',nargs='+',help='Render selected ids; previews/index still use full catalog')
    a=p.parse_args()
    cache=a.pdf_dir.resolve()
    if cache == ROOT or ROOT in cache.parents:
        p.error('Keep downloaded source PDFs outside the skill directory')
    cache.mkdir(parents=True,exist_ok=True)
    refs=ROOT/'references'
    records=json.loads((refs/'catalog.json').read_text())['papers']
    known={r['id'] for r in records}
    if a.only and not set(a.only)<=known:
        p.error('Unknown id in --only')
    manifest_path=refs/'atlas-manifest.json'
    old=json.loads(manifest_path.read_text())['figures'] if manifest_path.exists() else []
    results={r['id']:r for r in old}
    for r in records:
        if a.only and r['id'] not in a.only:continue
        results[r['id']]=render(r,read_pdf(r,cache,a.download),refs)
        print(f'Rendered {r["id"]}',flush=True)
    atomic_bytes(manifest_path,(json.dumps({'figures':[results[k] for k in sorted(results)]},indent=2)+'\n').encode())
    previews(records,refs)
    write_index(records,refs)


if __name__ == '__main__':
    main()
