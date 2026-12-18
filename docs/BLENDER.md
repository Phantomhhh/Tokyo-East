# Working in Blender · 场景使用

[Download](DOWNLOAD.md) · [Camera gallery](GALLERY.md) · [FAQ](VALIDATION.md)

## First shot

Open `Views/aki.blend` for a starter scene or `City.blend` with all eight libraries. Stay in Solid mode while navigating. Numpad 0 toggles the camera view. Without a numpad use **View → Cameras → Active Camera**. Overlays start hidden. Use the viewport's two-circle Overlays icon to show them. Press F12 for a still. Use **Image → Save As** in the Render Result to keep it.

首次建议在单区入口中操作。小键盘 0 在当前相机与普通视角间切换，默认隐藏叠加层。可以通过视图右上角的叠加层按钮显示物体轮廓。F12 渲染结束后，请在图像菜单中另存结果。

## Scene choices

The full master opens on the river. Use the Scene selector near the upper right to switch among nine scenes.

| Scene | Purpose |
| --- | --- |
| 01 | General camera selection, initially `riv / Main`, frame 1100 |
| 02 | Aerial camera |
| 03 | Free exploration. Use **View → Navigation → Walk Navigation** with the mouse over a 3D viewport. Esc cancels. |
| 04 | Main route from Manseibashi to Oshiage |
| 05–09 | Akihabara side streets, Asakusabashi, Kuramae, Azumabashi and east Asakusa |

Scrub the timeline in 04–09 for the camera paths. Traffic may stop or repeat over long intervals. Real-time playback and collision-free walking are not guaranteed.

全城主场景按 01–09 排列。01 在河边，02 为高空，03 为自由探索，04 为主线，05 至 09 为五条支路。拖动时间轴即可抽查路线。长路线和交通动画的长度不同，连续播放时请检查各段动作。

## Edit a layer

* For local framing, select a camera in **CE / Cameras** in a View, then use **View → Cameras → Set Active Object as Camera**. The [camera example](../tools/README.md) creates a local snapshot.
* Locked objects in City belong to a linked library. To edit the shared source, copy the extracted tree first. Open the matching file in `regions`, save changes inside your working copy, then reopen the master. A region library by itself may lack ground, lights or a camera.
* For independent use, choose **File → Append**, browse to a regional library, enter **Collection**, select a collection and append. Disable **Instance Collections** if individual objects are needed. For updates from the source, use **Link** and consider a [library override](https://docs.blender.org/manual/en/latest/files/linked_libraries/library_overrides.html).
* To add the tower to the river View, use **File → Link → regions/sky.blend → Collection → 33 / sky**. Keep the source transforms, use relative paths and save beside the original View. Avoid adding the same collection twice. [Blender linking reference](https://docs.blender.org/manual/en/latest/files/linked_libraries/link_append.html).

需要修改单区网格时，建议先复制整个解压目录，再在副本的 `regions` 中修改。若仅复用一个模型，请在新文件中选择 **文件 → 追加** 并进入 Object 或 Collection。需要源库跟随更新时再用链接。区域文件自身可能缺少光照或地面，取景请优先用 Views。

## Film and plants

Open package 11 independently. The first camera looks at the cassette through a neutral preview setup. Append by **Collection** for props or by **Object** for cameras. In `library/Nursery.blend`, append any marked Object, for example `PH_fern_02_0`. Several plants may share the origin in library view.

| Collection in `Extras/Film.blend` | Contents | Camera frame range |
| --- | --- | --- |
| 01 • Soramimi charm | Charm assembly in local coordinates | — |
| 02 • On the windowsill | Tape player, cassette, stationery and travel pieces in a local tabletop frame | C02 · 24–101 |
| 03 • Kaminarimon lantern | Lantern, trim, ropes and the surveyed parent | C03 · 1044–1154 |
| 04 • Moored skiff | Boat, fittings and mooring lines | C04 · 997–1095 |
| 05 • Service pipes | Outdoor units, supports and facade sections | C05 · 1030–1170 |

The cameras retain the original moves, including very subtle shifts. Surrounding sets, focus targets and shot lighting are omitted. C03–C05 expect city context and may frame empty space inside this asset library. Use the same frame range after appending. Film props are supplied separately to prevent duplicates over existing city geometry. Some assets are in city coordinates, several kilometres from the origin. Use **Frame Selected** after appending. A collection instance uses its stored placement offset.

独立的电影资产库提供道具及镜头运动。前两组为桌面局部坐标，后三组保留城市空间中的父级。以集合追加可带入必要的上级结构。资产库没有整部电影的布景、声音或剪辑。请先选中对象并聚焦，再按表中时间范围预览动作。
