# Debian artwork provenance report — 2027-01-01

This report separates **direct technical verification** from copyright
statements that only the relevant rights holders can make. It was prepared
against Linthesia - Studio 1.0.0 (`debian/main`) using Blender 4.3.2.

## Evidence available

| File group | Editable source and generator | Current technical result | Rights status |
|---|---|---|---|
| Keyboard and falling-note 3D meshes | `assets/blender3d/Linthesia_Modelos_3D.blend`; `tools/blender_generate_models.py` | Blender procedural cube primitives with bevels/normals | Generator source uses GPL-2.0-or-later; confirmation of all authors and copyright holders still required |
| Pianist, stage, six musicians and instruments | `assets/scenarios/blender/Linthesia_Pack_7_Escenarios.blend`; `grand_3d_export.py`, `crear_cinco_escenarios.py`, `renderizar_siete_escenarios.py` | Seven Workbench stage renders recreated exactly pixel-for-pixel | Copyright-holder authorization for original stage/music instrument artwork and any embedded non-MakeHuman material must be confirmed |
| Hands editable in Blender | `assets/scenarios/blender/Manos_Anatomicas_CC0_EDITABLE.blend`; `humano_cc0/palmas_editables_blender.py`, `crear_rig_manos_continuas.py` | Two 16-bone LHR rigs can be regenerated; current generator outputs 8210 instead of shipped 6196 triangles | Separate CC0 anatomical source from newly developed geometry; obtain original author confirmation |
| MakeHuman core source model and skin | `humano_cc0/base.obj`, `humano_cc0/textures/middleage_male_skin_diffuse.png`, `humano_cc0/README_ORIGEN.md` | Skin PNG converts byte-exact to `piel_masculina_cc0.tga`; packed in two `.blend` files | MakeHuman core assets documented as CC0, subject to normal verification |
| Seven `escena_06`–`12.tga` | New `render_sources/scenes/escena_06`–`12.png` | Direct Blender rerender matches TGA pixels; Pillow re-encode matches exact TGA bytes | Follows underlying scene artwork's rights |
| Eleven `pianista_00`–`10.tga` | New `render_sources/pianist/` PNGs, mapped in README | Byte-identical conversions; same-pixel render not asserted from modified current Blender scene | Follows underlying scene artwork's rights |

### Earlier possible dependencies on external imagery

A complete inspection of Blender image datablocks, image/environment nodes,
library links and active image paths in the **three current editable files and
21 local historical `.blend` backups** found no actual references to
`forest.exr` or a JPEG ending `1_500x500.jpg`. The only packed external image
in the recent scene/hand files was the MakeHuman skin PNG. This is **negative
technical evidence for these inspected revisions**, not a guarantee about all
rendering history. We cannot issue a categorical statement that unrelated
stock/environment images were never used in older lighting or bakes without a
rights-holder workflow declaration.

### Exact raster conversions and caveat

`python3 tools/rebuild_scenario_tga.py --verify` reports **19/19 original
binary TGA files reproduced byte-for-byte** from the PNG sources. This check
does not certify legal provenance. The render source images are included in
`assets/scenarios/render_sources/` so Debian can verify what the binaries were
built from; see `assets/scenarios/render_sources/README.md`.

## Project initiator confirmation (2027-01-01)

See `assets/scenarios/DECLARACION_PROCEDENCIA_Y_AUTORIZACION_2027-01-01.md` for the upstream initiator's subsequent confirmation of Blender/ChatGPT-assisted provenance and explicit
authorization for GPL-2.0-or-later distribution of original contributions.
This does not amount to a rights-holder declaration from separate third parties
or a complete legal assessment.

## Remaining independent licensing verification

Before a Debian archive upload, the rights holder(s) should explicitly
identify the author(s) of the non-MakeHuman Blender models, instruments,
lighting/background work and scripts; specify the applied licence(s) and
permission to redistribute editable Blender files and rendered imagery; and
confirm whether any historical external EXR/JPEG material contributed to the
shipped visuals (or replace the affected visuals if uncertain). No response
on GitHub, including this technical report, should be treated as a signed
copyright declaration from another individual.

The existing fork keeps upstream Linthesia GPL notices. This report does not
alter those notices, Debian's current packaging, or project ownership.
