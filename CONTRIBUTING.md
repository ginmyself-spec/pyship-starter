# Contributing to PyShip-Starter

Thank you for your interest in PyShip-Starter. This guide explains how to prepare a change and what to check before you submit it.

## 1. What contributions are welcome

- **Welcome:** bug fixes, documentation, and test reports from different systems. Windows reports help most, because the window has not been opened there by hand yet.
- **Discuss first:** new features. Please open an issue before you write code.
- **Not accepted:** features that overlap with the paid editions, such as license keys, multi-language support or a one-command build script.

The source code of PyShip-Kit Pro and Studio is not in this repository, so changes to those products cannot be made here.

## 2. Before you start

- Search the [existing issues](https://github.com/ginmyself-spec/pyship-starter/issues) first. Your bug or idea may already be there.
- For a large change, open an issue and discuss it before you write code.

## 3. Development setup

Follow the [Quick Start](README.md#-quick-start) in the README.

## 4. Where things live

See [Project structure](README.md#project-structure) in the README.

## 5. Checks before you submit

CI checks the syntax of the three Python files and runs a short sample job through `BackgroundWorker`. It runs on Windows, macOS and Linux, each with Python 3.10 and 3.12.

You can run the same syntax check from the project root:

```bash
python -m py_compile core/paths.py core/worker.py app/starter_window.py
```

CI does not open a window. If you change the interface, run the app yourself and attach a screenshot to your pull request.

## 6. Branches and pull requests

- Open your pull request against `main`. All CI checks must pass.
- Start the branch name with `fix/`, `docs/` or `feat/`, for example `fix/cancel-button`.
- Write commit messages like the existing ones: a type, a colon and a short summary, for example `docs: add demo GIF to README`.
- Follow the style of the code around your change. There is no formatter or linter to set up.
- Follow PEP 8 and keep the change as small as the fix allows. Do not add new dependencies without discussing it in an issue first.
- Before opening a pull request, open the demo window yourself and confirm Run and Cancel still work.

## 7. Licensing of contributions

PyShip-Starter is released under the [MIT License](LICENSE), and your contribution will be too.

Starter, Pro and Studio share some code, so your contribution may also be used in the paid editions, without additional consent or compensation. By opening a pull request, you confirm that you have the right to submit the code and agree to both points. If you do not agree, please do not submit the contribution; you are still welcome to open an issue instead. There is nothing else to sign.

## 8. Reporting problems

Open an [issue](https://github.com/ginmyself-spec/pyship-starter/issues) and include:

- Your operating system and its version
- Your Python version (`python --version`)
- Your CustomTkinter version (`pip show customtkinter`)
- The steps to reproduce the problem, what you expected, and what happened instead

**Security problems:** please do not post them in public. Email siaojiemyself@gmail.com instead.
