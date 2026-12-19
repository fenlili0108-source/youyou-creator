# youyou-creator · 你的私人 AI 封面设计师

**先找灵感，再做封面。** 给出一个选题，让助手去 Pinterest 看海报，讲清楚借鉴了什么，再把你的标题、照片和穿搭放进新构图里。没有照片也可以从产品、文字或场景开始。

[安装](#安装到-codex) · [试一句](#试一句) · [穿搭与记忆](references/studio.md) · [下载 ZIP](https://github.com/fenlili0108-source/youyou-creator/archive/refs/heads/main.zip)

<p align="center">
  <img src="assets/upper.png" width="65%" alt="独处练习与留白"><img src="assets/github.jpg" width="32%" alt="11 月 GitHub 必看，白嫖 87 家大模型"><br>
  <img src="assets/lower.png" width="65%" alt="夜航与城市切片"><img src="assets/harness.jpg" width="32%" alt="为什么外壳比大模型更值钱？">
</p>

右侧两张来自创作者的 GitHub 和 Harness 视频项目。左侧四张是 AI 生成的概念封面。

## 同一个人出镜，怎么让两期封面各有特点？

**GitHub · 让人物探出窗口**　手臂搭在半透明浏览器窗口上，指尖越过边框，落在标题旁。薄荷绿针织衫和粉色纸面衬出黑底黄字，第一眼就能看到「87 家」。

**Harness · 用撕纸讲清层次**　保留薄荷绿针织衫和黄色标题，把背景换成墨绿色纸面。撕开的纸层露出工具、记忆和任务，给标题里的「外壳」一个具体解释。

**《留白》· 从展览海报借空间**　[原作](https://www.neugraphic.com/muller-brockmann/images/1953a.jpg)用几个黑色矩形围出大片空白。上排中图把矩形换成展厅的墙和画框，让观众顺着人物的目光看向空墙。

## 同一期 Harness，三个画幅怎么排？

<table>
<tr>
<td rowspan="2" width="49%"><img src="assets/harness.jpg" width="100%" alt="3:4 竖版，标题分布在撕纸上下"></td>
<td width="51%"><img src="assets/standard.jpg" width="100%" alt="4:3 横版，人物靠右，撕纸横贯画面"></td>
</tr>
<tr><td><img src="assets/wide.jpg" width="100%" alt="约 16:9 宽屏版，左侧标题集中，示意图下移"></td></tr>
</table>

左侧竖版把问题拆在撕纸上下。右上横版把人物移到右侧，给左侧文字腾出空间。右下宽屏版把整句问题收在左上方，示意图放到下方，读标题时不用跳过插图。

原稿尺寸分别为 1086 × 1448（3:4）、1448 × 1086（4:3）和 1672 × 941（约 16:9）。这里展示的是压缩预览。

## 把喜欢的穿搭和审美留到下次

| 你可以这样说 | 助手会怎么做 |
| --- | --- |
| “这两张收进穿搭库，只记衣服。” | 在本机保存参考原图并标注单品，人物身份仍以另行提供的本人照为准。 |
| “第一套的夹克，搭第二套的耳环。” | 从两张原图分别取用外搭和配饰，按本期主题搭配。 |
| “以后保留自然肤色，标题优先用宋体。” | 记为长期偏好，后续制作时读取。 |
| “只记在这期，衣服可以，背景重来。” | 限定在本期，整稿仍待确认。 |
| “列出我的偏好，忘掉第 3 条。” | 核对条目，删除对应的本地记录。 |

记忆由你选择开启。个人和品牌可分别建档。档案保存在本机，未加密，保存原图会保留图片中的人物和元数据。仅想临时参考时不必入库。用于生图的图片可能交由宿主模型处理。[查看存储、读取与删除说明](references/studio.md)

## 安装到 Codex

[下载 ZIP](https://github.com/fenlili0108-source/youyou-creator/archive/refs/heads/main.zip) 并解压仓库，在含有 `SKILL.md` 的目录打开终端。macOS 或 Linux 可运行以下命令。目标已存在时停止，避免覆盖已有版本。

```sh
dest="$HOME/.agents/skills/youyou-creator"
mkdir -p "$HOME/.agents/skills" && mkdir "$dest" &&
  cp -R SKILL.md agents references scripts requirements.txt "$dest/"
```

也可以手动将解压后的目录命名为 `youyou-creator`，放进用户主目录下的 `.agents/skills/`。检查 `youyou-creator/SKILL.md` 是否直接存在。新开会话调用，若未识别则重启客户端。其他支持 SKILL.md 的助手可按各自的技能目录规则安装。

## 试一句

> 用 $youyou-creator 给《手机里的噪音》做一张 3:4 封面。不要人物，用排版表现信息过载。先告诉我参考了哪张海报，再直接出图。

> 用 $youyou-creator 为《一个人的工作室》设计 16:9 视频缩略图。用我附的本人照片，找一张不含人物的展览海报参考留白，标题用米白色。

> 用 $youyou-creator 给《晚安电台》做方形播客封面。先只给我看参考方向，我选好后再做图。

> 这张主稿确认了。保留标题和灯光关系，扩成 4:3 和 16:9，分别重新构图。

## 工作方式

1. 读选题和现有素材。新设计先搜 Pinterest，看图后给出来源和具体用法。你可以指定参考、限定来源或明确跳过检索。
2. 默认做一张主稿，检查缩略图可读性和文字。局部修改沿用原方向，换风格重新找图。
3. 需要多画幅时，默认确认主稿再扩版。也可以要求一次出齐。仅要求单个比例时直接制作该比例。

[更多选图与构图示例](references/examples.md) · [完整工作流](SKILL.md)

## 能力与隐私

这是供助手读取的工作流。浏览、看图和生图由运行它的助手提供。没有内置账号、浏览器驱动或图像服务。Pinterest 无法访问时会说明并尝试公开设计原作。没有可看的图片时会请求参考或跳过授权。没有生图工具时交付提示词与构图说明。

个人照片、品牌资料和成品请放在仓库外。只提供你有权使用的素材。公开分享前检查文件和 Git 暂存区。参考链接用于说明设计来源，不代表获得原图再发布许可。

## 可选的本地工具

基础封面流程无需安装 Python 依赖。可选的本地档案使用 Python 3 和 SQLite，存图与尺寸检查依赖 Pillow。要检查文件，请在仓库根目录用 Python 3 虚拟环境运行以下命令，将 draft.png 替换为你的图片路径。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/check_cover.py draft.png --ratio 16:9
python3 -m unittest discover -s tests
```

尺寸检查脚本只读本地文件，按 EXIF 方向报告显示宽高、比例是否精确匹配及 SHA-256。退出码 0 表示匹配，1 表示尺寸比例有偏差，2 表示参数或文件错误。不会裁图，也无法判断文案和审美。

## 手动验收

- 新选题只给本人照片时，仍应搜索海报并展示来源。仅要求参考时不生图。
- 只修改已确认设计的错字时，应保留原构图，不重新选风格。
- 指定无人物横版时，不应索要头像或先出竖版。
- 浏览不可用时，不能声称看过 Pinterest 图片。生图不可用时，不能把提示词称为成品。
