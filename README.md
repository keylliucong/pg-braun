# Braun 理容线（P&G）· 项目总库

**一个客户一个仓。** 所有专题、数据、图库、报告都在这里，按目录分，不再为每次发布单开仓库。

> 全部内容来自公开来源（厂商官网、服务目录、EPO 专利、零售商页）。**非 Braun / P&G 官方文件**，不含任何内部资料、图纸或实物测量。

## 专题

| 目录 | 回答什么问题 | 主要交付 |
|---|---|---|
| [`architecture/`](architecture/) | 产品架构：有多少型号、多少平台、零件怎么跨族共用 | 144 型号／14 平台／47 件号的架构报告（HTML／PDF／PPT／CSV） |
| [`tier-configuration/`](tier-configuration/) | 档位配置：每档箱内装什么、单独卖什么 | 档位清单口径与 36 型号完整清单 |
| [`s01-prefeasibility/`](s01-prefeasibility/) | 三形态四档位能不能共用一套结构平台 | 前期评估一页纸 + 7 份证据包（含 EPO 原文 PDF） |
| [`p0p1p2-response/`](p0p1p2-response/) | 客户提的 25 项结构问题怎么答 | 25 项逐条应答 + 数据切片 + 标准条款 |
| [`cmf/`](cmf/) | 表面处理三档怎么做才省钱 | CMF 研究 + 22 台矩阵 + 46 型号官方 finish 口径 |
| [`gallery/`](gallery/) | 配件与产品长什么样 | 47 件号配件图 / 107 型号产品图 / 14 平台图，文件名即标识 |
| [`teardown/`](teardown/) | 第三方拆机视频能支持什么、不能支持什么 | 28 条视频证据清单 + 六专题边界节 + 10 条纠错登记（[Release](https://github.com/keylliucong/pg-braun/releases/tag/teardown-research-2026.12.11-detailed)） |

## 数据口径（三处不可混用）

| 口径 | 值 | 定义 |
|---|---|---|
| 型号（去重） | **144** | 全库 `model_code` 去重 |
| 有件号映射的型号 | **131** | 出现在零件矩阵里的型号 |
| 件名去重 | **153** | 同一型号有多种标题写法，**不能当型号数用** |

## 仓库规则（从此以后）

1. **新专题 = 新目录 + tag**，不新开仓库。
2. 发布 = 打 tag + 更新本页表格；历史版本在 Release 里。
3. 每个专题目录自带 `README.md`，说明结论、方法、缺口与复现命令。
4. 数字必须能被复算：各专题目录内含 `对账.py` 或 `校验.py`。

## 历史仓库去哪了

本库由 6 个专题仓合并而来（`pg-braun-grooming-architecture`、`pg-braun-tier-configuration`、`pg-braun-s01-prefeasibility`、`pg-braun-p0p1p2-response`、`pg-braun-cmf`、`pg-braun-gallery`）。旧仓保留为**跳转页**，内容已全部迁入本库对应目录。私有档案仓 `pg-braun-grooming` 不在此列。

## 许可

文字与索引数据：CC BY 4.0。脚本：MIT。产品图与专利文献：版权归原权利人，仅作研究引用，不得商用。
