# OpenStreetMap data and access to the derivative database

**Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) (ODbL).** A [plain-text copy](LICENSES/ODbL-1.0.txt) accompanies this notice.

## Where to find the data

The offer of the OSM-derived geographic database under ODbL 1.0 spans the matching **scene packages 00–09** and **`TokyoEast-1.0-10-Data.zip`**. Obtain the full set for this edition. Extract the archives into the same parent directory. The files have distinct roles.

| Delivery | What it contains |
| --- | --- |
| Packages 00–09 | The editable native scene and regional geometry, transforms and associated layers. Keep the original relative directory layout when combining these files. The offer concerns the OSM-derived geographic records, including records represented in native geometry. Independent artwork and models retain their own terms. |
| `TokyoEast/Data/osm/` | Machine-readable features, ways and map records, plus the outer skyline's feature table and mesh arrays. The JSON records retain relevant attributes. The CSV contains footprints and the NPZ contains numeric geometry. |
| `TokyoEast/Data/derived/` | Additional geographic layers including bridges and transport links, paths, lots, street furniture, parks, building relationships and outer volumes. Related PLATEAU layers document the terrain, road surfaces, water and other spatial context. |
| `TokyoEast/Data/` | Reference frame, route samples and supporting scene information. Independent data such as PLATEAU footprints and height samples carry their own source notices. |

For public distribution, offer all parts of the corresponding geographic database to every recipient, including viewers of public works based on it. Make the online copy free of charge. Place working download links beside the credits or release files and verify access from outside the publishing account. If you mirror the edition, keep the corresponding data available with it. A single district, a preview or package 10 alone omits part of the offer. For free online access use the [v1.0.0 download list](https://github.com/Phantomhhh/Tokyo-East/blob/v1.0.0/docs/DOWNLOAD.md) or [all release assets](https://github.com/Phantomhhh/Tokyo-East/releases/tag/v1.0.0). Download packages 00 through 10 inclusive. Package 11 contains separate film assets and is optional.

## Origin and changes

* The source extract was [BBBike's Tokyo distribution](https://download.bbbike.org/osm/bbbike/Tokyo/) of OpenStreetMap. Its PBF header records **5 December 2026, 00:00 UTC**. The input SHA-256 was `53cf4f1dbdcadb5b9670432440d8744458df29dd609b5afdb6f8fdc15e35943e`. BBBike updates the extract. This identifier refers to the geographic input before project edits. An earlier small-area OpenStreetMap check informed names and street alignment in Akihabara.
* The city uses selected ways, features and tags. Processing included clipping, local coordinate conversion, filtering, combining and simplifying linework, and deriving bridge alignments, rail corridors, routes, green areas, frontage relationships and outer building volumes. Some heights and positions are estimates.
* The distant ground uses a raster map rendered directly from features in the BBBike extract, including roads, rails, roofs, parks, water and coastlines. It includes artistic color, shadows and an extrapolated edge. The city treats this raster as a [Produced Work](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Produced_Work_-_Guideline). The source PBF is identified for provenance. The package provides the edition's derivative layers with filtered tags.
* [PLATEAU](PLATEAU.md) supplies separate building, ground, traffic, water and appearance data. Where its records form part of an OSM-derived geographic database, this edition uses PLATEAU's ODbL option for those database contributions. Keep the PLATEAU source and change notices. Separately supplied PLATEAU content retains the stated CC BY 4.0 terms.

## When sharing your own version

| What you share | What to do |
| --- | --- |
| A copy of an OSM-derived database | Keep the notices in the database and supporting documents. Include the ODbL or its address. Where the file format prevents this, place the notice in an obvious accompanying location. |
| A changed geographic database, or a public work made from it | Offer the entire resulting derivative in machine-readable form or a file containing every change or method needed to reproduce it, including additional content. A snapshot of the original input or an upstream link by itself cannot describe later changes. Keep the resulting database under the applicable share-alike terms. |
| A rendered image, film, map or game | Put legible OSM attribution in the customary viewing location and make the license and matching data access easy to find. For a film this can be the end credits with a link in the description. For an interactive map use a visible map credit. For a game include it in the credits. Keep other asset credits where relevant. |

The ODbL governs the database rights and the uses it describes. Separate art, independently authored software and rendered works have their own rights. A file extension alone does not decide whether something contains reusable database records. Preserve ODbL access for any such records and avoid restrictions that prevent recipients from exercising their licensed rights.

See [ODbL sections 4.2–4.7](https://opendatacommons.org/licenses/odbl/1-0/), the [OpenStreetMap Foundation attribution guidelines](https://osmfoundation.org/wiki/Licence/Attribution_Guidelines) and the [OpenStreetMap copyright and source page](https://www.openstreetmap.org/copyright).
