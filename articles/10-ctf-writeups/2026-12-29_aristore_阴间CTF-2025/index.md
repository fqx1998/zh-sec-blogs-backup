---
title: 阴间CTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/HellCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 基于Python随机数种子预测和HTTP头参数篡改、PHP弱比较绕过多层验证的CTF解题过程。
license: 版权归原作者所有
content_hash: sha256:590158ea72f75c357f4ac4907aacff7806316ff963d4121e6d5c6e379a32ddee
---

> **原文标题**：阴间CTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/HellCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[阴间CTF 2025](https://hellctf2025.play.ctfplus.cn/problem/all-problem/)
>
> 比赛时间：4 Apr 2025 14:44 CST - 6 Apr 2025 14:44 CST

# Misc

## 阴曹地府税务总局

### Challenge

> 近年来，阴曹地府面临财政赤字，阎王爷特批成立了”阴曹地府税务总局”，专门对阳间烧给亡灵的冥币收税。然而，由于地府税务系统采用了一套基于Python随机数的税率波动算法，导致税率每时每刻都在变化，甚至有时会出现”零税率”的情况。
>
> 作为一名资深会计师，你在阳寿未尽时不慎掉入阴曹地府。为了回到阳间，你需要向地府税务总局贿赂足够的冥币，获取一张特殊通行证。但你需要预测税率波动，在低税率或零税率时交易，才能最大化你的有限资产。
> hint: python

### Solution

“基于Python随机数的税率波动算法”那多半就是 random 库了

“每时每刻都在变化”说明随机数的种子是时间戳

手动玩一遍发现服务器会在一开始就先给出10个税率，那么我就可以枚举近期的时间戳，然后通过对比找到正确的时间戳，进而推测出未来的税率，代码如下

python

```python
1import random
2from datetime import datetime, timezone
3import re
4
5# 提取税率
6rate_string = """
7第1轮交易税率: 92%
8第2轮交易税率: 13%
9第3轮交易税率: 87%
10第4轮交易税率: 78%
11第5轮交易税率: 71%
12第6轮交易税率: 1%
13第7轮交易税率: 16%
14第8轮交易税率: 11%
15第9轮交易税率: 27%
16第10轮交易税率: 82%
17"""
18pattern = r"第\d+轮交易税率:\s*(\d+)%"
19matches = re.findall(pattern, rate_string)
20history_rates = [int(rate) for rate in matches]
21
22# 获取当前 GMT 时间戳
23gmt_timestamp = int(datetime.now(timezone.utc).timestamp())
24found_timestamp = None
25for offset in range(-3600, 3601):  # 枚举时间戳范围±1小时
26    timestamp = gmt_timestamp + offset
27
28    # 枚举初始交易轮次（5到15轮）
29    for initial_rounds in range(5, 16):
30        # 初始化随机数生成器
31        random.seed(timestamp)
32
33        # 跳过初始交易轮次
34        for _ in range(initial_rounds):
35            random.randint(0, 99)
36
37        # 生成前 10 轮税率
38        generated_rates = [random.randint(0, 99) for _ in range(10)]
39
40        # 检查是否匹配历史数据
41        if generated_rates == history_rates:
42            found_timestamp = timestamp
43            print(f"找到正确的时间戳: {timestamp}")
44            print(f"初始交易轮次为: {initial_rounds}")
45            break
46
47    if found_timestamp is not None:
48        break
49
50# 如果找到正确的时间戳，继续预测下一轮税率
51if found_timestamp is not None:
52    random.seed(found_timestamp)
53
54    # 跳过初始交易轮次
55    for _ in range(initial_rounds):
56        random.randint(0, 99)
57
58    # 跳过已知的 10 轮历史数据
59    for _ in range(10):
60        random.randint(0, 99)
61
62    # 预测未来 100 轮税率
63    future_rates = [random.randint(0, 99) for _ in range(100)]
64    print("未来 100 轮税率为:")
65    print(future_rates)
66else:
67    print("未找到匹配的时间戳")
```

运行得到以下输出

text

```
1找到正确的时间戳: 1743752564
2初始交易轮次为: 13
3未来 100 轮税率为:
4[2, 39, 30, 52, 47, 19, 84, 91, 4, 15, 60, 21, 5, 89, 76, 58, 15, 18, 92, 83, 61, 54, 49, 20, 35, 2, 42, 37, 33, 19, 84, 55, 70, 90, 80, 6, 40, 1, 50, 69, 10, 54, 98, 18, 52, 97, 99, 28, 41, 65, 86, 80, 53, 25, 9, 41, 44, 59, 21, 15, 66, 66, 51, 54, 64, 39, 34, 47, 37, 74, 42, 51, 44, 87, 66, 6, 20, 25, 19, 9, 93, 39, 12, 65, 12, 20, 27, 56, 81, 47, 76, 69, 56, 90, 65, 25, 37, 39, 27, 70]
```

根据上面的输出手动进行交易即可（懒得写代码了，反正手动也不复杂）

text

```
1ncat nc1.ctfplus.cn 13343
2
3▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
4▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓████████▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
5▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓██▓▒▒▒▒▒▒▒▓███▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
6▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒███▒▒▒▒▒▒▒▒▒▒▒▒▒██▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
7▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
8▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
9▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
10▒▒▒▒▒▒▒▒▒▒▒▒▒▓█▒▒▒▒▒▓▓██████████▓▓▒▒▒█▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
11▒▒▒▒▒▒▒▒▒▒▒▒▒█▓▒▒▓███▓▒▒▒▒▒▒▒▒▒▓███▓▒▓█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
12▒▒▒▒▒▒▒▒▒▒▒▒▒█▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
13▒▒▒▒▒▒▒▒▒▒▒▒▒█▒▓█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓█▓▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
14▒▒▒▒▒▒▒▒▒▒▒▒▒█▒█▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓█▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
15▒▒▒▒▒▒▒▒▒▒▒▒▒█▒█▒▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒▒█▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
16▒▒▒▒▒▒▒▒▒▒▒▒▒█▒█▒▒▓█████████████▓▒▒▒█▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
17▒▒▒▒▒▒▒▒▒▒▒▒▒█▒█▒▒▓█████████████▓▒▒▒█▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
18▒▒▒▒▒▒▒▒▒▒▒▒▒█▒█▒▒▒▓▓▓▓▓▓▓▓▓▓▓▓▓▒▒▒▒█▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
19▒▒▒▒▒▒▒▒▒▒▒▒▒█▒▓█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓█▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
20▒▒▒▒▒▒▒▒▒▒▒▒▒█▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
21▒▒▒▒▒▒▒▒▒▒▒▒▒▒█▒▒███▓▒▒▒▒▒▒▒▒▒▒▓███▒▒█▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
22▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓█▒▒▒▓██████████▓▓▒▒▒▒█▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
23▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
24▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒██▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
25▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒███▒▒▒▒▒▒▒▒▒▒▒▒███▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
26▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓███▓▒▒▒▒▒▒▓███▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
27▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▓████████▓▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
28
29        阴曹地府税务总局 - 冥币税率查询系统
30        今日公告：2025年04月04日
31        进行烧纸交易需支付的税率会不断波动(0-99%)
32        预测准确可节省大量冥币，贿赂通行证需要10000冥币
33        税务总局提醒您：偷税漏税（预测税率）是违法行为...
34
35「税务局柜台工作人员抬头」：欢迎来到阴曹地府税务总局。
36「工作人员查看资料」：系统显示您目前持有 2000 冥币。
37「工作人员推了推眼镜」：我们这里的税率每时每刻都在变化，交易时会自动征税。
38「工作人员压低声音」：据说有些前世是会计师的鬼魂能预测税率走势...
39「工作人员左右张望后靠近窗口」：嘿，想获得点内部消息吗？价格公道，只要1000冥币...
40要贿赂工作人员吗？(y/n): n
41「工作人员面无表情」：随您便，祝您好运...
42
43【税率历史数据】
44「工作人员翻开记录本」：以下是最近十轮交易的税率记录，仅供参考...
45第1轮交易税率: 92%
46第2轮交易税率: 13%
47第3轮交易税率: 87%
48第4轮交易税率: 78%
49第5轮交易税率: 71%
50第6轮交易税率: 1%
51第7轮交易税率: 16%
52第8轮交易税率: 11%
53第9轮交易税率: 27%
54第10轮交易税率: 82%
55
56「工作人员合上记录本」：税率参考数据已经给您了。
57「工作人员解释道」：每轮交易，您可以烧1000冥币，但会根据当时的税率扣除部分作为税款。
58「工作人员指向价目表」：如果税率是50%，您烧1000冥币，实际只有500冥币到达亡灵手中。
59「工作人员眨眨眼」：偶尔税率为0时，您的冥币将完全不被课税。
60「工作人员提醒」：贿赂地府通行证需要10000冥币，您需要多轮交易才能积累足够的资金。
61
62==== 第1轮交易 ====
63当前冥币: 2000
64要进行烧纸交易吗？(y/n): y
65您预测的当前税率是(0-99%): 2
66「系统显示」：当前税率为: 2%
67「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
68「工作人员小声嘀咕」：这家伙难道是税务师转世？
69当前冥币余额: 2500
70
71==== 第2轮交易 ====
72当前冥币: 2500
73要进行烧纸交易吗？(y/n): 39
74「工作人员点头」：谨慎是明智的选择。下轮再来吧！
75
76==== 第3轮交易 ====
77当前冥币: 2500
78要进行烧纸交易吗？(y/n): y
79您预测的当前税率是(0-99%): 30
80「系统显示」：当前税率为: 30%
81「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
82「工作人员小声嘀咕」：这家伙难道是税务师转世？
83当前冥币余额: 3000
84
85==== 第4轮交易 ====
86当前冥币: 3000
87要进行烧纸交易吗？(y/n): y
88您预测的当前税率是(0-99%): 52
89「系统显示」：当前税率为: 52%
90「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
91「工作人员小声嘀咕」：这家伙难道是税务师转世？
92当前冥币余额: 3500
93
94==== 第5轮交易 ====
95当前冥币: 3500
96要进行烧纸交易吗？(y/n): y
97您预测的当前税率是(0-99%): 47
98「系统显示」：当前税率为: 47%
99「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
100「工作人员小声嘀咕」：这家伙难道是税务师转世？
101当前冥币余额: 4000
102
103==== 第6轮交易 ====
104当前冥币: 4000
105要进行烧纸交易吗？(y/n): y
106您预测的当前税率是(0-99%): 19
107「系统显示」：当前税率为: 19%
108「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
109「工作人员小声嘀咕」：这家伙难道是税务师转世？
110当前冥币余额: 4500
111
112==== 第7轮交易 ====
113当前冥币: 4500
114要进行烧纸交易吗？(y/n): y
115您预测的当前税率是(0-99%): 84
116「系统显示」：当前税率为: 84%
117「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
118「工作人员小声嘀咕」：这家伙难道是税务师转世？
119当前冥币余额: 5000
120
121==== 第8轮交易 ====
122当前冥币: 5000
123要进行烧纸交易吗？(y/n): y
124您预测的当前税率是(0-99%): 91
125「系统显示」：当前税率为: 91%
126「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
127「工作人员小声嘀咕」：这家伙难道是税务师转世？
128当前冥币余额: 5500
129
130==== 第9轮交易 ====
131当前冥币: 5500
132要进行烧纸交易吗？(y/n): y
133您预测的当前税率是(0-99%): 4
134「系统显示」：当前税率为: 4%
135「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
136「工作人员小声嘀咕」：这家伙难道是税务师转世？
137当前冥币余额: 6000
138
139==== 第10轮交易 ====
140当前冥币: 6000
141要进行烧纸交易吗？(y/n): y
142您预测的当前税率是(0-99%): 15
143「系统显示」：当前税率为: 15%
144「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
145「工作人员小声嘀咕」：这家伙难道是税务师转世？
146当前冥币余额: 6500
147
148==== 第11轮交易 ====
149当前冥币: 6500
150要进行烧纸交易吗？(y/n): y
151您预测的当前税率是(0-99%): 60
152「系统显示」：当前税率为: 60%
153「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
154「工作人员小声嘀咕」：这家伙难道是税务师转世？
155当前冥币余额: 7000
156
157==== 第12轮交易 ====
158当前冥币: 7000
159要进行烧纸交易吗？(y/n): y
160您预测的当前税率是(0-99%): 21
161「系统显示」：当前税率为: 21%
162「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
163「工作人员小声嘀咕」：这家伙难道是税务师转世？
164当前冥币余额: 7500
165
166==== 第13轮交易 ====
167当前冥币: 7500
168要进行烧纸交易吗？(y/n): y
169您预测的当前税率是(0-99%): 5
170「系统显示」：当前税率为: 5%
171「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
172「工作人员小声嘀咕」：这家伙难道是税务师转世？
173当前冥币余额: 8000
174
175==== 第14轮交易 ====
176当前冥币: 8000
177要进行烧纸交易吗？(y/n): y
178您预测的当前税率是(0-99%): 89
179「系统显示」：当前税率为: 89%
180「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
181「工作人员小声嘀咕」：这家伙难道是税务师转世？
182当前冥币余额: 8500
183
184==== 第15轮交易 ====
185当前冥币: 8500
186要进行烧纸交易吗？(y/n): y
187您预测的当前税率是(0-99%): 76
188「系统显示」：当前税率为: 76%
189「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
190「工作人员小声嘀咕」：这家伙难道是税务师转世？
191当前冥币余额: 9000
192
193==== 第16轮交易 ====
194当前冥币: 9000
195要进行烧纸交易吗？(y/n): y
196您预测的当前税率是(0-99%): 58
197「系统显示」：当前税率为: 58%
198「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
199「工作人员小声嘀咕」：这家伙难道是税务师转世？
200当前冥币余额: 9500
201
202==== 第17轮交易 ====
203当前冥币: 9500
204要进行烧纸交易吗？(y/n): y
205您预测的当前税率是(0-99%): 15
206「系统显示」：当前税率为: 15%
207「工作人员震惊」：您的预测非常准确！系统奖励您额外 500 冥币！
208「工作人员小声嘀咕」：这家伙难道是税务师转世？
209当前冥币余额: 10000
210
211「工作人员震惊地看着账本」：天啊！您已经积累了超过10000冥币！
212「工作人员左右张望」：嘘...小声点...这是您要的通行证。
213「工作人员从抽屉里拿出一张金色通行证」：凭此证可自由往返阴阳两界，无需再交税!
214「通行证背面刻着小字」：geesec{M4st3r_0f_T4x_Ev4s10n_4nd_R4nd0m_Pr3d1ct10n}
215「工作人员迅速关上窗口」：我们从未见过，您从未来过...
```

![HellCTF2025-1](./images/01.webp)

flag

```
🚩geesec{M4st3r_0f_T4x_Ev4s10n_4nd_R4nd0m_Pr3d1ct10n}
```

# Web

## 生死簿查阅系统

### Challenge

> 传闻，阎王爷座下有一本神秘典籍，记载天下众生命数。为追逐数字化潮流，阴曹地府上线了”生死簿查阅系统”。然，此系统乃鬼斧神工，诡谲难测，唯有精通阴阳之道的黑客才能窥其奥秘。听说有位技术鬼才曾潜入系统，但被抓去做了拔舌地狱的测试员…
>
> 你，可敢一试？
> HINT第一层：YIN-HOUR：丑时三刻
> HINT2: 阴~阳~两~界，生~死~轮~回，六~道~往~返，我~自~逍~遥 需要移除~ 转换为 阴阳两界，生死轮回，六道往返，我自逍遥

### Solution

![HellCTF2025-2](./images/02.webp)

第一次拿到1血（可惜不是misc题）

虽然这题被放在了Web，但我觉得把它归到Misc

![HellCTF2025-3](./images/03.webp)

首先打开容器地址，根据题目引导要修改HTTP头，但是要怎么修改还不是很清楚（至少我做的时候是不清楚的，我这层过了才出提示呜呜呜），所以就写个脚本挨个试

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6time_formats = [
7    "1743682800",
8    "2025-04-04T03:00:00Z",
9    "2025-04-04 03:00:00",
10    quote("丑时三刻"),
11    "+3 hours",
12]
13
14field_names = [
15    "HTTP_YIN_HOUR",
16    "X-Timestamp",
17    "Custom-Time",
18    "Date",
19    "Yin-Hour"
20]
21
22for field in field_names:
23    for time_format in time_formats:
24        headers = {
25            "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
26            field: time_format
27        }
28
29        response = requests.get(url, headers=headers)
30        print(f"Field: {field}, Time Format: {time_format}")
31        print(response.text)
32        print("-" * 50)
33
34        if "geesec" in response.text:
35            print("Success!")
36            break
```

此时的我还没有意识到问题的严重性，竟妄想在第一层就拿到flag

不过运气还算不错，其中有一条被我撞对了，摸到了第二层的门槛

![HellCTF2025-4](./images/04.webp)

根据这条线索立马更新脚本

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9}
10
11post_response = requests.get(url, headers=headers)
12
13print(post_response.text)
```

又根据提示可以知道要新增两个header，按要求写就好了

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13post_response = requests.get(url, headers=headers)
14
15print(post_response.text)
```

![HellCTF2025-5](./images/05.webp)

此时得到了新的提示，这里考察的是 PHP 中的 MD5 弱比较绕过，在[MD5 绕过第一式：弱比较绕过](https://blog.csdn.net/qq_44879989/article/details/133309856)这篇博客可以找到符合条件的值`0e215962017`，把这个参数传上去就好了

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15}
16
17post_response = requests.get(url, headers=headers, params=params)
18
19print(post_response.text)
```

![HellCTF2025-6](./images/06.webp)

根据提示加一个`鬼门关`参数就好了，随便填什么那就不填（懒）

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16}
17
18post_response = requests.get(url, headers=headers, params=params)
19
20print(post_response.text)
```

![HellCTF2025-7](./images/07.webp)

根据前面的经验（需要添加的参数都会被出题人用`·`给围起来，就比如说前面的`·鬼门关·`和这里的`·八卦·`）,所以就先新增一个参数`八卦`

![HellCTF2025-8](./images/08.webp)

其实我也不知道要填什么，想着先这么写了，要是有什么要算的后面再说，没想到竟然就这么过了（后来在群里看到有的师傅在提算卦这件事真的觉得挺搞笑的）

那么还是按照这个规律增加 `阴历` 和 `转生术` 这两个参数

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "",
18    "转生术": "",
19}
20
21post_response = requests.get(url, headers=headers, params=params)
22
23print(post_response.text)
```

