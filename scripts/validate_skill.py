#!/usr/bin/env python3
"""Validate reference provenance, local links, and rendered image integrity."""
import hashlib
import json
from pathlib import Path
import re
from PIL import Image
import yaml

ROOT = Path(__file__).resolve().parents[1]


def within(root, relative):
    p = (root / relative).resolve()
    if not p.is_relative_to(root.resolve()):
        raise ValueError(f'Path escapes package: {relative}')
    if not p.is_file():
        raise ValueError(f'Missing file: {relative}')
    return p


def main():
    text = (ROOT / 'SKILL.md').read_text()
    meta = yaml.safe_load(text.split('---', 2)[1])
    assert meta['name'] == ROOT.name == 'recsys-model-diagram'
    assert meta.get('description')
    ui = yaml.safe_load((ROOT / 'agents/openai.yaml').read_text())['interface']
    assert ui['display_name'] == '推荐领域的模型画图skills'
    assert '$recsys-model-diagram' in ui['default_prompt']
    refs = ROOT / 'references'
    catalog = json.loads((refs / 'catalog.json').read_text())
    rows = catalog['papers']
    assert rows and len({r['id'] for r in rows}) == len(rows)
    manifest = json.loads((refs / 'atlas-manifest.json').read_text())['figures']
    assert {r['id'] for r in rows} == {r['id'] for r in manifest}
    hashes = {r['id']:r for r in manifest}
    for r in rows:
        for key in ['title', 'model', 'venue', 'year', 'paper_url', 'pdf_url',
                    'pdf_version', 'pdf_sha256', 'pdf_page', 'figure_number',
                    'crop_points', 'tags', 'structure', 'borrow', 'caution',
                    'unsuitable', 'rights', 'venue_evidence']:
            assert r.get(key), (r['id'], key)
        assert re.fullmatch('[a-f0-9]{64}', r['pdf_sha256'])
        assert r['pdf_page'] >= 1 and r['figure_number'] >= 1
        assert r['dpi'] >= 300
        for key in ['paper_url', 'pdf_url', 'venue_evidence']:
            assert r[key].startswith('https://'), (r['id'], key)
        im_path = within(refs, r['image'])
        m = hashes[r['id']]
        assert hashlib.sha256(im_path.read_bytes()).hexdigest() == m['sha256'], r['id']
        assert m['source_pdf_sha256'] == r['pdf_sha256'], r['id']
        with Image.open(im_path) as im:
            assert list(im.size) == [m['width_px'], m['height_px']], r['id']
            im.verify()
    for doc in ROOT.rglob('*.md'):
        for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', doc.read_text()):
            if '://' in target or target.startswith('#'):
                continue
            within(doc.parent, target.split('#')[0]) if not target.startswith('../') else within(ROOT, str((doc.parent/target).resolve().relative_to(ROOT)))
    for path in ROOT.rglob('*'):
        if '.git' in path.parts or not path.is_file():
            continue
        assert path.suffix.lower() not in ['.pdf', '.pyc'], f'Unwanted artifact: {path.name}'
        if path.suffix in ['.md', '.py', '.json', '.yaml', '.txt']:
            assert not re.search(r'gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}', path.read_text()), 'Credential detected'
    print(f'PASS: {len(rows)} verified figure records; images, hashes, links and metadata consistent.')


if __name__ == '__main__':
    main()
