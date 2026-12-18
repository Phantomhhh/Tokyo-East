# Project PLATEAU · FY2025 data attribution

**TOKYO EAST Community Edition adapts Japan's Project PLATEAU 3D city models for Chiyoda, Taito and Sumida.** The Ministry of Land, Infrastructure, Transport and Tourism (MLIT) publishes the data through the [G-Spatial Information Center](https://www.geospatial.jp/ckan/). Copyright in the open city model data belongs to the relevant local governments as set out in [PLATEAU site policy, section 3](https://www.mlit.go.jp/plateau/site-policy/).

> 出典　国土交通省「3D都市モデル（Project PLATEAU）千代田区・台東区・墨田区（2025年度）」および東京都・台東区等関係地方公共団体。上記データを加工して TOKYO EAST Community Edition を作成。国土交通省・各自治体の公式成果物ではありません。

## Source records

The table links the public catalogue entries and the exact CityGML resources used for this edition. The CityGML downloads are large. The year identifies the release cycle, and the source observations span different dates.

| Catalogue | Source authority identified in the package | Use in the city |
| --- | --- | --- |
| [13101 · Chiyoda 千代田区](https://www.geospatial.jp/ckan/dataset/plateau-13101-chiyoda-ku-2025) · [CityGML v5](https://assets.cms.plateau.reearth.io/assets/d1/e11ec4-3ad6-4923-a441-32cbd7455dee/13101_chiyoda-ku_pref_2025_citygml_1_op.zip) | Tokyo Metropolitan Government, Bureau of Urban Development (東京都都市整備局都市づくり政策部広域調整課). The metadata also names PASCO Corporation (株式会社パスコ). | Akihabara and Kanda River buildings, road areas, bridges, water, terrain and photographic surface atlases. The [related dataset](https://assets.cms.plateau.reearth.io/assets/73/7dcd3e-a845-4331-b013-1542449f7e5e/13101_chiyoda-ku_2025_related.zip) informed rail alignment. |
| [13106 · Taito 台東区](https://www.geospatial.jp/ckan/dataset/plateau-13106-taito-ku-2025) · [CityGML v5](https://assets.cms.plateau.reearth.io/assets/80/45b2b1-5a88-40ab-9877-70b540b8707e/13106_taito-ku_city_2025_citygml_1_op.zip) | Taito City (台東区都市づくり部都市計画課). The metadata also names PASCO Corporation and Kokusai Kogyo Co., Ltd. (国際航業株式会社). | Asakusabashi, Kuramae, Asakusa and adjoining tiles. Roof projections, building surfaces, attributes, photographic textures, streets, water and terrain. |
| [13107 · Sumida 墨田区](https://www.geospatial.jp/ckan/dataset/plateau-13107-sumida-ku-2025) · [CityGML v5](https://assets.cms.plateau.reearth.io/assets/a6/8b550a-071a-4e70-9296-4dc203a0065f/13107_sumida-ku_pref_2025_citygml_1_op.zip) | Tokyo Metropolitan Government, Bureau of Urban Development (東京都都市整備局都市づくり政策部広域調整課). The metadata also names PASCO Corporation. | East-bank and Oshiage buildings, photographic surfaces, transport and terrain. Overlapping tiles can include features outside the source ward. |

The [package evidence table](PLATEAU-SOURCES.csv) locates the README, metadata XML and source register inside each of the three official ZIP files. It includes SHA-256 digests for those nine records, computed on the uncompressed member bytes. The registers identify underlying sources such as Tokyo government surveys and data from the Geospatial Information Authority of Japan. Approval numbers in those registers refer to the upstream work.

## Changes made for this edition

The city uses selected features and attributes, converted to approximate local metres, rotated, clipped, deduplicated and remeshed. Building heights and ground levels were adjusted, some footprints simplified, surfaces re-triangulated and selected façades or structures rebuilt. Texture processing included selection, resizing, atlas packing, UV remapping and material adjustments. Local detailing and artistic replacements can depart substantially from actual conditions. These changes are the project's responsibility. Public agencies did not produce or approve this adaptation.

The Kaminarimon lantern uses a remapped area of Taito's original image `udx/bldg/53394653_bldg_6697_appearance/TIAF9049.jpg`. The project changed the shader and recreated paper folds and light transmission. The Nakamise shop layouts and painted shutters also draw on Taito appearance references `MAT_7157.jpg` and `MAT_7186.jpg`. The shutters were newly drawn. Independent rights in depicted artwork and religious objects may apply.

## Terms and limits

Each source package's README permits use under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and lists [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) among its alternatives. Its general metadata XML identifies CC BY 4.0. We use CC BY 4.0 for the PLATEAU source material and the available ODbL option for database contributions integrated into [OSM-derived layers](ODbL.md). Keep the source, license and change notices when sharing these adaptations. Add your own changes and avoid presenting adaptations as the work of MLIT or the municipalities.

The [site policy](https://www.mlit.go.jp/plateau/site-policy/) flags individual rights notices and statutory limits, including Japan's Survey Act. Review the [official guidance, handbook 10](https://www.mlit.go.jp/plateau/libraries/handbooks/) and the source register for the intended reuse of survey results. A copyright license alone does not establish survey authorization. Check separate rights in incidental photographs, artwork, signs, recognizable faces, plates or marks before reuse. The source licenses and this notice carry no endorsement or guarantee of completeness or accuracy.