![HellCTF2025-9](./images/09.webp)

根据提示把 `甲子年正月初一` 填到 `阴历`

![HellCTF2025-10](./images/10.webp)

根据提示填写符合格式要求的六位数字

![HellCTF2025-11](./images/11.webp)

再根据提示把数字改为 `000004`

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "甲子年正月初一",
18    "转生术": "000004",
19}
20
21post_response = requests.get(url, headers=headers, params=params)
22
23print(post_response.text)
```

![HellCTF2025-12](./images/12.webp)

`curl` 的 `-d` 参数其实就是使用 `POST` 方法

在这里就是把请求方法从 `GET` 改成 `POST` ，然后请求体填入提示给的咒语

这里我不得不吐槽一下了

这玩意儿疑似鬼魂作祟，要把 `~`去掉

![HellCTF2025-13](./images/13.webp)

这一点后来新增了提示，因此请求体就是 `阴阳两界，生死轮回，六道往返，我自逍遥`

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "甲子年正月初一",
18    "转生术": "000004",
19}
20
21data = "阴阳两界，生死轮回，六道往返，我自逍遥"
22
23post_response = requests.post(url, headers=headers, params=params, data=data)
24
25print(post_response.text)
```

![HellCTF2025-14](./images/14.webp)

根据提示新增参数 `密码`，不传东西就把答案告诉我了 `029755`

