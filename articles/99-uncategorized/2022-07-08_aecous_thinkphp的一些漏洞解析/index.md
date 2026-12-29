---
title: thinkphp的一些漏洞解析
author: aecous
blog_name: Prove yourself
blog_url: https://aecous.github.io/
source_url: https://aecous.github.io/2022/07/08/thinkphp%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%E8%A7%A3%E6%9E%90
published_at: '2022-07-08'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 入口点 windows的destruct –>removeFiles fileexists可触发tostring，filename可控 payload这样写，触发Pivot的父类下修饰类Conversion的toString
  进toJson 进入toArray 往下看 别的不管，就这些玩意 首先$this->appen...
license: 版权归原作者所有
content_hash: sha256:dedae8799a3d061435f321e2051af5a398b2727a787c31605da1e2bfee998987
---

> **原文标题**：thinkphp的一些漏洞解析
> **作者 / 博客**：aecous（[Prove yourself](https://aecous.github.io/)）
> **原文链接**：<https://aecous.github.io/2022/07/08/thinkphp%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%E8%A7%A3%E6%9E%90>
> **发布日期**：2022-07-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### think5.1 反序列化

入口点

![image.png](./images/01.webp)

windows的__destruct –>removeFiles

![image.png](./images/02.webp)

file_exists可触发tostring，filename可控

![image.png](./images/03.webp)

payload这样写，触发Pivot的父类下修饰类Conversion的toString

![image.png](./images/04.webp)

进toJson

![image.png](./images/05.webp)

进入toArray

![image.png](./images/06.webp)

往下看

![image.png](./images/07.webp)

别的不管，就这些玩意
首先$this->append不能为空，遍历其键值，并且值得是个array
进入getRelation
relation得为空才能进入if，所以我们要这里函数返回为空

![image.png](./images/08.webp)

传入的key为Aecous,使name不为空，判断$this->relation中是否存在name键，很显然也没有，所以直接返回

![image.png](./images/09.webp)

满足条件，进入getAttr

![image.png](./images/10.webp)

name为传入的key值Aecous进入getData

![image.png](./images/11.webp)

因name不为空，进入elseif判断this->data总是否存在name键，并返回其值，这里我们可以控制，编写poc

![image.png](./images/12.webp)

因存在，所以返回new Request类赋值给$value

![image.png](./images/13.webp)

回到getData，直接返回$value赋值给$relation

![image.png](./images/14.webp)

调用Request->visible，因不存在此方法进入魔术函数call，mothod为函数名，args为Reuqest类

![image.png](./images/15.webp)

通过控制$this-hook[$method]，可以进行任意方法调用，进入isAjax

![image.png](./images/16.webp)

this->config[‘var_ajax’]也可以进行控制，进入param方法

![image.png](./images/17.webp)

进入input方法

![image.png](./images/18.webp)

进入getData方法，name为$this->config[‘var_ajax’]的值，data为get的传参，从传参中获取参数为name所对应的值

![image.png](./images/19.webp)

![image.png](./images/20.webp)

获取传的Aecous=whoami

![image.png](./images/21.webp)

进入getFilter

![image.png](./images/22.webp)

如果为空，则赋于this->filter的值，所以poc已形成

![image.png](./images/23.webp)

![image.png](./images/24.webp)

将filter赋值后转成数组，并加个新键，返回

![image.png](./images/25.webp)

![image.png](./images/26.webp)

进入filterValue

![image.png](./images/27.webp)

对filters进行遍历取值，value为whoami
call_user_func进行任意函数调用 system(‘whoami’)
分析结束

###

### thinkphp5.0.23 rce

记得开app_debug[image.png](https://cdn.nlark.com/yuque/0/2023/png/35213294/1686053354688-2d1691e4-2695-48c0-b603-df9c090234d3.png#averageHue=%2333373a&clientId=u40616a93-1171-4&from=paste&height=239&id=u146aff3f&originHeight=359&originWidth=970&originalType=binary&ratio=1&rotation=0&showTitle=false&size=37319&status=done&style=none&taskId=ub83a5e16-3bb2-4e55-a3b1-26bbeccf0cf&title=&width=646.6666666666666)
payload

![image.png](./images/28.webp)

```python
ip/public/?s=captcha

_method=__construct&filter[]=system&method=get&get[]=calc
```

![image.png](./images/29.webp)

![image.png](./images/30.webp)

进入run，找到关键函数

![image.png](./images/31.webp)

进入routeCheck

![image.png](./images/32.webp)

进入Route::check

![image.png](./images/33.webp)

进入$request->method()

![image.png](./images/34.webp)

关键点
判断是否存在_method参数，进入if

![image.png](./images/35.webp)

![image.png](./images/36.webp)

一个任意函数调用，通过控制_method，进入__construct方法，post作为传参

![image.png](./images/37.webp)

这里对post数组进行了遍历取出键值，检查当前类中是否存在该键，并且对该键进行赋值

![image.png](./images/38.webp)

这里会将 filter=[‘system’] method=”get” get=[“calc”]
回到App

![image.png](./images/39.webp)

进入$request->param

![image.png](./images/40.webp)

![image.png](./images/41.webp)

对$this->param赋值，合并多个值，param为空数组，vars为空，进入get
return一个input函数，进入input，第一参数为get，是我们覆盖过的[“calc”]

![image.png](./images/42.webp)

![image.png](./images/43.webp)

因为name为false，所以直接返回[“calc”]
再看看route

![image.png](./images/44.webp)

也是一样，只不过传入的第一参数是$this->route

![image.png](./images/45.webp)

返回是空数组
所以最后$this->param为[“calc”]

![image.png](./images/46.webp)

![image.png](./images/47.webp)

继续往下走，还是一个input，传入$this->param

![image.png](./images/48.webp)

进入input的getFilter

![image.png](./images/49.webp)

因为filter为空，一个条件表达式，把this->filter赋给filter ，this->filter是我们之前覆盖的[“system”]

![image.png](./images/50.webp)

添加了个空键值，返回

![image.png](./images/51.webp)

通过array_walk_recursive调用$this->filterValue

![image.png](./images/52.webp)

从filter数组中遍历取值，call_user_func执行

### thinkphp3 sql注入

![image.png](./images/53.webp)

<https://www.anquanke.com/post/id/250537#h2-1>
使用find函数进行注入
<https://static.kancloud.cn/manual/thinkphp/1715>
在index.php通过参数s直接访问sql路由，也可以像上面那样访问

```
?s=/Home/index/sql&id=sql注入payload
```

进入find函数

![image.png](./images/54.webp)

对传入的数据进行了判断，因options是数组，所以不进入if，这样options[‘where’]就不会变为数组

![image.png](./images/55.webp)

进入_parseOptions函数

![image.png](./images/56.webp)

![image.png](./images/57.webp)

因options[‘where’]为字符串，所以不进入if，绕过了_parseType中的intval处理，最终返回

![image.png](./images/58.webp)

![image.png](./images/59.webp)

传入select函数中

![image.png](./images/60.webp)

进行参数绑定处理，最终的语句为

![image.png](./images/61.webp)

执行后返回结果

![image.png](./images/62.webp)
