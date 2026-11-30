#!/usr/bin/env python3
"""金匮 CLI —— 自检 + 演示。

self : 六断言自检（首卷哈希、同名不覆盖、索引只增、核验通过、篡改现形、未知名不误判）
demo : 演示 snapshot → 同名再存 → verify → 篡改现形 完整流程
"""
import hashlib
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jinkui import Archive  # noqa: E402


def run_self():
    """六断言自检；断言目标先跑实际终态再落断言。"""
    tmp = tempfile.mkdtemp(prefix="jinkui-self-")
    a = Archive(base_dir=tmp)
    checks = []

    # ① 首卷 v1，哈希正确
    data1 = "资产包 V1.0".encode("utf-8")
    e1 = a.snapshot("资产包", data1)
    checks.append(("首卷v1哈希", e1["version"] == 1
                   and e1["sha256"] == hashlib.sha256(data1).hexdigest(),
                   f"version={e1['version']}，sha256前8={e1['sha256'][:8]}"))

    # ② 同名再存 v2 不覆盖：新旧两卷并存
    e2 = a.snapshot("资产包", "资产包 V2.0".encode("utf-8"))
    v1_exists = (Path(tmp) / "资产包.bin").exists()
    v2_exists = (Path(tmp) / "资产包.v2.bin").exists()
    checks.append(("同名不覆盖", e2["version"] == 2 and v1_exists and v2_exists,
                   f"v2版本={e2['version']}，v1在={v1_exists}，v2在={v2_exists}"))

    # ③ 索引只增不覆盖：三存三条
    a.snapshot("玄圭", "第三卷".encode("utf-8"))
    index = a._load_index()
    checks.append(("索引只增", len(index) == 3
                   and [e["name"] for e in index] == ["资产包", "资产包", "玄圭"],
                   f"索引{len(index)}条：{[e['name'] for e in index]}"))

    # ④ 未动卷核验通过
    checks.append(("核验通过", a.verify("资产包") is True, "最新一卷哈希一致"))

    # ⑤ 篡改现形：改文件字节，verify 返回 False
    (Path(tmp) / "资产包.v2.bin").write_bytes("被换过的卷".encode("utf-8"))
    checks.append(("篡改现形", a.verify("资产包") is False, "verify=False（哈希不符）"))

    # ⑥ 未知名不误判：无记录返回 False 而非报错
    checks.append(("未知名不误判", a.verify("从未入藏") is False, "verify=False"))

    failed = [c for c in checks if not c[1]]
    for name, ok, detail in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    print(f"self: {len(checks) - len(failed)}/{len(checks)} passed")
    return 0 if not failed else 1


def run_demo():
    """演示 snapshot → 同名再存 → verify → 篡改现形。"""
    tmp = tempfile.mkdtemp(prefix="jinkui-demo-")
    a = Archive(base_dir=tmp)
    print("== 金匮 · 档案快照冷备 演示 ==")
    print(f"describe: {a.describe()}")

    e1 = a.snapshot("体系快照", "第 7 代状态：全绿".encode("utf-8"))
    print(f"首卷入藏: v{e1['version']} sha256前8={e1['sha256'][:8]}")
    e2 = a.snapshot("体系快照", "第 8 代状态：全绿".encode("utf-8"))
    print(f"同名再存: v{e2['version']}（旧卷不覆盖，v1 仍在架上）")

    print(f"核验最新卷: {a.verify('体系快照')}")
    (Path(tmp) / "体系快照.v2.bin").write_bytes("被调包的卷".encode("utf-8"))
    print(f"调包后核验: {a.verify('体系快照')}（篡改现形）")
    print("== 演示结束：只增不覆盖，篡改必现形 ==")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "self"
    if cmd == "self":
        sys.exit(run_self())
    elif cmd == "demo":
        run_demo()
    else:
        print(__doc__)
        sys.exit(2)
