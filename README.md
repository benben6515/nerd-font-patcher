# Nerd Font Patcher

English | [繁體中文](README.tw.md)

Merge the **latest** Nerd Font icons (3,000+ glyphs) into any existing Nerd-patched font, producing a single self-contained font file.

## Why?

Pre-patched Nerd Fonts may ship with an outdated icon set. This script fills in any missing glyphs from the latest [Symbols Nerd Font](https://github.com/ryanoasis/nerd-fonts) release — no need to re-patch from scratch.

Especially useful for terminals that only support **one font** (e.g. [Warp](https://www.warp.dev)), where the dual-font fallback approach doesn't work.

## Prerequisites

| Tool | Install |
|------|---------|
| Python 3.10+ | System default |
| [fontforge](https://fontforge.org) | `brew install --cask fontforge` (macOS) / `sudo apt install fontforge python3-fontforge` (Linux) |
| fonttools | `pip install fonttools` |

Verify:
```bash
python3 -c "import fontforge; print('OK')"
```

## Usage

### 1. Prepare your fonts

Place your Nerd-patched font files (`.otf` or `.ttf`) in a directory.

### 2. Download Symbols Nerd Font

Get the latest from [Nerd Fonts releases](https://github.com/ryanoasis/nerd-fonts/releases/latest):

```bash
curl -fSL -o /tmp/NerdFontsSymbolsOnly.zip \
  "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/NerdFontsSymbolsOnly.zip"
unzip /tmp/NerdFontsSymbolsOnly.zip -d /tmp/NerdFontsSymbolsOnly
```

### 3. Run

```bash
python3 merge.py -s ./my-fonts -f /tmp/NerdFontsSymbolsOnly/SymbolsNerdFont-Regular.ttf -o ./output
```

Or use defaults (current dir → `~/Library/Fonts`):

```bash
python3 merge.py
```

### 4. Install

```bash
# macOS
cp ./output/*.otf ~/Library/Fonts/

# Linux
cp ./output/*.otf ~/.local/share/fonts/ && fc-cache -fv
```

## Options

```
  -s, --source DIR    Source directory with Nerd-patched fonts (default: .)
  -f, --symbols FILE  Path to SymbolsNerdFont.ttf (default: auto-detect)
  -o, --output DIR    Output directory (default: ~/Library/Fonts)
```

## Disclaimer

This project only provides a patching **script**. No font files are included or distributed. Users must obtain their fonts through a valid license.

Nerd Font symbols are from [ryanoasis/nerd-fonts](https://github.com/ryanoasis/nerd-fonts).

## License

[MIT](LICENSE)
