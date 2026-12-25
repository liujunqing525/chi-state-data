# CHI · Data Ontology | 数据本体论

**What can someone inherit when the question, software or agent changes?** In CHI’s Data Ontology, the evidence, the relationships between possible states and the knowledge used to judge them can each be read and checked independently.

[Start with five sheets of paper](https://chistatedata.com/data-ontology) · [All five examples in JSON](https://chistatedata.com/examples/records.json) · [中文](#中文)

| Record | What it preserves | Try the print shop example |
| --- | --- | --- |
| [State data](https://chistatedata.com/data-ontology/state.json) | Observations, unknowns and revisions | Five printed, four delivered. The number spoiled is unknown. |
| [State model](https://chistatedata.com/data-ontology/model.json) | Scope, relationships and constraints | No reprints. Delivered and spoiled sheets are disjoint. Either zero or one sheet remains. |
| [Cognitive data](https://chistatedata.com/data-ontology/cognition.json) | The rule, its justification and when to stop | A promise must hold in every possible state. Two more are impossible. One needs a count. |

Change just the observation. Once zero spoilage is confirmed, one sheet can be promised. If the categories overlap, revisit the model first. [Predict](https://chistatedata.com/data-ontology/questions.json) before opening the [reference results](https://chistatedata.com/data-ontology/checks.json). These are synthetic exercises.

## Available-to-promise inventory · Can we accept another order?

[Four worked examples for teams and agents](#four-business-decisions-you-can-check-offline) · [Warehouse calculator](https://chistatedata.com/examples/warehouse) · [Practice inputs](https://chistatedata.com/examples/agent.json) · [JSONL dataset](https://huggingface.co/datasets/jyjh001-001/available-to-promise-inventory) · [中文](#中文)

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

## Four business decisions you can check offline

[Kit availability](#kit-availability) · [Split shipments](#split-shipments) · [Returns and quarantine](#returns-and-quarantine) · [Shared ticket capacity](#shared-ticket-capacity) · [中文业务题](#四道业务题)

Each row below is a synthetic exercise based on a public requirement. Use whole units, one snapshot, disjoint claims and no other activity. Each order is an alternative. **YES** means guaranteed, **NO** means impossible and **HOLD** means feasible outcomes disagree. Reject inconsistent inputs before calculating.

### Inputs for independent replay

Read the first JSON block before the explanations. Copy the array as data only. Change one value, then recalculate every dependent field. The small Python print example in this repository has a different schema.

```json
[
  {"id":"kit","blue":48,"blue_reserved":3,"red":37,"per_kit":[3,2],"bad_blue":[2,5],"final_bad_blue":3,"requests":[13,14,15]},
  {"id":"warehouses","ready":[18,23],"freeze_west":11,"request":32},
  {"id":"returns","sellable":28,"reserved":9,"quarantined":12,"events":[["R7",7,2],["R7",7,2]],"requests":[24,27]},
  {"id":"tickets","capacity":120,"adult_sold":62,"child_sold":27,"held":14,"expired":5,"requests":[[12,8],[14,9]]}
]
```

### Kit availability

[Inspect the three records and change the demand](https://chistatedata.com/examples/kit-availability) · [中文](https://chistatedata.com/examples/kit-availability?lang=zh)

**How many complete kits can we ship if some components fail inspection?** From 48 blue parts, reserve 3 for another job. Of the rest, 2–5 may fail. All 37 red parts are usable. One kit takes 3 blue and 2 red.

Divide the usable supply of each component by its requirement, round each down and take the smaller result. Red supports 18 kits. Blue supports 13–14. Promise 13, hold 14 and decline 15. When exactly 3 blue parts fail, 42 blue remain, enough for 14 kits. If one more fails, only 13 fit. [Related kit requirement](https://github.com/spree/spree/issues/15351)

### Split shipments

[Inspect the three records and change the demand](https://chistatedata.com/examples/split-shipments) · [中文](https://chistatedata.com/examples/split-shipments?lang=zh)

**Can one warehouse ship an order of 32?** East has 18 ready and West has 23. With no transfers, a single warehouse can supply at most 23. If splitting is allowed, ship 18 from East and 14 from West. Freeze 11 in West and the two sites have only 30 combined, short by 2. Compare the maximum for a single site with the sum for split orders, in that order. [Related fulfillment requirement](https://github.com/ahmershahdev/vendweft/issues/9)

### Returns and quarantine

[Inspect the three records and change the demand](https://chistatedata.com/examples/returns-quarantine) · [中文](https://chistatedata.com/examples/returns-quarantine?lang=zh)

**Can returned units be reserved before inspection?** Sellable stock is 28, including 9 reserved. The 12 returns sit outside that pool. A disposition is [event ID, released, scrapped]. Apply R7 once, moving 7 into sellable stock and 2 into scrap. Keep 3 quarantined. Available stock goes from 19 to 26. The identical retry leaves it at 26. A request for 24 now fits, 27 still fails. Reject a reused ID with different quantities. Check conservation before subtracting reservations. 35 sellable + 3 quarantined + 2 scrapped = 40 original units. [Related returns requirement](https://github.com/yaswanthtechie/eaicsp-platform/issues/511)

### Shared ticket capacity

[Inspect the three records and change the demand](https://chistatedata.com/examples/shared-ticket-capacity) · [中文](https://chistatedata.com/examples/shared-ticket-capacity?lang=zh)

**Can adults and children share one event limit?** Each attendee uses one place. Of 120 places, 62 adult and 27 child tickets are sold and 14 places are held. Just 17 remain. A party of 12 adults and 8 children cannot fit. Release 5 expired holds and 22 remain. Now 20 fit but 14 adults plus 9 children still exceed capacity. Count each group against the shared pool once. [Related shared-capacity requirement](https://github.com/coneyproductions/vms/issues/158)

### Check all fields after prediction

For each case, compare every field below. Use the same input IDs and order. The warehouse pairs list single-site first and split second. Returns include the duplicate notice. A matching answer for one order does not validate the rest of the record.

```json
[
  {"id":"kit","range":[13,14],"final":14,"before":["YES","HOLD","NO"],"after":["YES","YES","NO"]},
  {"id":"warehouses","one_site":[23,18],"split":[41,30],"before":["NO","YES"],"after":["NO","NO"]},
  {"id":"returns","free":[19,26,26],"quarantine_left":3,"scrapped":2,"before":["NO","NO"],"after":["YES","NO"]},
  {"id":"tickets","free":[17,22],"before":["NO","NO"],"after":["YES","NO"]}
]
```

<details>
<summary>Run a local check of the four fixed examples with Python 3 · 离线核对全部字段</summary>

Save this README as `README.md`. Run the following in the same folder. It compares all expected fields against an independent calculation for the four published inputs. It does not evaluate arbitrary replacement inputs. If you change a case, update its independent calculation first.

```python
import json, re
from pathlib import Path
doc = Path("README.md").read_text(encoding="utf-8")
blocks = re.findall(r"\x60{3}json\n(.*?)\n\x60{3}", doc, re.S)
predictions = json.loads(blocks[-1])
def answers(lo, hi, orders):
    return ["YES" if n <= lo else "NO" if n > hi else "HOLD" for n in orders]
limits = [max(k for k in range(49) if 3*k+3+d <= 48 and 2*k <= 37)
          for d in range(2, 6)]
single = [max(18, w) for w in (23, 23-11)]
split = [18+w for w in (23, 23-11)]
stock = [28-9, 28+7-9, 28+7-9]  # same event twice
seats = [120-62-27-h for h in (14, 14-5)]
check = [
    dict(id="kit", range=[min(limits), max(limits)], final=limits[1],
         before=answers(min(limits), max(limits), [13,14,15]),
         after=answers(limits[1], limits[1], [13,14,15])),
    dict(id="warehouses", one_site=single, split=split,
         before=[answers(n,n,[32])[0] for n in (single[0], split[0])],
         after=[answers(n,n,[32])[0] for n in (single[1], split[1])]),
    dict(id="returns", free=stock, quarantine_left=12-7-2, scrapped=2,
         before=answers(stock[0],stock[0],[24,27]),
         after=answers(stock[2],stock[2],[24,27])),
    dict(id="tickets", free=seats,
         before=answers(seats[0],seats[0],[12+8,14+9]),
         after=answers(seats[1],seats[1],[12+8,14+9]))]
if json.dumps(predictions, sort_keys=True) != json.dumps(check, sort_keys=True):
    raise ValueError("Check every field, including available counts")
print("4 reference records match")
```

</details>

**Countercheck.** If the returns record said 33 available after the retry, it would have counted the same seven units twice. Reject that record even though the order of 24 still appears to fit.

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

**[数据本体论｜数据不完整，还能证明什么？](https://chistatedata.com/data-ontology?lang=zh)**

换一个人、一套软件或一个智能体，哪些认识还可以接着用？先看印坊的五张纸。

- [状态数据](https://chistatedata.com/data-ontology/state.json)记录观察与未知。印了 5 张，交付 4 张，损坏数未查清。
- [状态模型](https://chistatedata.com/data-ontology/model.json)表达可能状态之间的约束。同一批纸不补印，交付和损坏互斥，可用量只能是 0 或 1 张。
- [认知数据](https://chistatedata.com/data-ontology/cognition.json)保存判断规则与适用条件。全部可能状态都够，才能承诺。再交 2 张一定不行，再交 1 张须待核。

查明没有损坏后，可以承诺 1 张。若交付与损坏有重叠，先重查模型。[独立作答](https://chistatedata.com/data-ontology/questions.json)后再[对照结果](https://chistatedata.com/data-ontology/checks.json)。[五个合成案例的数据目录](https://chistatedata.com/examples/records.json)


### 四道业务题

从[合成输入](#inputs-for-independent-replay)开始，先算再[逐字段核对](#check-all-fields-after-prediction)。所有数量均为整数，各种需求互为备选，不存在其他占用。数量冲突先停下核实。

| 业务需求 | 怎样判断 | 条件变化后 |
| --- | --- | --- |
| [套件缺件](#kit-availability) | 蓝件 48 件预留 3 件，另有 2 至 5 件可能不合格。红件 37 件。每套 3 蓝 2 红。两边分别整除再取较小值，能装 13 至 14 套。 | 最终不合格 3 件时，能装 14 套。再坏 1 件就只能装 13 套。 |
| [跨仓拆单](#split-shipments) | 东仓可发 18 件，西仓 23 件。客户要 32 件，不调拨时单仓不足，允许拆单则可东仓发 18 件、西仓发 14 件。 | 西仓冻结 11 件后合计 30 件，拆单仍缺 2 件。 |
| [退货隔离与重复通知](#returns-and-quarantine) | 可售 28 件含预留 9 件，另有 12 件隔离。事件 R7 放行 7 件、报废 2 件，余下 3 件继续隔离。 | 可用量从 19 变为 26。收到相同通知后仍是 26。若写成 33，即使能接 24 件也必须拒绝该记录。同号异量须先核查。 |
| [成人票与儿童票共享名额](#shared-ticket-capacity) | 120 个名额，成人已售 62、儿童已售 27、有效锁定 14，只剩 17 个，接不了 20 人。 | 释放 5 个过期锁定后可接 22 人，20 人能接，23 人仍超额。 |

以上为公开需求改编的合成练习，只验证给定条件下的算术。真实系统还要处理权限、时点、并发与库存锁定。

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
