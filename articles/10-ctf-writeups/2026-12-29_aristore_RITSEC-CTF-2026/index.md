---
title: RITSEC CTF 2026
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/RITSECCTF2026
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Aristore 的个人博客，记录 CTF、渗透测试、数字取证、应急响应与独立开发中的学习、实践和思考。
license: 版权归原作者所有
content_hash: sha256:c407b21943d7add2906b2cf295f2f528f0c9a369e5af336c1cef7e82fe5e6f17
---

> **原文标题**：RITSEC CTF 2026
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/RITSECCTF2026>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Forensics

## Ocean Wildlife

### Challenge

> You have recieved a message in a bottle, saying something about the strange behavior of sea creatures. I wonder what that could be about?

### Solution

观察 `metadata.yaml` 可以知道这是一个 ROS2 rosbag2 数据包，存储是 sqlite3，并且包含这些 topic：

- `/draw_commands`
- `/rosout`
- `/turtle1/pose`
- `/turtle1/color_sensor`

其中 `/draw_commands` 和 `/turtle1/*` 这两个名字非常像 turtlesim， `/rosout` 也说明程序运行时打印过日志。整个包总共 1404 条消息，其中 `/draw_commands` 284 条，`/turtle1/pose` 552 条，`/turtle1/color_sensor` 552 条，`/rosout` 15 条。

基本可以判断出这是一个 ROS2 rosbag2 录制文件，题目和 turtlesim 高度相关，很可能有一只 turtle 在“画字”或者“写消息”。

`.db3` 本质上是 SQLite 数据库，rosbag2 常见的表有：

- `topics` （topic 名称、消息类型）
- `messages` （实际消息内容）

先枚举 topic：

python

```python
1import sqlite3
2
3conn = sqlite3.connect("mystery_message_0.db3")
4cur = conn.cursor()
5
6print(cur.execute("SELECT id, name, type FROM topics ORDER BY id").fetchall())
7
8# [(1, '/turtle1/pose', 'turtlesim/msg/Pose'), (2, '/turtle1/color_sensor', 'turtlesim/msg/Color'), (3, '/rosout', 'rcl_interfaces/msg/Log'), (4, '/parameter_events', 'rcl_interfaces/msg/ParameterEvent'), (5, '/events/write_split', 'rosbag2_interfaces/msg/WriteSplitEvent'), (6, '/draw_commands', 'std_msgs/msg/String')]
```

`/rosout` 是 ROS2 的日志输出 topic，程序在绘制结束后可能会直接打印出 flag。也可能要解析 `/draw_commands` 来重建 turtle 的书写轨迹。

这里先尝试 `/rosout` 的路线。

`/rosout` 的消息类型是 `rcl_interfaces/msg/Log`，而 rosbag2 数据库存的是 CDR 序列化后的二进制 BLOB，所以要做一点简单解析。

ROS2 CDR 数据前面一般有 4 字节封装头，`rcl_interfaces/msg/Log` 的字段主要包括：

- 时间戳 `stamp`
- 日志级别 `level`
- 节点名 `name`
- 日志内容 `msg`
- 源文件 `file`
- 函数名 `function`
- 行号 `line`

python

```python
1import sqlite3
2import struct
3
4def align(off, n):
5    return (off + (n - 1)) & ~(n - 1)
6
7def parse_cdr_string(blob, off):
8    off = align(off, 4)
9    (length,) = struct.unpack_from("<I", blob, off)
10    off += 4
11    s = blob[off:off + length - 1].decode(errors="replace") if length else ""
12    off += length
13    return s, off
14
15def parse_rosout_log(blob):
16    off = 4  # 跳过 CDR encapsulation header
17
18    off = align(off, 4)
19    sec, nanosec = struct.unpack_from("<iI", blob, off)
20    off += 8
21
22    level = blob[off]
23    off += 1
24
25    name, off = parse_cdr_string(blob, off)
26    msg, off = parse_cdr_string(blob, off)
27    file_name, off = parse_cdr_string(blob, off)
28    function, off = parse_cdr_string(blob, off)
29
30    off = align(off, 4)
31    (line,) = struct.unpack_from("<I", blob, off)
32
33    return {
34        "sec": sec,
35        "nanosec": nanosec,
36        "level": level,
37        "name": name,
38        "msg": msg,
39        "file": file_name,
40        "function": function,
41        "line": line,
42    }
43
44conn = sqlite3.connect("mystery_message_0.db3")
45cur = conn.cursor()
46
47rosout_topic_id = cur.execute(
48    "SELECT id FROM topics WHERE name='/rosout'"
49).fetchone()[0]
50
51rows = cur.execute(
52    "SELECT timestamp, data FROM messages WHERE topic_id=? ORDER BY timestamp",
53    (rosout_topic_id,)
54).fetchall()
55
56for _, blob in rows:
57    log = parse_rosout_log(blob)
58    print(f"[{log['name']}] {log['msg']}")
```

输出：

text

```
1[turtlesim] Starting turtlesim with node name /turtlesim
2[turtlesim] Spawning turtle [turtle1] at x=[5.544445], y=[5.544445], theta=[0.000000]
3[rosbag2_recorder] Press SPACE for pausing/resuming
4[rosbag2_recorder] Listening for topics...
5[rosbag2_recorder] Event publisher thread: Starting
6[rosbag2_recorder] Subscribed to topic '/turtle1/pose'
7[rosbag2_recorder] Subscribed to topic '/turtle1/color_sensor'
8[rosbag2_recorder] Subscribed to topic '/rosout'
9[rosbag2_recorder] Subscribed to topic '/parameter_events'
10[rosbag2_recorder] Subscribed to topic '/events/write_split'
11[rosbag2_recorder] Recording...
12[draw_text_node] Waiting for turtlesim services...
13[draw_text_node] Services available.
14[rosbag2_recorder] Subscribed to topic '/draw_commands'
15[draw_text_node] Finished drawing: RS{f0ll0w_th3_5ea_Turtles}
```

从最后一条日志拿到 flag：

text

```
1RS{f0ll0w_th3_5ea_Turtles}
```

再尝试 `/draw_commands` 的路线，重建 turtle 的书写轨迹。

`/draw_commands` 类型是 `std_msgs/msg/String`，也就是说消息本质上就是一个字符串

尝试解析 `std_msgs/msg/String`， CDR 格式是：

- 4 字节 encapsulation header
- 4 字节字符串长度
- 字符串内容（末尾带 `\x00`）

python

```python
1import sqlite3
2import struct
3import json
4
5def parse_std_string(blob):
6    (length,) = struct.unpack_from("<I", blob, 4)
7    return blob[8:8 + length - 1].decode(errors="replace")
8
9conn = sqlite3.connect("mystery_message_0.db3")
10cur = conn.cursor()
11
12draw_topic_id = cur.execute(
13    "SELECT id FROM topics WHERE name='/draw_commands'"
14).fetchone()[0]
15
16rows = cur.execute(
17    "SELECT timestamp, data FROM messages WHERE topic_id=? ORDER BY timestamp",
18    (draw_topic_id,)
19).fetchall()
20
21for _, blob in rows:
22    print(json.loads(parse_std_string(blob)))
```

