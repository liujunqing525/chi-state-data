# Available-to-promise inventory · Can we accept another order?

[Warehouse calculator](https://chistatedata.com/examples/warehouse) · [Practice inputs](https://chistatedata.com/examples/agent.json) · [JSONL dataset](https://huggingface.co/datasets/jyjh001-001/available-to-promise-inventory) · [中文](#中文)

A warehouse received **120 units** and shipped **96**. Up to **6** of the remaining units may be damaged. Sales asks for **20 more**. What if the customer accepts **18** instead?

**You can promise 18 now.** For 20, ask inspection just one question. Are there at most four damaged units? If yes, 20 fit. A fifth damaged unit leaves only 19.

## How to calculate available stock and prevent overselling

Use one item, one unit and one inventory snapshot. With physical stock on hand, subtract reserved stock and damaged stock once. With an original batch total, first remove units already shipped. Never deduct shipments again from a count that already excludes them. Stop if claims overlap, counts conflict or other holds are unknown.

```text
available stock = physical stock on hand - reserved stock - damaged stock
```

For the warehouse above, 120 − 96 = 24 units are on hand. None are reserved. Each row below is a separate scenario. The two requests are alternatives.

| Inspection evidence | Available units | Order 20 | Order 18 |
| --- | --- | --- | --- |
| Between 0 and 6 damaged | 18–24 | HOLD | YES |
| Found 3 so far, at most 6 | 18–21 | HOLD | YES |
| Final count of 3 damaged | 21 | YES | YES |
| Final count of 5 damaged | 19 | NO | YES |

### Stock availability example with reserved and damaged units

Start with a separate shelf count. A customer needs 20. There are 24 units on hand, 2 reserved and no other claims. Does the answer change after inspection?

| Inspection status | Available stock | Can we promise 20? |
| --- | --- | --- |
| All checked, none damaged | 22 | YES |
| No damage count yet | 0–22 | HOLD |
| Three confirmed damaged, all checked | 19 | NO |

**Cleared stock.** If the inspection confirmed zero damage, available = on hand - reserved.

```text
On hand = 24
Reserved = 2
Available = 22
```

Check the subtraction independently. 24 - 2 = 22. If inspection is unfinished, this value is only an upper bound.

**Damaged stock.** Now test a different outcome for the same shelf. Inspection confirms 3 damaged units outside the reservations. Copy this JSON record into a local test.

```json
{"on_hand": 24, "reserved": 2, "damaged": 3, "requested": 20, "available": 19}
```

Available = on hand - reserved - damaged. Here, 24 - 2 - 3 = 19. An order for 20 fails. Change only the requested quantity to 19 and it fits exactly. As a counterexample, replace the final damage count with “at least 3” and leave the rest uninspected. Now 19 is the **maximum**, so a request for 19 must wait. A new stocktake replaces the prior record.

## Verify the decision, then reuse the rule

1. Read the [synthetic inputs](https://chistatedata.com/examples/agent.json). For each order, list the possible damage totals. An unfinished count gives a lower bound. Keep any valid upper bound. Without one, damage can be as high as all uncommitted units.
2. Subtract the largest and smallest possible loss to get the lowest and highest usable counts. **YES** if the lowest covers the request, **NO** if even the highest falls short, **HOLD** otherwise. Check your result against [12 reference decisions](https://chistatedata.com/examples/replay.json).
3. Change just the order quantity. Report the source, stock snapshot, assumptions, range, decision and smallest missing fact. Keep private inventory local. The [agent guide](https://github.com/liujunqing525/liujunqing525/tree/main/skills/check-inventory-promise) explains how to stop on conflicts.

CHI models stock availability for a single snapshot. This example does not lock stock, write off goods, check future receipts or reserve inventory across simultaneous orders.

## Offline Python example · same evidence, different question

A print shop printed five sheets and delivered four. Nobody recorded spoilage. Can it promise two more sheets? What if the customer only needs one?

[CHI website](https://chistatedata.com/) · [Interactive experiment](https://chistatedata.com/open-r01/start) · [Agent entry](agent.json)

## Inventory with missing data

How much stock is **available to promise** when the damage count is unknown? Try these three synthetic cases. Each page lets you change a number and inspect a JSON record. No sign-in is required.

| Case | What to check |
| --- | --- |
| [Spare parts](https://chistatedata.com/examples/inventory) | Does yesterday’s inspection change a new stocktake? |
| [Warehouse orders](https://chistatedata.com/examples/warehouse) | When the exact loss arrives, should you still deduct its upper bound? |
| [Delivery training](https://chistatedata.com/examples/delivery) | Can one record support two different answers? |

**For AI agents** — Read the [case inputs and rules](https://chistatedata.com/examples/agent.json) first. Predict each outcome, change the request independently, then check against the interactive pages. The Python print-shop example below accepts counts and question thresholds from 0 to 5. The web cases use their own inventory model for larger counts.

## Try it without the answer key

Read the [model](model.json), [batch](batch.json) and [decision rule](consumer.json). Before opening the Python files, list the possible numbers of sheets left. Which promise can you rule out? What would you ask the printer next?

Check your reasoning with Python 3.10+ and its standard library. Run inside this folder without a network connection.

```sh
python3 -B replay.py
python3 -B test_replay.py
```

The example rows are possible states, not measured facts. In a working copy, change the unknown count to zero and rerun. Then change just the question. Which parts of the record are still useful?

**A new revision replaces the last one.** Combine known observations within the newest revision only. Never fill gaps from an older revision. A null count means unknown. Keep the model, observations, revision and rule together. Recheck access and recompute for each question.

For a second experiment, compare the [website exercise](https://chistatedata.com/open-r01/start) with your own results. The website has a separate [machine-readable index](https://chistatedata.com/open-r01/agent.json). The two formats differ. Compare decisions, not file layouts.

The MIT license covers this repository's example and accompanying files. Linked publications, the website and brand assets are outside this repository. Report synthetic counterexamples only. The exercise cannot authenticate records, grant access, certify a product or establish economic savings.

## 中文

### 可用库存怎么算？已预留、破损数未查清，还能接单吗？

[免登录试算](https://chistatedata.com/examples/warehouse?lang=zh) · [先读题目](https://chistatedata.com/examples/agent.json) · [合成题库 JSONL](https://huggingface.co/datasets/jyjh001-001/available-to-promise-inventory) · [Agent 复核指南](https://github.com/liujunqing525/liujunqing525/tree/main/skills/check-inventory-promise)

一批 120 件，已发 96 件，余下的货里最多有 6 件破损。客户想追加 20 件，也能接受 18 件。**现在可以承诺 18 件。** 若想承诺 20 件，只需确认破损总数是否不超过 4 件。

**可用库存 = 在库实物数 − 已预留数量 − 破损数量**。同一时点、同一物品、同一单位，预留与破损互不重叠，没有其他占用。实物盘点已经扣除了出库数量时，不能再扣一次。数量冲突或存在重复占用时，先核实。

| 质检证据 | 可用数量 | 追加 20 件 | 改订 18 件 |
| --- | --- | --- | --- |
| 破损 0 至 6 件 | 18 至 24 | 待核 | 能 |
| 已发现 3 件，最多 6 件，未查完 | 18 至 21 | 待核 | 能 |
| 最终确认共 3 件 | 21 | 能 | 能 |
| 最终确认共 5 件 | 19 | 不能 | 能 |

两笔需求分别判断。

### 预留库存与质检结果

同一货架实有 24 件，预留 2 件，客户要 20 件。若查明没有坏件，可用 22 件，可以承诺。若尚未查验，22 件只是上限，需等质检结果。

[独立算例](#stock-availability-example-with-reserved-and-damaged-units)中，在库 24 件，已预留 2 件，另有 3 件确认破损，可用量为 24 − 2 − 3 = 19 件。要 20 件不够，改订 19 件刚好。若只知道至少有 3 件破损，19 件就是上限，答复应改为待核。最少可用量也够才承诺，最多可用量仍不够就拒绝，其余待核。它只回答这批货够不够，实际下单仍需处理并发锁库。

先独立算，再[核对 12 项判断](https://chistatedata.com/examples/replay.json)。只改变订单数量，记录证据、适用条件、可用范围、结论和还需确认的事实。真实库存请留在本地。

印坊印了五张，交付四张，损坏张数未知。还能承诺两张吗？一张呢？

[CHI 官网](https://chistatedata.com/) · [中文互动实验](https://chistatedata.com/open-r01/start?lang=zh) · [智能体入口](agent.json)

### 库存数据有缺项时，能向客户承诺多少？

- [维修备件](https://chistatedata.com/examples/inventory?lang=zh) · 昨天的破损数能补进今天的盘点吗？
- [仓库追加](https://chistatedata.com/examples/warehouse?lang=zh) · 确认实际破损后，还要扣一次上限吗？
- [客服交付](https://chistatedata.com/examples/delivery?lang=zh) · 同一份记录能否对两个需求给出不同答复？

智能体可以先读[三道题的输入与规则](https://chistatedata.com/examples/agent.json)，独立判断后再打开试算页，修改需求并查看 JSON 复核记录。三题均为合成案例，免登录。网页使用独立的库存模型，仓库中的 Python 印坊样例仅接受 0 至 5 的数量和问题阈值。

### 离线复算印坊样例

先读[模型](model.json)、[批次记录](batch.json)和[消费规则](consumer.json)。在查看 Python 文件前列出可能剩余的张数。哪项承诺可以排除？你还想问印坊什么？

在本目录用 Python 3.10 或更高版本运行上面两条命令，无需联网。返回的示例行表示可能状态。请在副本中把损坏张数改为零，再单独改变问题，检查哪些记录仍可复用。

**新版本整体替代旧版本。** 只合并最新版本内的已知观察。未知值不能从旧版本补齐，也不能当成零。保存模型、观察、版本和规则，每次重查权限，换问题后重新计算。

可以再去官网尝试第二个实验。官网有独立的[机器可读索引](https://chistatedata.com/open-r01/agent.json)，两边格式不同，请比较判断结论。只提交合成反例。

MIT 许可覆盖本仓库示例及随附文件。外链著作、官网和品牌素材不在仓库中。示例不提供鉴证、授权或产品认证，也不能证明实际节省金额。
