#!/usr/bin/env python3
"""SWJTU NSA 2026 培训 Part0 lab ✨"""

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

import config

ROOT = Path(__file__).resolve().parent.parent
STAGE_FILE = ROOT / "build" / "stage.dat"
SEED = "nsa-linux-101-2026"
MASK = 0x5A
OBFUSCATED = [
    60, 54, 59, 61, 33, 45, 105, 54, 57, 106, 55, 105, 5, 104, 5,
    54, 107, 52, 47, 34, 5, 41, 50, 105, 54, 54, 5, 104, 106, 104, 108, 39,
]


def expected_digest() -> str:
    return hashlib.sha256(SEED.encode("utf-8")).hexdigest()[:16]


def build_stage() -> None:
    STAGE_FILE.parent.mkdir(parents=True, exist_ok=True)
    payload = {"seed": SEED, "digest": expected_digest()}
    STAGE_FILE.write_text(json.dumps(payload), encoding="utf-8")
    print(f"[build] 已生成 {STAGE_FILE.relative_to(ROOT)}")


def check_windows_env() -> bool:
    if sys.platform.startswith("win") or os.name == "nt":
        print(
            "[!] 不好！检测到你好像在 Windows 原生终端（PowerShell / CMD）里呢(っ °Д °;)っ！\n"
            "    请切换到 WSL2（Ubuntu）终端后再执行吧！",
            file=sys.stderr,
        )
        return True
    return False

def run_app() -> int:
    if not STAGE_FILE.exists():
        print("[!] 看起来还没有执行过构建呢，试试看执行: make ?", file=sys.stderr)
        return 1
    try:
        data = json.loads(STAGE_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        print("[!] Oops! 构建产物好像损坏了ヽ(*。>Д<)o゜，请执行: make clean && make 清理再重新构建吧", file=sys.stderr)
        return 1

    if data.get("digest") != expected_digest():
        print("[!] 构建校验失败，请执行: make clean && make", file=sys.stderr)
        return 1

    if not config.READY or not str(config.NICKNAME).strip():
        print(
            "[!] 看起来你还没有完成配置呢( •̀ ω •́ )✧：请用 `code .` 或 `nano src/config.py` 打开配置文件，\n"
            "    将 READY 改为 True 并填写 NICKNAME，保存后重新运行 `make run` 吧！",
            file=sys.stderr,
        )
        return 1

    flag = "".join(chr(b ^ MASK) for b in OBFUSCATED)
    print(flag)
    return 0


def main() -> int:
    if check_windows_env():
        return 1

    parser = argparse.ArgumentParser(description="SWJTU NSA 2026 培训 Part0 lab")
    parser.add_argument("--build", action="store_true", help="Generate build stage")
    args = parser.parse_args()

    if args.build:
        build_stage()
        return 0
    return run_app()


if __name__ == "__main__":
    raise SystemExit(main())