解析后发现里面装的是 JSON：

json

```json
1{'cmd': 'teleport', 'x': 1.044999999999999, 'y': 5.845, 'theta': 0.0}
2{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
3{'cmd': 'teleport', 'x': 1.044999999999999, 'y': 6.67, 'theta': 0.0}
4{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
5{'cmd': 'teleport', 'x': 1.044999999999999, 'y': 6.67, 'theta': 0.0}
6{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
7{'cmd': 'teleport', 'x': 1.429999999999999, 'y': 6.67, 'theta': 0.0}
8{'cmd': 'teleport', 'x': 1.594999999999999, 'y': 6.5325, 'theta': 0.0}
9{'cmd': 'teleport', 'x': 1.594999999999999, 'y': 6.395, 'theta': 0.0}
10{'cmd': 'teleport', 'x': 1.429999999999999, 'y': 6.257499999999999, 'theta': 0.0}
11{'cmd': 'teleport', 'x': 1.044999999999999, 'y': 6.257499999999999, 'theta': 0.0}
12{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
13{'cmd': 'teleport', 'x': 1.319999999999999, 'y': 6.257499999999999, 'theta': 0.0}
14{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
15{'cmd': 'teleport', 'x': 1.594999999999999, 'y': 5.845, 'theta': 0.0}
16{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
17{'cmd': 'teleport', 'x': 1.694999999999999, 'y': 5.927499999999999, 'theta': 0.0}
18{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
19{'cmd': 'teleport', 'x': 1.859999999999999, 'y': 5.845, 'theta': 0.0}
20{'cmd': 'teleport', 'x': 2.079999999999999, 'y': 5.845, 'theta': 0.0}
21{'cmd': 'teleport', 'x': 2.244999999999999, 'y': 5.927499999999999, 'theta': 0.0}
22{'cmd': 'teleport', 'x': 2.244999999999999, 'y': 6.0649999999999995, 'theta': 0.0}
23{'cmd': 'teleport', 'x': 2.189999999999999, 'y': 6.175, 'theta': 0.0}
24{'cmd': 'teleport', 'x': 2.079999999999999, 'y': 6.257499999999999, 'theta': 0.0}
25{'cmd': 'teleport', 'x': 1.859999999999999, 'y': 6.257499999999999, 'theta': 0.0}
26{'cmd': 'teleport', 'x': 1.749999999999999, 'y': 6.34, 'theta': 0.0}
27{'cmd': 'teleport', 'x': 1.694999999999999, 'y': 6.45, 'theta': 0.0}
28{'cmd': 'teleport', 'x': 1.694999999999999, 'y': 6.5875, 'theta': 0.0}
29{'cmd': 'teleport', 'x': 1.859999999999999, 'y': 6.67, 'theta': 0.0}
30{'cmd': 'teleport', 'x': 2.079999999999999, 'y': 6.67, 'theta': 0.0}
31{'cmd': 'teleport', 'x': 2.244999999999999, 'y': 6.5875, 'theta': 0.0}
32{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
33{'cmd': 'teleport', 'x': 2.784999999999999, 'y': 6.67, 'theta': 0.0}
34{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
35{'cmd': 'teleport', 'x': 2.6199999999999988, 'y': 6.615, 'theta': 0.0}
36{'cmd': 'teleport', 'x': 2.564999999999999, 'y': 6.505, 'theta': 0.0}
37{'cmd': 'teleport', 'x': 2.564999999999999, 'y': 6.34, 'theta': 0.0}
38{'cmd': 'teleport', 'x': 2.4549999999999987, 'y': 6.257499999999999, 'theta': 0.0}
39{'cmd': 'teleport', 'x': 2.564999999999999, 'y': 6.175, 'theta': 0.0}
40{'cmd': 'teleport', 'x': 2.564999999999999, 'y': 6.01, 'theta': 0.0}
41{'cmd': 'teleport', 'x': 2.6199999999999988, 'y': 5.8999999999999995, 'theta': 0.0}
42{'cmd': 'teleport', 'x': 2.784999999999999, 'y': 5.845, 'theta': 0.0}
43{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
44{'cmd': 'teleport', 'x': 3.1599999999999993, 'y': 5.845, 'theta': 0.0}
45{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
46{'cmd': 'teleport', 'x': 3.1599999999999993, 'y': 6.56, 'theta': 0.0}
47{'cmd': 'teleport', 'x': 3.2149999999999994, 'y': 6.6425, 'theta': 0.0}
48{'cmd': 'teleport', 'x': 3.3249999999999993, 'y': 6.67, 'theta': 0.0}
49{'cmd': 'teleport', 'x': 3.4899999999999993, 'y': 6.67, 'theta': 0.0}
50{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
51{'cmd': 'teleport', 'x': 2.994999999999999, 'y': 6.34, 'theta': 0.0}
52{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
53{'cmd': 'teleport', 'x': 3.379999999999999, 'y': 6.34, 'theta': 0.0}
54{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
55{'cmd': 'teleport', 'x': 3.919999999999999, 'y': 5.845, 'theta': 0.0}
56{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
57{'cmd': 'teleport', 'x': 3.754999999999999, 'y': 5.8999999999999995, 'theta': 0.0}
58{'cmd': 'teleport', 'x': 3.644999999999999, 'y': 6.0649999999999995, 'theta': 0.0}
59{'cmd': 'teleport', 'x': 3.644999999999999, 'y': 6.45, 'theta': 0.0}
60{'cmd': 'teleport', 'x': 3.754999999999999, 'y': 6.615, 'theta': 0.0}
61{'cmd': 'teleport', 'x': 3.919999999999999, 'y': 6.67, 'theta': 0.0}
62{'cmd': 'teleport', 'x': 4.084999999999999, 'y': 6.615, 'theta': 0.0}
63{'cmd': 'teleport', 'x': 4.194999999999999, 'y': 6.45, 'theta': 0.0}
64{'cmd': 'teleport', 'x': 4.194999999999999, 'y': 6.0649999999999995, 'theta': 0.0}
65{'cmd': 'teleport', 'x': 4.084999999999999, 'y': 5.8999999999999995, 'theta': 0.0}
66{'cmd': 'teleport', 'x': 3.919999999999999, 'y': 5.845, 'theta': 0.0}
67{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
68{'cmd': 'teleport', 'x': 3.754999999999999, 'y': 5.927499999999999, 'theta': 0.0}
69{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
70{'cmd': 'teleport', 'x': 4.084999999999999, 'y': 6.5875, 'theta': 0.0}
71{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
72{'cmd': 'teleport', 'x': 4.569999999999999, 'y': 6.67, 'theta': 0.0}
73{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
74{'cmd': 'teleport', 'x': 4.569999999999999, 'y': 5.8999999999999995, 'theta': 0.0}
75{'cmd': 'teleport', 'x': 4.569999999999999, 'y': 5.845, 'theta': 0.0}
76{'cmd': 'teleport', 'x': 4.734999999999999, 'y': 5.845, 'theta': 0.0}
77{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
78{'cmd': 'teleport', 'x': 5.22, 'y': 6.67, 'theta': 0.0}
79{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
80{'cmd': 'teleport', 'x': 5.22, 'y': 5.8999999999999995, 'theta': 0.0}
81{'cmd': 'teleport', 'x': 5.22, 'y': 5.845, 'theta': 0.0}
82{'cmd': 'teleport', 'x': 5.385, 'y': 5.845, 'theta': 0.0}
83{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
84{'cmd': 'teleport', 'x': 5.869999999999999, 'y': 5.845, 'theta': 0.0}
85{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
86{'cmd': 'teleport', 'x': 5.704999999999999, 'y': 5.8999999999999995, 'theta': 0.0}
87{'cmd': 'teleport', 'x': 5.594999999999999, 'y': 6.0649999999999995, 'theta': 0.0}
88{'cmd': 'teleport', 'x': 5.594999999999999, 'y': 6.45, 'theta': 0.0}
89{'cmd': 'teleport', 'x': 5.704999999999999, 'y': 6.615, 'theta': 0.0}
90{'cmd': 'teleport', 'x': 5.869999999999999, 'y': 6.67, 'theta': 0.0}
91{'cmd': 'teleport', 'x': 6.034999999999999, 'y': 6.615, 'theta': 0.0}
92{'cmd': 'teleport', 'x': 6.144999999999999, 'y': 6.45, 'theta': 0.0}
93{'cmd': 'teleport', 'x': 6.144999999999999, 'y': 6.0649999999999995, 'theta': 0.0}
94{'cmd': 'teleport', 'x': 6.034999999999999, 'y': 5.8999999999999995, 'theta': 0.0}
95{'cmd': 'teleport', 'x': 5.869999999999999, 'y': 5.845, 'theta': 0.0}
96{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
97{'cmd': 'teleport', 'x': 5.704999999999999, 'y': 5.927499999999999, 'theta': 0.0}
98{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
99{'cmd': 'teleport', 'x': 6.034999999999999, 'y': 6.5875, 'theta': 0.0}
100{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
101{'cmd': 'teleport', 'x': 6.244999999999999, 'y': 6.45, 'theta': 0.0}
102{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
103{'cmd': 'teleport', 'x': 6.382499999999999, 'y': 5.845, 'theta': 0.0}
104{'cmd': 'teleport', 'x': 6.52, 'y': 6.2299999999999995, 'theta': 0.0}
105{'cmd': 'teleport', 'x': 6.657499999999999, 'y': 5.845, 'theta': 0.0}
106{'cmd': 'teleport', 'x': 6.794999999999999, 'y': 6.45, 'theta': 0.0}
107{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
108{'cmd': 'teleport', 'x': 6.895, 'y': 5.845, 'theta': 0.0}
109{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
110{'cmd': 'teleport', 'x': 7.444999999999999, 'y': 5.845, 'theta': 0.0}
111{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
112{'cmd': 'teleport', 'x': 7.764999999999999, 'y': 6.67, 'theta': 0.0}
113{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
114{'cmd': 'teleport', 'x': 7.764999999999999, 'y': 5.8999999999999995, 'theta': 0.0}
115{'cmd': 'teleport', 'x': 7.819999999999999, 'y': 5.845, 'theta': 0.0}
116{'cmd': 'teleport', 'x': 7.984999999999999, 'y': 5.845, 'theta': 0.0}
117{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
118{'cmd': 'teleport', 'x': 7.599999999999999, 'y': 6.34, 'theta': 0.0}
119{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
120{'cmd': 'teleport', 'x': 7.929999999999999, 'y': 6.34, 'theta': 0.0}
121{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
122{'cmd': 'teleport', 'x': 8.195, 'y': 5.845, 'theta': 0.0}
123{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
124{'cmd': 'teleport', 'x': 8.195, 'y': 6.67, 'theta': 0.0}
125{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
126{'cmd': 'teleport', 'x': 8.195, 'y': 6.285, 'theta': 0.0}
127{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
128{'cmd': 'teleport', 'x': 8.36, 'y': 6.45, 'theta': 0.0}
129{'cmd': 'teleport', 'x': 8.58, 'y': 6.45, 'theta': 0.0}
130{'cmd': 'teleport', 'x': 8.745000000000001, 'y': 6.285, 'theta': 0.0}
131{'cmd': 'teleport', 'x': 8.745000000000001, 'y': 5.845, 'theta': 0.0}
132{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
133{'cmd': 'teleport', 'x': 8.844999999999999, 'y': 6.5875, 'theta': 0.0}
134{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
135{'cmd': 'teleport', 'x': 9.009999999999998, 'y': 6.67, 'theta': 0.0}
136{'cmd': 'teleport', 'x': 9.229999999999999, 'y': 6.67, 'theta': 0.0}
137{'cmd': 'teleport', 'x': 9.395, 'y': 6.56, 'theta': 0.0}
138{'cmd': 'teleport', 'x': 9.395, 'y': 6.395, 'theta': 0.0}
139{'cmd': 'teleport', 'x': 9.229999999999999, 'y': 6.285, 'theta': 0.0}
140{'cmd': 'teleport', 'x': 9.065, 'y': 6.257499999999999, 'theta': 0.0}
141{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
142{'cmd': 'teleport', 'x': 9.065, 'y': 6.257499999999999, 'theta': 0.0}
143{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
144{'cmd': 'teleport', 'x': 9.229999999999999, 'y': 6.2299999999999995, 'theta': 0.0}
145{'cmd': 'teleport', 'x': 9.395, 'y': 6.12, 'theta': 0.0}
146{'cmd': 'teleport', 'x': 9.395, 'y': 5.955, 'theta': 0.0}
147{'cmd': 'teleport', 'x': 9.229999999999999, 'y': 5.845, 'theta': 0.0}
148{'cmd': 'teleport', 'x': 9.009999999999998, 'y': 5.845, 'theta': 0.0}
149{'cmd': 'teleport', 'x': 8.844999999999999, 'y': 5.927499999999999, 'theta': 0.0}
150{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
151{'cmd': 'teleport', 'x': 9.495000000000001, 'y': 5.845, 'theta': 0.0}
152{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
153{'cmd': 'teleport', 'x': 10.045000000000002, 'y': 5.845, 'theta': 0.0}
154{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
155{'cmd': 'teleport', 'x': 2.244999999999999, 'y': 5.245, 'theta': 0.0}
156{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
157{'cmd': 'teleport', 'x': 1.6949999999999994, 'y': 5.245, 'theta': 0.0}
158{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
159{'cmd': 'teleport', 'x': 1.6949999999999994, 'y': 5.245, 'theta': 0.0}
160{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
161{'cmd': 'teleport', 'x': 1.6949999999999994, 'y': 4.8875, 'theta': 0.0}
162{'cmd': 'teleport', 'x': 1.8599999999999994, 'y': 4.915, 'theta': 0.0}
163{'cmd': 'teleport', 'x': 2.079999999999999, 'y': 4.915, 'theta': 0.0}
164{'cmd': 'teleport', 'x': 2.244999999999999, 'y': 4.805, 'theta': 0.0}
165{'cmd': 'teleport', 'x': 2.244999999999999, 'y': 4.585, 'theta': 0.0}
166{'cmd': 'teleport', 'x': 2.079999999999999, 'y': 4.42, 'theta': 0.0}
167{'cmd': 'teleport', 'x': 1.8599999999999994, 'y': 4.42, 'theta': 0.0}
168{'cmd': 'teleport', 'x': 1.6949999999999994, 'y': 4.5024999999999995, 'theta': 0.0}
169{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
170{'cmd': 'teleport', 'x': 2.3449999999999993, 'y': 4.7225, 'theta': 0.0}
171{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
172{'cmd': 'teleport', 'x': 2.8949999999999996, 'y': 4.7225, 'theta': 0.0}
173{'cmd': 'teleport', 'x': 2.8949999999999996, 'y': 4.8875, 'theta': 0.0}
174{'cmd': 'teleport', 'x': 2.7299999999999995, 'y': 5.025, 'theta': 0.0}
175{'cmd': 'teleport', 'x': 2.5099999999999993, 'y': 5.025, 'theta': 0.0}
176{'cmd': 'teleport', 'x': 2.3449999999999993, 'y': 4.8875, 'theta': 0.0}
177{'cmd': 'teleport', 'x': 2.3449999999999993, 'y': 4.5575, 'theta': 0.0}
178{'cmd': 'teleport', 'x': 2.5099999999999993, 'y': 4.42, 'theta': 0.0}
179{'cmd': 'teleport', 'x': 2.7299999999999995, 'y': 4.42, 'theta': 0.0}
180{'cmd': 'teleport', 'x': 2.8949999999999996, 'y': 4.5024999999999995, 'theta': 0.0}
181{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
182{'cmd': 'teleport', 'x': 3.4899999999999993, 'y': 4.42, 'theta': 0.0}
183{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
184{'cmd': 'teleport', 'x': 3.4899999999999993, 'y': 4.97, 'theta': 0.0}
185{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
186{'cmd': 'teleport', 'x': 3.4899999999999993, 'y': 4.97, 'theta': 0.0}
187{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
188{'cmd': 'teleport', 'x': 3.379999999999999, 'y': 5.025, 'theta': 0.0}
189{'cmd': 'teleport', 'x': 3.1599999999999993, 'y': 5.025, 'theta': 0.0}
190{'cmd': 'teleport', 'x': 3.0499999999999994, 'y': 4.915, 'theta': 0.0}
191{'cmd': 'teleport', 'x': 2.994999999999999, 'y': 4.7775, 'theta': 0.0}
192{'cmd': 'teleport', 'x': 2.994999999999999, 'y': 4.6674999999999995, 'theta': 0.0}
193{'cmd': 'teleport', 'x': 3.0499999999999994, 'y': 4.53, 'theta': 0.0}
194{'cmd': 'teleport', 'x': 3.1599999999999993, 'y': 4.4475, 'theta': 0.0}
195{'cmd': 'teleport', 'x': 3.3249999999999993, 'y': 4.42, 'theta': 0.0}
196{'cmd': 'teleport', 'x': 3.4899999999999993, 'y': 4.475, 'theta': 0.0}
197{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
198{'cmd': 'teleport', 'x': 3.6449999999999996, 'y': 4.42, 'theta': 0.0}
199{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
200{'cmd': 'teleport', 'x': 4.194999999999999, 'y': 4.42, 'theta': 0.0}
201{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
202{'cmd': 'teleport', 'x': 4.295, 'y': 5.245, 'theta': 0.0}
203{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
204{'cmd': 'teleport', 'x': 4.845, 'y': 5.245, 'theta': 0.0}
205{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
206{'cmd': 'teleport', 'x': 4.57, 'y': 5.245, 'theta': 0.0}
207{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
208{'cmd': 'teleport', 'x': 4.57, 'y': 4.42, 'theta': 0.0}
209{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
210{'cmd': 'teleport', 'x': 4.944999999999999, 'y': 5.025, 'theta': 0.0}
211{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
212{'cmd': 'teleport', 'x': 4.944999999999999, 'y': 4.585, 'theta': 0.0}
213{'cmd': 'teleport', 'x': 5.055, 'y': 4.4475, 'theta': 0.0}
214{'cmd': 'teleport', 'x': 5.22, 'y': 4.42, 'theta': 0.0}
215{'cmd': 'teleport', 'x': 5.385, 'y': 4.4475, 'theta': 0.0}
216{'cmd': 'teleport', 'x': 5.494999999999999, 'y': 4.585, 'theta': 0.0}
217{'cmd': 'teleport', 'x': 5.494999999999999, 'y': 5.025, 'theta': 0.0}
218{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
219{'cmd': 'teleport', 'x': 5.595, 'y': 4.42, 'theta': 0.0}
220{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
221{'cmd': 'teleport', 'x': 5.595, 'y': 5.025, 'theta': 0.0}
222{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
223{'cmd': 'teleport', 'x': 5.595, 'y': 4.86, 'theta': 0.0}
224{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
225{'cmd': 'teleport', 'x': 5.76, 'y': 4.9975000000000005, 'theta': 0.0}
226{'cmd': 'teleport', 'x': 5.925, 'y': 5.025, 'theta': 0.0}
227{'cmd': 'teleport', 'x': 6.09, 'y': 4.9975000000000005, 'theta': 0.0}
228{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
229{'cmd': 'teleport', 'x': 6.464999999999999, 'y': 5.245, 'theta': 0.0}
230{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
231{'cmd': 'teleport', 'x': 6.464999999999999, 'y': 4.475, 'theta': 0.0}
232{'cmd': 'teleport', 'x': 6.52, 'y': 4.42, 'theta': 0.0}
233{'cmd': 'teleport', 'x': 6.685, 'y': 4.42, 'theta': 0.0}
234{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
235{'cmd': 'teleport', 'x': 6.299999999999999, 'y': 4.915, 'theta': 0.0}
236{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
237{'cmd': 'teleport', 'x': 6.629999999999999, 'y': 4.915, 'theta': 0.0}
238{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
239{'cmd': 'teleport', 'x': 7.17, 'y': 5.245, 'theta': 0.0}
240{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
241{'cmd': 'teleport', 'x': 7.17, 'y': 4.475, 'theta': 0.0}
242{'cmd': 'teleport', 'x': 7.17, 'y': 4.42, 'theta': 0.0}
243{'cmd': 'teleport', 'x': 7.335, 'y': 4.42, 'theta': 0.0}
244{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
245{'cmd': 'teleport', 'x': 7.545, 'y': 4.7225, 'theta': 0.0}
246{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
247{'cmd': 'teleport', 'x': 8.095, 'y': 4.7225, 'theta': 0.0}
248{'cmd': 'teleport', 'x': 8.095, 'y': 4.8875, 'theta': 0.0}
249{'cmd': 'teleport', 'x': 7.93, 'y': 5.025, 'theta': 0.0}
250{'cmd': 'teleport', 'x': 7.71, 'y': 5.025, 'theta': 0.0}
251{'cmd': 'teleport', 'x': 7.545, 'y': 4.8875, 'theta': 0.0}
252{'cmd': 'teleport', 'x': 7.545, 'y': 4.5575, 'theta': 0.0}
253{'cmd': 'teleport', 'x': 7.71, 'y': 4.42, 'theta': 0.0}
254{'cmd': 'teleport', 'x': 7.93, 'y': 4.42, 'theta': 0.0}
255{'cmd': 'teleport', 'x': 8.095, 'y': 4.5024999999999995, 'theta': 0.0}
256{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
257{'cmd': 'teleport', 'x': 8.195, 'y': 4.475, 'theta': 0.0}
258{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
259{'cmd': 'teleport', 'x': 8.36, 'y': 4.42, 'theta': 0.0}
260{'cmd': 'teleport', 'x': 8.58, 'y': 4.42, 'theta': 0.0}
261{'cmd': 'teleport', 'x': 8.745000000000001, 'y': 4.475, 'theta': 0.0}
262{'cmd': 'teleport', 'x': 8.745000000000001, 'y': 4.585, 'theta': 0.0}
263{'cmd': 'teleport', 'x': 8.69, 'y': 4.6674999999999995, 'theta': 0.0}
264{'cmd': 'teleport', 'x': 8.58, 'y': 4.7225, 'theta': 0.0}
265{'cmd': 'teleport', 'x': 8.36, 'y': 4.7225, 'theta': 0.0}
266{'cmd': 'teleport', 'x': 8.25, 'y': 4.7775, 'theta': 0.0}
267{'cmd': 'teleport', 'x': 8.195, 'y': 4.86, 'theta': 0.0}
268{'cmd': 'teleport', 'x': 8.195, 'y': 4.97, 'theta': 0.0}
269{'cmd': 'teleport', 'x': 8.36, 'y': 5.025, 'theta': 0.0}
270{'cmd': 'teleport', 'x': 8.58, 'y': 5.025, 'theta': 0.0}
271{'cmd': 'teleport', 'x': 8.745000000000001, 'y': 4.97, 'theta': 0.0}
272{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
273{'cmd': 'teleport', 'x': 8.954999999999998, 'y': 5.245, 'theta': 0.0}
274{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0}
275{'cmd': 'teleport', 'x': 9.12, 'y': 5.1899999999999995, 'theta': 0.0}
276{'cmd': 'teleport', 'x': 9.174999999999999, 'y': 5.08, 'theta': 0.0}
277{'cmd': 'teleport', 'x': 9.174999999999999, 'y': 4.915, 'theta': 0.0}
278{'cmd': 'teleport', 'x': 9.284999999999998, 'y': 4.8325, 'theta': 0.0}
279{'cmd': 'teleport', 'x': 9.174999999999999, 'y': 4.75, 'theta': 0.0}
280{'cmd': 'teleport', 'x': 9.174999999999999, 'y': 4.585, 'theta': 0.0}
281{'cmd': 'teleport', 'x': 9.12, 'y': 4.475, 'theta': 0.0}
282{'cmd': 'teleport', 'x': 8.954999999999998, 'y': 4.42, 'theta': 0.0}
283{'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 1}
284{'cmd': 'teleport', 'x': 10.0, 'y': 10.0, 'theta': 0.0}
```

