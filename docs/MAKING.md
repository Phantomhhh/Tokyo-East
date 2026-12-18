# How the city fits together · 制作方法

[README](../README.md) · [Tools](../tools/README.md) · [Credits](../LEGAL/CREDITS.md)

## From mapped streets to filmed streets

The study began along the railway in Akihabara. A later pass joined the eastern districts into a common city. Nakamise, Sensō-ji, the river and Skytree received individual architectural and material studies. Work then returned to the less photographed parts of the walk, including paper shops, workshops, apartment entrances and the backs of buildings. The film introduced tighter sets and smaller objects. Community Edition keeps the reusable city separate from those shot-specific additions.

The visual season is late autumn, with a November 2025 art-direction reference. Data from other dates, inferred interiors and fictional graphics coexist with measured geography. Conditions at a specific past or present date cannot be inferred from the scene.

## Spatial frame

The nominal core rectangle extends from (−520, −550) to (4,680, 3,040) metres in this local plane. Its area is 18.668 km². The backdrop, water and distant context extend beyond the rectangle. `Data/footprints.json` has 66,253 input rows. Parts, exclusions, overlapping footprints and joined geometry make that a different count from the number of buildings or Blender objects.

For longitude λ and latitude φ in degrees, use the local approximation below.

```text
E = (λ - 139.771271) × 90506
N = (φ - 35.698494) × 110955
x = E cos(0.082) - N sin(0.082)
y = E sin(0.082) + N cos(0.082)
z = scene height in metres, positive up
```

Heights include manual adjustments near streets and bridges. Reuse the native transforms when aligning an object. This frame is unsuitable for surveying.

| Camera path | Projected XY length |
| --- | ---: |
| Manseibashi → Oshiage | 6,283.37 m |
| Akihabara | 212.16 m |
| Asakusabashi | 681.36 m |
| Kuramae | 600.09 m |
| Azumabashi | 856.52 m |
| East Asakusa | 395.84 m |

Total sampled path length is 9,029.36 m before rounding individual rows. It is the sum of XY segment lengths, including any overlapping walks. Route parameters can differ after smoothing.

## Scene architecture

`City.blend` owns the base context, routes, and cross-district scene controls. It links eight library collections. To let a single district work without the other seven, the package also contains `Context.blend`, a separate base without those links. A View references this base and its own regional library. Changes made only to Context are local to the Views. Edits to the shared regional library can affect both City and Views. For base edits, decide which copy is authoritative and transfer changed collections intentionally. Never drop Context on top of the full City.

The camera register and building script are reproducible entry points for experimentation. They cover a subset of the production pipeline. You can edit the authored scenes directly. The examples do not regenerate all eight finished layers or the final film.

## Credits and automation

The human project lead supplied the creative brief, selected the pilgrimage direction, reviewed results over multiple stages, requested changes to people and shots, and set the release scope. AI agents helped turn that direction into research, Python and Blender tools, modeling, material work, shot decisions, renders, edit, music and sound design. AI-generated graphic art appears on some fictional product packaging and advertisements. Street views here were rendered from geometry in the supplied city. The public gallery contains no travel-video inserts.

Geographic layers use Project PLATEAU and OpenStreetMap. People and plants include external artists' work, as do vehicles, props, surface maps and the sky. See the [itemized record](../LEGAL/ATTRIBUTION.csv) and [packed asset fingerprints](../LEGAL/PACKED-CREDITS.csv). Human and automated review do not guarantee a complete rights clearance.

## Planning a real-time port

Keep the Blender sources intact. Begin with one test tile and a few landmarks. Record persistent source IDs and instance transforms, then plan origin rebasing, handedness, unit conversion, texture packing, collision and level of detail. Check multiple copies of a mesh for unique object material overrides. Preserve all UV sets before baking. Materials using Blender procedural nodes, volumes, transparency or displacement will need interpretation. Validate animation and scale against the scene before committing to an interchange format. Recheck geographic database and third-party terms before distributing a game.

This release has no UE5 project, tested import pipeline, game logic, baked LODs or gameplay collision system.

## 中文摘要

从真实测绘数据到可编辑场景，制作流程包含坐标转换、街区分层、重点建筑精修、沿线环境补充和电影道具制作。地理底座使用局部米制坐标，正北方向相对场景 Y 轴向左约 4.70°。66,253 是输入记录数。地图中的长距离背景不代表同等精度的实景复原。

全城有自己的地面与公共环境。为了让单区可以独立下载，另有一份无分区依赖的 Context。修改 Context 不会自动同步给 City，修改共享的 regions 库则可能同时影响二者。建议开发前确定公共层的主副本。今后迁移到实时引擎时先测试一个街段，保留实例、UV、材质覆盖、源 ID 和坐标转换记录。当前仅提供 Blender 资产与开发实例。

