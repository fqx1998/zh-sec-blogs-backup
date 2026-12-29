---
title: 2023 USTC Hackergame Writeup
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/2023-hackergame-wp
published_at: '2024-02-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- 技术
- 题解
summary: 非常好玩的一场比赛。（补档）
license: 版权归原作者所有
content_hash: sha256:39b4dd6261b1dd06180a509b2485ec1d2a6fedccb2ddb05e7bd6edfbe34afed3
---

> **原文标题**：2023 USTC Hackergame Writeup
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/2023-hackergame-wp>
> **发布日期**：2024-02-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间：2023-11-04

#### Hackergame 启动

到页面直接点提交，发现是`?similarity=`的格式

所以直接改成100即可

启动！

#### 猫咪小测

第一题在USTC官网找 12

第二题Google一下，会发现一篇知乎的论文摘要 23

第三题...Google一下 CONFIG_TCP_CONG_BBR

第四题...

~~因为网上找了篇~~

![](./images/01.webp)

遂一片一片试 ECOOP

答案是 `12,23,CONFIG_TCP_CONG_BBR,ECOOP`

#### 更深更暗

F12 即可

#### 旅行照片

首先根据信息大学在东京，诺奖得主也是东京大学

故搜索东京大学理学部诺贝尔奖得主

找到年龄最小的 梶田隆章

看维基百科中“东京大学宇宙射线研究所”->ICRR

然后旁边有几个景点，喷泉、彩虹大桥、上野站（坐电车

猜测是东京大学

东京大学周围的湖/水池有几个

![](./images/02.webp)

可以找到喷泉（谷歌街景）->上野公园，对比一下差不多（2014年的街景

![](./images/03.webp)

拉面馆直接去找Isshin Lamenn

正好也在那一块区域

![](./images/04.webp)

![](./images/05.webp)

上述信息直接得出

学校为东京大学（咱梦校（不是

喷泉所在位置是上野公園 大噴水

Google 搜索6-8月内容发现有一个"全国梅酒まつりin東京2023"

![](./images/06.webp)

去社交媒体搜素也差不多

![](./images/07.webp)

所以参观时间在8.10-13号 第一问试一试就拿到了

官网上可以找到志愿者的页面中的问卷编号S495584522

对面是东京国立博物馆，查询价格（这里需要看底下一句话）常设展免费 答案0

3-4的flag拿到了

时效性问题去搜索twitter-熊猫——

![](./images/08.webp)

由于最后那张马里奥的图片丢到Google里搜索只有涩谷的任天堂总店有

所以我们下车的站点是涩谷站。搜索涩谷 3D 动物可以看到一些新闻报道是秋田犬。

第五题由于拉面店学长的脖子上挂了个STATPHYS28

