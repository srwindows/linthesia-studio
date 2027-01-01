# Linthesia - Studio — upstream project declaration on artwork provenance and permission

**Date:** 2027-01-01

**Project:** https://github.com/srwindows/linthesia-studio

**Project account / declaration source:** `@srwindows`

**Debian:** ITP #1152933, artwork review for PR #3

## Statement confirmed by the upstream project initiator

The project initiator controlling the GitHub account `srwindows` confirmed the
following on 2027-01-01 in the Linthesia - Studio development conversation:

1. The additional 3D models, stage scenes, instruments, performers, hands,
   animations and backgrounds developed for the **Linthesia - Studio fork**
   were made **for this project at the initiator's request and under their
   creative direction**. Their production was performed with **Blender via
   an AI assistant (ChatGPT)**, which used **Remote Desktop** to operate
   Blender and work with the project files on the initiator's authorized
   development computer. The initiator provided the creative specifications,
   the Blender application and the working environment. This is a disclosure
   of AI-assisted production, **not an assertion that the initiator personally
   hand-modelled each asset, or that ChatGPT is a legal copyright owner**.
2. The initiator **expressly authorizes public reuse, modification and
   redistribution under GPL-2.0-or-later** of original contributions to the
   fork, including the editable Blender projects, project-specific procedural
   models and instruments, stage scenery, animated resources, original
   raster renders and their PNG/TGA conversions, **to the extent of any
   rights they hold or control**. The intention is ongoing community use,
   improvement, forkability and Debian packaging, not exclusive use.
3. To the best of the initiator's knowledge, those original contributions
   were made for this fork and do not incorporate third-party material with
   unknown redistribution rights, **except for third-party items already
   identified and documented**, notably MakeHuman core geometry and skin
   (CC0-1.0), and material inherited from the original Linthesia project.
   This is a good-faith statement based on the initiator's knowledge, **not a
   claim of exhaustive examination of every historical input**.

## Provenance and licence by group

| Resource group | Files/sources | Provenance / proposed redistribution basis |
|---|---|---|
| Editable piano, keys and note geometry | `assets/blender3d/Linthesia_Modelos_3D.blend`, `tools/blender_generate_models.py`, `src/BlenderMeshes.h` | Procedural Blender-generated extensions for the fork; contributor-controlled aspects offered under GPL-2.0-or-later, subject to prior copyrights. |
| Editable piano stage, guitar, drums, microphone, singer(s), band and lighting | `assets/scenarios/blender/Linthesia_Pack_7_Escenarios.blend`, scene generator scripts under `assets/scenarios/blender/`, rendered PNG/TGA backgrounds | Created for the fork using Blender by ChatGPT under the initiator's direction; original contributions authorized for GPL-2.0-or-later redistribution. Exclude any discovered unlicensed material. |
| Hands, pianist anatomical model and articulated rig | `assets/scenarios/blender/Manos_Anatomicas_CC0_EDITABLE.blend`, `crear_rig_manos_continuas.py`, `.lhr` rig exports | AI-assisted Blender/project-specific additions under GPL-2.0-or-later, **combined with third-party MakeHuman core CC0 anatomy/skin**. The rebuilt `.lhr` meshes presently differ from the distributed 1.0 binaries (documented in PR #3). |
| MakeHuman base mesh and human skin atlas | `assets/scenarios/blender/humano_cc0/base.obj`, `humano_cc0/textures/middleage_male_skin_diffuse.png`, `graphics/scenarios/piel_masculina_cc0.tga` | MakeHuman core CC0-1.0; original attribution and source documented in `humano_cc0/README_ORIGEN.md` and `LICENSE.ASSETS.md`. This confirmation does **not** attempt to relicense those third-party assets. |
| 18 original source PNG renders and their corresponding TGA conversions | `assets/scenarios/render_sources/`, `graphics/scenarios/escena_06..12.tga` and `pianista_00..10.tga` | Original raster/render outputs of the project scenes. GPL-2.0-or-later authorization applies to rights controlled by the initiator; exact 19/19 PNG-to-TGA reproduction verified in PR #3. |
| Original Linthesia code and inherited interface art | Original Linthesia code/resources, `COPYING` | Retain their original authors, licensing and copyright notices; this statement **cannot** waive third-party rights. |

## External EXR/JPEG references: evidence versus certainty

The files `forest.exr` and a JPEG ending `1_500x500.jpg` appeared as stray
strings in a prior scan. The three released `.blend` projects and 21 locally
retained historical `.blend` backups were inspected using Blender 4.3.2; none
contained an image datablock, image/environment node, packed asset or linked
library reference to either image. Only the documented MakeHuman skin appeared
as a packed external image in the relevant scene/hand projects.

Based on the initiator's best knowledge and the inspected source/render
workflow, **neither is identified as a required resource for the shipped
assets**. Nonetheless, the evidence does not establish that either was never
used transiently during early rendering, lighting experiments or bake passes.
Do not present the entire historical workflow as conclusively certified.
If later evidence reveals unlicensed content incorporated into an asset, its
provenance must be established or the affected asset replaced before upload.

## Why the statement does not substitute for Debian legal review

- This is a **record of the initiator's confirmation and permission**, not a
  digital signature, independent chain-of-title legal opinion, or declaration
  that every AI-generated detail necessarily attracts copyright protection.
- The stated GPL permission concerns rights the initiator actually controls;
  some AI-assisted output may have uncertain copyright status under national
  law. Third-party rights and upstream Linthesia GPL obligations remain.
- Debian's prospective maintainer must still verify the licence metadata and
  decide whether this evidence is sufficient, adjust `debian/copyright`, and
  seek additional written statements where needed.
- Debian's official archive upload remains on hold pending that review.

## Confirmación en español

La persona responsable del proyecto `srwindows` confirma que el trabajo gráfico
nuevo del fork fue solicitado y dirigido por ella, y generado con Blender
mediante ChatGPT utilizando Remote Desktop en su equipo autorizado.
**Confirma y autoriza** la reutilización, modificación y redistribución de sus
aportaciones originales bajo **GPL-2.0-or-later**, en la medida en que controle
los derechos aplicables. Esta autorización no cambia las licencias originales
de Linthesia ni la **CC0** de los recursos MakeHuman, y tampoco garantiza que
los archivos históricos `forest.exr` o el JPEG mencionado nunca participasen
en experimentos anteriores: esa conclusión no puede acreditarse solo con los
archivos conservados.

Review and technical reproduction evidence: https://github.com/srwindows/linthesia-studio/pull/3
