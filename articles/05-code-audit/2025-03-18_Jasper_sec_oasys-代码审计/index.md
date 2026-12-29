---
title: oasys 代码审计
author: Jasper_sec
blog_name: Jasper_sec
blog_url: https://jaspersec.top/
source_url: https://jaspersec.top/posts/3302810806.html
published_at: '2025-03-18'
archived_at: '2026-12-29'
category: 05-code-audit
tags:
- Java
- 代码审计
summary: 星盟安全团队长期招新中~ 我们的目标是星辰大海！ 简历格式：ID、联系方式、掌握技术、比赛情况 简历投递邮箱： xmcve@qq.com 联系QQ：1609410364 前言oasys 这个项目适合新手代审入门，尝试了下 codeql
  + 人工 的审计的思路，最后效果还是不错
license: 版权归原作者所有
content_hash: sha256:0e2e007a59b527410c6fb2d7a8cec4ad8920f4b229a9d705910313bef96712a3
---

> **原文标题**：oasys 代码审计
> **作者 / 博客**：Jasper_sec（[Jasper_sec](https://jaspersec.top/)）
> **原文链接**：<https://jaspersec.top/posts/3302810806.html>
> **发布日期**：2025-03-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[星盟安全团队](https://xmcve.com/)长期招新中~ 我们的目标是星辰大海！

- 简历格式：ID、联系方式、掌握技术、比赛情况
- 简历投递邮箱： [xmcve@qq.com](mailto:xmcve@qq.com)
- 联系QQ：1609410364

## 前言

oasys 这个项目适合新手代审入门，尝试了下 `codeql + 人工` 的审计的思路，最后效果还是不错的。
项目地址： <https://github.com/misstt123/oasys>

## 环境搭建

### 调试环境

标准maven项目，README.md有教程，不多赘述。

![](./images/01.webp)

### codeql环境

标准 mvn 项目，一行命令搞定。

```
codeql database create oasys-database --language=java --command="mvn clean package -Dmaven.test.skip=true" --source-root ./ --ram=32000 --threads=4 --overwrite
```

直接使用自带的分析脚本， codeql analyse 一键分析：

```shell
## 直接指定查询脚本根目录，codeql会自动递归查找
codeql database analyze .\oasys-master D:\Security\tools\codeql\codeql-cli\qlpacks\codeql\java-queries\1.2.0\experimental\Security\CWE --format=csv --output=oasys_scan_result.csv --ram=32000 --threads=4

## 直接指定查询套件，套件封装好了去查哪些脚本
codeql database analyze .\oasys-master\ D:\Security\tools\codeql\codeql-cli\qlpacks\codeql\java-queries\1.2.0\codeql-suites\java-security-experimental.qls --format=csv --output=oasys_scan_result.csv --ram=32000 --threads=4
```

注意：如果不特别指定查询脚本，而默认使用 `java-code-scanning.qls`效果差，得用`java-security-experimental.qls`

![](./images/02.webp)

可以看到，查出来了 SQL注入、log注入、文件名注入、CSRF等等，codeql当作漏扫还是挺好用的哈哈 XD

![](./images/03.webp)

## 组件漏洞

README.md 里写了使用到的组件， 可以看到常见的漏洞组件有：freemaker、fastjson、mybatis

![](./images/04.webp)

### fastjson

漏洞函数：

1. parse
2. parseObject
   `parse` 和 `parseObject`，这边我用 codeql 搜索、全局搜索都是没有写对应逻辑的，遂放弃。

   ```q
   import java
   class Sink extends Method {
       Sink() {
           this.getName() = "parseObject"
           or this.getName() = "parse"
       }
   }
   from Sink sink
   select sink,sink.getQualifiedName(),sink.getFile().getAbsolutePath()
   ```

### freemarker

freemarker 低版本情况下，需要能够上传恶意模板文件，或者修改原有模板文件实现 RCE 或者任意文件读取，但整个项目并没有发现模板修改或者文件上传点，故放弃。

### log4j

查看 pom 依赖发现并没有 log4j2-core 这个jar包，项目使用的是 slf4j，虽然log参数可控，但是无法利用。

## 基础漏洞

### informListPaging - SQLI

全局搜索 `${`，`notice-mapper.xml` 里发现了 like 语句的动态拼接，显然是漏洞点

![](./images/05.webp)

回溯代码逻辑，参数是否用户可控，最终找到`cn.gson.oasys.controller.inform.InformController#informListPaging`，basKey 可控且为字符串类型，显然可控。

![](./images/06.webp)

构造 payload 实现 like SQL注入

![](./images/07.webp)

**防御思路**：like 后的参数改为使用 `concat("%",#{xxx},"%")` 的形式，不要使用 `${}` 动态拼接用户参数。

### outaddresspaging - SQLI

和上面的思路一样，全局搜索后在 `address-mapper.xml` 发现在 like 后面存在滥用 `${}` 的情况

![](./images/08.webp)

根据Mybatis映射规则找到对应路由`cn.gson.oasys.controller.address.AddrController#outAddress`，发现参数可控：

![](./images/09.webp)

然后就是尝试构造payload利用，payload如下：

```sql
alph=Jasper' OR '1' like '1
```

![](./images/10.webp)

Jasper 的叨叨念：在大型项目里（当然不是说这个），有时很难通过代码完整地反推到路由和传参来进行利用，这时可以先找功能点，然后从用户的角度去到处点点 Fuzz 接口，再到yakit里搜索对应路由关键字找到路由

![](./images/11.webp)

**修复方案**：like 后的参数改为使用 `concat("%",#{xxx},"%")` 的形式，不要使用 `${}` 动态拼接用户参数。

### 讨论区 - 存储XSS

普通用户和管理员均可发表讨论，插入任意js代码实现存储xss。

![](./images/12.webp)

任意用户在讨论区点击查看时触发

![](./images/13.webp)

**防御方式**：

1. 对用户的输入的特殊字符做实体编码
2. 引入 CSP

### CSRF

这个是 codeql 找到的，CSRF 逻辑洞我就没去测了，感兴趣的师傅可以试试。

## 小结

这种个人作者开发的小项目漏洞还是比较明显的，人工审计很快就能找到漏洞点，同时使用 codeql 的自带的 suites 也具备一定的漏洞检出能力。
思考：对于这种小项目，codeql 的优势似乎没有体现出来，另外，我这里把它当作一个静态漏扫工具去使用了，这显然不是它的全部实力

## 参考链接

- <https://docs.github.com/zh/code-security/code-scanning/managing-your-code-scanning-configuration/codeql-query-suites>
