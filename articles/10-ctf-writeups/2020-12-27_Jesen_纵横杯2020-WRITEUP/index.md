---
title: 纵横杯2020-WRITEUP
author: Jesen
blog_name: Jesen's Blog
blog_url: https://jesen.ddwhm.com/
source_url: https://jesen.ddwhm.com/2020/12/27/zongheng-wp.html
published_at: '2020-12-27'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- Jesen
- Jesen's Blog
- ctf
- writeups
- web
- 渗透
- 渗透测试
- writeup
- 纵横杯
summary: '纵横杯WRITEUP纵横杯的wp版权不仅仅属于本人，转载请注明来源。 马赛克操作内容：根据题目mosaic以及得到的马赛克图片 利用工具Depix github地址：https://github.com/beurtschipper/Depix
  EXP: 1python depix.py -p mosaic.png -s...'
license: 版权归原作者所有
content_hash: sha256:67405cd89c2e3c4b328482ce4e1a6d51fc0bc117b1261f40903d8fec6093dea3
---

> **原文标题**：纵横杯2020-WRITEUP
> **作者 / 博客**：Jesen（[Jesen's Blog](https://jesen.ddwhm.com/)）
> **原文链接**：<https://jesen.ddwhm.com/2020/12/27/zongheng-wp.html>
> **发布日期**：2020-12-27 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# **纵横杯WRITEUP**

纵横杯的wp版权不仅仅属于本人，转载请注明来源。

# 马赛克

## 操作内容：

根据题目mosaic以及得到的马赛克图片

利用工具Depix

github地址：<https://github.com/beurtschipper/Depix>

EXP:

```python
python depix.py -p mosaic.png -s images/searchimages/debruinseq_notepad_Windows10_closeAndSpaced.png -o flag.png
```

![图片](./images/01.webp)

成功得到flag.png

打开是：

![图片](https://uploader.shimo.im/f/eV9jy9AvIp7oqYme.png!thumbnail?fileGuid=MKnRiUUP7yE3zW1Y)

根据题目信息，包裹字符串

**flag值：**

```
flag{0123468abd68abd0123}
```

# **Web-ezcms**

## **操作内容：**

扫描得到源代码[www.zip](http://www.zip)

下载后与官方版本对比，发现此处不同，猜测是ssrf：

![图片](./images/02.webp)

根据注释得知是采集功能。

同时根据config.php的数据库密码是admin868,那么试了一下后台也是这个密码。

于此同时在github上也发现了对应的ssrf的issue：

<https://github.com/yzmcms/yzmcms/issues/53>

进入后台直奔采集功能，看了一下yzmcms的文档，把<http://127.0.0.1/>当作采集目标。

然后修改系统设置的统计代码为[jeseniscool](httpxxx://../../../../../../flag)

那么按如下配置即可采集到我们自定义的链接：

![图片](./images/03.webp)

根据issue，可以看到，当scheme为未知协议时候会变成null，代表file协议。

试了读取etc/passwd成功了，

那么顺理成章读到flag文件

**flag值：**

```
flag{3578aa8d-3fab-4042-988c-e94c8bcd127b}
```

# **Web-hello_php**

## **操作内容：**

扫描得到源代码[www.zip](http://www.zip)

下载后进行审计，发现是后台上传（密码admin/admin888）phar

然后前台img利用phar://xxxxxxxxxxxx/ + 爆破文件名（十位时间戳很好爆破）+ file_exsits()进行触发。

<http://eci-2ze3qpk9e6qoiveebamt.cloudeci1.ichunqiu.com/?img=phar:///var/www/html/static/920827b634efb6f03d85bf5dc072cb4d.jpg>

就这样，先写了个shell，

写完shell之后，直接post:

```
jesen=echo(file_get_contents("/flag"));
```

**flag值：**

```
flag{376eb548-2f8a-4e5d-952f-6d130a300072}
```

# **Web-**大家一起来审代码

## **操作内容：**

源代码[www.zip](http://www.zip)

下载后进行搜索，搜索到已有代码审计的文章：<https://www.freebuf.com/vuls/241106.html>

后台是弱密码（密码admin/admin）

发现admin_weixin.php符合freebuf文章里面的后台RCE2，因此按照他给的构造，

我这里自定义了参数是dpic。

我让（记得url编码，否则会出现问题）

```
dpic=");?><?php $_=`/b?n/c?? /fl?g`; ?><?=$_?>
```

![图片](./images/04.webp)

就这样，直接就得到了flag

![图片](./images/05.webp)

**flag值：**

```
flag{5e20e6fb-cf3c-44f9-b605-c65d90cc77a9}
```
