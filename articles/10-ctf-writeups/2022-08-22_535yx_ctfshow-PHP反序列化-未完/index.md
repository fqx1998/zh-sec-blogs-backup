---
title: '[ctfshow]PHP反序列化(未完)'
author: 535yx
blog_name: YX'BLOG - 分享信安知识
blog_url: https://535yx.cn/
source_url: https://535yx.cn/index.php/archives/908
published_at: '2022-08-22'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 反序列化
summary: WEB255这题可以看出，是从cookie处触发了反序列化。只需要$isVip是True的状态，vipOneKeyGetFlag()即可返回flag注意，由于此处是从cookie处触发，所以pa...
license: 版权归原作者所有
content_hash: sha256:9b0ea1ae2e4b9f79034358b2f915be5aee52aab63bb5d4f5a105f3e7fda9a70b
---

> **原文标题**：[ctfshow]PHP反序列化(未完)
> **作者 / 博客**：535yx（[YX'BLOG - 分享信安知识](https://535yx.cn/)）
> **原文链接**：<https://535yx.cn/index.php/archives/908>
> **发布日期**：2022-08-22 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## WEB255

![65386-dvh47j21rk.png](./images/01.png)

这题可以看出，是从cookie处触发了反序列化。只需要$isVip是True的状态，vipOneKeyGetFlag()即可返回flag
注意，由于此处是从cookie处触发，所以payload需要url加密

```
<?php
class ctfShowUser{
    public $isVip=true;
}
    $a=new ctfShowUser();
    echo urlencode(serialize($a));
?>
```

![98453-1m4rnp5qnk7h.png](./images/02.webp)

## WEB256

该题多了个对username和password值的对比

![16225-nstvkp43xk.png](./images/03.png)

所以，我们只需要增加个通过反序列化修改他们值的操作便好

![91196-g0sy2d8verk.png](./images/04.webp)

![14322-kq7xcercqzg.png](./images/05.webp)

## WEB257

![55399-6hdbrjx7j5l.png](./images/06.webp)

首先，我们知道__construct()函数会被new调用，所以这里我们可以修改其调用的函数，修改至backDoor().并修改$code的值来进行反序列化攻击。
所以，这里我们仅需要保证username和password不为空就够执行该后门了(后面我又发现当cat flag.php时不被执行，所以利用tac进行绕过)

![62314-jhfnpvx6joi.png](./images/07.webp)

![43599-moasv7uad68.png](./images/08.webp)

## WEB258

![12804-6sdfechoi9c.png](./images/09.png)

```
/[oc]:\d+:/i
```

这个正则的意思就是。匹配第一个是0或c，第二个字符是:,第三个字符跟随着数字的这种形式

```
\d:  匹配一个数字字符。等价于 [0-9]。
 +:  匹配前面的子表达式一次或多次。例如，'zo+' 能匹配 "zo" 以及 "zoo"，但不能匹配 "z"。+ 等价于 {1,}。
/i:  表示匹配的时候不区分大小写
```

所以说如果要绕过这个正则，我们可以把0:数字这种形式改成0:+数字

> 放一个加号可以直接退出序列处理，从而绕过正则匹配。
> 详情可以参考<https://www.phpbug.cn/archives/32.html>

![86584-xq1dqdor4a9.png](./images/10.webp)

![84014-4x98hte0aam.png](./images/11.webp)

## WEB260

额。这题不知道有什么意义

![73263-npjd8o1klti.png](./images/12.webp)

## WEB261

![26041-bl158l751f.png](./images/13.png)

> 在php7.4.0开始，如果类中同时定义了 __unserialize() 和 __wakeup() 两个魔术方法，则只有
> __unserialize() 方法会生效，__wakeup() 方法会被忽略
> __invoke()则要在将对象当做方法来使用才能触发，__sleep()则是被serialize调用，所以也可以忽略不计。
> 所以现在只需要梳理下图即可
>
> ![50992-0t5go026v01g.png](./images/14.webp)

```
$this->code==0x36d
```

由于这是双==，即php弱类型，所以只要传递的是877跟上字母即可

![97151-e1yftg9awv.png](./images/15.webp)

![56667-5c2rkg0mnfp.png](./images/16.webp)
