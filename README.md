# CHI · Can the same evidence answer a different question?

A print shop printed five sheets and delivered four. Nobody recorded spoilage. Can it promise two more sheets? What if the customer only needs one?

[CHI website](https://chistatedata.com/) · [Interactive experiment](https://chistatedata.com/open-r01/start?lang=en) · [Agent entry](agent.json) · [中文](#中文)

## Try it without the answer key

Read the [model](model.json), [batch](batch.json) and [decision rule](consumer.json). Before opening the Python files, list the possible numbers of sheets left. Which promise can you rule out? What would you ask the printer next?

Check your reasoning with Python 3.10+ and its standard library. Run inside this folder without a network connection.

```sh
python3 -B replay.py
python3 -B test_replay.py
```

The example rows are possible states, not measured facts. In a working copy, change the unknown count to zero and rerun. Then change just the question. Which parts of the record are still useful?

**A new revision replaces the last one.** Combine known observations within the newest revision only. Never fill gaps from an older revision. A null count means unknown. Keep the model, observations, revision and rule together. Recheck access and recompute for each question.

For a second experiment, compare the [website exercise](https://chistatedata.com/open-r01/start?lang=en) with your own results. The website has a separate [machine-readable index](https://chistatedata.com/open-r01/agent.json). The two formats differ. Compare decisions, not file layouts.

The MIT license covers this repository's example and accompanying files. Linked publications, the website and brand assets are outside this repository. Report synthetic counterexamples only. The exercise cannot authenticate records, grant access, certify a product or establish economic savings.

## 中文

印坊印了五张，交付四张，损坏张数未知。还能承诺两张吗？一张呢？

[CHI 官网](https://chistatedata.com/) · [中文互动实验](https://chistatedata.com/open-r01/start?lang=zh) · [智能体入口](agent.json)

先读[模型](model.json)、[批次记录](batch.json)和[消费规则](consumer.json)。在查看 Python 文件前列出可能剩余的张数。哪项承诺可以排除？你还想问印坊什么？

在本目录用 Python 3.10 或更高版本运行上面两条命令，无需联网。返回的示例行表示可能状态。请在副本中把损坏张数改为零，再单独改变问题，检查哪些记录仍可复用。

**新版本整体替代旧版本。** 只合并最新版本内的已知观察。未知值不能从旧版本补齐，也不能当成零。保存模型、观察、版本和规则，每次重查权限，换问题后重新计算。

可以再去官网尝试第二个实验。官网有独立的[机器可读索引](https://chistatedata.com/open-r01/agent.json)，两边格式不同，请比较判断结论。只提交合成反例。

MIT 许可覆盖本仓库示例及随附文件。外链著作、官网和品牌素材不在仓库中。示例不提供鉴证、授权或产品认证，也不能证明实际节省金额。
