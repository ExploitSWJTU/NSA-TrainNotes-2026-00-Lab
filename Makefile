.PHONY: all run clean

VENV_PY := .venv/bin/python

all: build/stage.dat

.venv/.ready: scripts/precheck.sh
	./scripts/precheck.sh
	python3 -m venv .venv
	@touch .venv/.ready
	@echo "[venv] 已创建虚拟环境 .venv/"

build/stage.dat: .venv/.ready src/app.py
	@mkdir -p build
	$(VENV_PY) src/app.py --build

run: all
	@$(VENV_PY) src/app.py

clean:
	rm -rf build .venv
	@echo "[clean] 已清理 build/ 与 .venv/"
