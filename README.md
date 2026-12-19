# youyou-creator · 海报灵感封面

给 AI 助手一个选题，让它先去 Pinterest 看真实海报，说明准备借鉴什么，再做一张适合本期内容的原创封面。

**参考图不必有人，成品也不必有人。** 一张展览海报的留白可以用来排人像，一张电影海报的光影可以用来拍产品。颜色、人物和比例由你的内容决定。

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

## 可选的本地尺寸检查

仅使用工作流无需安装 Python 依赖。要检查文件，请在仓库根目录用 Python 3 虚拟环境运行以下命令，将 draft.png 替换为你的图片路径。

```sh
python3 -m pip install -r requirements.txt
python3 scripts/check_cover.py draft.png --ratio 16:9
python3 -m unittest discover -s tests
```

脚本只读本地文件，按 EXIF 方向报告显示宽高、比例是否精确匹配及 SHA-256。退出码 0 表示匹配，1 表示尺寸比例有偏差，2 表示参数或文件错误。不会裁图，也无法判断文案和审美。

## 手动验收

- 新选题只给本人照片时，仍应搜索海报并展示来源。仅要求参考时不生图。
- 只修改已确认设计的错字时，应保留原构图，不重新选风格。
- 指定无人物横版时，不应索要头像或先出竖版。
- 浏览不可用时，不能声称看过 Pinterest 图片。生图不可用时，不能把提示词称为成品。
