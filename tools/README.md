# Tools • Optional

Opening the city needs only Blender. These short examples are also included in package 10. They use Python's standard library or Blender's built-in Python. No pip installs, network calls or scene startup scripts are required.

## Check downloads

Use Python 3.10+ from the repository root or from the extracted TokyoEast folder after installing 10. Replace `downloads` with the directory holding the ZIPs and SHA256SUMS.txt. Quote paths with spaces. The command checks only the files you downloaded. Add `--city` to require 00–09 and `--crc` to read every ZIP member. Compare the checksum file with the publisher's copy when using a mirror. A hash detects changes relative to that file. It does not authenticate the publisher.

```sh
python tools/verify.py downloads --crc
```

## Build an editable neighbourhood study

Extract 10, then run **from inside TokyoEast/** with Blender on PATH. Otherwise replace `blender` with the quoted path of its executable. PowerShell users should prefix a quoted executable with `&`. These single-line commands also work with spaces in the project root when run from the stated folder.

```sh
blender --background --factory-startup --disable-autoexec --python-exit-code 1 --python tools/build_block.py -- --data Data --out Kuramae.blend --center 1597 689 --radius 125
```

The generator selects footprints by their recorded (x, y) anchor, checks winding, extrudes flat roofs, preserves one editable object per usable ring and cuts disconnected route guides. It uses metres and a flat study ground. It skips degeneracies and does not reproduce the lit set, materials, underground geometry, roof detail or architectural exceptions. Choose a radius of 5–500 m. Move the centre to `1362 14` for Asakusabashi. Use a new output name each time.

## Add a local camera

With 00, 01 and 10 extracted into the same folder, use the Akihabara entry as input. This command adds an editable local camera and writes a sibling copy. The register contains 44 original camera snapshots. Only the matching layers will appear. A snapshot restores the view and frame, leaving the current scene's illumination in place.

```sh
blender --background --factory-startup --disable-autoexec Views/aki.blend --python-exit-code 1 --python tools/camera.py -- --data Data --key F03 --out Views/Entry.blend
```

All examples create your own local outputs. Keep the notices in the download when redistributing derivatives. Code terms are in [LICENSE.txt](LICENSE.txt).
