---
title: commons-collections 2
author: fault
blog_name: fault's blog - 风起青萍末，云梦烟水间
blog_url: https://fault.thisis.host/
source_url: https://fault.thisis.host/2024/03/21/commons-collections%202
published_at: '2024-03-21'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 总结 1
- 年终总结 1
- 比赛wp 4
- 渗透测试 4
- Web 2
- Java各种注入 1
- Java 10
- 春秋云境 3
- IOT 1
- 域相关 4
- 日常 1
- Crypto 2
summary: 终于！！！绕了一大圈终于过来力！！！ CC2它其实是没有走TrAXFilter的这里 的实例化，而是尝试用InvokerTransformer去调用了 我们使用invokerTransformer方法调用代码如下 1InvokerTransformer
  invokerTransformer = n
license: 版权归原作者所有
content_hash: sha256:1cc8948111f0a6c9b1fd3442e7e55d82cc8b5d105b8c769f3082f1ac5d0efbd9
---

> **原文标题**：commons-collections 2
> **作者 / 博客**：fault（[fault's blog - 风起青萍末，云梦烟水间](https://fault.thisis.host/)）
> **原文链接**：<https://fault.thisis.host/2024/03/21/commons-collections%202>
> **发布日期**：2024-03-21 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

终于！！！绕了一大圈终于过来力！！！
CC2它其实是没有走TrAXFilter的这里

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206192627.png)

的实例化，而是尝试用InvokerTransformer去调用了
我们使用invokerTransformer方法调用代码如下

```java
InvokerTransformer invokerTransformer = new InvokerTransformer<>("newTransformer",new Class[]{},new Object[]{});
```

后面的就还和CC4一样
但当我运行的时候说没有这个类，所以我考虑是template没有传进去
最后看了别人的说要在add那里加上templates，而且第一个必须是templates
我进行了一个调试
当我们还是用add1和2的时候我们跟进去看看
走到heapify

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200013.png)

compare方法

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200106.png)

找到原因了，因为它需要在这里调用它的method，而我们传的是数字，所以这里变成了这样

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200145.png)

而当我们将1和2改成template后我们追到这里看看吧
compare方法

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200354.png)

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200430.png)

我们会发现这里加载到了TemplatesImpl，而之所以第一个必须要是templates的原因是如果第一次就加载不到，那么它就会抛出异常。
那为什么我们刚才在调CC4的时候这里是1和2就可以呢，我们接着去对比调试
compare方法

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200718.png)

看吧，它这里调用的是ChainedTransformer方法而不是我们CC2中调用的InvokerTransformer方法，所以不用担心类加载不到，加add的原因仅仅是为了绕过这里的if

![image.png](https://fault-1315577519.cos.ap-nanjing.myqcloud.com/images/20240206200900.png)

而我们CC2中这样设置一方面是为了绕过if，另一方面则是为了加载类。
