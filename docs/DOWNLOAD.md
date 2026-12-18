# Download & assembly · 下载与组装

[English home](../README.md) · [中文主页](../README.zh-CN.md) · [Release notes](RELEASE.md)

**[Release v1.0.0](https://github.com/Phantomhhh/Tokyo-East/releases/tag/v1.0.0)**　·　[Download checksums](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/SHA256SUMS.txt)　·　[日本語](../README.ja.md)

Pick the links below or use the **Assets** list on the release page. Find the package number in the filename. All downloads are independent standard ZIP archives. A numbered ZIP does **not** need the preceding numbered ZIPs for extraction.

在当前版本 Release 的 Assets 列表或同版镜像中按编号选择。每个 ZIP 都可以独立解压。**不要用 GitHub 的 Code → Download ZIP 代替城市数据包。** 如只看到代码与说明，请查找独立下载附件。

## Select a set · 选择组合

| Use | Packages | File to open after merging |
| --- | --- | --- |
| Start in Akihabara · 秋叶原 | 00 + 01 | `TokyoEast/Views/aki.blend` |
| A smaller two-file trial · 屋顶小样 | 00 + 08 | `TokyoEast/Views/roofs.blend` |
| A neighbourhood · 任意单区 | 00 + one of 01–08 | `TokyoEast/Views/<key>.blend` |
| Complete city · 城市全景 | **00–09** | `TokyoEast/City.blend` |
| A plant or a prop · 植物或道具 | 00 alone or 11 alone | `library/Nursery.blend` or `Extras/Film.blend` |
| Procedural sample · 程序化样块 | 10 alone | [Examples](../tools/README.md) |
| All project assets · 全部内容 | 00–11 | Start in `City.blend`. 10 and 11 remain independent. |

## Files · 附件

Names start with `TokyoEast-1.0-` and end with `.zip`. MB are decimal. [Exact byte counts and SHA-256](packages.csv) · [Checksum file](SHA256SUMS.txt).

| Download ZIP · 点击下载 | MB | Key | Purpose |
| --- | ---: | --- | --- |
| [00-Base](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-00-Base.zip) | 721.1 | Context | Shared ground, buildings, lighting, trains, vegetation library · 公共底座与植物库 |
| [01-Akihabara](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-01-Akihabara.zip) | 502.1 | aki | Electric Town, shops and trains · 秋叶原 |
| [02-Nakamise](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-02-Nakamise.zip) | 251.8 | nak | Kaminarimon and shopfronts · 雷门与仲见世 |
| [03-Sensoji](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-03-Sensoji.zip) | 153.3 | tem | Temple approach · 浅草寺 |
| [04-Sumida](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-04-Sumida.zip) | 324.6 | riv | Azumabashi and waterfront · 吾妻桥与隅田川 |
| [05-Skytree](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-05-Skytree.zip) | 157.0 | sky | Tower and podium · 晴空塔与塔底 |
| [06-Streets](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-06-Streets.zip) | 401.8 | streets | Asakusabashi, Kuramae, Oshiage and corridor facades · 日常街道 |
| [07-Links](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-07-Links.zip) | 84.1 | links | Viaduct shops, street furniture, handoffs · 连接街区 |
| [08-Roofs](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-08-Roofs.zip) | 26.6 | roofs | Rooftop details, Kuramae aerial entry · 屋顶层 |
| [09-City](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-09-City.zip) | 640.3 | City | Master with all eight relative library links · 全城主工程 |
| [10-Data](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-10-Data.zip) | 27.8 | Data | Geographic tables, 44 camera snapshots, example scripts · 地理数据、机位与源码 |
| [11-Film](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-11-Film.zip) | 120.0 | Film | Five collections, four animated cameras · 电影资产与摄影机 |

**00–09** total 3,262,570,612 bytes. **00–11** total 3,410,315,323 bytes. Budget about 7 GB for the complete archives and extracted files together, plus space for your edits, renders and temporary files. Downloads include the license texts. If mirroring this project, offer the [matching geographic database](../LEGAL/ODbL.md) in full.

## Unpack · 解压

1. Keep the exact ZIP names. Put the selected files and `SHA256SUMS.txt` in one folder. Verify each selected file against the publisher's checksum list. The [optional verifier](../tools/README.md) reports one OK line for each recognized package. Browsers may append `(1)` to a repeated download. Check **each name** against your selection.
2. Extract into the **same parent**. Merge the top-level `TokyoEast` directory. All 15 repeated files are identical in this edition. Overwrite or skip these identical notices only. Never extract over your own edited copy.
3. Check the tree below. Select a file from `Views` or open `City.blend`. Keep Blender's default script protections on. Start in Solid mode. A camera view and F12 render show more than the grey viewport.

1. 保留原文件名，把下载的 ZIP 和校验清单放在一起。对照每个 OK 行，浏览器给重名下载追加的 `(1)` 会影响识别。
2. 每次解压选择同一父目录。所有包都带有一层 `TokyoEast`，请合并这层目录。只有同版的 15 个共享说明及许可文件会重复，内容相同。请勿覆盖个人改稿。
3. 按下方结构核对文件。在 `Views` 中打开单区，完整城市用 `City.blend`。保持脚本自动运行关闭即可。实体预览偏灰属于正常现象，按 F12 出图。

```text
TokyoEast/
├── START.txt
├── LICENSE.md
├── LEGAL/
├── Context.blend                  00
├── library/Nursery.blend          00
├── Views/aki.blend …              01–08
├── regions/aki.blend …            01–08
├── City.blend                     09
├── Data/                          10
├── tools/                         10
└── Extras/Film.blend              11
```

**Check one file in PowerShell** · 单包校验

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\TokyoEast-1.0-01-Akihabara.zip
```

**macOS or Linux** · Use `shasum -a 256 filename.zip` or `sha256sum filename.zip`. Compare with the release checksum. The published list also lives in this repository.

## Why is a building missing?

A View links Context and one layer only. The river View omits the high-detail tower. A corridor View may not include a neighbouring landmark or the next street's facade. Loading more files onto disk does not change an existing View. Use City for continuous coverage. A red missing-library warning usually means an archive is missing or a numbered directory sits between the files. Check for `TokyoEast/TokyoEast` and preserve capitalization.

单区入口只链接底座与本图层。单独打开隅田川看不到远处的精细晴空塔，属于组合范围限制。下载更多 ZIP 后，仍需用全城工程或手动链接才能看见其他层。出现红色丢库警告时，请先检查目录是否多套了一层。