不难理解这套画图指令：

- `teleport`：瞬移到某个坐标
- `pen`：设置画笔状态
  - `off = 0` 表示落笔
  - `off = 1` 表示抬笔

根据这些 JSON 命令重现轨迹即可，这里用 matplotlib 实现：

python

```python
1import matplotlib.pyplot as plt
2
3def plot_trajectory():
4    commands = [
5        {'cmd': 'teleport', 'x': 1.044999999999999, 'y': 5.845, 'theta': 0.0},
6        {'cmd': 'pen', 'r': 255, 'g': 255, 'b': 255, 'width': 3, 'off': 0},
7        ...
8    ]
9
10    _, ax = plt.subplots()
11    ax.set_facecolor('black')
12
13    # 当前线段的点
14    current_line_x = []
15    current_line_y = []
16
17    # 需要绘制的线段
18    segments = []
19
20    pen_down = False
21    pen_color = (1.0, 1.0, 1.0)
22    pen_width = 1
23
24    # 当前画笔位置
25    curr_x = 0
26    curr_y = 0
27
28    for cmd in commands:
29        if cmd['cmd'] == 'teleport':
30            new_x = cmd['x']
31            new_y = cmd['y']
32
33            if pen_down:
34                # 如果笔是落下的，添加从当前位置到新位置的线段
35                current_line_x.append(curr_x)
36                current_line_y.append(curr_y)
37                current_line_x.append(new_x)
38                current_line_y.append(new_y)
39            else:
40                # 如果笔是抬起的，且之前有累积的点，结算之前的线段
41                if current_line_x:
42                    segments.append((current_line_x[:], current_line_y[:], pen_color, pen_width))
43                    current_line_x = []
44                    current_line_y = []
45
46            curr_x = new_x
47            curr_y = new_y
48
49        elif cmd['cmd'] == 'pen':
50            r = cmd['r'] / 255.0
51            g = cmd['g'] / 255.0
52            b = cmd['b'] / 255.0
53            w = cmd['width']
54            off = cmd['off']
55
56            # 更新画笔属性
57            pen_color = (r, g, b)
58            pen_width = w
59
60            if off == 1: # 抬笔
61                if pen_down: # 之前是落笔状态，现在要抬起，结算当前线段
62                    if current_line_x:
63                        segments.append((current_line_x[:], current_line_y[:], pen_color, pen_width))
64                        current_line_x = []
65                        current_line_y = []
66                pen_down = False
67            else: # 落笔
68                pen_down = True
69                # 落笔时，起点是当前所在位置
70                current_line_x = [curr_x]
71                current_line_y = [curr_y]
72
73    # 处理最后可能残留的线段
74    if current_line_x:
75        segments.append((current_line_x[:], current_line_y[:], pen_color, pen_width))
76
77    # 绘制所有线段
78    for x_vals, y_vals, color, width in segments:
79        ax.plot(x_vals, y_vals, color=color, linewidth=width)
80
81    # 设置坐标轴比例一致，防止变形
82    ax.set_aspect('equal', adjustable='box')
83
84    # 调整视图范围
85    all_x = [p['x'] for p in commands if p['cmd'] == 'teleport']
86    all_y = [p['y'] for p in commands if p['cmd'] == 'teleport']
87    if all_x and all_y:
88        margin = 0.5
89        ax.set_xlim(min(all_x) - margin, max(all_x) + margin)
90        ax.set_ylim(min(all_y) - margin, max(all_y) + margin)
91
92    plt.show()
93
94if __name__ == '__main__':
95    plot_trajectory()
```

