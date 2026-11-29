#!/usr/bin/env bash
set -e

case "$PWD" in
    /mnt/*)
        echo "[!] 提示：当前位于 $PWD（Windows 磁盘挂载区），建议以后把代码放到 ~ 下。"
        ;;
esac

if ! command -v python3 >/dev/null 2>&1; then
    echo "[x] 未找到 python3，请先安装 python3。" >&2
    exit 1
fi

echo "[ok] 环境预检通过 ($(python3 --version))"
