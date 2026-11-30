#!/usr/bin/env python3
"""金匮示例：snapshot → 同名再存 → verify → 篡改现形。"""
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from jinkui import Archive  # noqa: E402


def main():
    tmp = tempfile.mkdtemp(prefix="jinkui-example-")
    a = Archive(base_dir=tmp)
    print("== 金匮 · 档案快照冷备 示例 ==")

    a.snapshot("台账", "12-01 早班台账".encode("utf-8"))
    e2 = a.snapshot("台账", "12-01 午班台账".encode("utf-8"))
    print(f"同名两卷并存：最新 v{e2['version']}，早班卷未被覆盖")

    print(f"核验未动卷: {a.verify('台账')}")
    (Path(tmp) / "台账.v2.bin").write_bytes("偷换的台账".encode("utf-8"))
    print(f"核验被换卷: {a.verify('台账')}（篡改现形，False）")
    print("== 石渠兰台：卷卷上架，永不覆盖 ==")


if __name__ == "__main__":
    main()
