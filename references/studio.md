# 可选的个人档案

用自然语言操作即可。以下命令由助手在技能目录执行，替换示例参数。需要 Python 3，存图还需要 Pillow。没有本地文件能力时只在对话内使用，不声称已保存。无参数时使用 default，用户指定品牌时使用独立的英文短名。不要混用不同人的档案。

## 选衣服

用户说“收进穿搭库”时，查看授权图片，按可见单品记录颜色、轮廓、层次与配饰。看不到的部分留空，不推测品牌或身份。只存穿搭描述和用户允许保存的图片。图片将按原文件保存，可能包含脸和位置元数据。若仅获准临时参考，不入库。

```sh
python3 scripts/studio.py --profile demo add outfit "外搭：短款蓝夹克；内搭：白T；配饰：银色耳圈" --image jacket.jpg
python3 scripts/studio.py --profile demo list --project spring
python3 scripts/studio.py --profile demo extract 1 /private-project/look-1.jpg
```

选择时按本期内容和配色挑单品，允许跨条目组合。按返回的真实编号导出到用户私有目录的新文件，扩展名沿用原图格式。查看并实际附上选中原图，说明每张图只借哪些单品。服装图不决定人脸。临时副本用完清理，保留用户原件。重复加入同一图片和相同描述会返回原编号。

## 记住什么

```sh
python3 scripts/studio.py --profile demo add prefer "今后标题优先用粗宋体"
python3 scripts/studio.py --profile demo add avoid "避免荧光绿"
python3 scripts/studio.py --profile demo add review "v2 只认可衣服，整稿待修改" --project spring
python3 scripts/studio.py --profile demo add review "v3 用户已确认竖稿，喜欢留白" --project spring --image cover.png
python3 scripts/studio.py --profile demo list --all
python3 scripts/studio.py --profile demo forget 2
```

只有明确要求记住、归档或开启持续记录时才写入。保存图片还需要用户同意保存该图。仅本期适用的 prefer 或 avoid 加 --project。review 必须带项目，写清版本、真实确认范围和原意。不能把喜欢局部推成通过整张，不能从一次反馈推断长期偏好。

读取时默认只返回长期记录，加 --project 同时返回本期记录。优先顺序为当前请求、本期偏好、长期偏好，同范围冲突时用较新的明确表达。旧稿不替代新检索。用户要求纠正时先保存新记录，再按明确指向删除旧编号。删除前核对档案和编号，歧义时先澄清。forget 只删除这一条及其库内图片，不删除原文件、备份或已导出副本。

数据保存在用户主目录的 `.youyou-creator/<profile>.sqlite3`，未加密。脚本不联网。用于生成时，选中的图片可能发送给宿主的模型服务，遵循用户对素材的使用授权。不要提交数据库或私人导出目录。
