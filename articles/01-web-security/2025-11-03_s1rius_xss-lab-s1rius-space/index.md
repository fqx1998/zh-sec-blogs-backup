---
title: xss-lab | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2022/03/xsslab
published_at: '2025-11-03'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: xss-lab
license: 版权归原作者所有
content_hash: sha256:dbf6c83cfac4d6ea18370162714158ee17b60295f44e6de769675f95ec842e79
---

> **原文标题**：xss-lab | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2022/03/xsslab>
> **发布日期**：2025-11-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章主要介绍了XSS（跨站脚本攻击）的多个级别，从基本的alert弹窗到复杂的flash xss漏洞利用。文章详细解释了每个级别的攻击方法和防御措施，特别强调了在web应用开发中防止XSS攻击的重要性。对于熟悉XSS漏洞和防御策略的开发者来说，这是一篇非常有价值的参考资料。

xss-lab

## level 1

没啥好说的
直接 alert

![在这里插入图片描述](./images/01.webp)

## level 2

HTML

```html
<input name=keyword  value="test">
//改后是
<input name=keyword  value="1111"><script>……>//
1111"><script>……这是输入的部分
前后闭合
```

## level 3

![在这里插入图片描述](./images/02.webp)

用了 htmlspeialchars()函数 <>“都被过滤

![在这里插入图片描述](./images/03.webp)

二者都写可以

## level 4

和上面一样

## level 5

on 和 script 都被过滤

![在这里插入图片描述](./images/04.webp)

这里用 javascript:伪协议

![在这里插入图片描述](./images/05.webp)

出来的链接就是答案

## level 6

可以大小写绕过

## level 7

把特殊字符便空了
可以双写绕过

## level 8

这关卡的死死的
要编码绕过

![](./images/06.webp)

## level 9

strpos 函数看是否有 http://
验证是否为安全连接
但是没有限定位置
要编码下
还要把 [http://放最后面用//注释掉](http://%E6%94%BE%E6%9C%80%E5%90%8E%E9%9D%A2%E7%94%A8//%E6%B3%A8%E9%87%8A%E6%8E%89)

![在这里插入图片描述](./images/07.webp)

## level 10-13

页面没有注入点
看源代码发现隐藏的表单
要改为文本框 text

CSS

```css
type="text" onclick="alert(1)"
```

后面几关都要改 t_sort
因为后端获取 t_sort 和 user-agent 等
要从相应注入点注入

![在这里插入图片描述](./images/08.webp)

## level 14

> exif xss 漏洞，exif 是可交换图像文件格式（英语：Exchangeable image file format，官方简称 Exif），是专门为数码相机的照片设定的，可以记录数码照片的属性信息和拍摄数据。我们右键图片选择属性，点击详细信息就可以看到 exif 的相关属性。
>
> 喜欢摄影的应该都知道一张照片可以看快门时间 快门次数等很多参数
> 甚至有些照片能看到经纬度
> 这关要用到
> [exifviewer](http://ww1.exifviewer.org/)网页
> 但是
>
> ![在这里插入图片描述](./images/09.webp)
>
>  >
>
> ![在这里插入图片描述](./images/10.webp)

## level 15

## level 16

对 script、/、空格进行了转换
空格不可以就用换行符

CSS

```css
<a%0atype="text"%0a"alert">
```

## level 17-18

![在这里插入图片描述](./images/11.webp)

火狐不支持 swf 格式
把链接加网页上显示出这样
很奇怪
开始整套娃了

![在这里插入图片描述](./images/12.webp)

要找个支持 flash 的浏览器才能正常打开
17-20 关都能用 flash xss
[flash xss 原理](https://www.secpulse.com/archives/44299.html)
但这里先用别的办法
以 18 关为例
注入点可以在 arg02
但是你连 swf 都没有哪来的 moouseover 哪
所以得 url 连接一下

Python

```python
http://127.0.0.1/xss-labs/level18.php/xsf02.swf?a=?arg01=a&arg02=%20onmouseover=javascript:alert(1)
```

![在这里插入图片描述](./images/13.webp)

## level 19-20

[Flash XSS 漏洞快速上手](https://www.cnblogs.com/-qing-/p/10853379.html)
[flash xss 原理](https://www.secpulse.com/archives/44299.html)
[flash 反编译工具](https://github.com/jindrapetrik/jpexs-decompiler)
以下是大佬的 payload

> 卑微小杨在线 emo
> flash 反编译也不懂
> 等有空了再研究吧
> 好多困难等着被克服那
> 这次没支持 flash 的浏览器真没法做
>
> 18 关

CSS

```css
http: //10.0.1.83/xsslab/level19.php?arg01=version&arg02=<a href="javascript:alert(/bmfx/)">bmfx</a> ;
```

19 关

CSS

```css
http: ; //10.0.1.83/xsslab/level20.php?arg01=id&arg02=bmfx\"))}catch(e){alert(/bmfx/)}//%26width=998%26height=998
```

[#web](/tags/web/) [#xss](/tags/xss/) [#xss-lab](/tags/xss-lab/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2022/03/xsslab/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
