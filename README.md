# 🚀 PyShip-Starter

**English** | [繁體中文](README.zh-TW.md)

![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![GUI](https://img.shields.io/badge/GUI-CustomTkinter%20Non--Blocking-success.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A free, MIT-licensed CustomTkinter starter that keeps your window responsive during long jobs and finds its files after PyInstaller packaging.

It is for developers who already have a Python script and want to give it a desktop window.

![PyShip-Starter demo: a background job runs with live progress, then cancels cleanly](docs/demo.gif)

## What's included

- **Background worker** (`core/worker.py`): runs your job in a separate thread, with live progress and clean cancellation.
- **Path helpers** (`core/paths.py`): find bundled files after packaging, and find the right folder for user data on each system.
- **Demo window** (`app/starter_window.py`): a small dark-mode CustomTkinter window that shows both the progress bar and the log.

## Is it right for you?

It fits well if you have a script that takes a while, such as a batch converter, scraper or AI tool, and you want a window with progress and a Cancel button.

It does not cover:

- **Mobile or web apps.** It makes desktop windows only.
- **Several jobs at once in one worker.** Each `BackgroundWorker` runs one job at a time.
- **Selling features.** License keys, multi-language support and the one-command build script are in the [paid editions](#starter-pro-and-studio).

## Requirements

- **Python** 3.10 or newer. CI tests 3.10 and 3.12.
- **CustomTkinter** 5.2.0 or newer, below 7. `requirements.txt` installs it for you.
- **Tk.** On Ubuntu and Debian, install it first: `sudo apt install python3-tk`

| System | Automated checks (no window) | Window opened by hand |
| :--- | :---: | :---: |
| macOS | ✅ | ✅ |
| Linux | ✅ | Start-up only |
| Windows | ✅ | Not yet |

Tried it on Windows? [Tell us how it went](https://github.com/ginmyself-spec/pyship-starter/issues).

## ⚡ Quick Start

1. Get the code:

   ```bash
   git clone https://github.com/ginmyself-spec/pyship-starter.git
   cd pyship-starter
   ```

   No git? Download the free ZIP from [Gumroad](https://siaojiemyself.gumroad.com/l/pyship-kit) and unzip it. GitHub always has the latest version.

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows (PowerShell):

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Install and run:

   ```bash
   pip install -r requirements.txt
   python app/starter_window.py
   ```

4. Click **Run Background Job**. The log lists 15 items and ends with `[DONE]`. Run it again and click **Cancel**: it ends with `[CANCELLED]`.

## Use your own job

Replace `sample_batch_job` in `core/worker.py`. Your function receives two arguments first: `cancel_event` and `emit`.

```python
def my_job(cancel_event, emit, files):
    for i, path in enumerate(files, start=1):
        if cancel_event.is_set():
            return {"processed": i - 1}
        convert(path)  # your own code
        emit("progress", {"pct": int(i / len(files) * 100), "log": f"Done: {path}"})
    return {"processed": len(files)}
```

Then import it in `app/starter_window.py` and start it in `_start()`:

```python
self.worker.start(my_job, files=my_files)
```

Keep the `pct` and `log` keys, because the demo window reads both. Update the window only from the main thread, never from inside your job.

## Project structure

| Path | Contents |
| :--- | :--- |
| `app/` | The demo window |
| `core/` | The background worker and the path helpers |
| `docs/` | The project web page and the images in this README |
| `.github/workflows/` | The CI checks |

## Settings and user data

There is no settings file, and the demo saves nothing to disk. To change the title, size or theme, edit the first lines of `PyShipStarter` in `app/starter_window.py`.

To store your own data, call `get_user_data_dir("MyApp")` from `core/paths.py`. It creates the folder if needed and returns its path. Use your own app name: with the default, `PyShipApp`, different apps would share one folder.

| System | Folder |
| :--- | :--- |
| Windows | `%APPDATA%\MyApp` |
| macOS | `~/Library/Application Support/MyApp` |
| Linux | `$XDG_CONFIG_HOME/MyApp`, or `~/.config/MyApp` if it is not set |

Starter only gives you the folder. Saving and loading settings for you is part of the paid editions.

## Package it as an app

With the virtual environment active:

```bash
pip install pyinstaller
pyinstaller --noconfirm --windowed --name MyApp --paths . app/starter_window.py
```

The result is in `dist/`. PyInstaller builds for the system it runs on, so build each version on its own system. This command has been tried on macOS and Linux, not yet on Windows.

If your app needs extra files, add them with `--add-data "assets:assets"` and open them with `resource_path("assets/icon.png")`.

## FAQ

### Can I use PyShip-Starter in a product I sell?

Yes. The MIT License lets you use, modify and sell software built with it. Keep the copyright and license notice in all copies or substantial portions of the code.

### Why doesn't the window freeze during a long job?

The job runs in a background thread and puts its progress into a thread-safe queue. The window reads that queue every 60 milliseconds, so it stays responsive.

### Why doesn't the job stop immediately when I click Cancel?

Cancel only sets a flag. Your job has to check `cancel_event.is_set()` regularly and return when it is true. The sample job finishes its current step first.

### Can I run two jobs at the same time?

Not with the same `BackgroundWorker`. If you call `start()` while a job is running, it returns `False` and the new job does not start.

### What happens if my job raises an error?

The worker catches it, the log shows `[ERROR]` with the message, and the Run button becomes available again.

### I get "No module named 'tkinter'". What now?

Your Python was installed without Tk. On Ubuntu and Debian, run `sudo apt install python3-tk` and start the app again.

### Is the GitHub version the same as the free Gumroad version?

The program code is the same. GitHub gets updates first.

### Where do I get help?

Open a [GitHub issue](https://github.com/ginmyself-spec/pyship-starter/issues). For security problems or help with a paid edition, email siaojiemyself@gmail.com.

## Starter, Pro and Studio

PyShip-Kit Pro and Studio add the parts you need to sell your app:

![PyShip-Kit Pro app shell](docs/preview.png)

| Module / Capability | Starter (this repo) | Pro ($49) | Studio ($99) |
| :--- | :---: | :---: | :---: |
| **Non-blocking background worker with live progress** | ✅ | ✅ | ✅ |
| **PyInstaller-safe path helper** | ✅ | ✅ | ✅ |
| **User data folder helper** | ✅ | ✅ | ✅ |
| **Multi-tab dark/light app shell with saved settings** | ❌ | ✅ | ✅ |
| **JSON multi-language support (EN / 繁中 / 日本語)** | ❌ | ✅ | ✅ |
| **Ed25519-signed offline license keys (with expiry) and keygen CLI** | ❌ | ✅ | ✅ |
| **Gumroad license verification (refund checks, activation limit) and feature gating** | ❌ | ✅ | ✅ |
| **One-command PyInstaller builder (`build_app.py`)** | ❌ | ✅ | ✅ |
| **Bilingual sales page template** | ❌ | ❌ | ✅ |
| **Client projects and team seats** | ❌ | Up to 2 devs, own products | ✅ Up to 10 devs, client work |

- **[Try the interactive preview](https://ginmyself-spec.github.io/pyship-starter/)**
- **[See Pro and Studio on Gumroad](https://siaojiemyself.gumroad.com/l/pyship-kit)**, including refunds and updates

## Contributing

Bug fixes, documentation and test reports are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) first. Changes are listed in [CHANGELOG.md](CHANGELOG.md).

## 📄 License

PyShip-Starter (this repository) is released under the [MIT License](LICENSE).

PyShip-Kit Pro and Studio are separate paid products under a commercial license. Their source code is **not** included in this repository.
