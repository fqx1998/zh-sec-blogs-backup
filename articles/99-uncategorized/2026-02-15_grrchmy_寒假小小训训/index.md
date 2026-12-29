---
title: 寒假小小训训
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/02/15/han-jia-xiao-xiao-xun-xun
published_at: '2026-02-15'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 寒假小小训训 前言 寒假真的太无聊了，来雪雪技术，于是就有了这么一篇文章，贵州真…
license: 版权归原作者所有
content_hash: sha256:061918a4aacd5eb006d7845cabdaef06bf9bac778ac40f1847c72ce5cf4e48cb
---

> **原文标题**：寒假小小训训
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/02/15/han-jia-xiao-xiao-xun-xun>
> **发布日期**：2026-02-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年2月15日2026年2月15日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# 寒假小小训训

# 前言

寒假真的太无聊了，来雪雪技术，于是就有了这么一篇文章，贵州真的太冷了。。。

感谢HelloCTF提供的便利，对我的帮助真的很大。探花师傅做的网站真的很棒。

## 工厂流量分析

```bash
任务 1：谁把阀门打开了？
2.00 分
找到 Modbus 打开阀门指令的相关信息。

提交格式：flag{0xtransaction_id_0xfunction_code_0xcoil_address}

任务 2：被读取的 NodeId
2.00 分
找到通过 OPC UA 协议读取的 NodeId。

提交格式：flag{ns=X;s=Path/To/Node}
请输入 Flag...
验证
任务 3：控制站域名解析结果
2.00 分
找出控制站域名 ctrlws.factory.local 的解析 IP。

提交格式：flag{IP地址}
请输入 Flag...
验证
任务 4：连接建立时间
2.00 分
确定SCADA（源：192.168.1.5）到控制站（目的：192.168.1.10）上首个成功发起的时间点(UTC)。

提交格式：flag{YYYY-MM-DDTHH:MM:SSZ}
请输入 Flag...
验证
任务 5：HTTP 请求痕迹
2.00 分
提取 SCADA 对控制站发起的 HTTP 请求的 Host 与 URI。

提交格式：flag{Host_URI}
请输入 Flag...
验证
任务 6：ICMP Echo Request 序列号
2.00 分
攻击者（192.168.1.100）对控制站发起了 ICMP Echo Request（ping）。找出该 ICMP 请求的序列号（Sequence Number）。

提交格式：flag{0x序列号}
请输入 Flag...
验证
任务 7：SNMP Get 请求的 OID
2.00 分
SCADA 对控制站发起了 SNMP Get 请求。找出该请求查询的 OID（Object Identifier）。

提交格式：flag{OID}
```

附件：blob:https://unictf.play.ctfplus.cn/de9745e6-c79e-4cb9-a026-67c2a99ff3ad

### 任务一

打开发现 Modbus端口:

![image-20260126162006641](./images/02.webp)

