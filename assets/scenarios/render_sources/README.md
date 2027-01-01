# Reproducible scenario backplates (PNG source → TGA)

**Purpose:** supply the actual editable/lossless raster source images used to
produce all 19 distributed `graphics/scenarios/*.tga` files and the exact
conversion procedure. These PNGs were recovered from the development copy
of Linthesia - Studio and compared against the `v1.0.0` images.

Recreate and check **all 19 files byte-for-byte** using Python 3 and Pillow:

```sh
python3 tools/rebuild_scenario_tga.py --verify
python3 tools/rebuild_scenario_tga.py --output-dir /tmp/linthesia-rebuilt-tga
```

The second command writes only to a **new/empty destination**; no shipped file
is changed. Equivalent conversion for each PNG:

```python
from PIL import Image
Image.open(source_png).convert('RGB').save(destination_tga, format='TGA')
```

| Distributed TGA | Source PNG | Blender rendering source |
|---|---|---|
| `escena_06.tga` … `escena_12.tga` | `scenes/escena_06.png` … `scenes/escena_12.png` | `assets/scenarios/blender/renderizar_siete_escenarios.py`, frame 1 in each of seven scenes, Workbench at 1280×720. The seven Blender 4.3.2 rerenders from the shipped scene pack matched their TGA pixel data exactly on Debian in January 2027. |
| `pianista_00.tga` | `pianist/escenario_06.png` | Pianist scene, frame 1, 960×540. |
| `pianista_01.tga` … `pianista_10.tga` | `pianist/pianista_07.png`, `pianista_13.png`, …, `pianista_61.png` | `assets/scenarios/blender/render_pack_grand.py` uses frames 7…61 in steps of six, Cycles 12 samples, 960×540. |
| `piel_masculina_cc0.tga` | `../blender/humano_cc0/textures/middleage_male_skin_diffuse.png` (already in Git) | Original MakeHuman skin PNG (see `humano_cc0/README_ORIGEN.md`). |

**Reproducibility scope:** all 19 original PNG→TGA conversions produced
identical bytes with Pillow 11.1.0. The seven stage backplates also reproduced
exact pixel values directly from the present Blender source. The eleven
pianist TGAs are recovered from their *original cached PNG renders*, not
claimed to be pixel-exact reproducible from the currently modified `.blend`
scene: an isolated re-render of pianist frame 1 from the present file differs.
This distinction matters to future Debian/DFSG source reviews.

## Licensing and authorship still require human verification

A conversion match is **not** a legal licence or an authorship certificate.
Blender generators and editable projects document much of the procedural
geometry, and the MakeHuman core source geometry and skin image have documented
CC0 provenance. However, the original authorship / licence declaration for
non-MakeHuman instruments, stages, renders and possible historic third-party
inputs must still be confirmed by the relevant rights holders before Debian
archive acceptance. Do not equate packaging success with DFSG clearance.

Three current `.blend` projects and 21 historical local backup `.blend` files
were inspected on Debian (Jan 2027). Only the MakeHuman skin image was found
as a packed / node-linked external image. No Blender image datablock/node
referring to `forest.exr` or a JPEG ending `1_500x500.jpg` was found in the
files inspected. **This does not prove that earlier renders, lighting or bakes
never used those external images**. Verify historic workflows separately or
replace any uncertain inputs if their use cannot be ruled out.

## Articulated hand rigs: related but not byte-identical

In an isolated copy of the source tree, Blender 4.3.2 successfully ran
`assets/scenarios/blender/crear_rig_manos_continuas.py` and generated the two
16-bone `mesh_mano_rig_00.lhr` and `mesh_mano_rig_01.lhr` files.

| Artifact | Triangles in v1.0.0 | Triangles in isolated rebuild | Result |
|---|---:|---:|---|
| `mesh_mano_rig_00.lhr` | 6196 | 8210 | Format/source can be rebuilt; bytes differ |
| `mesh_mano_rig_01.lhr` | 6196 | 8210 | Format/source can be rebuilt; bytes differ |

The generator was executed against a **copy of the Blender source** and never
wrote to the original project. The rig script modifies the `.blend` it opens;
always run on a disposable working directory. Recovering the specific source
revision/settings of the released 6,196-triangle rigs remains separate QA work.
These regenerated 8,210-triangle outputs must **not** silently replace the
released meshes without runtime/geometry testing.

**Clarification from the project initiator (2027-01-01):** the hands underwent
subsequent geometry refinements, **which explains the increased polygon count**.
The released 6,196-triangle rigs and the current 8,210-triangle export are
different modelling revisions, rather than evidence that the extra polygons
came from a third-party model. This is the initiator's account of the
development chronology, not a byte-for-byte reconstruction of the earlier
revision.

For a reproducible Debian source package, the maintainer can either
(a) recover/document the older export settings and keep the shipped
6,196-triangle meshes, or (b) **intentionally update the package to the newer
8,210-triangle rigs**, regenerate those assets from the corresponding Blender
source and script, and verify compatibility with the Linthesia runtime.
Neither option should change the already published 1.0 release implicitly.
