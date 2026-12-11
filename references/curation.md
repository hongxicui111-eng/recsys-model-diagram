# 筛选与更新规则

当前库按任务匹配与视觉设计选取 8 篇论文/技术报告。包括 SIGIR、WWW、WSDM、ACL、EMNLP 以及明确标注的 arXiv 技术报告。前五张支持丰富的主架构表达，后三张补充奖励、扩散和策略适配等局部关系。数量不作为目标，不声称“最佳论文”或全面覆盖最新研究。

## 选择依据

1. 先用论文、作者主页/仓库、官方会议程序或出版记录核验标题、会议和年份。arXiv 上传年不是会议年；模板中的占位会议/DOI 不作证据。
2. 打开方法页面，检查主次层级、分区、对象对应、颜色语义、局部展开和连接质量。题材相关或论文经典，不能替代图的设计质量。
3. 评估图适合解释的关系，记录借鉴点、易误读点与不适用情形。针对整图构图的参考与针对局部机制的参考分别标明。
4. 保存源 PDF 的 SHA-256、版本、1 起始 PDF 页码、原图号与裁切坐标。坐标为 PDF point，原点在页面左上角。
5. 保留 Figure 的相关子图、图内标签及图例；移除正文和外部图注，在索引附完整标题、作者、版本与来源。不改色重排后称原图。
6. 逐图打开裁图，检查边缘、箭头、公式、图例和 panel 标号。缩略图只用于选图，精读打开独立 PNG。

`catalog.json` 是机器可读来源；`atlas-manifest.json` 记录成图尺寸与哈希。源文件发生变化时重新核对版本、哈希及裁切，不绕过校验。

```bash
python scripts/build_reference_atlas.py --pdf-dir /absolute/path/to/pdf-cache --download
python scripts/validate_skill.py
```

依赖见根目录 requirements.txt。无 `--download` 时仅用本地 PDF；缓存置于技能目录外，不提交全文。刷新参考裁图、索引及预览不会改动源 PDF。

## 版本与筛选说明

- OneRec-Think 与 RecGPT (foundation) 的发表记录已核验；本库使用明确版本的 arXiv 图，图号/页码对应所链接的 PDF，而非保证对应最终排版。
- OneRec-V2 和淘宝 RecGPT 标注为 arXiv 技术报告，不归入 SIGIR/WWW/WSDM。
- 原先按方法覆盖收集的 LightGCN 等经典图及第一批扩充候选未收入最终图库；它们的主题相关性不足以满足本任务的视觉参考需求。
- LC-Rec 属于 ICDE，不误标 WWW；原 academic-diagram 的 CV 图库未复制到本包。
- 对更高质量的新图可替换旧图，不为补齐某个会议数量而降低选图标准。