![RITSECCTF2026-1](./images/01.webp)

### FLAG

flag

```
🚩RS{f0ll0w_th3_5ea_Turtles}
```

## Ocean Wildlife Revenge

### Challenge

> See the first challenge

### Solution

解法同上一题

![RITSECCTF2026-2](./images/02.webp)

### FLAG

flag

```
🚩RS{W4tch1ng_r0b0t_turtl3s}
```

## Davy Jones’ Message

### Challenge

> When sailors get lost, sometimes they will put a message in a bottle and set it off to sea in search of help. You sailor, have come across one of these bottles. Only thing is- it’s broken. Something might be hidden here, if you can figure it out…

### Solution

先查看协议分级，这个 pcap 里几乎全是 RTPS 流量，而且两端通信很集中：

- `10.42.0.10 -> 10.42.0.11`
- `10.42.0.11 -> 10.42.0.10`

![RITSECCTF2026-3](./images/03.webp)

先看 IP 分片，因为如果忽略 IP 分片，后面直接拿单个 UDP 去解析 RTPS 可能会发现很多地方数据看起来像坏的一样

text

```
1ip.flags.mf == 1 || ip.frag_offset > 0
```

发现分片很多，和题面里的 broken 对上了

![RITSECCTF2026-4](./images/04.webp)

