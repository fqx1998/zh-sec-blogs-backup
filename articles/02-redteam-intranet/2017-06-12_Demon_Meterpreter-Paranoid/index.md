---
title: Meterpreter-Paranoid
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/Meterpreter-Paranoid.html
published_at: '2017-06-12'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Metasploit
summary: 前段日子看到r00t-3xp10it 大牛出了个新教程，自己也打算尝试下 ， <https://github.com/r00t-3xp10it/MeterpreterParanoidMode-SSL> meterpreterparanoidmode.sh允许用户安全上演/无级连接Meterpreter经检查合格证书的处...
license: 版权归原作者所有
content_hash: sha256:03db061ddbf705b384235e6140dd3c704d95ba5399036ef14773f808d29e87c0
---

> **原文标题**：Meterpreter-Paranoid
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/Meterpreter-Paranoid.html>
> **发布日期**：2017-06-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/Untitled.png)

前段日子看到r00t-3xp10it 大牛出了个新教程，自己也打算尝试下 ，
<https://github.com/r00t-3xp10it/Meterpreter_Paranoid_Mode-SSL>
&nbsp;

## github的介绍：

meterpreter_paranoid_mode.sh允许用户安全上演/无级连接Meterpreter经检查合格证书的处理程序正在连接到。

我们开始通过PEM格式的证书生成，一旦证书有我们可以创建一个HTTP或HTTPS或EXE有效载荷，并给予
它是用来验证连接的PEM格式证书的路径。

要验证连接，我们需要告诉有效负载什么证书处理程序将通过设置handlersslcert选项然后使该证书的检查
设置stagerverifysslcert真实。

一旦创建了有效负载，我们就需要创建一个处理程序来接收连接，并再次使用PEM证书，以便处理程序可以使用为验证SHA1哈希。就像是有效载荷一样，我们设置参数。

handlersslcert路径的PEM文件和stagerverifysslcert真实。

## 实验&验证

0x00
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497279581594.jpg)

&nbsp;
首先下载，然后进入目录给予权限。

```
git clone https://github.com/r00t-3xp10it/Meterpreter_Paranoid_Mode-SSL.git
```

&nbsp;
0x01
运行Meterpreter_Paranoid_Mode.sh
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497279712213.jpg)

&nbsp;
0x02
回车后我们可以看到，比如选择impersonate domain (模拟域),点击确定后，让我们随便输入一个 网站地
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280010639.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280150458.jpg)

&nbsp;
我这边就习惯性的输入了一个百度网址。然后确定。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280204379.jpg)

&nbsp;
同时这边在output 会生成一个[www.baidu.com.pem](http://www.baidu.com.pem/) RSA私钥文件
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280288089.jpg)

&nbsp;
0x03
&nbsp;
选择我们要输出的payload 的格式 bat/exe,我这边选择的是bat，点击确定，exe没来得及测试。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280322292.jpg)

&nbsp;
以及这边让我们输入攻击者的ip和端口，以及我们的msf的PAYLOAD 反向shell连接方式。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280533182.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280579273.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280600370.jpg)

&nbsp;
开始构建payload，并且开启msf
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280693129.jpg)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280752359.jpg)

&nbsp;
0x04
最后将bat发给受害者运行即可，返回meterpreter.
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1497280877395.jpg)

&nbsp;
END……………….
THANKS……..