这边去查了一下资料（[Mobdbus function code 5 – write single coil](https://www.ozeki.hu/p_5880-mobdbus-function-code-5-write-single-coil.html)）：

Response1

The normal response is an echo of the request, returned after the coil state has been written.

| Function code | 1 Byte | **0x05** |
| --- | --- | --- |
| Output Address | 2 Bytes | 0x0000 to 0xFFFF |
| Output Value | 2 Bytes | 0x0000 or 0xFF00 |

Response2

The normal response is an echo of the query, returned after the coil has been written.

**0B 05 00BF 0000 FC84**

- **0B:** The Slave Address (0B hex = address 11)
- **05:** The Function Code 5 (Write Single Coil)
- **00BF:** The Data Address of the coil (coil# 192 – 1 offset = 191 = BF hex).
- **0000:** The status written (FF00 = ON, 0000 = OFF)
- **FC84:** The CRC (Cyclic Redundancy Check) for error checking

得知ff00对应ON，即命令为开启，于是找到该条流量：

![image-20260126162634003](./images/03.webp)

.000 0101 = Function Code: Write Single Coil (5)

Data: ff00

**Modbus 功能码**：`0x05`（Write Single Coil）

**Coil Address（阀门线圈地址）**：`0x0015`

**写入值**：`0xFF00`（ON / 打开）

**Transaction ID**：`0x3c4d`（十进制 15437）

**flag{0x3c4d_0x05_0x0015}**

### 任务二

第一次见到这个协议，查了一次下资料：[OPC UA 协议：特性、工作原理及其与 MQTT 的结合 | EMQ](https://www.emqx.com/zh/blog/opc-ua-protocol)

[OPC UA 服务器端点](https://www.emqx.com/zh/blog/opc-ua-protocol#opc-ua-%E6%9C%8D%E5%8A%A1%E5%99%A8%E7%AB%AF%E7%82%B9)

| **Protocol** | **Url** |
| --- | --- |
| OPC UA TCP | `opc.tcp://localhost:4840/UADiscovery` |
| OPC UA Websockets | `opc.wss://localhost:443/UADiscovery` |
| OPC UA HTTPS | `https://localhost:443/UADiscovery` |

这边知道该协议的传输协议有：TCP,HTTPS

这边http协议应该是保持连接的心跳，主要是tcp,这边直接说最简单的做法，直接搜pocua协议占用什么端口即可：

![image-20260126165205688](./images/04.webp)

知道是4840，直接过滤：tcp.port ==4840

![image-20260126165320635](./images/05.webp)

第一条就是了，数据藏在下方的data里，需要转化为ASCII对应的字符为（直接双击第一条流量即可）：

![image-20260126165409512](./images/06.webp)

flag{ns=2;s=Valve/Status}

### 任务三

找出控制站域名 ctrlws.factory.local 的解析 IP

找解析的话一般是DNS协议，直接过滤DNS协议即可：

![image-20260126165814632](./images/07.webp)

图中已经找到，即图中标记为灰色的那一条就是ip，192.168.1.10

### 任务四

确定SCADA（源：192.168.1.5）到控制站（目的：192.168.1.10）上首个成功发起的时间点(UTC)。

这张图直接就有了，只要过滤ip地址即可，当然连接时是第一次TCP连接，要看到三次握手

![image-20260126170901617](./images/08.webp)

flag{2025-03-15T09:30:01Z}

### 任务五

提取 SCADA 对控制站发起的 HTTP 请求的 Host 与 URI。

控制站的ip时192.168.1.10,顺着这个去找应该没问题，下面贴出的图已经出现了答案

![image-20260126171545549](./images/09.webp)

- **Host**：`ctrlws.factory.local`
- **URI**：`/api/status`

按提交格式 `flag{Host_URI}`，一般就是用下划线把两者拼起来：

**flag{ctrlws.factory.local_/api/status}**

### 任务六

攻击者（192.168.1.100）对控制站发起了 ICMP Echo Request（ping）。找出该 ICMP 请求的序列号（Sequence Number）

找ip,过滤:`ip.addr == 192.168.1.100`,下面的图已经找到：

![image-20260126172011640](./images/10.webp)

Sequence Number (BE): 291 (0x0123)

### 任务七

SCADA 对控制站发起了 SNMP Get 请求。找出该请求查询的 OID（Object Identifier）

重点看get请求，过滤ip:`ip.addr ==192.168.1.10`

这边查找了一下资料（[简单网络管理协议（SNMP），从零基础到精通，收藏这篇就够了！_snmp协议-CSDN博客](https://blog.csdn.net/Libra1313/article/details/146345456)）

SNMP 协议的设计理念就是“简单粗暴好用”，它采用 UDP 作为传输协议

所以接下来找UDP,这边又找了SNMP协议的UDP的端口：

![image-20260126172645268](./images/11.webp)

过滤`udp.port==161 && ip.src==192.168.1.5 && ip.dst==192.168.1.10`

已经知道端口就是161，源地址也知道，目的地址也知道，直接精确过滤：

![image-20260126175342836](./images/12.webp)

![image-20260126175354805](./images/13.webp)

来自UniCTF2026

# CTFshow

来自[ctf.show](https://ctf.show/challenges)的萌新栏目,想着学点Web是没问题的。

## web1

```php
<html>
<head>
    <title>ctf.show萌新计划web1</title>
    <meta charset="utf-8">
</head>
<body>
<?php
# 包含数据库连接文件
include("config.php");
# 判断get提交的参数id是否存在
if(isset($_GET['id'])){
    $id = $_GET['id'];
    # 判断id的值是否大于999
    if(intval($id) > 999){
        # id 大于 999 直接退出并返回错误
        die("id error");
    }else{
        # id 小于 999 拼接sql语句
        $sql = "select * from article where id = $id order by id limit 1 ";
        echo "执行的sql为：$sql<br>";
        # 执行sql 语句
        $result = $conn->query($sql);
        # 判断有没有查询结果
        if ($result->num_rows > 0) {
            # 如果有结果，获取结果对象的值$row
            while($row = $result->fetch_assoc()) {
                echo "id: " . $row["id"]. " - title: " . $row["title"]. " <br><hr>" . $row["content"]. "<br>";
            }
        }
        # 关闭数据库连接
        $conn->close();
    }

}else{
    highlight_file(__FILE__);
}

?>
</body>
<!-- flag in id = 1000 -->
</html>
```

这道题考了intval()函数的绕过和没有对id的值进行过滤，导致SQL拼接语句能被利用。参考了这篇资料：[PHP intval()函数详解，intval()函数漏洞原理及绕过思路_intval函数-CSDN博客](https://blog.csdn.net/wangyuxiang946/article/details/131156104)

在文章当中提到：

`intval()` 转换字符串类型时，会判断字符串是否以数字开头

- 如果以数字开头，就返回1个或多个连续的数字
- 如果以字母开头，就返回0

单双引号对转换结果没有影响，并且 0 或 0x 开头也只会当做普通字符串处理

所以按照资料显示这道题只需要`?id=1 or id=1000`，这句话会被`intval(id=1 or id=1000)`理论值应该是1

最后得到的回显也证明:

```bash
执行的sql为：select * from article where id = 2 or id=1000 order by id limit 1
id: 1000 - title: CTFshowflag
ctfshow{c441a467-6a3e-468d-8f78-3b2ff5683a32}
```

## web2

```php+html
<html>
<head>
    <title>ctf.show萌新计划web1</title>
    <meta charset="utf-8">
</head>
<body>
<?php
# 包含数据库连接文件
include("config.php");
# 判断get提交的参数id是否存在
if(isset($_GET['id'])){
        $id = $_GET['id'];
    if(preg_match("/or|\+/i",$id)){
            die("id error");
    }
    # 判断id的值是否大于999
    if(intval($id) > 999){
        # id 大于 999 直接退出并返回错误
        die("id error");
    }else{
        # id 小于 999 拼接sql语句
        $sql = "select * from article where id = $id order by id limit 1 ";
        echo "执行的sql为：$sql<br>";
        # 执行sql 语句
        $result = $conn->query($sql);
        # 判断有没有查询结果
        if ($result->num_rows > 0) {
            # 如果有结果，获取结果对象的值$row
            while($row = $result->fetch_assoc()) {
                echo "id: " . $row["id"]. " - title: " . $row["title"]. " <br><hr>" . $row["content"]. "<br>";
            }
        }
        # 关闭数据库连接
        $conn->close();
    }

}else{
    highlight_file(__FILE__);
}

?>
</body>
<!-- flag in id = 1000 -->
</html>
```

这个语句`preg_match("/or|\+/i",$id)`对输入的内容进行了过滤，所以我们的输入不能包含这些字符，

id =1 and select * from article where id =1000

/or|+/i

最终解法就是把1000组合字符，可以是‘1000’，“1000”，`10*100`，id=25*40等。

$sql = “select * from article where id = $id order by id limit 1 “;

当id参数与sql语句组合时，查询语句会被自动解析。

## web3

```bash
<html>
<head>
    <title>ctf.show萌新计划web1</title>
    <meta charset="utf-8">
</head>
<body>
<?php
# 包含数据库连接文件
include("config.php");
# 判断get提交的参数id是否存在
if(isset($_GET['id'])){
        $id = $_GET['id'];
    if(preg_match("/or|\-|\\|\*|\<|\>|\!|x|hex|\+/i",$id)){
            die("id error");
    }
    # 判断id的值是否大于999
    if(intval($id) > 999){
        # id 大于 999 直接退出并返回错误
        die("id error");
    }else{
        # id 小于 999 拼接sql语句
        $sql = "select * from article where id = $id order by id limit 1 ";
        echo "执行的sql为：$sql<br>";
        # 执行sql 语句
        $result = $conn->query($sql);
        # 判断有没有查询结果
        if ($result->num_rows > 0) {
            # 如果有结果，获取结果对象的值$row
            while($row = $result->fetch_assoc()) {
                echo "id: " . $row["id"]. " - title: " . $row["title"]. " <br><hr>" . $row["content"]. "<br>";
            }
        }
        # 关闭数据库连接
        $conn->close();
    }

}else{
    highlight_file(__FILE__);
}

?>
</body>
<!-- flag in id = 1000 -->
</html>
```

`/or|\-|\\|\*|\<|\>|\!|x|hex|\+/i`对过滤的内容加强，所以乘号方法不能用了，

id=”1000″和id=’1000’还可用

## web4

```bash
<html>
<head>
    <title>ctf.show萌新计划web1</title>
    <meta charset="utf-8">
</head>
<body>
<?php
# 包含数据库连接文件
include("config.php");
# 判断get提交的参数id是否存在
if(isset($_GET['id'])){
        $id = $_GET['id'];
    if(preg_match("/or|\-|\\\|\/|\\*|\<|\>|\!|x|hex|\(|\)|\+|select/i",$id)){
            die("id error");
    }
    # 判断id的值是否大于999
    if(intval($id) > 999){
        # id 大于 999 直接退出并返回错误
        die("id error");
    }else{
        # id 小于 999 拼接sql语句
        $sql = "select * from article where id = $id order by id limit 1 ";
        echo "执行的sql为：$sql<br>";
        # 执行sql 语句
        $result = $conn->query($sql);
        # 判断有没有查询结果
        if ($result->num_rows > 0) {
            # 如果有结果，获取结果对象的值$row
            while($row = $result->fetch_assoc()) {
                echo "id: " . $row["id"]. " - title: " . $row["title"]. " <br><hr>" . $row["content"]. "<br>";
            }
        }
        # 关闭数据库连接
        $conn->close();
    }

}else{
    highlight_file(__FILE__);
}

?>
</body>
<!-- flag in id = 1000 -->
</html>
```

过滤语句`/or|\-|\\\|\/|\\*|\<|\>|\!|x|hex|\(|\)|\+|select/i`增加了关键词select,

但是解法还是和web2 web3一样，似乎这道题我没有按照预期解决。

## web5

```bash
<html>
<head>
    <title>ctf.show萌新计划web1</title>
    <meta charset="utf-8">
</head>
<body>
<?php
# 包含数据库连接文件
include("config.php");
# 判断get提交的参数id是否存在
if(isset($_GET['id'])){
        $id = $_GET['id'];
    if(preg_match("/\'|\"|or|\||\-|\\\|\/|\\*|\<|\>|\!|x|hex|\(|\)|\+|select/i",$id)){
            die("id error");
    }
    # 判断id的值是否大于999
    if(intval($id) > 999){
        # id 大于 999 直接退出并返回错误
        die("id error");
    }else{
        # id 小于 999 拼接sql语句
        $sql = "select * from article where id = $id order by id limit 1 ";
        echo "执行的sql为：$sql<br>";
        # 执行sql 语句
        $result = $conn->query($sql);
        # 判断有没有查询结果
        if ($result->num_rows > 0) {
            # 如果有结果，获取结果对象的值$row
            while($row = $result->fetch_assoc()) {
                echo "id: " . $row["id"]. " - title: " . $row["title"]. " <br><hr>" . $row["content"]. "<br>";
            }
        }
        # 关闭数据库连接
        $conn->close();
    }

}else{
    highlight_file(__FILE__);
}

?>
</body>
<!-- flag in id = 1000 -->
</html>
```

`/\'|\"|or|\||\-|\\\|\/|\\*|\<|\>|\!|x|hex|\(|\)|\+|select/i`，`''`和`""`都不能用了。

表格

| 字符/字符串 | 说明 |
| --- | --- |
| `'` | 单引号 —— 常用于 SQL 注入中闭合字符串 |
| `"` | 双引号 —— 同上 |
| `or` | SQL 逻辑操作符，常用于绕过登录验证等注入攻击（如 `' OR '1'='1`） |
| `|` | 管道符（` |
| `\-` | 连字符（`-`）—— 可能用于注释（如 `--`）或负数构造 |
| `\\` | 反斜杠（`\`）—— 转义字符，可能用于绕过过滤 |
| `\/` | 正斜杠（`/`）—— 可能用于注释（如 `/* */`）或路径遍历 |
| `\*` | 星号（`*`）—— 常与 `/` 配合用于 SQL 注释（`/* ... */`） |
| `\<` 和 `\>` | 尖括号（`<`, `>`）—— 常用于 XSS 攻击（如 ` |

[寒假小小训训](https://grrchmy.cn/2026/02/15/han-jia-xiao-xiao-xun-xun/)
<https://grrchmy.cn/2026/02/15/han-jia-xiao-xiao-xun-xun/>

作者
:   清屿

发布于
:   2026年2月15日

更新于
:   2026年2月15日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#寒假训练](https://grrchmy.cn/tag/%e5%af%92%e5%81%87%e8%ae%ad%e7%bb%83/)
