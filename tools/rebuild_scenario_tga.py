#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Recreate / verify the 19 redistributed TGA images from PNG source artwork.

Needs Python 3 and Pillow. No source artwork or binary asset is modified by
--verify. --output-dir writes only to a new directory, without overwriting
existing files. This is pixel/byte-level conversion, not Blender scene creation.
"""
from __future__ import annotations

import argparse
import io
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "assets/scenarios/render_sources"
TARGETS = ROOT / "graphics/scenarios"


def mapping() -> list[tuple[Path, Path]]:
    files = [
        (SOURCES / "scenes" / f"escena_{n:02d}.png", Path(f"escena_{n:02d}.tga"))
        for n in range(6, 13)
    ]
    frames = [1] + list(range(7, 62, 6))
    files += [
        (
            SOURCES / "pianist" / ("escenario_06.png" if frame == 1 else f"pianista_{frame:02d}.png"),
            Path(f"pianista_{index:02d}.tga"),
        )
        for index, frame in enumerate(frames)
    ]
    files.append((
        ROOT / "assets/scenarios/blender/humano_cc0/textures/middleage_male_skin_diffuse.png",
        Path("piel_masculina_cc0.tga"),
    ))
    assert len(files) == 19
    return files


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--verify", action="store_true", help="compare byte-for-byte with the shipped 19 .tga files")
    p.add_argument("--output-dir", type=Path, help="write regenerated TGAs into a new empty directory")
    args = p.parse_args()
    if args.output_dir is None and not args.verify:
        p.error("choose --verify and/or --output-dir")
    if args.output_dir is not None:
        target = args.output_dir.resolve()
        if target.exists() and any(target.iterdir()):
            p.error(f"output directory is not empty: {target}")
        target.mkdir(parents=True, exist_ok=True)
    matches = 0
    for original_png, relative_tga in mapping():
        if not original_png.is_file():
            p.error(f"missing original PNG source {original_png}")
        with Image.open(original_png) as image:
            stream = io.BytesIO()
            image.convert("RGB").save(stream, format="TGA")
        regenerated = stream.getvalue()
        if args.verify:
            supplied = TARGETS / relative_tga
            if not supplied.is_file() or supplied.read_bytes() != regenerated:
                raise SystemExit(f"BYTE MISMATCH: {relative_tga} from {original_png}")
            print(f"MATCH {relative_tga} <-- {original_png.relative_to(ROOT)}")
            matches += 1
        if args.output_dir is not None:
            (target / relative_tga).write_bytes(regenerated)
    print(f"RESULT: {matches}/19 byte-identical verified" if args.verify else "RESULT: 19 TGAs regenerated")


if __name__ == "__main__":
    main()
