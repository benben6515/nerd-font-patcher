# Nerd Font Patcher

[English](README.md) | 繁體中文

將**最新**的 Nerd Font 圖示（3,000+ 字形）合併到任何已 patch 的 Nerd 字型中，產生單一自包含的字型檔案。

## 為什麼需要這個？

預先 patch 的 Nerd 字型可能附帶過時的圖示集。這個腳本會從最新的 [Symbols Nerd Font](https://github.com/ryanoasis/nerd-fonts) 版本中補齊缺少的字形，不需要從頭重新 patch。

特別適用於只支援**單一字型**的終端器（例如 [Warp](https://www.warp.dev)），在無法使用雙字型 fallback 方案的情況下。

## 環境需求

| 工具 | 安裝方式 |
|------|---------|
| Python 3.10+ | 系統預設 |
| [fontforge](https://fontforge.org) | macOS: `brew install --cask fontforge` / Linux: `sudo apt install fontforge python3-fontforge` |
| fonttools | `pip install fonttools` |

驗證安裝：
```bash
python3 -c "import fontforge; print('OK')"
```

## 使用方式

### 1. 準備字型檔案

將你已 patch 的 Nerd 字型檔（`.otf` 或 `.ttf`）放在同一個目錄中。

### 2. 下載 Symbols Nerd Font

從 [Nerd Fonts Releases](https://github.com/ryanoasis/nerd-fonts/releases/latest) 下載最新版本：

```bash
curl -fSL -o /tmp/NerdFontsSymbolsOnly.zip \
  "https://github.com/ryanoasis/nerd-fonts/releases/latest/download/NerdFontsSymbolsOnly.zip"
unzip /tmp/NerdFontsSymbolsOnly.zip -d /tmp/NerdFontsSymbolsOnly
```

### 3. 執行合併

```bash
python3 merge.py -s ./my-fonts -f /tmp/NerdFontsSymbolsOnly/SymbolsNerdFont-Regular.ttf -o ./output
```

或使用預設值（當前目錄 → `~/Library/Fonts`）：

```bash
python3 merge.py
```

### 4. 安裝字型

```bash
# macOS
cp ./output/*.otf ~/Library/Fonts/

# Linux
cp ./output/*.otf ~/.local/share/fonts/ && fc-cache -fv
```

## 參數選項

```
  -s, --source DIR    包含已 patch 字型的來源目錄（預設：當前目錄）
  -f, --symbols FILE  SymbolsNerdFont.ttf 的路徑（預設：自動偵測）
  -o, --output DIR    輸出目錄（預設：~/Library/Fonts）
```

## 免責聲明

本專案僅提供 patch **腳本**，不包含也不散布任何字型檔案。使用者必須透過合法授權取得字型。

Nerd Font 圖示來自 [ryanoasis/nerd-fonts](https://github.com/ryanoasis/nerd-fonts)。

## 授權

[MIT](LICENSE)
