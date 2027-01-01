# Linthesia - Studio: historical development conversation and Blender reference audit

**Prepared:** 2027-01-01. **For:** Debian ITP #1152933, artwork copyright review, PR #3.  
**Scope:** historical conversation excerpts retrievable from the project development period (21–23 October 2026), published Blender generator scripts and verified asset inspections. **This is an explanatory timeline, not a complete unredacted chat export or a signed copyright certificate.** The initiator's GPL permission is recorded separately in `DECLARACION_PROCEDENCIA_Y_AUTORIZACION_2027-01-01.md`.

## Dated development record

| Date (Oct 2026) | What the original project conversation records | Independently available source |
|---|---|---|
| **21 Oct, 12:47–12:55 UTC** | ChatGPT operated Blender 4.3.2 and described producing 88 separate piano keys (MIDI 21–108), 3D falling notes, geometry, materials, cameras and area lights, with generated mesh data integrated into Linthesia's OpenGL/C++ renderer. | `tools/blender_generate_models.py`; `assets/blender3d/Linthesia_Modelos_3D.blend`; `src/BlenderMeshes.h`. |
| **21 Oct, afternoon UTC** | Screenshots/videos from SeeMusic were given as **visual references** for luminous notes and particles. The assistant reported an **independent** GLSL/OpenGL effects implementation rather than incorporating SeeMusic's proprietary shaders or images. These image references were *not* asserted to be embedded as graphic resources in the Blender scene packs. | Independent Linthesia rendering code; the project records include `analysis/seemusic/ESTUDIO_EFECTOS_20261021.md` on the development machine, not necessarily in the public archive. |
| **22 Oct, 01:15–01:29 UTC** | After the initiator selected seven scenes, ChatGPT reported creating `Linthesia_Pack_7_Escenarios.blend` with editable geometric objects, procedural materials, stage lighting, cameras and an animated pianist. Initial scene names included Minimalista, Concierto oscuro, Neón futurista, Auditorio clásico, Galaxia, Fuego cinematográfico and Pianista animado. | Blender scene sources in `assets/scenarios/blender/` and historical scene-generator scripts. |
| **22 Oct, 18:21–23:03 UTC** | The assistant reported integrating a MakeHuman CC0 anatomical mesh and a 2048×2048 skin texture for the pianist and hands, together with articulated fingers, UV maps and camera changes. | `assets/scenarios/blender/humano_cc0/base.obj`, `textures/middleage_male_skin_diffuse.png`, `README_ORIGEN.md`, `LICENSE.ASSETS.md`. |
| **23 Oct, around 14:06–18:25 UTC** | The assistant described a 16-bone hand rig and a MakeHuman CC0 anatomical hand mesh with **6,196 triangles per hand** in the contemporaneous project conversation. This independently establishes that the shipped 6,196-triangle geometry was already described in the original October development, before the later 8,210-triangle generator output. It does **not** recover the exact exporter version/settings. | `Manos_Anatomicas_CC0_EDITABLE.blend`; `crear_rig_manos_continuas.py`; current `.lhr` format and source-revision comparison in PR #3. |
| **23 Oct, 21:05–21:10 UTC** | The initiator requested a guitarist, drummer, male singer, female singer and complete band. The assistant reported creating editable Blender scene objects and separate animation frames, not importing external photographic scenery, then integrating them into Linthesia. | `crear_cinco_escenarios.py`, `Linthesia_Pack_7_Escenarios.blend` and stage export scripts. |

**Attribution:** This chronology records what the participants said they requested and implemented; dates and technical facts were recovered from prior ChatGPT conversations. These excerpts are historical development notes, **not standalone proof of third-party intellectual-property clearance** or a guarantee that every intermediate experiment survives.

## `forest.exr`: specifically identified as a Blender-supplied CC0 file

A search of the **Blender project's own source code and asset licensing** identifies the exact filename `forest.exr`:

1. Blender's Studio Light implementation defines `STUDIOLIGHT_WORLD_DEFAULT = "forest.exr"`.  
   <https://projects.blender.org/blender/blender/src/branch/main/source/blender/blenkernel/intern/studiolight.cc>
2. Blender itself distributes this file under `release/datafiles/studiolights/world/forest.exr`.  
   <https://github.com/blender/blender/blob/main/release/datafiles/studiolights/world/forest.exr>
3. Blender's **own** `studiolights/world/license.txt` explicitly states that **all these HDRIs are CC0**, credits **Greg Zaal / Poly Haven**, and identifies the Forest HDRI original as `ninomaru_teien`.  
   <https://github.com/blender/blender/blob/main/release/datafiles/studiolights/world/license.txt>  
   <https://polyhaven.com/a/ninomaru_teien>

**Implication:** A stray `forest.exr` string in Blender saved-state data is *compatible* with the application's bundled default viewport/studio environment; it need not represent an independently imported image. Crucially, if the specific Blender-shipped `forest.exr` were used for appearance/lighting, **that particular resource has documented CC0 provenance**. The project still needs to distinguish saved viewport lighting from any actual baked/final-rendered material. This finding does **not** establish such historical use, nor eliminate the need for review of other art.

## The JPEG ending in `1_500x500.jpg`

Searches of the retrievable October Linthesia conversations found **no recorded download, import, authorship, use or licence statement** for an image with this suffix. The name fragment is not unique: independent sites have unrelated filenames ending in `1_500x500.jpg`. No credible identification or licence should be inferred without the *complete path, full filename, actual bytes or source*. The three current Blender files and 21 historical local backup files already inspected show **no image datablock/node referencing it**, but a bare string alone cannot prove it was never used in some prior lighting experiment.

## Status and open technical issues

- The project initiator has explicitly confirmed: original fork artwork was directed by them, built by ChatGPT through Blender/Remote Desktop on their authorized computer, and is authorized for GPL-2.0-or-later distribution to the extent of rights controlled by the initiator.
- `forest.exr` is no longer an unidentified third-party filename: Blender's **official asset attribution and CC0 licence** are linked above. Please document the source as Blender Studio Light / Greg Zaal / Poly Haven, **if** relevant to shipped artifacts.
- There is **no historical chat evidence** identifying the JPEG or demonstrating that it was used in final rendered assets.
- The released 6,196-triangle hand rigs were documented in the October conversation. Their later reconstruction yielding 8,210 triangles is a **source-revision reproducibility issue**, not by itself evidence that the earlier geometry was unlicensed. Exact old exporter configuration remains to be recovered on the development machine.
- Do not merge this PR or authorize an official Debian upload without the volunteer maintainer's completed copyright/DFSG review.
