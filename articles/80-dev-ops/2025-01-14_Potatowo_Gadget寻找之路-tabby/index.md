---
title: Gadget寻找之路-tabby
author: Potatowo
blog_name: Potatowo
blog_url: https://blog.potatowo.top/
source_url: https://blog.potatowo.top/2025/01/14/Gadget%E5%AF%BB%E6%89%BE%E4%B9%8B%E8%B7%AF-tabby
published_at: '2025-01-14'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- 工具
summary: tabbyyyyyyyyyy
license: 版权归原作者所有
content_hash: sha256:1d7eb26f6759d3ed0dc70308f34db5f8491f77c30d054b7ca486e9f307e7ce92
---

> **原文标题**：Gadget寻找之路-tabby
> **作者 / 博客**：Potatowo（[Potatowo](https://blog.potatowo.top/)）
> **原文链接**：<https://blog.potatowo.top/2025/01/14/Gadget%E5%AF%BB%E6%89%BE%E4%B9%8B%E8%B7%AF-tabby>
> **发布日期**：2025-01-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近正苦于学习codeql，但是发现其在分析比较大项目的时候效率之低下，并且有时候当我希望结合jdk代码分析的时候会显得很麻烦，并且这玩意前面讲过只会分析项目中的代码，依赖在mvn编译的时候都是直接从网上或本地maven库脱下来jar包直接用的，根本不存在编译过程，所以会显得很麻烦，，总之各种的小事情堆在一起会让他显得略微麻烦（当然codeql还是非常强大的绝对不能丢）

于是有了这篇文章，学一学另一个强大的工具Tabby

## 环境搭建

（截止至2025.1.14的tabby最新版[v1.3.2-3](https://github.com/wh1t3p1g/tabby/releases/tag/v1.3.2-3)）

建议使用jdk17的环境来进行以下所有操作：

### tabby配置

设置JAVA_HOME环境变量为jdk17的安装目录，然后添加进Path，再在Path下将%JAVA_HOME%\bin添加进去

![](./images/01.webp)

打开命令行验证当前环境

![](./images/02.webp)

在项目地址：[https://github.com/wh1t3p1g/tabby的release下载下最新的tabby，如果出问题了可以pull一份源码自己本地用gradle编译一下（注意gradle使用的jdk环境也得是至少17）](https://github.com/wh1t3p1g/tabby%E7%9A%84release%E4%B8%8B%E8%BD%BD%E4%B8%8B%E6%9C%80%E6%96%B0%E7%9A%84tabby%EF%BC%8C%E5%A6%82%E6%9E%9C%E5%87%BA%E9%97%AE%E9%A2%98%E4%BA%86%E5%8F%AF%E4%BB%A5pull%E4%B8%80%E4%BB%BD%E6%BA%90%E7%A0%81%E8%87%AA%E5%B7%B1%E6%9C%AC%E5%9C%B0%E7%94%A8gradle%E7%BC%96%E8%AF%91%E4%B8%80%E4%B8%8B%EF%BC%88%E6%B3%A8%E6%84%8Fgradle%E4%BD%BF%E7%94%A8%E7%9A%84jdk%E7%8E%AF%E5%A2%83%E4%B9%9F%E5%BE%97%E6%98%AF%E8%87%B3%E5%B0%9117%EF%BC%89)

一个编译打包好的tabby目录结构应该如下：

config目录下仅有一个文件settings.properties，是来修改相关运行参数，tabby>=1.1后，不再使用命令行的参数了，所有参数放在这个文件里

具体配置请在源码的[doc目录下](https://github.com/wh1t3p1g/tabby/blob/master/doc/Tabby%20%E9%85%8D%E7%BD%AE%E6%96%87%E4%BB%B6%E4%BB%8B%E7%BB%8D.md)参考官方的说明

output（默认）下存放的是分析的输出结果，csv表格格式，重点其实就这两个目录

初次运行tabby会创建output目录，但是会报个错，但是看一眼原因也很明显了，找不到target，显然这时候我们还没指定待分析的数据源，先不管他

![](./images/03.webp)

![](./images/04.webp)

### neo4j配置

首先不是特别建议下载neo4j desktop，

否则你将面对的是：

- 初始化向被墙的neo4j站点发送签名验证，如果没走代理可能进程打开了但是没有界面弹出来
- 即使走了代理也可能抽风403
- 明明环境变量确实是17但是启动数据库仍然提示主类找不到
- 数据库启动异常缓慢，明明成功启动了但是还是报错得再点一次

当然，以上除了第一二点，其他的可能存在个人因素，总之各有千秋

这里侧重使用社区版：

在官网：<https://neo4j.com/deployment-center/#community>

或

微云的站点：<https://we-yun.com/doc/neo4j/>

我就顺势划到最下面下了个5.9.0的（实际上当时最高版本都5.23了hhhhhh）

随便解压到一个地方，环境变量配不配看自己心情了，不配就每次去bin目录下执行一下

证书好像装不装没啥影响，我没装也没碰上啥问题

![](./images/05.webp)

然后再bin目录下运行，出现Started也就算成功了，去浏览器访问[http://localhost:7474/就能看到自己的neo4j界面辣！第一次登陆的时候账密都是neo4j，登陆后会让你改一下密码，改就完事了，记住这个密码！](http://localhost:7474/%E5%B0%B1%E8%83%BD%E7%9C%8B%E5%88%B0%E8%87%AA%E5%B7%B1%E7%9A%84neo4j%E7%95%8C%E9%9D%A2%E8%BE%A3%EF%BC%81%E7%AC%AC%E4%B8%80%E6%AC%A1%E7%99%BB%E9%99%86%E7%9A%84%E6%97%B6%E5%80%99%E8%B4%A6%E5%AF%86%E9%83%BD%E6%98%AFneo4j%EF%BC%8C%E7%99%BB%E9%99%86%E5%90%8E%E4%BC%9A%E8%AE%A9%E4%BD%A0%E6%94%B9%E4%B8%80%E4%B8%8B%E5%AF%86%E7%A0%81%EF%BC%8C%E6%94%B9%E5%B0%B1%E5%AE%8C%E4%BA%8B%E4%BA%86%EF%BC%8C%E8%AE%B0%E4%BD%8F%E8%BF%99%E4%B8%AA%E5%AF%86%E7%A0%81%EF%BC%81)

![](./images/06.webp)

还是回到doc，官方给了两个环境配置的文件，得结合着看

![](./images/07.webp)

官方在这里说的很详细了，下载两个插件，以及对应版本不要搞错，否则会报错

![](./images/08.webp)

在settings.properties里添加一个字段，是你本地的tabby（实际上高版本tabby在这里填没什么用，可填可不填，他不会自动上传数据库）

![](./images/09.webp)

插件下载：

tabby-path-finder-1.1.jar

apoc-core.jar

apoc-extend.jar

在对应官网下载好后，丢到plugins目录下（那个neo4j-jwt-addons是我从桌面版薅过来的，没有问题也不大）

![](./images/10.webp)

然后在conf\neo4j.conf下，修改一些配置

取消下面代码的注释

```elm
server.directories.import=import
```

允许apoc插件

```pgsql
dbms.security.procedures.unrestricted=jwt.security.*,apoc.*
```

下面几个内存分配字段自己看着改一改，和tabby文档有点不同的是这里是server.而不是tabby文档中的dbms.开头

![](./images/11.webp)

在conf目录下创建一个新文件apoc.conf，内容

```gradle
apoc.import.file.enabled=true
apoc.import.file.use_neo4j_config=false
```

至此neo4j该配置的也配置完了，重启一下看看效果

查询语句

CALL apoc.help(‘all’)

apoc插件启动正常

![](./images/12.webp)

查询语句

CALL tabby.help(‘tabby’)

tabby-path-finder依赖启动正常

![](./images/13.webp)

剩下的就参考doc中给出的，对数据库做一些前期工作了

![](./images/14.webp)

### 扫描结果上传至neo4j数据库

前面提到过了，高版本的tabby是不会自动将结果上传到neo4j，所以这里需要用官方给出的另一款工具

[tabby-vul-finder](https://github.com/wh1t3p1g/tabby-vul-finder)

我们先用maven仓库里的cc漏洞版本试一试，具体配置参数参考官方文档：

![](./images/15.webp)

```ini
# need to modify
tabby.build.target                        = C:\\Users\\linfe\\.m2\\repository\\commons-collections\\commons-collections\\3.2.1\\commons-collections-3.2.1.jar
tabby.build.libraries                     = libs
tabby.build.mode                          = gadget
tabby.output.directory                    = ./output/dev

# debug
tabby.debug.details                       = false
tabby.debug.print.current.methods         = true

# jdk settings
tabby.build.useSettingJRE                 = true #这里用手动设置的jdk不然他会自己去环境变量找jdk来分析
tabby.build.isJRE9Module                  = false #我们分析的是8u65所以是false
#tabby.build.javaHome                      = /Library/Java/JavaVirtualMachines/zulu-8.jdk/Contents/Home
tabby.build.javaHome                      = C:\\Users\\linfe\\.jdks\\jdk1.8.0_65 #然后指定一下jdk_home
tabby.build.isJDKProcess                  = true
tabby.build.withAllJDK                    = false #简单做个示范就不分析全量jdk了
tabby.build.isJDKOnly                     = false #还分析依赖呢哥们儿！

# dealing fatjar
tabby.build.checkFatJar                   = true

# pointed-to analysis
tabby.build.isFullCallGraphCreate         = false
tabby.build.thread.timeout                = 2
tabby.build.method.timeout                = 5
tabby.build.isNeedToCreateIgnoreList      = false
tabby.build.timeout.forceStop             = false
tabby.build.isNeedToDealNewAddedMethod    = true

tabby.neo4j.username                      = neo4j
tabby.neo4j.password                      = ******
tabby.neo4j.url                           = bolt://127.0.0.1:7687 #可有可无的三行，
```

然后运行，我想让他跑快点就多分配了些内存，Xms不是必须参数

```mipsasm
java -jar -Xms4G tabby.jar
```

然后output目录下就出现了几个csv：

![](./images/16.webp)

这时候我们打开tabby-vul-finder，根据官方给的参数load

like this

```moonscript
java -jar tabby-vul-finder.jar load D:\HACK\CTF\Web\tabby\output\dev
```

他每次都会清除上次上传的关系和数据

然后等一会之后提示Done就上传成功了

这时候我们打开neo4j的web页

参考官方给出的一些链子查询：<https://github.com/wh1t3p1g/tabby/wiki/%E7%8E%B0%E6%9C%89%E5%88%A9%E7%94%A8%E9%93%BE%E8%A6%86%E7%9B%96>

随便拿个cc2测试

![](./images/17.webp)

好了，现在你已经会一点点的基本使用辣！句子怎么写，就靠自己了

至于idea插件啥的有兴趣的也可以拿来玩玩实际上就是方便了一点查找代码，但是时常面临代码找不到的问题

简单改一下官方给出的找setter->jndi的查询语句，

![](./images/18.webp)