这题大概率不止一层 broken，可能外面是 IP fragment，里面还会有 RTPS 自己的 fragment

接下来先把 IP 分片重组，按 `(src, dst, protocol, ip.id)` 聚合 IPv4 分片，然后按 offset 重组：

python

```python
1# reassemble_ip.py
2import struct
3import socket
4import collections
5
6PCAP = "davy_jones_message.pcap"
7
8def parse_pcap_packets(path):
9    with open(path, 'rb') as f:
10        gh = f.read(24)
11        if len(gh) != 24:
12            return
13        while True:
14            ph = f.read(16)
15            if not ph:
16                break
17            ts_sec, ts_usec, incl_len, orig_len = struct.unpack('<IIII', ph)
18            data = f.read(incl_len)
19            yield ts_sec, ts_usec, data
20
21def reassemble_ipv4_udp(path):
22    frags = collections.defaultdict(list)
23    complete_udp = []
24    total_frames = 0
25    frag_frames = 0
26
27    for ts_sec, ts_usec, data in parse_pcap_packets(path):
28        total_frames += 1
29        if len(data) < 14 + 20:
30            continue
31
32        eth_type = struct.unpack('!H', data[12:14])[0]
33        if eth_type != 0x0800:
34            continue
35
36        ip = data[14:]
37        version_ihl = ip[0]
38        version = version_ihl >> 4
39        ihl = (version_ihl & 0x0f) * 4
40        if version != 4 or len(ip) < ihl:
41            continue
42
43        total_len = struct.unpack('!H', ip[2:4])[0]
44        ident = struct.unpack('!H', ip[4:6])[0]
45        flags_frag = struct.unpack('!H', ip[6:8])[0]
46        mf = bool(flags_frag & 0x2000)
47        frag_offset = (flags_frag & 0x1fff) * 8
48        proto = ip[9]
49        src = socket.inet_ntoa(ip[12:16])
50        dst = socket.inet_ntoa(ip[16:20])
51
52        if proto != 17:
53            continue
54
55        payload = ip[ihl:total_len]
56
57        if mf or frag_offset != 0:
58            frag_frames += 1
59
60        if not mf and frag_offset == 0:
61            complete_udp.append((src, dst, payload))
62        else:
63            key = (src, dst, proto, ident)
64            frags[key].append((frag_offset, mf, payload))
65
66    reassembled = []
67    for key, parts in frags.items():
68        parts.sort(key=lambda x: x[0])
69
70        end = None
71        blocks = {}
72        for off, mf, payload in parts:
73            blocks[off] = payload
74            if not mf:
75                end = off + len(payload)
76
77        if end is None:
78            continue
79
80        cur = 0
81        out = bytearray()
82        ok = True
83        while cur < end:
84            if cur not in blocks:
85                ok = False
86                break
87            out += blocks[cur]
88            cur += len(blocks[cur])
89
90        if ok:
91            src, dst, proto, ident = key
92            reassembled.append((src, dst, bytes(out)))
93
94    # print(f"[+] total ethernet frames: {total_frames}")
95    # print(f"[+] fragmented ipv4 frames: {frag_frames}")
96    # print(f"[+] complete udp datagrams (already whole): {len(complete_udp)}")
97    # print(f"[+] reassembled udp datagrams: {len(reassembled)}")
98
99    return complete_udp + reassembled
100
101if __name__ == "__main__":
102    all_udp = reassemble_ipv4_udp(PCAP)
103    print(f"[+] total usable udp datagrams: {len(all_udp)}")
```

