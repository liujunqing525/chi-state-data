# CHI · Can I fulfill an order with missing inventory data?

**Available-to-promise inventory with damaged stock** · [Try the calculator](https://chistatedata.com/examples/warehouse) · [Open the JSONL dataset](https://huggingface.co/datasets/jyjh001-001/available-to-promise-inventory) · [中文](#中文)

Subtract reservations or shipments once. When the damage count is unknown, check the full range of available quantities. A confirmed total loss replaces the estimate. Finding one damaged unit during an unfinished inspection only establishes a lower bound.

**Check it yourself.** Start with [three synthetic cases](https://chistatedata.com/examples/agent.json). Calculate each order independently. Then [compare 12 expected decisions](https://chistatedata.com/examples/replay.json) and change one request. The [agent guide](https://github.com/liujunqing525/liujunqing525/tree/main/skills/check-inventory-promise) explains how to check a new example without uploading stock records.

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

### 库存有破损、数量还没报，能再接一单吗？

[免登录试算](https://chistatedata.com/examples/warehouse?lang=zh) · [合成题库 JSONL](https://huggingface.co/datasets/jyjh001-001/available-to-promise-inventory) · [核对 12 项判断](https://chistatedata.com/examples/replay.json) · [Agent 复核指南](https://github.com/liujunqing525/liujunqing525/tree/main/skills/check-inventory-promise)

先扣除已预留或已发出的数量，再检查剩余库存的可用范围。盘点结束、确认总共损坏一件时，才可把损失定为一件。只发现一件坏品、其余尚未查完时，实际损失仍然未知。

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