![HellCTF2025-15](./images/15.webp)

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "甲子年正月初一",
18    "转生术": "000004",
19    "密码": "029755",
20}
21
22data = "阴阳两界，生死轮回，六道往返，我自逍遥"
23
24post_response = requests.post(url, headers=headers, params=params, data=data)
25
26print(post_response.text)
```

![HellCTF2025-16](./images/16.webp)

用的是脚本看到的本身就是网页源代码

这次是新增参数 `真解` 和 `查阅`

![HellCTF2025-17](./images/17.webp)

这里前面说我 `持有的'真解'不正确` ，后面又给出了一个答案 `▁▁▁▁▁▁ ▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁▁▁ ▁▁▁ ▁▁` ，那很明显这里给出的答案就是 `真解` 的

![HellCTF2025-18](./images/18.webp)

接着又给出了 `查阅` 的答案 `mingfu_zhenjie`

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "甲子年正月初一",
18    "转生术": "000004",
19    "密码": "029755",
20    "真解": "▁▁▁▁▁▁ ▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁▁▁ ▁▁▁ ▁▁",
21    "查阅": "mingfu_zhenjie",
22}
23
24data = "阴阳两界，生死轮回，六道往返，我自逍遥"
25
26post_response = requests.post(url, headers=headers, params=params, data=data)
27
28print(post_response.text)
```