输出：

text

```
1[+] total ethernet frames: 13059
2[+] fragmented ipv4 frames: 8532
3[+] complete udp datagrams (already whole): 4403
4[+] reassembled udp datagrams: 948
5[+] total usable udp datagrams: 5351
```

题目的 broken，第一层确实是在提示 **IP fragmentation**，但这还没完，因为 RTPS 里面还有一层

重组完 IP 以后，确认 RTPS 里还有没有继续分片

现在有完整 UDP datagram 了，接下来要识别哪些 UDP 载荷是 RTPS，解析 RTPS 子消息类型，看是不是有 `DATA_FRAG`

用脚本扫 RTPS：

python

```python
1# rtps_scan.py
2import struct
3import collections
4from reassemble_ip import reassemble_ipv4_udp
5
6PCAP = "davy_jones_message.pcap"
7
8SID_NAMES = {
9    0x06: "ACKNACK",
10    0x07: "HEARTBEAT",
11    0x09: "INFO_TS",
12    0x0e: "INFO_DST",
13    0x15: "DATA",
14    0x16: "DATA_FRAG",
15    0x13: "HEARTBEAT_FRAG",
16}
17
18def iter_rtps_submessages(udp_payload):
19    if len(udp_payload) < 8:
20        return
21    sport, dport, ulen, cksum = struct.unpack('!HHHH', udp_payload[:8])
22    payload = udp_payload[8:]
23    if not payload.startswith(b'RTPS'):
24        return
25
26    off = 20  # RTPS header
27    while off + 4 <= len(payload):
28        sid = payload[off]
29        flags = payload[off + 1]
30        little = bool(flags & 0x01)
31        endian = '<' if little else '>'
32        sublen = struct.unpack(endian + 'H', payload[off+2:off+4])[0]
33        body = payload[off+4:off+4+sublen]
34        yield sid, flags, body
35        if sublen == 0:
36            break
37        off += 4 + sublen
38
39cnt = collections.Counter()
40
41for src, dst, udp_payload in reassemble_ipv4_udp(PCAP):
42    if len(udp_payload) < 12:
43        continue
44    payload = udp_payload[8:]
45    if not payload.startswith(b'RTPS'):
46        continue
47    for sid, flags, body in iter_rtps_submessages(udp_payload):
48        cnt[SID_NAMES.get(sid, hex(sid))] += 1
49
50# for k, v in cnt.most_common():
51#     print(f"{k:15s} {v}")
```

