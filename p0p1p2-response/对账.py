#!/usr/bin/env python3
# P0/P1/P2 应答包的公开数字对账：每个对外数字都要能从 data/ 与原始台账复算
import csv, collections, os, sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
RAW = os.environ.get("P12_RAW", "")  # 可选：指向原始 架构调研/ 目录做全量复算

def rows(name):
    return list(csv.DictReader(open(os.path.join(D, name), encoding="utf-8-sig")))

out, bad = [], 0
def chk(name, ok, val):
    global bad
    out.append((name, ok, val))
    if not ok: bad += 1

parts = rows("件号覆盖.csv")
cats = {r["类别"]: r for r in rows("类别汇总.csv")}

chk("件号 47 个", len(parts) == 47, len(parts))
chk("类别件数 19/13/12/2/1",
    [len([p for p in parts if p["类别"] == c]) for c in
     ("梳齿与导向梳", "外接电源", "修剪与剃刮刀头", "充电底座", "挂架")] == [19, 13, 12, 2, 1],
    {c: len([p for p in parts if p["类别"] == c]) for c in set(p["类别"] for p in parts)})

comb = [p for p in parts if p["类别"] == "梳齿与导向梳"]
head = [p for p in parts if p["类别"] == "修剪与剃刮刀头"]
chk("梳齿 19/19 跨族（≥2 族）", all(int(p["覆盖族数"]) >= 2 for p in comb), len(comb))
chk("梳齿 11/19 跨三族", sum(1 for p in comb if p["跨三族"] == "是") == 11,
    sum(1 for p in comb if p["跨三族"] == "是"))
chk("刀头 12/12 跨族（≥2 族）", all(int(p["覆盖族数"]) >= 2 for p in head), len(head))
chk("刀头 10/12 跨三族（高于梳齿 58%）",
    sum(1 for p in head if p["跨三族"] == "是") == 10,
    sum(1 for p in head if p["跨三族"] == "是"))
chk("梳齿覆盖 131 型号、最强单件 104",
    cats["梳齿与导向梳"]["覆盖型号并集"] == "131" and "104" in cats["梳齿与导向梳"]["最多单件覆盖"],
    cats["梳齿与导向梳"])
chk("底座 2 件号、跨三族、覆盖并集 67",
    cats["充电底座"]["件号数"] == "2" and cats["充电底座"]["跨三族件号数"] == "2"
    and cats["充电底座"]["覆盖型号并集"] == "67", cats["充电底座"])

mk = {r["口径"]: r["数值"] for r in rows("型号口径.csv")}
chk("三个型号口径 144／131／153 并存",
    mk.get("全部型号(model_code 去重)") == "144"
    and mk.get("有件号映射的型号") == "131"
    and mk.get("件名去重(model_name)") == "153", mk)

dock = rows("底座装箱台账.csv")
chk("底座装箱台账只有 5 条、4 个型号",
    len(dock) == 5 and len({d["型号"] for d in dock}) == 4,
    f"{len(dock)} 条 / {sorted({d['型号'] for d in dock})}")

pw = rows("电源电压分组.csv")
v23 = [p for p in pw if p["电压标记"] == "2.3V"]
chk("2.3V 电源只覆盖 S3（镍氢旁证）",
    len(v23) == 4 and all(p["覆盖档位"] == "S3" for p in v23),
    [(p["件号"], p["覆盖档位"]) for p in v23])

for name, ok, val in out:
    print(("PASS " if ok else "FAIL ") + name + "  → " + str(val))
print(f"\n{len(out)-bad}/{len(out)} 通过")
sys.exit(1 if bad else 0)
