---
title: 离线单文件替换打包Jar
author: s1mh0
blog_name: S1mh0's Blog
blog_url: https://www.s1mh0.cn/blog/
source_url: https://www.s1mh0.cn/blog/index.php/2024/06/06/jar_patch
published_at: '2024-06-06'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 在打AWD或AWDP时，经常会遇到Jar包起的Web服务，初学patch时总会遇到本地依赖缺失或者报错等问题，在公众号看到AWD离线-Jar文件冷补丁这篇文章，算是又学会了一种简单方便的Jar包离线patch方法，关键点就是生成修复后的.class文件，总体操作如下：
  以数字中国决赛AWDP的一道java题为例，首先通...
license: 版权归原作者所有
content_hash: sha256:025bdffcc34b6dade4d0db5a4c92f7e9e565a472af3c57cb7bcea6e9792975a8
---

> **原文标题**：离线单文件替换打包Jar
> **作者 / 博客**：s1mh0（[S1mh0's Blog](https://www.s1mh0.cn/blog/)）
> **原文链接**：<https://www.s1mh0.cn/blog/index.php/2024/06/06/jar_patch>
> **发布日期**：2024-06-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在打AWD或AWDP时，经常会遇到Jar包起的Web服务，初学patch时总会遇到本地依赖缺失或者报错等问题，在公众号看到[AWD离线-Jar文件冷补丁](https://mp.weixin.qq.com/s/WbF7T4_WfkdeP27RG-pNEQ)这篇文章，算是又学会了一种简单方便的Jar包离线patch方法，关键点就是生成修复后的.class文件，总体操作如下：

### 一、反编译Jar包得到源码及相关依赖文件

以数字中国决赛AWDP的一道java题为例，首先通过jadx直接导出源码，其中.java源码文件在`sources`目录下，依赖文件在`resources\BOOT-INF\lib`目录下

### 二、修改源码文件并同依赖一起打包编译

因为需要设置临时环境变量，所以编译操作是在Linux环境下

将依赖文件与已经改好的源码放在同一目录下，方便后续编译操作，如果源码中导入了自定义的类，也需要将这些类的源码放在一起（PS：如果没有javac环境的话，可以直接下一个jdk）

![](./images/01.webp)

![](./images/02.webp)

接着对修改后的源码进行编译

```bash
# 设置一个临时依赖所在的环境变量
CLASS_LIB=$(find ./BOOT-INF/lib/ -name "*.jar" | tr '\n' ':');

~/Desktop/jdk1.8.0_202/bin/javac -cp ".:${CLASS_LIB%:}" ./UserServiceImpl.java ./com/example/demo/model/User.java  ./com/example/demo/service/UserService.java ./com/example/demo/utils.java
```

![](./images/03.webp)

编译成功，如果报错就根据报错信息添加对应类的.java文件

### 三、直接在Jar包替换.class文件

将Jar包以压缩包形式打开，直接将编译后的.class文件拖入替换

![](./images/04.webp)

测试Web服务启动成功，且漏洞存在点已被修复

![](./images/05.webp)

![](./images/06.webp)