输出：

text

```
1HEARTBEAT       2539
2INFO_TS         2529
3ACKNACK         2512
4DATA            2213
5INFO_DST        2189
6DATA_FRAG       948
7HEARTBEAT_FRAG  632
```

`DATA_FRAG` 说明了 broken 不只是 IP 分片，RTPS 自己也在分片

也就是说这题是两层 broken：

1. 外层：**IP fragment**
2. 内层：**RTPS DATA_FRAG**

下一步要做的是找出哪一条 writer 最像真正藏东西的那条 RTPS 数据流

统计不同 writer 的 `DATA_FRAG` 数量：

python

```python
1# rtps_frag_stats.py
2import struct
3import sys
4import collections
5from reassemble_ip import reassemble_ipv4_udp
6from rtps_scan import iter_rtps_submessages
7
8PCAP = "davy_jones_message.pcap"
9
10writer_counts = collections.Counter()
11
12for src, dst, udp_payload in reassemble_ipv4_udp(PCAP):
13    if len(udp_payload) < 12:
14        continue
15    payload = udp_payload[8:]
16    if not payload.startswith(b'RTPS'):
17        continue
18
19    for sid, flags, body in iter_rtps_submessages(udp_payload):
20        if sid != 0x16:  # DATA_FRAG
21            continue
22
23        # 这里只是按这个题的包结构取 writerId
24        if len(body) < 12:
25            continue
26        writer_id = body[8:12].hex()
27        writer_counts[writer_id] += 1
28
29for wid, n in writer_counts.most_common():
30    print(wid, n)
```

输出：

text

```
100001403 948
```

这意味着 `writerId = 00001403`，对应 948 个 `DATA_FRAG` 子消息

这个数量非常大，明显不像普通状态消息，把目标锁定在这条 writer 上，重组 `writerId = 00001403` 的 `DATA_FRAG`

接下来按 writer sequence number 去拼应用层分片：

python

```python
1# reassemble_data_frag.py
2import struct
3import sys
4import collections
5from reassemble_ip import reassemble_ipv4_udp
6from rtps_scan import iter_rtps_submessages
7
8PCAP = sys.argv[1]
9TARGET_WRITER = bytes.fromhex("00001403")
10
11samples = collections.defaultdict(list)
12
13for src, dst, udp_payload in reassemble_ipv4_udp(PCAP):
14    if len(udp_payload) < 12:
15        continue
16    payload = udp_payload[8:]
17    if not payload.startswith(b'RTPS'):
18        continue
19
20    for sid, flags, body in iter_rtps_submessages(udp_payload):
21        if sid != 0x16:
22            continue
23        if len(body) < 32:
24            continue
25
26        writer_id = body[8:12]
27        if writer_id != TARGET_WRITER:
28            continue
29
30        writer_sn_hi, writer_sn_lo = struct.unpack('<ii', body[12:20])
31        frag_start, frags_in_submsg, frag_size, sample_size = struct.unpack('<IHHI', body[20:32])
32
33        key = (writer_sn_hi, writer_sn_lo)
34        samples[key].append({
35            "frag_start": frag_start,
36            "frags_in_submsg": frags_in_submsg,
37            "frag_size": frag_size,
38            "sample_size": sample_size,
39            "data": body[32:]
40        })
41
42print(f"[+] logical samples: {len(samples)}")
43
44ok = 0
45for sn, parts in sorted(samples.items()):
46    parts.sort(key=lambda x: x["frag_start"])
47    blob = b"".join(p["data"] for p in parts)
48
49    print(f"SN={sn} submsgs={len(parts)} sample_size={parts[0]['sample_size']} "
50          f"frag_size={parts[0]['frag_size']} starts={[p['frag_start'] for p in parts]} "
51          f"joined={len(blob)}")
52
53    with open(f"sample_{sn[1]:04d}.bin", "wb") as f:
54        f.write(blob[:parts[0]["sample_size"]])
55    ok += 1
56
57print(f"[+] dumped {ok} samples")
```

输出：

text

```
1[+] logical samples: 316
2SN=(0, 1) submsgs=3 sample_size=36628 frag_size=1344 starts=[1, 11, 21] joined=36628
3SN=(0, 2) submsgs=3 sample_size=36628 frag_size=1344 starts=[1, 11, 21] joined=36628
4...
5SN=(0, 315) submsgs=3 sample_size=36628 frag_size=1344 starts=[1, 11, 21] joined=36628
6SN=(0, 316) submsgs=3 sample_size=36628 frag_size=1344 starts=[1, 11, 21] joined=36628
7[+] dumped 316 samples
```

到这里可以得到几个非常关键的结论：

1. `writerId = 00001403` 一共对应 316 份逻辑样本
2. 每份样本由 3 个 `DATA_FRAG` 子消息组成
3. 每份样本大小稳定为 36628 bytes
4. 每个样本都能完整拼出来

先看看重组出来的样本长什么样

现在目录里已经有很多 `sample_XXXX.bin` 了，先看前几个样本的十六进制和字符串，判断是不是某种已知消息格式

![RITSECCTF2026-5](./images/05.webp)

光看十六进制不容易一下子看懂，但如果继续按常见 ROS2/DDS 序列化格式去猜，很快会发现它像某种 CDR 序列化消息体，于是下一步就尝试把它当成 `PointCloud2` 去解析（因为这类机器人/仿真题里，最容易藏视觉信息的载体就是图像、激光点云、PointCloud2,而且题面说 “Something might be hidden here”，很像把字藏在空间数据里）

写了一个解析脚本把 `sample_0001.bin` 当作 `PointCloud2` 解：

python

