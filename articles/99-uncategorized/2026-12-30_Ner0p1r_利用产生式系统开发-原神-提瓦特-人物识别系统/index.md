---
title: 利用产生式系统开发《原神·提瓦特》人物识别系统
author: Ner0p1r
blog_name: Ner0p1r's Blog
blog_url: https://iloli.moe/
source_url: https://iloli.moe/posts/%E5%88%A9%E7%94%A8%E6%9C%BA%E5%99%A8%E5%AD%A6%E4%B9%A0%E5%BC%80%E5%8F%91%E3%80%8A%E5%8E%9F%E7%A5%9E%C2%B7%E6%8F%90%E7%93%A6%E7%89%B9%E3%80%8B%E4%BA%BA%E7%89%A9%E8%AF%86%E5%88%AB%E7%B3%BB%E7%BB%9F
published_at: '2026-12-30'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- AI
- Notes
- Ner0p1r
- IceCliffs
- iloli.moe
summary: 这是笔者在 2022 年用古法搓出来的代码，仓库地址：https://github.com/icecliffs/Genshin_Impact_Artificial_Intelligence 当年就觉得 AI 会颠覆整个世界，于是硬着头皮学了下来，后续会陆续更新几篇
  AI 相关的文章，把这块内容慢慢补完整...
license: 版权归原作者所有
content_hash: sha256:09f4a48550956873092796f2f2b7b9aed13876010ec64d44c9664ce9c3c0efd2
---

> **原文标题**：利用产生式系统开发《原神·提瓦特》人物识别系统
> **作者 / 博客**：Ner0p1r（[Ner0p1r's Blog](https://iloli.moe/)）
> **原文链接**：<https://iloli.moe/posts/%E5%88%A9%E7%94%A8%E6%9C%BA%E5%99%A8%E5%AD%A6%E4%B9%A0%E5%BC%80%E5%8F%91%E3%80%8A%E5%8E%9F%E7%A5%9E%C2%B7%E6%8F%90%E7%93%A6%E7%89%B9%E3%80%8B%E4%BA%BA%E7%89%A9%E8%AF%86%E5%88%AB%E7%B3%BB%E7%BB%9F>
> **发布日期**：2026-12-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这是笔者在 2022 年用古法搓出来的代码，仓库地址：<https://github.com/icecliffs/Genshin_Impact_Artificial_Intelligence> 当年就觉得 AI 会颠覆整个世界，于是硬着头皮学了下来，后续会陆续更新几篇 AI 相关的文章，把这块内容慢慢补完整，作为系列开篇，本文先讲**产生式系统（Production System）**，核心由三部分组成：

- **知识表示（Rules）**
- **规则加载（processRules）**
- **推理机（forward / reverse）**

下面给出剥离了 Qt 界面后的核心逻辑

知识表示

```python
from dataclasses import dataclass

@dataclass
class Rules:
    x: set   # 前提条件集合（IF 部分）
    y: str   # 结论（THEN 部分）
```

数据加载（知识库 + 事实库）

```python
def processRules(self):
    dataSets = []     # 初始事实（条件）
    dataRules = []    # 规则库
    peopleData = []   # 候选结论库（人物集合）

    with open('data/condition.txt', mode='r', encoding='gbk') as file:
        for line in file:
            dataSets = line.split()

    with open('data/datasets.txt', mode='r', encoding='gbk') as file:
        for line in file:
            tmp = line.split()
            dataRules.append(Rules(x=set(tmp[:-1]), y=str(tmp[-1])))

    with open('data/people.txt', mode='r', encoding='gbk') as file:
        for line in file:
            peopleData = line.split()

    return dataSets, dataRules, peopleData
```

正向推理（Forward Chaining）

核心思想：从已知事实出发，反复匹配规则前提，推出新结论，直到命中人物或规则耗尽。

```python
def forward(self, rules):
    dataSets, dataRules, peopleData = self.processRules()
    middles = [rule.y for rule in dataRules]
    epoch = 0

    while epoch < len(dataRules):
        cnt = 0
        dataProcess = dataRules[epoch]

        # 统计当前规则前提被满足的个数
        for rule in rules:
            if rule in list(dataProcess.x) or rule == dataProcess.y:
                cnt += 1

        # 前提全部满足 → 规则可触发
        if cnt == len(dataProcess.x):
            self.useRules.append(str(list(dataProcess.x)[0]))

            if middles[epoch] not in peopleData:
                # 结论是中间事实 → 递归加入已知事实继续推理
                conclusion = middles.pop(epoch)
                if conclusion not in rules:
                    condition = self.forward(rules + [conclusion])
                else:
                    condition = self.forward(rules)
                return 1 if condition == 1 else 0
            else:
                # 结论是人物 → 推理成功
                process = dataRules.pop(epoch)
                self.dynamicRules = ",".join(process.x) + "->" + process.y
                self.finalPerson = process.y
                return 1
        else:
            epoch += 1

    return 0   # 无匹配规则，推理失败
```

反向推理

核心思想：从**目标人物**出发，反向查找哪条规则能推出它，再看该规则的前提能否被进一步推出。

```python
def reverse(self, person):
    dataSets, dataRules, peopleData = self.processRules()
    tmpRule = []

    # 第一步：找出所有能推出目标人物的规则，收集其前提
    for last in dataRules:
        if person in last.y:
            tmpRule = list(last.x)

    # 第二步：对每个前提，查找只有单一前提且结论为其的规则（反向推一层）
    for last in dataRules:
        for rule in tmpRule:
            if rule in last.y and len(last.x) == 1:
                self.useRulesReverse.append(f"{person}->{rule}->{list(last.x)[0]}")

    self.dynamicRulesReverse = f"{person}->{','.join(tmpRule)}"
```

推理驱动

```python
def clickToConsider(self):
    self.forward(self.rules)
    for useRule in self.useRules:
        self.listWidgetRules.addItem(useRule)
    self.listWidgetFinal.addItem(self.dynamicRules)
    # 根据 self.finalPerson 加载对应人物图片
    scene = QtWidgets.QGraphicsScene()
    scene.addPixmap(QtGui.QPixmap(f'./assets/{self.finalPerson}.png'))
    self.img.setScene(scene)
```
