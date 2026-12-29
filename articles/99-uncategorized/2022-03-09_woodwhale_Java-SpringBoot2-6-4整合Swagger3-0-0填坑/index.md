---
title: 【Java】SpringBoot2.6.4整合Swagger3.0.0填坑
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/swagger300-with-springboot264
published_at: '2022-03-09'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 一些SpringBoot2.6.4整合Swagger3.0.0的坑...
license: 版权归原作者所有
content_hash: sha256:adf9bd4d7e2bc5c1e4702ecc469effd572a522fea80bbcbf6e85d8a4b4505fb1
---

> **原文标题**：【Java】SpringBoot2.6.4整合Swagger3.0.0填坑
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/swagger300-with-springboot264>
> **发布日期**：2022-03-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 仓库配置

使用如下依赖

```xml
 <!--swagger-ui-->
<dependency>
    <groupId>io.springfox</groupId>
    <artifactId>springfox-boot-starter</artifactId>
    <version>3.0.0</version>
</dependency>
```

如果一直爆红，maven同步不了，就去本地maven仓库将`io`软件包中的`springfox`给删了，重新同步

## 空指针异常错误

自从SpringBoot2.6.0开始，Spring默认路径匹配策略从ANT_PATH_MATCHER改成PATH_PATTERN_PARSER

解决方式就是在在application.yml中添加

```yaml
spring:
  mvc:
    pathmatch:
      matching-strategy: ant_path_matcher
```

## 在application中使用注解@EnableOpenApi

Swagger3.0.0只需要使用``@EnableOpenApi`注解在Applicatio启动项即可，无需再使用`@EnableSwagger2`

```java
@EnableOpenApi
@SpringBootApplication
public class BlogApplication {
    public static void main(String[] args) {
        SpringApplication.run(BlogApplication.class,args);
    }
}
```

## Swagger的index地址

Swagger3.0.0之后，默认的页面从 `http://localhost:8080/swagger-ui.html` 的变为`http://localhost:8080/swagger-ui/index.html`

## 效果

填完坑之后，最终效果如下：

![image-20220307194647238](./images/01.webp)
