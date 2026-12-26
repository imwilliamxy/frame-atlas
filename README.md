# 画风志 · Frame Atlas

[打开 AI 视频审美图鉴 ↗](https://lhlGitHub.github.io/frame-atlas/)　·　策划与整理 [Hailey](https://x.com/HaileyAILabs)

[![逆光绘本奇幻](images/216a-sm.webp)](https://lhlGitHub.github.io/frame-atlas/#style-216)

两辑共收录 **32 种画风、33 张参考图、103 组提示词与 13 条动态建议**。可以按媒介和辑数筛选，或直接搜索材质、色彩和造型。

- **换题材**　复制通用风格词，补上新的主体、动作和景别。
- **研究原图**　打开画风详情，对照色板与美术拆解，切换到「画面复现」。[欧式手绘电影](https://lhlGitHub.github.io/frame-atlas/#style-202) 的两张图各有对应提示词。
- **做短片**　第一辑提供动态建议，第二辑提供视频动态与负面提示词。

收藏保存在当前浏览器。下载整个仓库并解压后，可以直接打开 `index.html` 离线浏览。

## 给 AI Agent 使用

[`frame-atlas` Skill](skills/frame-atlas/SKILL.md) 让 Agent 按题材、材质或画风查找条目，读取色板、参考图链接、通用风格提示词和镜头动态。Skill 和网页使用同一份图鉴数据。查询需要 Python 3.7 或更新版本，文本可离线读取，参考图链接指向 Hailey 的在线图鉴。

使用支持 `gh skill` 的 GitHub CLI，按你使用的 Agent 任选一条安装：

```sh
# Codex
gh skill install imwilliamxy/frame-atlas frame-atlas --agent codex --scope user

# Claude Code
gh skill install imwilliamxy/frame-atlas frame-atlas --agent claude-code --scope user
```

也可以将整个 `skills/frame-atlas/` 目录复制到 Agent 的 Skill 目录。Codex 使用 `~/.agents/skills/`，Claude Code 使用 `~/.claude/skills/`。

安装后，在 Codex 输入 `$frame-atlas 给雨夜书店推荐两种画风并写图生视频提示词`，或在 Claude Code 输入 `/frame-atlas 给雨夜书店推荐两种画风并写图生视频提示词`。

## 第二辑新增画风

- [东方青蓝工笔幻想](https://lhlgithub.github.io/frame-atlas/#style-215)　月下荷塘 · 石桥仕女
- [逆光绘本奇幻](https://lhlgithub.github.io/frame-atlas/#style-216)　森林灵兽 · 花灯相遇
- [高彩植物童话水粉](https://lhlgithub.github.io/frame-atlas/#style-217)　夏日花坡 · 白蝶
- [欧美复古赛璐璐](https://lhlgithub.github.io/frame-atlas/#style-218)　复古梳妆镜 · 金发女性
- [高精材质童话3D](https://lhlgithub.github.io/frame-atlas/#style-219)　星月女巫 · 肩头的猫
