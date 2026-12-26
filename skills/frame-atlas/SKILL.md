---
name: frame-atlas
description: 帮助用户用画风志 Frame Atlas 为 AI 插画、分镜和短片选画风、查色板与参考图、改写文生图或图生视频提示词。Use for Frame Atlas style lookup, style recommendations, visual references, and image or motion prompts based on the atlas.
---

# 画风志 Frame Atlas

使用 Hailey 的图鉴为用户选定可执行的视觉方向。通过[查询脚本](scripts/atlas.py)读取[图鉴数据](references/atlas.js)。查询需要 Python 3.7 或更新版本。以 `SKILL.md` 所在目录为基准运行脚本，当前工作目录不同时使用脚本的绝对路径。

```sh
python3 scripts/atlas.py list
python3 scripts/atlas.py list --volume 2 --category '手工定格'
python3 scripts/atlas.py search '剪纸'
python3 scripts/atlas.py show 202
```

`list` 和 `search` 返回画风摘要，`show` 按编号读取完整条目。搜索支持中英文关键词，空格分隔的词必须同时出现。如果搜索结果太少，试一个材质或媒介词，或用 `list` 浏览候选。选定条目后读取详情，按用户想要的氛围、材质或动作说明推荐理由，并附 `source_url`。

## 按创作目标选提示词

- **换题材**。以 `style_prompt` 为起点，提取该画风的线条、材质、色彩或构图特点，再写入用户的主体、场景、动作和景别。
- **参考图复现**。从 `frames` 中选定参考图，将同一项的 `image_url` 和 `reconstruction_prompt` 配对。第 202 条有两张图，优先按用户给出的图、描述或编号匹配。需要核对画面细节时，用支持看图的工具打开所选参考图。
- **图生视频**。根据用户的画面，改写 `motion_prompt` 或第一辑的 `motion_suggestion`，交代主体动作、环境变化和镜头运动。第二辑还可按所用模型的能力选用 `negative_prompt`。

用户要原始提示词时，返回图鉴原文并标明条目。用户要新场景时，给出改写后可直接粘贴的文本，并按需要提供参考图链接与色板。
