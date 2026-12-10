#!/usr/bin/env python3
# 一页纸数字对账：所有对外数字必须能被本脚本从原始 CSV 复算出来
# 用法：python3 对账.py
import csv, collections, os
BASE = os.path.dirname(os.path.abspath(__file__))
W1 = os.path.join(BASE, "W1-备件拓扑/备件拓扑.csv")
SKU = os.path.join(BASE, "..", "架构调研", "sku_matrix.csv")

r = list(csv.DictReader(open(W1)))
m = list(csv.DictReader(open(SKU, encoding="utf-8-sig")))
out = []

def chk(name, ok, val):
    out.append((name, ok, val))

chk("47 件号", len(r) == 47, len(r))
y = sum(1 for x in r if x["跨族_本单"] == "Y")
chk("跨族 43/47", y == 43, f"{y}/{len(r)} = {y/len(r)*100:.1f}%")
sub = [x for x in r if x["本方总成归类"] in ("梳齿与导向梳", "修剪与剃刮刀头")]
chk("刀头+梳齿 31/31 跨族", len(sub) == 31 and all(x["跨族_本单"] == "Y" for x in sub),
    f"{len(sub)}/{sum(1 for x in sub if x['跨族_本单']=='Y')}")
n = [x for x in r if x["跨族_本单"] == "N"]
chk("单族 4 件＝外接电源3+挂架1", len(n) == 4
    and sum(1 for x in n if x["本方总成归类"] == "外接电源") == 3
    and sum(1 for x in n if x["本方总成归类"] == "挂架") == 1,
    [x["本方总成归类"] for x in n])
chk("件图 47/47 取到（HTTP 200）", sum(1 for x in r if x["图HTTP"].strip() == "200") == 47,
    sum(1 for x in r if x["图HTTP"].strip() == "200"))
chk("公开总成字段全为 Accessories", all(x["公开总成字段"] == "Accessories" for x in r),
    collections.Counter(x["公开总成字段"] for x in r).most_common())
rows = [x for x in m if x["type_number"] == "5544"]
uniq = collections.defaultdict(set)
for x in rows:
    uniq[x["family"]].add(x["model_name"])
chk("type 5544 覆盖 17 型号（BT8/AIO5/BG4）",
    sum(len(v) for v in uniq.values()) == 17 and len(uniq["BT"]) == 8
    and len(uniq["AIO"]) == 5 and len(uniq["BG"]) == 4,
    {k: len(v) for k, v in uniq.items()})


# —— W4 现款尺寸三项（2026-12-09 追加）——
W4 = os.path.join(BASE, "W4-尺寸基线", "尺寸基线.csv")
d4 = [x for x in csv.DictReader(open(W4, encoding="utf-8-sig")) if x["长mm"]]
cell = collections.defaultdict(set)
for x in d4:
    cell[(x["形态"], x["档位"])].add((x["长mm"], x["宽mm"], x["厚mm"]))
chk("11 个格子内同壳（每格尺寸唯一）",
    len(cell) == 11 and all(len(v) == 1 for v in cell.values()),
    {f"{k[0][:2]}{k[1]}": len(v) for k, v in sorted(cell.items())})
def vol(v):
    return float(v["长mm"]) * float(v["宽mm"]) * float(v["厚mm"])
bt = {x["档位"]: vol(x) for x in d4 if x["形态"].startswith("BT")}
ratio = bt["S9"] / bt["S7"]
chk("BT S9 体积比 S7 大 ~22%（推翻'越高越细'）", 1.20 <= ratio <= 1.24, f"{ratio:.1%}")
bg = {x["档位"]: vol(x) for x in d4 if x["形态"].startswith("BG")}
r2 = 1 - bg["S7"] / bg["S5"]
chk("BG S7 比 S5 小 ~21.5%（只有 BG 真更细）", 0.20 <= r2 <= 0.23, f"{r2:.1%}")
aio = {x["档位"]: (x["长mm"], x["宽mm"], x["厚mm"]) for x in d4 if x["形态"].startswith("AIO")}
chk("AIO S5=S7=S9 完全同壳", aio["S5"] == aio["S7"] == aio["S9"], aio)

bad = 0
for name, ok, val in out:
    print(("PASS " if ok else "FAIL ") + name + "  → " + str(val))
    bad += 0 if ok else 1
print(f"\n{len(out)-bad}/{len(out)} 通过")
raise SystemExit(1 if bad else 0)
