# Checks, limits and FAQ · 验证与限制

[Start](DOWNLOAD.md) · [Scene guide](BLENDER.md) · [Rights](../LICENSE.md)

## What was tested

* Windows, Blender 5.3.1 build `6dba84d904e6`, Ryzen 9 9950X3D, 64 GB system memory and a GeForce RTX 5090 with 32 GB VRAM. This was the production test machine. We have no measured minimum specification or macOS, Linux or older-version compatibility result.
* The 12 standard ZIPs include 20 native Blender files. Each of the eight Views links the shared Context and one specific regional layer. City links eight regional libraries. Each download includes the same legal notices.
* A separate Windows AppContainer run used a clean copy of Blender and extracted downloads. Access to the original archive and the original scene location was denied. Tests included the city, one region on its own, packed images, a small CPU render, appending a plant and a film collection, saving and reopening, and running the example tools. The CPU preview checks function at low resolution. It is separate from the gallery renders.
* Ten City camera comparisons were rendered on the same machine from the original city and the extracted public scene. The camera matrices, focal lengths, lens shifts, frames, exposure and color transform were matched. Cycles used OptiX, 24 samples, a fixed seed and denoising. The output was 1792 × 1120. The public gallery includes only the Community Edition side. These stills do not test every animation frame.
* The optional block example at (1597, 689) with a 125 m radius generated 162 editable footprint meshes and two route segments. Results vary with selection and data version.

## Memory and viewport

One full-scene GPU comparison run reached approximately 46 GiB of Blender process working set on this machine. GPU memory in use across the system rose above 24 GiB. These observations depend on the shot, driver, caches and render options. The packaged files default to CPU Cycles for compatibility. Start with one layer and Solid view. If memory is tight, try only a prop, one object via Append or a generated block. Smaller images reduce some buffers but do not reduce the full geometry footprint. Save a working copy before changing render devices.

实测机器为 64 GB 内存、RTX 5090 32 GB，完整城市测试曾使用约 46 GiB 的 Blender 进程工作集。这个数字不等于最低配置。配置较低时请先试单区或从资产库追加单个对象。全城场景载入和构建加速结构需要时间。

## Known differences

| Area | What to look for |
| --- | --- |
| People | 224 scan-based placements across seven layers were reassigned to background figures. Pose, hair, clothing, props and movement differ. Some figures are static. Recheck shoes, steps, hand contact and silhouette before close shots. |
| Vehicles and shops | Selected vehicle trim, omitted texture channels, simplified cabin details and relettered panels change reflections and typography. Small badges, marks and incidental signage remain. Some ads are fictional. |
| Regional downloads | Views exclude all other regional layers. For example, a river-only file lacks the detailed tower in the distance. Roof geometry and the corridor layers overlap geographically. |
| Ground and distance | Surveyed features coexist with inferred surfaces and simplified or joined buildings. Some facades are photographic, distant textures can be soft, and isolated layers can expose gaps. |
| Motion and editing | Route cameras have much longer timelines than many actions. Check individual frame ranges. No guarantee of collision, simulation or continuous motion across the whole walk. Film cameras omit their full lighting and focus rigs. |
| Privacy and scope | Project startup texts, movie audio and stale source paths were removed. Map coordinates and deliberately authored location information remain. Review visible signs and recognizable third-party works for your intended use. |

## FAQ

**Where is the textures folder?** File-based images are packed. Relative names such as `//textures/…` describe how Blender could unpack them. Avoid unpacking into a shared working tree without taking a copy first.

**Can I open just City?** It needs all eight regional files. A View is the smaller entry point for an individual layer.

**Why does Solid mode look flat?** The production appearance comes from Cycles, materials and the world. A viewport screenshot may look very different. Use F12.

**Why can’t I select the facade?** Check whether it is a linked library object, a collection instance or a joined backdrop. [Edit a layer](BLENDER.md#edit-a-layer) describes the options.

**Does this recreate the film?** It gives access to the city and selected assets. Private shot assemblies, the editorial timeline, sound and final grading are excluded.

**May I publish my game or renders?** Review [component terms](../LICENSE.md), [credits](../LEGAL/CREDITS.md) and [database availability](../LEGAL/ODbL.md). A particular use may require separate clearance.

