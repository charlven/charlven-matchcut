# 用 Matchcut 剪一支 Vlog

在编程助手里打开仓库，直接指向下面任一份 SKILL.md。也可以把相应技能目录复制到 Codex 的 `~/.agents/skills/` 下，已有同名版本时先保留旧版。单装一个也能用。macOS 和 Linux 可使用 [README 中的安装命令](../README.md#install-and-try-it)，已有同名目录会跳过。实际剪片需要助手能读取本地音画并调用剪辑或渲染工具。

| 想做的事 | 可以这样说 |
| --- | --- |
| [剪整片](../skills/vlog-edit/SKILL.md) | 用 $vlog-edit 把周末早餐剪成一分钟。磨豆机响起前留一点安静，保留画外那句回应。交一版能看的小样。 |
| [只改开头](../skills/vlog-opening/SKILL.md) | 用 $vlog-opening 试两种片名。人物贴纸保留，第一眼先读到地点。正片和声音都别动。 |
| 只复看 | 用 $vlog-edit 帮我判断为什么正片开始不明显。标出时间和理由，先别改工程。 |
| 局部追加 | 用 $vlog-edit 检查我加入合唱的瞬间有没有剪到。缺了就补到大家唱完这句，别删原镜头，可以长一点。 |

给出可用素材目录和已确认的版本。偏好可以记在项目私有笔记里，例如「不放旁白，保留环境声，周日夜景不要用」。不必每次填表。想保留的瞬间尽量描述动作或声音。

## 先试一次返修检查

在仓库根目录用 Python 3.9 或更高版本运行

```sh
python3 skills/vlog-edit/scripts/check_cut.py examples/breakfast-before.json --selects examples/breakfast-selects.csv
python3 skills/vlog-edit/scripts/check_cut.py examples/breakfast-after.json --selects examples/breakfast-selects.csv --append-only examples/breakfast-before.json
```

第一次查询的结果里，安静的厨房已完整覆盖（full），磨豆机还没入片（absent），画外回应只用了一部分（partial）。第二次查询三段都已覆盖。程序会将重复使用的时间段合并计算，覆盖完整也可能分散在多个镜头里。

示例从 5.5 秒变为 7.5 秒。检查结果里 `added` 是插入的磨豆机，`extended` 是多留了一秒的回应。真实工程要先从时间线导出[同格式记录](../skills/vlog-edit/references/revision.md)。这个检查只看连续主画面轨，合唱有没有唱完、字幕有没有遮脸，仍要回看成片。

示例用虚构文件名，无需下载媒体。仓库没有打包渲染引擎、歌曲、字体或私人素材。项目采用 [MIT 许可](../LICENSE)。
