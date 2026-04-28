# 🌲 Directory Tree Generator

A lightweight, cross-platform alternative to the Unix `tree` command. Specifically designed for generating copy-pasteable ASCII art for `README.md` files.

## ✨ Features
- Automatically ignores bloated directories (`node_modules`, `.git`, `__pycache__`).
- Uses pretty Unicode characters and emojis for folders and files.

## 🚀 Usage
```bash
python3 tree.py /path/to/project
```
Outputs:
```text
📦 project
┣━ 📂 src
┃  ┣━ 📜 index.js
┃  ┗━ 📜 utils.js
┗━ 📜 package.json
```
