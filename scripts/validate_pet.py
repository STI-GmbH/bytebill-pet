#!/usr/bin/env python3
"""Validate Bytebill desktop and web pet packages."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

from PIL import Image


CELL_SIZE = (192, 208)
COLUMNS = 8
DESKTOP_USED_CELLS = (7, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)
WEB_USED_CELLS = (6, 8, 8, 4, 5, 8, 6, 6, 6)
ABSOLUTE_PATH = re.compile(r"^(?:[A-Za-z]:[\\/]|/Users/|/home/|/var/|/tmp/)")


class ValidationError(RuntimeError):
    pass


def load_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValidationError(f"Cannot read JSON file {path}: {exc}") from exc


def validate_image(path: Path, used_cells: tuple[int, ...]) -> None:
    if not path.is_file():
        raise ValidationError(f"Missing image: {path}")

    expected_size = (COLUMNS * CELL_SIZE[0], len(used_cells) * CELL_SIZE[1])
    with Image.open(path) as source:
        image = source.convert("RGBA")

    if image.size != expected_size:
        raise ValidationError(
            f"{path} has size {image.size}; expected {expected_size}"
        )

    pixels = (
        image.get_flattened_data()
        if hasattr(image, "get_flattened_data")
        else image.getdata()
    )
    residue = sum(
        1
        for red, green, blue, alpha in pixels
        if alpha == 0 and (red or green or blue)
    )
    if residue:
        raise ValidationError(
            f"{path} has {residue} fully transparent pixels with RGB residue"
        )

    for row, used_count in enumerate(used_cells):
        for column in range(COLUMNS):
            left = column * CELL_SIZE[0]
            top = row * CELL_SIZE[1]
            cell = image.crop(
                (left, top, left + CELL_SIZE[0], top + CELL_SIZE[1])
            )
            populated = cell.getchannel("A").getbbox() is not None
            expected_populated = column < used_count
            if populated != expected_populated:
                state = "populated" if populated else "empty"
                expected = "populated" if expected_populated else "empty"
                raise ValidationError(
                    f"{path}: row {row}, column {column} is {state}; expected {expected}"
                )


def validate_desktop(directory: Path) -> None:
    manifest_path = directory / "pet.json"
    manifest = load_json(manifest_path)
    required = {
        "id": "bytebill",
        "displayName": "Bytebill",
        "spriteVersionNumber": 2,
        "spritesheetPath": "spritesheet.webp",
    }
    for key, expected in required.items():
        if manifest.get(key) != expected:
            raise ValidationError(
                f"{manifest_path}: {key!r} is {manifest.get(key)!r}; expected {expected!r}"
            )
    description = manifest.get("description")
    if not isinstance(description, str) or not description.strip():
        raise ValidationError(f"{manifest_path}: description must be non-empty")

    spritesheet = directory / manifest["spritesheetPath"]
    validate_image(spritesheet, DESKTOP_USED_CELLS)


def validate_web(path: Path) -> None:
    validate_image(path, WEB_USED_CELLS)
    maximum_size = 20 * 1024 * 1024
    if path.stat().st_size > maximum_size:
        raise ValidationError(
            f"{path} is {path.stat().st_size} bytes; maximum is {maximum_size}"
        )


def iter_strings(value: Any):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from iter_strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from iter_strings(item)


def validate_repository_json(root: Path) -> None:
    ignored = {".git", ".qa-work", ".venv", "__pycache__"}
    for path in root.rglob("*.json"):
        if any(part in ignored for part in path.parts):
            continue
        value = load_json(path)
        for item in iter_strings(value):
            if ABSOLUTE_PATH.match(item):
                raise ValidationError(f"{path} contains an absolute local path: {item}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--desktop", type=Path, required=True)
    parser.add_argument("--web", type=Path, required=True)
    parser.add_argument("--scan-root", type=Path)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        validate_desktop(args.desktop)
        validate_web(args.web)
        if args.scan_root:
            validate_repository_json(args.scan_root)
    except ValidationError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print("Bytebill validation passed.")
    print(f"Desktop package: {args.desktop}")
    print(f"Web upload: {args.web}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
