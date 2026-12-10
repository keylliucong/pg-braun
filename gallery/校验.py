#!/usr/bin/env python3
# 图库一致性校验：①索引有图必有文件 ②磁盘文件必在索引 ③文件名无多余后缀
import csv, os, sys, re

G = os.path.dirname(os.path.abspath(__file__))
bad = []

def check(kind, dirname, idx, idcol, ext_ok):
    rows = list(csv.DictReader(open(os.path.join(G, "索引", idx), encoding="utf-8-sig")))
    d = os.path.join(G, dirname)
    on_disk = set(os.listdir(d)) if os.path.isdir(d) else set()
    listed = {}
    for r in rows:
        f = (r.get("文件") or "").strip()
        if not f:
            continue
        listed[os.path.basename(f)] = r[idcol]
        if not os.path.exists(os.path.join(G, f)):
            bad.append(f"[{kind}] 索引有图但磁盘缺：{f}")
    not_wild = {f for f in on_disk if f not in listed}
    if not_wild:
        bad.append(f"[{kind}] 磁盘有文件但索引里没有：{sorted(not_wild)[:5]}")
    for f in on_disk:
        stem, ext = os.path.splitext(f)
        ident = listed.get(f)
        if ident is None:
            continue
        if stem != ident:
            bad.append(f"[{kind}] 文件名与标识不一致：{f} vs {ident}")
        if ext.lower() not in ext_ok:
            bad.append(f"[{kind}] 扩展名异常：{f}")
    got = sum(1 for r in rows if (r.get("文件") or "").strip())
    print(f"{kind:6s} 索引 {len(rows):3d} 行，有图 {got:3d}，磁盘 {len(on_disk):3d}")
    return len(rows), got

a = check("配件图", "配件图", "配件索引.csv", "件号", {".jpg"})
b = check("产品图", "产品图", "产品索引.csv", "型号", {".jpg"})
c = check("平台图", "平台图", "平台索引.csv", "type_number", {".png", ".jpg"})

print()
if bad:
    print("FAIL")
    for x in bad[:20]:
        print("  ", x)
    sys.exit(1)
print("PASS 三库命名一一对应，无缺失、无多余文件")
