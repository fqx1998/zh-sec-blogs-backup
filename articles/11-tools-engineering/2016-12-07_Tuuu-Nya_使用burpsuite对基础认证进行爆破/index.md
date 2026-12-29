---
title: 使用burpsuite对基础认证进行爆破
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/hacker/183.html
published_at: '2016-12-07'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- hexo
- hexo-theme
- hexo-blog
- burpsuite
- 基础认证
- base64
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:781c6656e40f920255cb881b0a0fa7e9edacd6a9defd938cf86b7063eb9433a2
---

> **原文标题**：使用burpsuite对基础认证进行爆破
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/hacker/183.html>
> **发布日期**：2016-12-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

很多小伙伴不知道怎么使用burpsuite对基础认证进行报错,这次工作中遇到了,刚好写篇文章记录一下,更是为了分享给不知道的小伙伴。

## 基础认证

有的人可能不知道基础认证是啥，但我相信你一定在实战中遇到过，比如tomcat的manager平台的登录验证：

![4023401861](./images/01.webp)

基础认证的数据包跟往常的POST和GET的包认证方式不一样,他的请求包是像下面这样的格式：

```
GET /manager/html HTTP/1.1
Host: www.xxx.com
Connection: keep-alive
Cache-Control: max-age=0
Authorization: Basic YWRtaW46MTIzNDU2
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/55.0.2883.75 Safari/537.36
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8
Accept-Encoding: gzip, deflate, sdch, br
Accept-Language: zh-CN,zh;q=0.8,en;q=0.6,zh-TW;q=0.4,ko;q=0.2
Cookie: JSESSIONID=xxxxxxxxx;
```

其中`Authorization`这一行才是认证的重点：

```
Authorization: Basic YWRtaW46MTIzNDU2
```

我们可以看到他的数据包是经过加密以后才发送出去的，并且前面有加上`Basic`字样。

并且加密方式是base64：

![1615691261](./images/02.webp)

解密以后的格式是：

```
账号:密码
```

这样的认证方式可是难倒了很多人，也有一些人问过我，今天刚好写篇博文科普一下。

## 用burpsuite爆破

burpsuite简单的爆破如果都不会的话，还是建议看一看官方文档，再来看我这个吧。

首先我们把认证的请求包发送到`intruder`中，然后设置好要爆破的地方，这里直接把`整个base64`选中，然后点`add $`

![3373222932](./images/03.webp)

设置payload这里跟平常爆破POST包和get包的有一丁点不一样，`payload type`选择`Custom iterator`：

![1328176673](./images/04.webp)

`Custom iterator`翻译成中文就是`自定义迭代器`，官方文档上有详细的描述，我这里摘抄过来给大家：

> **Custom Iterator**
>
> This payload type lets you configure multiple lists of items, and
> generate payloads using all permutations of items in the lists. It
> provides a powerful way to generate custom permutations of characters
> or other items according to a given template. For example, a payroll
> application may identify individuals using a personnel number of the
> form AB/12; you may need to iterate through all possible personnel
> numbers to obtain the details of all individuals.
>
> The custom iterator defines up to 8 different “positions” which are
> used to generate permutations. Each position is configured with a list
> of items, and an optional “separator” string, which is inserted
> between that position and the next. In the example already mentioned,
> positions 1 and 2 would be configured with the items A - Z, positions
> 3 and 4 with the items 0 - 9, and position 2 would be set with the
> separator character /. When the attack is executed, the custom
> iterator iterates through each item in each position, to cover all
> possible permutations. Hence, in this example, the total number of
> payloads is equal to 26 *26* 10 * 10.
>
> The list items can be edited in the same way as described for the
> simple list payload type. The “Clear all” button removes all
> configuration from all positions of the custom iterator.
>
> The “Choose a preset scheme” drop-down menu can be used to select a
> preconfigured setup for the custom iterator. These can be used for
> various standard attacks or modified for customized attacks. Available
> schemes are “directory / file . extension”, which can be used to
> generate URLs, and “password + digit” which can be used to generate an
> extended wordlist for password guessing attacks.

官方文档大意是说我们可以灵活的组合payload，官方举得例子是我们可以组合类似于`AB/12`这样的`payload`，

当然这也就刚好适用于我们要爆破的基础认证，把`AB/12`中间的`/`换成`:`，再`base64加密`一下，不就是基础认证了吗？

基础认证的格式如下：

```
username:password
```

一共分为三个部分：

1. 用户名
2. :(冒号)
3. 密码

我们一个一个来设置，我们先设置自定义迭代器的第一组payload，设置为账号：

![2072609307](./images/05.webp)

我这里使用`load`功能从文件中载入了一些账号，也可以自己手动添加，这样第一组payload就设置好了。

第二组payload只有一个值，就是冒号，所以我们如下设置：

![924677974](./images/06.webp)

第二组就设置OK了。

第三组的设置跟第一组几乎是一模一样的，按自己需求就可以：

![2619797660](./images/07.webp)

现在三组payload都设置好了，还有最后最重要的一步：base64加密！

![3008055962](./images/08.webp)

在`Payload Processing`中点击`add`添加相应的加密就可以。

在最后的`Payload Encoding`中可以选择是否urlencode加密特殊字符，基础认证是不需要urlencode的，所以可以取消掉这个对号。

![1084919665](./images/09.webp)

最后点击`Start Attack`开始攻击即可！

![1762175088](./images/10.webp)

使用burpsuite对基础认证进行爆破 bingo !!

**这里只是对intruder功能的一个小扩展,可以灵活运用在实战中**

## 参考文档

- [Custom Iterator的官方文档](https://portswigger.net/burp/help/intruder_payloads_types.html#customiterator)