于是搜索，找到[https://statphys28.org/发现集合地点是安田讲堂](https://statphys28.org/%E5%8F%91%E7%8E%B0%E9%9B%86%E5%90%88%E5%9C%B0%E7%82%B9%E6%98%AF%E5%AE%89%E7%94%B0%E8%AE%B2%E5%A0%82)

答案：`2023-08-10,ICRR,S495584522,0,安田讲堂,熊猫-秋田犬`

#### 赛博井字棋

两种办法：1.后端暴力填格子

2.前端改动setMove抢机器人的格子

两边都是最优解所以直接下只能平局/输

#### 奶奶的睡前flag故事

推测是lsb隐写但是扔到stegsolve并没有找到

然后用pngcheck查看之后发现在`IEND`块之后还有内容。查看发现后面也是IDAT块，但是前面的IDAT是zlib包后面不是，重组之后也不是

后面查到[https://zh.wikipedia.org/wiki/ACropalypse，发现是pixel截图的漏洞。](https://zh.wikipedia.org/wiki/ACropalypse%EF%BC%8C%E5%8F%91%E7%8E%B0%E6%98%AFpixel%E6%88%AA%E5%9B%BE%E7%9A%84%E6%BC%8F%E6%B4%9E%E3%80%82)

故可以直接使用某工具<https://acropalypse.app/>

#### 组委会模拟器

F12然后一行搞定 `setInterval(()=>{document.querySelectorAll(".fakeqq-message__bubble").forEach(u=>{if(/hack\\[.*?\\]/.test(u.innerText))u.click()})},500)`

#### 虫

搜索ISS发送图片知道是SSTV信号

网上随便找个Decoder就好了

图片如下

![](./images/09.webp)

#### JSON ⊂ YAML?

网上查 json yaml可以找到一篇[stackoverflow](https://stackoverflow.com/questions/21584985/what-valid-json-files-are-not-valid-yaml-1-1-files)

遂构造两个`{"1":12345e999}` `{"1":1,"1":2}`

#### Git？Git！

直接在Git文件夹里找文件就行

每个`.git/object`中的文件，直接`find ./.git/objects -type f | sed 's,^./.git/objects/,,' | tr -d '/' | grep -v idx | grep -v pack | xargs -I {} git cat-file -p {} | grep flag` 即可（写得有点丑凑合看吧

![](./images/10.webp)

#### HTTP集邮册

收集了12个

#### 空状态

关于状态码的定义：在**http/https**请求中需要有状态码....

那如果不是http请求呢...?

```
GET /\\r\\n

```

也可以去翻nginx的源代码[http://ngx.su/src/http/ngx\_http\_header\_filter\_module.c#ngx\_http\_status\_lines](http://ngx.su/src/http/ngx%5C_http%5C_header%5C_filter%5C_module.c#ngx%5C_http%5C_status%5C_lines)

12种状态如下

#### 404

```
GET /404 HTTP/1.1\\r\\n
Host: example.com\\r\\n
\\r\\n

```

#### 200

```
GET / HTTP/1.1\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 206

```
GET / HTTP/1.1\\r\\n
Range: bytes=0-0\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 100

```
GET / HTTP/1.1\\r\\n
Expect: 100-continue\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 416

```
GET / HTTP/1.1\\r\\n
Range:bytes=0--1\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 505

```
GET / HTTP/3\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 405

```
POST / HTTP/1.1\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 412

```
GET / HTTP/1.1\\r\\n
If-Match: 123\\r\\n
Host: example.com\\r\\n\\r\\n

```

#### 414

```
$("textarea").value=`GET /${"a".repeat(100000)} HTTP/1.1\\r\\n
Host: example.com\\r\\n
\\r\\n`

```

#### 304

```
GET / HTTP/1.1\\r\\n
Host: example.com\\r\\n
If-None-Match: "64dbafc8-267"\\r\\n
\\r\\n

```

#### 413

```
GET / HTTP/1.1\\r\\n
Host: example.com\\r\\n
Content-Length: 100000000\\r\\n
\\r\\n

```

#### Docker for Everyone

喜闻乐见的权限问题（docker中可以直接得到root权限）

`docker run -it -e PUID=0 -e PGID=0 -e MASK=22 -v /flag:/flag --rm alpine`

![](./images/11.webp)

#### 高频率星球

`asciinema`是有查看功能的

故`asciinema cat ./file.rec > 1.txt`

然后删掉某些字符即可

![](./images/12.webp)

#### 小型大语言星球

第一问简单, the smart boy asks,are you clever

第二问查了一些资料找到了提示词攻击🤔（明天尝试一下（失败了！

#### 流式星球

照着给的代码反过来写一个就好了

麻烦的点是图像的拉伸问题

一个分辨率一个分辨率试就好了

最后视频分辨率设成（427,253）的时候刚刚好

最后好评BanG Dream

![](./images/13.webp)

#### 低带宽星球

第一问直接找个压缩即可

比如TinyPng

#### 为什么要打开 /flag 😡

呵呵舔狗（为什么骂我呜呜

#### LD_PRELOAD

gcc会将文件编译成动态库

然后交由ld执行，然后设置的LD_PRELOAD就会加载

如果我静态编译呢

```c
#include<stdio.h>
#include<stdlib.h>
int main(){
    freopen("/flag","r",stdin);
    char flag[1100];
    fgets(flag,1100,stdin);
    printf("%s",flag);
}

```

编译命令`gcc 1.cpp -o 1 -static`

#### seccomp

看沙箱的文档[https://crates.io/crates/greenhook发现~~最后贴心的列出了几种attack方式~~](https://crates.io/crates/greenhook%E5%8F%91%E7%8E%B0~~%E6%9C%80%E5%90%8E%E8%B4%B4%E5%BF%83%E7%9A%84%E5%88%97%E5%87%BA%E4%BA%86%E5%87%A0%E7%A7%8Dattack%E6%96%B9%E5%BC%8F~~)

![](./images/14.webp)

tictou攻击中有一些问题，他syscall的函数限制了很多，然后不太好直接使用。

最后想法是用open函数，然后不停修改目标的参数最后得到某次成功。

#### 异星崛起

大概意思是让四个模块都输出

第一组：点开微型处理器即可10100101

![](./images/15.webp)

第二组：同样是逻辑处理器，number是一个8位二进制数，然后并且第1和第6个开关必须开，也就是对应二进制位必须1。枚举得到 。于是开关为 11000100。

第三组：目标是启动反应堆，需要冷却水然后启动反应堆故开关为10001100（先后面两个再前面一个

第四组：电路图，倒推即可01110111
