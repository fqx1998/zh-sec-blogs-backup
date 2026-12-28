---
title: 【Reverse】[FlareOn4]login(JavaScript基础)-Fup1p1 's Blog
author: Fup1p1
blog_name: Fup1p1 's Blog-null
blog_url: https://www.fup1p1.cn/
source_url: https://www.fup1p1.cn/archives/reverse
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Fup1p1 傅晋元
summary: site.seo.description
license: 版权归原作者所有
content_hash: sha256:d225961ee526de4a4be6b7e7b666750522c285f0e5ef4e5e2c61839ec4094991
---

> **原文标题**：【Reverse】[FlareOn4]login(JavaScript基础)-Fup1p1 's Blog
> **作者 / 博客**：Fup1p1（[Fup1p1 's Blog-null](https://www.fup1p1.cn/)）
> **原文链接**：<https://www.fup1p1.cn/archives/reverse>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 知识点：会看基础JavaScript代码（反正我不会o(╥﹏╥)o）

空间裂隙：

![QQ截图20220415134356](./images/01.webp)

---->题目传送：[题目链接](https://buuoj.cn/challenges#[FlareOn4]login)
解压后是个html文件，点开，没有flag（我在想peach）
只有下图，没什么用。

![QQ截图20220415134035-1650004920876](./images/02.webp)

按F12检查网页源代码

![QQ截图20220415134116](./images/03.webp)

script 开始就是网页脚本了。

```
 var flag = document.getElementById("flag").value;
```

var 定义flag这个变量，document.getElementById().value将文本框中输入的值赋给flag。[该函数的用法](https://www.runoob.com/jsref/prop-text-value.html)

```
var rotFlag = flag.replace(/[a-zA-Z]/g, function(c){return String.fromCharCode((c <= "Z" ? 90 : 122) >= (c = c.charCodeAt(0) + 13) ? c : c - 26);});
```

我们一步一步分析（百度每一个函数，不愧是我O(∩_∩)O）
先看replace函数[replace函数](https://www.runoob.com/jsref/jsref-replace.html)用法:string.replace(searchvalue,newvalue)
故此处searchvalue值为**/[a-zA-Z]/g**
what is --->**/[a-zA-Z]/g**[正则表达式](https://www.runoob.com/regexp/regexp-rule.html)
原来是指大小写字母哦。后面的/g 指全局替换(g-->global),否则就只会替换查找到的第一处。
继续分析。
newvalue 我靠( ‵o′)凸 蒟然是个自定义函数。
返回的是

```
return String.fromCharCode((c <= "Z" ? 90 : 122) >= (c = c.charCodeAt(0) + 13) ? c : c - 26);
```

百度百度函数（看函数名其实也能盲猜出来）
[fromCharCode函数](https://www.runoob.com/jsref/jsref-fromcharcode.html)
Unicode转成char（其实就是ASCII-->字符啦）
[charCodeAt函数](https://www.runoob.com/jsref/jsref-charcodeat.html)
char->unicode
噢，再加上三目运算符，我看懂咯！这就是个凯撒移位密码！
即将字母后移13位，越界了就回到字母序的开头
写一个python脚本

```
rotflag="PyvragFvqrYbtvafNerRnfl@syner-ba.pbz"
flag="flag{"
for i in rotflag:
    if i.islower():
        if (ord(i)+13<=122):
            flag+=chr(ord(i)+13)
        else:
            flag+=chr(ord(i)-13)
    elif i.isupper():
        if (ord(i)+13<=90):
            flag+=chr(ord(i)+13)
        else:
            flag+=chr(ord(i)-13)
    else: flag+=i
print(flag+'}')
```

![QQ截图20220415143431](./images/04.webp)

挺水的一题，主要没接触过JavaScript，有空还是学一下吧，想玩玩前端（嘿嘿嘿）。
