# SWJTU NSA 2026 培训 Part0 · 实战练习

欢迎来到 SWJTU NSA 2026 培训 Part0 现场实战！你的目标是**从零跑通这个项目，拿到单行 `flag{...}`**。

## 运行步骤

1. 构建环境与项目（会自动检查权限并创建 `.venv`）：
   ```bash
   make
   ```
2. 按提示修改配置：
   用 `code .`（推荐）或 `nano src/config.py` 打开 `src/config.py`，将 `READY` 改为 `True` 并填写你的 `NICKNAME`。
3. 运行程序获取 flag：
   ```bash
   make run
   ```
4. 如需清理构建产物与虚拟环境重新开始：
   ```bash
   make clean
   ```

## 遇到报错怎么办？

- **`Permission denied`**：检查报错脚本路径，使用 `chmod +x <文件路径>` 加上可执行权限。
- **缺少 `make` 或 `python3-venv`**：按终端报错提示用 `sudo apt update && sudo apt install <包名>` 补充依赖。
- **不会用某个命令**：用 `tldr <命令>` 或 `<命令> --help` 自救。
