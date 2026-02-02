# LinguaGacha（非官方繁體版說明）

> 本專案基於原作者 [neavo/LinguaGacha](https://github.com/neavo/LinguaGacha) v0.52.0 進行二次開發，僅供學習與內部使用。請尊重原授權條款並保留原始版權聲明，避免任何侵權風險。

## 專案簡介
LinguaGacha 是一款以 LLM 驅動的次世代視覺小說／電子書／字幕翻譯工具，支援多語言與多種檔案格式（.md、.ass、.srt、.epub、RenPy .rpy、RPGMaker、KiriKiri 等），可搭配 OpenAI、Anthropic、Google、SakuraLLM 或自建 API 進行機器翻譯與校對。

詳情請參照 [這](./README_Original.md)

## 本分支的新增與調整
- **離線 tokenizer**：新增對手動下載 `o200k_base.tiktoken` 的優先載入，避免因 SSL 憑證導致下載失敗。
- **繁體翻譯選項**：在 `BaseLanguage` 增加 `ZH_TW`，可直接選擇翻譯成繁體中文。
- **Prompt 調整**：繁體翻譯沿用英文 Prompt（特別針對 translategemma 模型 (使用 [ollama](https://ollama.com/library/translategemma) 本地模型布署)），修改後的預設 Prompt 位於 `resource/preset/prompt/en/`。

## 安裝與執行
1. 安裝依賴  
   ```powershell
   uv sync
   ```
2. 執行（GUI / CLI）  
   ```powershell
   uv run python app.py
   ```

## 打包（PyInstaller）
1. 產生 `requirements.txt`  
   ```powershell
   uv run python buildtools/generate_deps.py
   ```
2. 打包  
   ```powershell
   uv run python buildtools/build_exe.py
   ```
   - Windows 輸出：`dist/LinguaGacha/LinguaGacha.exe`
   - macOS 輸出：`dist/LinguaGacha.app`（onedir）
   - Linux 輸出：`dist/LinguaGacha/`（onedir，可再轉 AppImage）
   - **別忘了帶上資源檔**：將 `resource/` 整個資料夾與 `version.txt` 一起放在可執行檔同層（例如 `dist/LinguaGacha/resource`），否則啟動時找不到圖示、預設提示詞等資源。

## 離線 tokenizer 快取放置方式
- 預設快取目錄：`%LOCALAPPDATA%\tiktoken`
- 將已下載的 `o200k_base.tiktoken` 置於上述目錄，並可選擇設定  
  ```powershell
  $env:TIKTOKEN_LOCAL_DIR = "$env:LOCALAPPDATA\\tiktoken"
  ```
  程式會先嘗試讀取本機檔案，避免對 `openaipublic.blob.core.windows.net` 的網路請求。

## 使用提示（繁體 + 英文 Prompt）
- 目標語言選擇 `繁體中文 (ZH_TW)`。
- 提示詞組裝：仍使用 `prompt/en/` 底下的 `prefix.txt`、`base.txt`、`suffix.txt`、`suffix_glossary.txt`，確保輸出格式與 translategemma 的習慣一致。

## 支援與來源
- 原始專案文件、使用教學、最佳實踐請參考官方 Wiki 與 Releases：<https://github.com/neavo/LinguaGacha>
- 本分支僅描述與繁體化相關的變更，其餘功能與授權以原始專案為準。
