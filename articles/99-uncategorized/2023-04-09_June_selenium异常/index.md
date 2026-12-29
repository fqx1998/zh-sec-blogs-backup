---
title: selenium异常
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/fbec30db
published_at: '2023-04-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Java
- Bug
- Selenium
summary: 'selenium异常：Exception in thread “main“ org.openqa.selenium.remote.http.ConnectionFailedException: Una'
license: 版权归原作者所有
content_hash: sha256:df4e084adab8138dd26719d6c482faeffdc47a64777edb422339f95da3069d53
---

> **原文标题**：selenium异常
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/fbec30db>
> **发布日期**：2023-04-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

今天用webdriver打开edge浏览器的时候，程序在创建EdgeDriver实例的时候报错，搞了一两个小时才搞好。

![selenium异常报错](./images/01.webp)

## 解决方法

### 1. 添加启动参数

此方法参考：[selenium启动ChromiumDriver出现403错误的解决办法](/go.html?u=aHR0cHM6Ly96aHVhbmxhbi56aGlodS5jb20vcC82MTMxMTUxNzk%3D)

我原先采用的是无参构造，现在它报了403的错，所以干脆禁掉它。

```java
String key = "webdriver.edge.driver";
String value = "E:\\MyCode\\edgedriver\\msedgedriver_112.exe";
System.setProperty(key, value);

EdgeOptions edgeOptions = new EdgeOptions();
edgeOptions.addArguments("--remote-allow-origins=*");//解决 403 出错问题

WebDriver driver = new EdgeDriver(edgeOptions);
```

但是通过这种方法会有警告：

![警告](./images/02.webp)

意思是：找不到用于 的 CDP 版本。您可能需要使用类似于“org.seleniumhq.selenium：selenium-devtools-v86：4.6.0”的内容包含对特定版本的CDP的依赖，其中版本（“v86”）与您正在使用的基于铬的浏览器的版本匹配，并且工件的版本号与Selenium的版本号相同。

### 2. 修改selenium依赖

看到上面说依赖的问题，我就想是不是我selenium依赖的版本不适配了，就修改了pom。

selenium的maven依赖：[selenium-maven依赖库](/go.html?u=aHR0cHM6Ly9tdm5yZXBvc2l0b3J5LmNvbS9hcnRpZmFjdC9vcmcuc2VsZW5pdW1ocS5zZWxlbml1bS9zZWxlbml1bS1qYXZh)

将我原先`4.6.0`的版本切换为`4.8.0`：

```xml
<dependency>
    <groupId>org.seleniumhq.selenium</groupId>
    <artifactId>selenium-java</artifactId>
    <version>4.8.0</version>
</dependency>
```

重新运行后就不会出现上种方法的警告了。

## 参考链接

[🔗 站外链接，请注意甄别

selenium启动ChromiumDriver出现403错误的解决办法

中老年Java民工](/go.html?u=aHR0cHM6Ly96aHVhbmxhbi56aGlodS5jb20vcC82MTMxMTUxNzk%3D)

[🔗 站外链接，请注意甄别

selenium-maven依赖库

mvnrepository](/go.html?u=aHR0cHM6Ly9tdm5yZXBvc2l0b3J5LmNvbS9hcnRpZmFjdC9vcmcuc2VsZW5pdW1ocS5zZWxlbml1bS9zZWxlbml1bS1qYXZh)