![HellCTF2025-19](./images/19.webp)

这里说还缺三个关键参数，先根据题目要求填上去

![HellCTF2025-20](./images/20.webp)

`final_incantation` 的计算公式是 `新字符 = (原字符的 Unicode 编码 - 0x4e00 - 13) % 总范围 + 0x4e00` ，明文是 `地府无常，勾魂索命，生死判定，我命由我`

python

```python
1def enc(text):
2    encrypted_text = []
3    for char in text:
4        code = ord(char)
5        if 0x4e00 <= code <= 0x9fa5:  # 非汉字字符保持不变
6            new_code = (code - 0x4e00 - 13) % 20902 + 0x4e00
7            encrypted_text.append(chr(new_code))
8        else:
9            encrypted_text.append(char)
10    return ''.join(encrypted_text)
11
12# 测试加密函数
13plain_text = "地府无常，勾魂索命，生死判定，我命由我"
14print(enc(plain_text))
```

输出得到 `圣序旓師，勱鬵紕呰，甒歮列宍，戄呰甤戄`

![HellCTF2025-21](./images/21.webp)

`soul_phase` 的计算公式是 `soul_phase = ((日期 + 月份) % 4 + 1) * 90`

今天是 `2025年4月4日` ，带入得到 `soul_phase = ((4 + 4) % 4 + 1) * 90` ，口算一下得到 `90`

