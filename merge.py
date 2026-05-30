#!/usr/bin/env python3
"""
Merge latest Nerd Font symbols into any Nerd-patched font.

This script takes already-patched Nerd fonts and supplements them with any
missing glyphs from the latest Symbols Nerd Font release, producing a single
self-contained font file.

Requirements:
  - fontforge (with Python bindings)
  - fonttools

Usage:
  python3 merge.py [--source DIR] [--symbols FILE] [--output DIR]

Examples:
  python3 merge.py
  python3 merge.py --source ./fonts --symbols ./SymbolsNerdFont.ttf --output ./out
"""

import argparse
import fontforge
import os
import shutil
import sys
import tempfile
from pathlib import Path


def get_existing_cps(font_path):
    """Get set of all unicode codepoints in a font."""
    cps = set()
    f = fontforge.open(font_path)
    for glyph in f.glyphs():
        if glyph.unicode >= 0:
            cps.add(glyph.unicode)
    f.close()
    return cps


def create_symbols_subset(symbols_path, existing_cps, tmp_dir):
    """Create a temporary font containing only glyphs missing from the source."""
    sym = fontforge.open(symbols_path)

    to_remove = []
    for glyph in sym.glyphs():
        if glyph.unicode >= 0 and glyph.unicode in existing_cps:
            to_remove.append(glyph.glyphname)

    if to_remove:
        sym.selection.none()
        for name in to_remove:
            sym.selection.select(("more",), name)
        sym.clear()

    out_path = os.path.join(tmp_dir, "subset_symbols.ttf")
    sym.generate(out_path, flags=("opentype",))
    sym.close()
    return out_path


def merge_one(src_path, symbols_path, out_path):
    """Merge missing glyphs from symbols into source font."""
    existing = get_existing_cps(src_path)

    tmp_dir = tempfile.mkdtemp()
    try:
        subset_path = create_symbols_subset(symbols_path, existing, tmp_dir)

        src = fontforge.open(src_path)
        src.mergeFonts(subset_path)
        src.generate(out_path, flags=("opentype",))
        src.close()
    finally:
        shutil.rmtree(tmp_dir)

    result_cps = get_existing_cps(out_path)
    added = len(result_cps) - len(existing)
    print(f"  {Path(src_path).name}: +{added} glyphs ({len(existing)} -> {len(result_cps)})")
    return added


def main():
    parser = argparse.ArgumentParser(
        description="Merge latest Nerd Font symbols into any Nerd-patched font"
    )
    parser.add_argument(
        "--source", "-s",
        default=".",
        help="Directory containing Nerd-patched font files (default: current dir)",
    )
    parser.add_argument(
        "--symbols", "-f",
        help="Path to SymbolsNerdFont.ttf (default: auto-detect)",
    )
    parser.add_argument(
        "--output", "-o",
        default=str(Path.home() / "Library" / "Fonts"),
        help="Output directory (default: ~/Library/Fonts)",
    )
    args = parser.parse_args()

    source_dir = Path(args.source)
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Find source fonts (any Nerd-patched font)
    font_files = sorted(
        list(source_dir.glob("*Nerd*.otf")) +
        list(source_dir.glob("*Nerd*.ttf"))
    )
    # Deduplicate (glob may return same file from different patterns)
    seen = set()
    unique = []
    for f in font_files:
        if f.name not in seen:
            seen.add(f.name)
            unique.append(f)
    font_files = sorted(unique)

    if not font_files:
        print("Error: No Nerd-patched fonts found in source directory.")
        print("Place your font files there or use --source to specify the path.")
        sys.exit(1)

    # Find or download symbols font
    symbols_path = args.symbols
    if not symbols_path:
        candidates = [
            Path.home() / "Library" / "Fonts" / "SymbolsNerdFont-Regular.ttf",
            Path.home() / ".local" / "share" / "fonts" / "SymbolsNerdFont-Regular.ttf",
            source_dir / "SymbolsNerdFont-Regular.ttf",
        ]
        for c in candidates:
            if c.exists():
                symbols_path = str(c)
                break

        if not symbols_path:
            print("Error: SymbolsNerdFont not found.")
            print("Download from: https://github.com/ryanoasis/nerd-fonts/releases/latest")
            print("Then use --symbols to specify the path.")
            sys.exit(1)

    print(f"Source:     {source_dir}")
    print(f"Symbols:    {symbols_path}")
    print(f"Output:     {output_dir}")
    print(f"Fonts:      {len(font_files)}")
    print()

    total = 0
    for f in font_files:
        out = str(output_dir / f.name)
        total += merge_one(str(f), symbols_path, out)

    print(f"\nDone. Total new glyphs added: {total}")


if __name__ == "__main__":
    main()
