# 推荐领域的模型画图skills

一个可独立使用的 Codex Skill，技术名 **`recsys-model-diagram`**。根据论文、代码和方法描述绘制可编辑的推荐模型架构图、训练流程图及机制图，重点支持**生成式推荐、LLM 和强化学习**。

它根据任务选择构图：架构主干、多阶段训练、共享模型的多任务展开、系统模块协作、条件生成或策略反馈。没有固定的万能模板，也不要求额外的图像生成 API。

## 参考内容

收录 **8 篇论文/报告的实际方法图**，每张附独立 PNG、原文链接、准确版本、图号、页码、适用任务、视觉借鉴点和易误读点。主架构与局部机制分别索引。

| 参考 | 记录 | 主要借鉴 |
|---|---|---|
| OneRec-Think | ACL 2026；裁图来自 2025 arXiv 版本 | 总览 + 多阶段训练/RL 展开 |
| RecGPT (foundation) | EMNLP 2025 | 分词—建模—解码三分区 |
| EAGER-LLM | WWW 2025 | 共享 LLM + 任务矩阵 + 对齐侧栏 |
| OneRec-V2 | arXiv 技术报告，2025 | 核心模块局部展开 |
| RecGPT (Taobao) | arXiv 技术报告，2025 | 系统模块协作与输出实例 |
| Flower | SIGIR 2025 | 前缀树、状态流与 token 奖励 |
| DimeRec | WSDM 2025 | 多兴趣指导与条件扩散 |
| iALP | WSDM 2025 | 离线预训练到模拟在线适配 |

查看 [完整参考索引](references/README.md)、[主架构预览](references/previews/architectures.jpg)、[局部机制预览](references/previews/mechanisms.jpg)；选择规则见 [layout-selection.md](references/layout-selection.md)。

## 使用

安装后在 Codex 中调用：

```text
使用 $recsys-model-diagram，根据我的方法章节和代码画模型总览图。
先根据方法选择合适的构图与参考；输出可编辑源文件、论文用 SVG/PDF 和 PNG。
```

也可以指定任务：

```text
我的方法包含 semantic ID、LLM 生成器和 GRPO 后训练。
请先核对训练/推理边界、奖励来源和参数更新对象，再设计总览与局部机制图。
```

Skill 提供工作流、领域规则与参考，不是论文图自动复现器。最终质量取决于方法描述、绘图后端与渲染检查。参考 PNG 本身是位图，**生成的新方法图要求保留可编辑结构**。实验数据曲线不是它的主要范围。

## 安装与维护

将本仓库目录置于本机的 `~/.codex/skills/recsys-model-diagram`（配置了 CODEX_HOME 时使用相应 skills 目录）。已有安装时先比较并更新，避免直接覆盖自己的改动。

参考图已随包提供，日常使用无需安装脚本依赖。维护图库时使用 Python 3.9+：

```bash
python -m pip install -r requirements.txt
python scripts/validate_skill.py
python scripts/build_reference_atlas.py --pdf-dir /absolute/path/outside-skill/pdf-cache --download
```

PDF 缓存在技能目录外；构建会校验源哈希。来源变更时应重新核验，详见 [维护规则](references/curation.md)。

派生自 [academic-diagram-skill](https://github.com/plbbl/academic-diagram-skill)，保留 MIT 署名；第三方论文图另见 [来源与权利说明](THIRD_PARTY_NOTICES.md)。