![HellCTF2025-22](./images/22.webp)

`karma_hex` 的计算公式是 `karma_value = (日期 * 31 + 月份) * 100 + 年份的最后两位`，然后转为十六进制

带入公式得到 `karma_value = (4 * 31 + 4) * 100 + 25`

python

```python
1karma_value = (4 * 31 + 4) * 100 + 25
2print(f"{karma_value:06x}")
```

输出得到 `003219`

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "甲子年正月初一",
18    "转生术": "000004",
19    "密码": "029755",
20    "真解": "▁▁▁▁▁▁ ▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁▁▁ ▁▁▁ ▁▁",
21    "查阅": "mingfu_zhenjie",
22    "final_incantation": "圣序旓師，勱鬵紕呰，甒歮列宍，戄呰甤戄",
23    "soul_phase": "90",
24    "karma_hex": "003219",
25}
26
27data = "阴阳两界，生死轮回，六道往返，我自逍遥"
28
29post_response = requests.post(url, headers=headers, params=params, data=data)
30
31print(post_response.text)
```

![HellCTF2025-23](./images/23.webp)

就差最后一步了，提示说`阎王爷的密码就在：ghosssssssssssssssssssssssssttttt`，因此只要查阅 `ghosssssssssssssssssssssssssttttt` 即可

最终的 exp 如下：

python

```python
1import requests
2from urllib.parse import quote
3
4url = "http://80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn/"
5
6headers = {
7    "Host": "80-57511269-f6eb-4870-8838-fcf6e2d9fb91.challenge.ctfplus.cn",
8    "Yin-Hour": quote("丑时三刻"),
9    "Ming-Wang-Token": quote("玄冥鬼神，听吾号令"),
10    "Hell-Dimension": quote("第十八层"),
11}
12
13params = {
14    "c": "0e215962017",
15    "鬼门关": "",
16    "八卦": "",
17    "阴历": "甲子年正月初一",
18    "转生术": "000004",
19    "密码": "029755",
20    "真解": "▁▁▁▁▁▁ ▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁ ▁▁▁▁▁▁▁▁ ▁▁▁ ▁▁",
21    "查阅": "ghosssssssssssssssssssssssssttttt",
22    "final_incantation": "圣序旓師，勱鬵紕呰，甒歮列宍，戄呰甤戄",
23    "soul_phase": "90",
24    "karma_hex": "003219",
25}
26
27data = "阴阳两界，生死轮回，六道往返，我自逍遥"
28
29post_response = requests.post(url, headers=headers, params=params, data=data)
30
31print(post_response.text)
```

![HellCTF2025-24](./images/24.webp)

flag

```
🚩geesec{6601bea6-bebf-49e5-8a02-402454cd245a}
```
