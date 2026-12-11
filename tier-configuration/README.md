# 博朗理容档位配置阶梯（BT / AIO / BG）

按**档位**而不是按平台看配置：每个档位（BT3/5/7/9、AIO3/5/7/9、BG3/5/7）随箱自带什么、哪些要另买、同档位内型号之间差在哪。

配套的架构调研（平台与配件共用）在 [pg-braun-grooming-architecture](https://github.com/keylliucong/pg-braun-grooming-architecture)。

**[在线报告](https://keylliucong.github.io/pg-braun-tier-configuration/)** · [口径文件](data/frozen_rule.json) · [覆盖与方法](data/coverage.md) · [结论原文](data/conclusions.md)

非官方研究，与 Procter & Gamble / Braun 无隶属关系。

---

## 结论（三句）

1. 11 个档位中 **10 档**达到每档 ≥5 个型号有清单（BG7 仅 2 个型号，不适用 n≥5 判据）；其中 **9 档**有 ≥2 份完整清单，可判「某类未出现」；BG3 无完整清单、BG7 仅 1 份，只能判「有」与「未核」。
2. **36 个完整清单型号**里，同档位型号之间的配件分歧为 **0–4 类**：BT7 4 类（n=5）、BT5 3 类（n=4），其余各档 0–2 类。
3. 该幅度**对「完整清单」判据敏感**：严格判据下 BT7 的 4 类分歧消失（0 类），BT5 由 3 类降至 2 类，AIO5 由 2 类降至 1 类。故本报告只陈述观察到的分歧，**不做档间排序**；要支撑排序，每档需 ≥5 个完整清单型号，当前单档最多 5 个，仅达下限。

## 数据与口径

| 项 | 值 |
|---|---|
| 分母 | 144 个整机型号 |
| 有文字清单 | **66** 个型号 |
| 可映射件号 | **58** 个型号 |
| 完整清单（过四条规则） | **36** 个型号 / 46 份清单 |
| 类级证据 | 9 个型号有类级记录，其中 7 个至少一类有明确判断 |

**完整清单四条规则**（原文见 `data/frozen_rule.json`）：
1. 来源是箱内清单区块（witb / Lieferumfang / contenu / contenido）
2. 条目 ≥3
3. 含电源件（SmartPlug / Netzteil / 适配器）**或**含主体机型条目
4. 有宣称数时条目数 ≥ 宣称数；同型号跨站条数差 <2

被四条规则各自砍掉的量：条目<3 计 152 条、条目<宣称 13 条、跨站差≥2 计 5 条、无电源且无主体 4 条。

**两个独立实现同得 36**：同一规则由两条独立实现复算，均得 46 份 / 36 型号 / 9 档。另一实现未做件号过滤时得 49 个型号；因本报告是件号级矩阵，采用经件号过滤的 36 个型号样本（差异见 `data/reconcile.csv`）。

## 数据表

| 文件 | 内容 |
|---|---|
| [`data/tier_matrix.csv`](data/tier_matrix.csv) | 11 档 × 47 件号 = 517 行；含 `n_complete` 与空白类型（未出现／未出现-单样本／未核／结构不适用） |
| [`data/completeness.csv`](data/completeness.csv) | 220 个「型号 × 站点」逐条判定与省略原因 |
| [`data/tier_class_answers.csv`](data/tier_class_answers.csv) | 11 档 × 5 类的「有／无／几类」与依据 |
| [`data/class_level.csv`](data/class_level.csv) | 类级证据原始行（9 个型号 × 5 类） |
| [`data/list_samples.csv`](data/list_samples.csv) | 五份清单原文（意／法／西／波／荷） |
| [`data/suite_size.csv`](data/suite_size.csv) | 宣称套件数与清单条目数对照 |
| [`data/variant_diff.csv`](data/variant_diff.csv) | 同型号国别／版本差异 |
| [`data/reconcile.csv`](data/reconcile.csv) | 两套实现的逐型号对账 |

## 局限

- 清单多为省略式：66 个有清单型号里只有 36 个可算完整枚举，其余只能证「有」、不能证「无」。
- 电商渠道基本不可用（Walmart/Target/Currys/MediaMarkt 等被反爬拦截），仅贡献 9 个型号的类级证据。
- 分歧幅度随判据变化，故不提供档间排序。
- 数据截止 **2026-12-08**。

## 拆机视频证据边界（2026-12-11）

**证据等级：第三方视频证据，非实测。** 只回答"看见什么、在哪一层"；本节不改动上文任何数字、分子分母、件数与覆盖率。

- **B4 两套计数不可互换**：包装上的"3／9／12／13 合一"是宣称数（`上手与横评证据.html` #15，00:00–01:35），与"36 个完整清单型号／46 份清单"的清单件数口径不同；引用须标"宣称"，两者不得互相加减。

## 版权

文字与数据采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
产品图与件号图来自 Braun / P&G 官方页面，**版权归原权利方**，仅作研究引用与来源标注。商标与产品名归其各自所有者。