```python
1# parse_pointcloud2.py
2import struct
3
4buf = open("sample_0001.bin", "rb").read()
5
6off = 4  # CDR encapsulation
7
8sec, nsec = struct.unpack_from('<II', buf, off)
9off += 8
10
11frame_id_len = struct.unpack_from('<I', buf, off)[0]
12off += 4
13frame_id = buf[off:off+frame_id_len].rstrip(b'\x00').decode(errors='ignore')
14off += frame_id_len
15while off % 4:
16    off += 1
17
18height, width = struct.unpack_from('<II', buf, off)
19off += 8
20
21fields_len = struct.unpack_from('<I', buf, off)[0]
22off += 4
23
24fields = []
25for _ in range(fields_len):
26    name_len = struct.unpack_from('<I', buf, off)[0]
27    off += 4
28    name = buf[off:off+name_len].rstrip(b'\x00').decode(errors='ignore')
29    off += name_len
30    while off % 4:
31        off += 1
32
33    field_offset = struct.unpack_from('<I', buf, off)[0]
34    off += 4
35
36    datatype = buf[off]
37    off += 1
38    while off % 4:
39        off += 1
40
41    count = struct.unpack_from('<I', buf, off)[0]
42    off += 4
43    fields.append((name, field_offset, datatype, count))
44
45is_bigendian = buf[off]
46off += 1
47while off % 4:
48    off += 1
49
50point_step, row_step = struct.unpack_from('<II', buf, off)
51off += 8
52
53data_len = struct.unpack_from('<I', buf, off)[0]
54off += 4
55
56print("frame_id   =", frame_id)
57print("height     =", height)
58print("width      =", width)
59print("fields     =", fields)
60print("point_step =", point_step)
61print("row_step   =", row_step)
62print("data_len   =", data_len)
```

输出：

text

```
1frame_id   = wf
2height     = 1
3width      = 2281
4fields     = [('x', 0, 7, 1), ('y', 4, 7, 1), ('z', 8, 7, 1), ('rgb', 12, 7, 1)]
5point_step = 16
6row_step   = 36496
7data_len   = 36496
```

这里就完全坐实了这 316 份样本其实是 PointCloud2 点云帧，所以接下来很自然猜测题目要藏的信息应该就在这些点云里

先把点云画出来看看，把 `PointCloud2` 中的点提出来并且先尝试不同投影面：

python

```python
1# dump_all_points.py
2import struct
3import glob
4import math
5
6def load_pc2(path):
7    buf = open(path, "rb").read()
8    off = 4
9
10    sec, nsec = struct.unpack_from('<II', buf, off)
11    off += 8
12
13    frame_id_len = struct.unpack_from('<I', buf, off)[0]
14    off += 4
15    off += frame_id_len
16    while off % 4:
17        off += 1
18
19    height, width = struct.unpack_from('<II', buf, off)
20    off += 8
21
22    fields_len = struct.unpack_from('<I', buf, off)[0]
23    off += 4
24
25    for _ in range(fields_len):
26        name_len = struct.unpack_from('<I', buf, off)[0]
27        off += 4 + name_len
28        while off % 4:
29            off += 1
30        off += 4  # offset
31        off += 1  # datatype
32        while off % 4:
33            off += 1
34        off += 4  # count
35
36    off += 1
37    while off % 4:
38        off += 1
39
40    point_step, row_step = struct.unpack_from('<II', buf, off)
41    off += 8
42
43    data_len = struct.unpack_from('<I', buf, off)[0]
44    off += 4
45    data = buf[off:off+data_len]
46
47    pts = []
48    for i in range(0, len(data), point_step):
49        x, y, z, rgbf = struct.unpack_from('<ffff', data, i)
50        rgb_u = struct.unpack('<I', struct.pack('<f', rgbf))[0]
51        r = (rgb_u >> 16) & 0xff
52        g = (rgb_u >> 8) & 0xff
53        b = rgb_u & 0xff
54        if math.isfinite(x) and math.isfinite(y) and math.isfinite(z):
55            pts.append((x, y, z, r, g, b))
56    return pts
57
58all_pts = []
59for fn in sorted(glob.glob("sample_*.bin")):
60    all_pts.extend(load_pc2(fn))
61
62print("[+] total points:", len(all_pts))
63
64with open("all_points.xyzrgb", "w") as f:
65    for x, y, z, r, g, b in all_pts:
66        f.write(f"{x} {y} {z} {r} {g} {b}\n")
```

输出：

text

```
1[+] total points: 720796
```

画几个最直观的投影：

python

```python
1# plot_views.py
2import matplotlib.pyplot as plt
3
4pts = []
5with open("all_points.xyzrgb") as f:
6    for line in f:
7        x, y, z, r, g, b = map(float, line.split())
8        pts.append((x, y, z, int(r), int(g), int(b)))
9
10xs = [p[0] for p in pts]
11ys = [p[1] for p in pts]
12zs = [p[2] for p in pts]
13
14plt.figure(figsize=(12, 8))
15plt.scatter(xs, ys, s=0.1)
16plt.savefig("all_pts_xy.png", dpi=300)
17
18plt.figure(figsize=(12, 8))
19plt.scatter(xs, zs, s=0.1)
20plt.savefig("all_pts_xz.png", dpi=300)
```

最后发现 flag 就在 `all_pts_xz.png` 里

![RITSECCTF2026-6](./images/06.webp)

### FLAG

flag

```
🚩RS{D4vy_J0nes_Sp3aks_1n_5il3nce}
```

## Song Inside a Shell

### Challenge

> You have been marooned on a beach, only the waves and the sea around you. Sitting down in the shade of the few trees on the island, you pick up a seashell and put it to your ear. Download the file and figure out what the sea has to tell you.

### Solution

先从音频的双声道中提取差分声道（L-R）

bash

```bash
1sox song-inside-a-shell.wav side_audio.wav remix 1v1,2v-1 gain -n
```

- `remix 1v1,2v-1`：`1v1`：取左声道，权重 `+1`；`2v-1`：取右声道，权重 `-1`；合起来就是 `L - R`
- `gain -n`：自动归一化，避免差分信号太小听不清

观察频谱图发现约 82 - 102 秒可疑：

![RITSECCTF2026-7](./images/07.webp)

截出可疑段

bash

```bash
1sox side_audio.wav suspicious.wav trim 80 25
```

听了几遍发现像是倒放的，把它倒放再听听看

bash

```bash
1sox suspicious.wav suspicious_rev.wav reverse
```

这回能很清晰得听出里面的内容是有意义的，听到 `underscore` 基本就能确定这是 flag 了，但还是听不太清，用 [Whisper Large V3 - a Hugging Face Space by hf-audio](https://huggingface.co/spaces/hf-audio/whisper-large-v3) 识别

![RITSECCTF2026-8](./images/08.webp)

text

```
1 V-O-I-C-E underscore O-F underscore T-H-E underscore S-E-A right curly bracket R-S left curly bracket L-I-S-T-E-N underscore T-O underscore T-H-E underscore
```

组合起来就是 flag 了

### FLAG

flag

```
🚩RS{LISTEN_TO_THE_VOICE_OF_THE_SEA}
```
