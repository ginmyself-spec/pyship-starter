# 🚀 PyShip-Starter

[English](README.md) | **繁體中文**

![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter%20Non--Blocking-success.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

免費、採用 MIT 授權的 CustomTkinter 起點：長時間工作不會卡住視窗，用 PyInstaller 打包後也找得到資源檔。

寫給已經有 Python 腳本、想加上桌面視窗的開發者。

![PyShip-Starter 示範：背景工作顯示即時進度，並能正常取消](docs/demo.gif)

## 包含什麼

- **背景工作**（`core/worker.py`）：在另一個執行緒跑你的工作，提供即時進度，也能正常取消。
- **路徑工具**（`core/paths.py`）：打包後找到資源檔，並找到各系統存放使用者資料的資料夾。
- **示範視窗**（`app/starter_window.py`）：深色的 CustomTkinter 小視窗，有進度條和紀錄區。

## 適合你嗎

如果你有一個要跑一段時間的腳本，例如批次轉檔、爬蟲或 AI 工具，想要有進度和取消按鈕的視窗，就很適合。

不包含：

- **手機和網頁應用：** 只做桌面視窗。
- **一個 worker 同時跑多個工作：** 每個 `BackgroundWorker` 一次只跑一個。
- **收費功能：** 授權金鑰、多語系和一鍵打包腳本在[付費版](#starterpro-和-studio)。

## 系統需求

- **Python** 3.10 以上，自動測試涵蓋 3.10 和 3.12。
- **CustomTkinter** 5.2.0 以上、低於 7，`requirements.txt` 會幫你安裝。
- **Tk：** Ubuntu 和 Debian 要先執行 `sudo apt install python3-tk`

| 系統 | 自動檢查（不開視窗） | 實際開過視窗 |
| :--- | :---: | :---: |
| macOS | ✅ | ✅ |
| Linux | ✅ | 只確認能啟動 |
| Windows | ✅ | 尚未 |

在 Windows 上試過了嗎？歡迎[告訴我們結果](https://github.com/ginmyself-spec/pyship-starter/issues)。

## ⚡ 快速開始

1. 取得程式碼：

   ```bash
   git clone https://github.com/ginmyself-spec/pyship-starter.git
   cd pyship-starter
   ```

   沒有 git 的話，可以到 [Gumroad](https://siaojiemyself.gumroad.com/l/pyship-kit) 下載免費 ZIP 再解壓縮。GitHub 上一定是最新版。

2. 建立並啟用虛擬環境：

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   Windows（PowerShell）：

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. 安裝並執行：

   ```bash
   pip install -r requirements.txt
   python app/starter_window.py
   ```

4. 按 **Run Background Job**，紀錄區會列出 15 筆，最後出現 `[DONE]`。再跑一次並按 **Cancel**，最後會出現 `[CANCELLED]`。

## 換成自己的工作

替換 `core/worker.py` 裡的 `sample_batch_job`。你的函式會先收到兩個參數：`cancel_event` 和 `emit`。

```python
def my_job(cancel_event, emit, files):
    for i, path in enumerate(files, start=1):
        if cancel_event.is_set():
            return {"processed": i - 1}
        convert(path)  # 你自己的程式
        emit("progress", {"pct": int(i / len(files) * 100), "log": f"完成：{path}"})
    return {"processed": len(files)}
```

接著在 `app/starter_window.py` 匯入它，並在 `_start()` 裡啟動：

```python
self.worker.start(my_job, files=my_files)
```

請保留 `pct` 和 `log` 這兩個鍵，示範視窗會讀取它們。只能從主執行緒更新視窗，不要在工作函式裡更新。

## 專案結構

| 路徑 | 內容 |
| :--- | :--- |
| `app/` | 示範視窗 |
| `core/` | 背景工作和路徑工具 |
| `docs/` | 專案網頁和這份 README 的圖片 |
| `.github/workflows/` | 自動檢查 |

## 設定與使用者資料

專案沒有設定檔，示範視窗也不會存任何檔案。要改標題、大小或主題，請編輯 `app/starter_window.py` 裡 `PyShipStarter` 開頭的幾行。

要存自己的資料，可以呼叫 `core/paths.py` 的 `get_user_data_dir("MyApp")`，它會在需要時建立資料夾並回傳路徑。請換成自己的程式名稱：沿用預設的 `PyShipApp`，不同程式會共用同一個資料夾。

| 系統 | 資料夾 |
| :--- | :--- |
| Windows | `%APPDATA%\MyApp` |
| macOS | `~/Library/Application Support/MyApp` |
| Linux | `$XDG_CONFIG_HOME/MyApp`，沒設定時用 `~/.config/MyApp` |

Starter 只提供資料夾，自動儲存和讀取設定是付費版的功能。

## 打包成應用程式

先啟用虛擬環境，再執行：

```bash
pip install pyinstaller
pyinstaller --noconfirm --windowed --name MyApp --paths . app/starter_window.py
```

結果在 `dist/`。PyInstaller 只會產生目前系統的版本，所以每個平台都要在該系統上打包。這行指令在 macOS 和 Linux 試過，Windows 還沒試。

如果程式需要其他檔案，用 `--add-data "assets:assets"` 加入，再用 `resource_path("assets/icon.png")` 開啟。

## 常見問題

### 可以用在要賣的產品嗎？

可以。MIT 授權允許使用、修改和販售，但完整副本或主要部分都要保留著作權與授權聲明。

### 長時間的工作為什麼不會卡住視窗？

工作在背景執行緒跑，進度放進執行緒安全的佇列，視窗每 60 毫秒取一次，所以能保持回應。

### 按了 Cancel，為什麼沒有馬上停？

Cancel 只會設一個旗標。你的工作函式要定期檢查 `cancel_event.is_set()`，成立時就結束。示範工作會先做完目前這一步。

### 可以同時跑兩個工作嗎？

同一個 `BackgroundWorker` 不行。執行中再呼叫 `start()` 會回傳 `False`，新工作不會開始。

### 工作中途出錯會怎樣？

錯誤會被接住，紀錄區顯示 `[ERROR]` 和錯誤訊息，Run 按鈕也會恢復。

### 出現「No module named 'tkinter'」怎麼辦？

你的 Python 沒有安裝 Tk。在 Ubuntu 和 Debian 執行 `sudo apt install python3-tk`，再重新啟動程式。

### GitHub 和 Gumroad 的免費版一樣嗎？

程式碼相同，GitHub 會先更新。

### 在哪裡求助？

請開 [GitHub issue](https://github.com/ginmyself-spec/pyship-starter/issues)。資安問題或付費版支援，請寄到 siaojiemyself@gmail.com。

## Starter、Pro 和 Studio

PyShip-Kit Pro 和 Studio 加上販售程式需要的功能：

![PyShip-Kit Pro 畫面](docs/preview.png)

| 功能 | Starter（這個 repo） | Pro（$49） | Studio（$99） |
| :--- | :---: | :---: | :---: |
| **不卡視窗的背景工作與即時進度** | ✅ | ✅ | ✅ |
| **支援 PyInstaller 的路徑工具** | ✅ | ✅ | ✅ |
| **使用者資料夾工具** | ✅ | ✅ | ✅ |
| **多分頁深色／淺色介面，會儲存設定** | ❌ | ✅ | ✅ |
| **JSON 多語系（EN / 繁中 / 日本語）** | ❌ | ✅ | ✅ |
| **Ed25519 簽章離線授權金鑰（可設到期日）與產生工具** | ❌ | ✅ | ✅ |
| **Gumroad 授權驗證（檢查退款、限制啟用次數）與功能分級** | ❌ | ✅ | ✅ |
| **一鍵 PyInstaller 打包（`build_app.py`）** | ❌ | ✅ | ✅ |
| **雙語銷售頁模板** | ❌ | ❌ | ✅ |
| **客戶專案與團隊席次** | ❌ | 最多 2 位開發者，限自己的產品 | ✅ 最多 10 位開發者，可接案 |

- **[試用互動預覽](https://ginmyself-spec.github.io/pyship-starter/)**
- **[到 Gumroad 看 Pro 和 Studio](https://siaojiemyself.gumroad.com/l/pyship-kit)**，退款和更新說明也在那裡

## 參與貢獻

歡迎修正錯誤、改進文件和回報測試結果，請先看 [CONTRIBUTING.md](CONTRIBUTING.md)（英文）。版本紀錄在 [CHANGELOG.md](CHANGELOG.md)（英文）。

## 📄 授權

PyShip-Starter（這個 repo）採用 [MIT 授權](LICENSE)。

PyShip-Kit Pro 和 Studio 是另外販售的付費產品，採商業授權，原始碼**不在**這個 repo 裡。
