![TOKYO EAST · F30 从隅田川看向东岸](gallery/banner.jpg)

[English](README.md)　・　[日本語](README.ja.md)　・　[下载与组装](docs/DOWNLOAD.md)　・　[画廊](docs/GALLERY.md)　・　[授权与署名](LEGAL/README.md)

# TOKYO EAST — Community Edition

**[下载 Blender 城市工程 · v1.0.0](https://github.com/Phantomhhh/Tokyo-East/releases/tag/v1.0.0)**　·　[按区选择与解压](docs/DOWNLOAD.md)　·　[SHA-256 校验清单](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/SHA256SUMS.txt)

**在 Blender 里，重新走一遍《B面の東京》。**　社区版 1.0

黄色列车从秋叶原的高架桥上经过。再往东走，浅草桥的纸品店把一卷卷包装纸陈列到门口。在押上，沿着一条窄巷抬头，能看见晴空塔从住宅之间露出来。

现在你可以停在这些地方，把摄影机往旁边移一点，看一看电影画框以外的东京。

| 城市底座 | 探索路线 | 验证版本 | 下载体积 |
| --- | --- | --- | --- |
| 研究范围约 18.668 km² | 6.28 km 主线和 5 条支路 | Blender 5.3.1 | 城市约 3.26 GB · 全部约 3.41 GB |

**第一次打开，推荐先下 [00 公共底座](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-00-Base.zip) 和 [01 秋叶原](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-01-Akihabara.zip)。** 将两个 ZIP 解压到同一个父目录，合并同名的 `TokyoEast` 文件夹，打开 `Views/aki.blend`，按 **F12** 渲染。打开场景无需安装插件、额外贴图或 Python 环境。

完整城市请把 **00 至 09 共十个 ZIP** 全部下载并合并解压，打开 `TokyoEast/City.blend`。单区用 **00 + 01 至 08 中的任一包**，从 `Views` 进入。**10** 包含地理数据和程序化建模示例，**11** 可以独立使用，里面有电影中的道具和摄影机。GitHub 的源码 ZIP 仅含仓库内容，大型工程在对应版本的 Release 附件中。[查看完整下载清单与解压示例](docs/DOWNLOAD.md)。

| 点击下载 · 00–04 和可选数据 | 点击下载 · 05–09 和电影扩展 |
| --- | --- |
| [00　公共底座](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-00-Base.zip) | [05　晴空塔](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-05-Skytree.zip) |
| [01　秋叶原](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-01-Akihabara.zip) | [06　浅草桥、藏前与押上](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-06-Streets.zip) |
| [02　雷门与仲见世](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-02-Nakamise.zip) | [07　连接街区](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-07-Links.zip) |
| [03　浅草寺](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-03-Sensoji.zip) | [08　屋顶](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-08-Roofs.zip) |
| [04　隅田川](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-04-Sumida.zip) | [09　全城主工程](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-09-City.zip) |
| [10　地理数据与示例](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-10-Data.zip) | [11　电影道具与摄影机](https://github.com/Phantomhhh/Tokyo-East/releases/download/v1.0.0/TokyoEast-1.0-11-Film.zip) |

## 街道与日常

| [![秋叶原中央通](gallery/F02.jpg)](gallery/F02.jpg) | [![浅草桥纸品店](gallery/F08.jpg)](gallery/F08.jpg) |
| --- | --- |
| **F02**　秋叶原 · 总武线高架 | **F08**　浅草桥 · 纸品店门前 |
| [![仲见世商店街](gallery/F22.jpg)](gallery/F22.jpg) | [![押上住宅街](gallery/F35.jpg)](gallery/F35.jpg) |
| **F22**　仲见世 · 开店以后 | **F35**　押上 · 巷口的塔 |

以上画面由 AI 辅助制作的社区版三维工程经 Cycles 渲染。点击图片可看大图。地图数据 © [OpenStreetMap 贡献者](https://www.openstreetmap.org/copyright)，遵循 [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)。本项目加工了日本国土交通省、东京都及台东区提供的 [Project PLATEAU](https://www.mlit.go.jp/plateau/site-policy/) 2025 年度千代田、台东、墨田三区数据，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。[数据获取方式](LEGAL/ODbL.md) · [署名清单](LEGAL/CREDITS.md)。

## 八个图层，共用一个坐标系

[![全城范围、主线与支路、代表性机位](gallery/map.png)](gallery/map.png)

秋叶原、仲见世、浅草寺、隅田川、晴空塔五个重点区域之外，还有日常街道、连接街区、屋顶三个跨区图层。图层存在空间重叠。核心街段与远处建筑的精度有差别。单区入口只加载公共环境与所选图层，跨区远景请用全城工程查看。

| 想做什么 | 从这里开始 |
| --- | --- |
| 选择下载组合，检查文件 | [分区表、校验与常见错误](docs/DOWNLOAD.md) |
| 换机位、改建筑或追加资产 | [Blender 使用指南](docs/BLENDER.md) |
| 从城市数据生成一小片街区 | [示例源码及运行方法](tools/README.md) |
| 理解数据、坐标和未来 UE5 移植边界 | [制作方法](docs/MAKING.md) |
| 了解机器负载、测试条件和已知缺陷 | [验证与常见问题](docs/VALIDATION.md) |

## 从《B面の東京》到社区版

电影里的旅行者带着对动画与游戏里那些街景的记忆来到东京。最初的念头很简单，在秋叶原找到记忆里的那个角度。路上遇见的店铺、街角和水岸，渐渐有了自己的意义。录音机、旅人的随身物件和岸边的小船，都可以从这次提供的电影扩展库里取用。

创作者提出项目目标和巡礼主题，审阅多轮结果并决定发行范围。AI 智能体承担了地点研究、程序化建模、资产处理、虚拟摄影、渲染、剪辑、音乐与声音制作以及社区版验证等工作。外部作者和数据机构的贡献见[逐项署名](LEGAL/CREDITS.md)。

原创代码采用 [MIT](tools/LICENSE.txt)，有权授权的原创模型和美术资产采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，两者均允许按许可商用。完整地理衍生数据库可通过 00 至 10 免费获取。公开使用前，请按[许可范围](LICENSE.md)分别核对代码、地理数据库、原创内容和第三方资产，保留署名及对应数据库获取方式。发行包不含整部电影、原声带或剪辑母版。

[版本记录](CHANGELOG.md)　・　[参与贡献](CONTRIBUTING.md)　・　[Release 说明](docs/RELEASE.md)
