---
title: 【Java】SpringBoot集成邮箱发送
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/springboot-mail
published_at: '2022-03-09'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: SpringBoot集成邮箱发送...
license: 版权归原作者所有
content_hash: sha256:488bb8dfa9681e4671ea9550d2e13092c003e8bc1e39fcd866836c593daf2751
---

> **原文标题**：【Java】SpringBoot集成邮箱发送
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/springboot-mail>
> **发布日期**：2022-03-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

使用SpringBoot邮箱继承，在用户创建账户发送验证码等情况时非常有效，主要分为下面几个步骤：

1. 开通邮箱POP3
2. 导入maven依赖
3. 配置application.yml
4. 实现Service
5. 测试发送

## 1、开通邮箱POP3

非常的简单，我这里使用的是网易的`yeah.net`免费邮箱，开启POP3其实就可以了，我这里也开通了IMAP

学过计算机网络就知道这两个协议有啥区别了

![image-20220309151932289](./images/01.webp)

注意看一下网易下面的提示

![image-20220309152017087](./images/02.webp)

## 2、导入maven依赖

也是非常的简单，导入完同步更新一下

```xml
<!--spring mail 邮箱模块-->
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-mail</artifactId>
</dependency>
```

## 3、配置application.yml

```yaml
spring:
  mail:
    host: smtp.yeah.net
    username: [email protected]
    password: 开启POP3协议后会给一个密码
    default-encoding: UTF-8
```

注意这里的host使用邮箱提供的！

## 4、实现Service

先写一个IMailService接口

```java
public interface IMailService {
    void sendSimpleMailMessage(String to, String subject, String content);
}
```

实现这个接口

```java
package top.woodwhale.blog.services.impl;

import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.mail.SimpleMailMessage;
import org.springframework.mail.javamail.JavaMailSender;
import org.springframework.stereotype.Service;
import top.woodwhale.blog.services.IMailService;

@Slf4j
@Service
public class MailServiceImpl implements IMailService {

    @Autowired
    private JavaMailSender mailSender;

    @Value("${spring.mail.username}")
    private String sendFrom;

    @Override
    public void sendSimpleMailMessage(String to, String subject, String content) {
        SimpleMailMessage message = new SimpleMailMessage();
        message.setFrom(sendFrom);
        message.setTo(to);
        message.setSubject(subject);
        message.setText(content);
        try {
            mailSender.send(message);
            log.info("简单邮件发送成功");
        } catch (Exception e) {
            log.error("发送简单邮件时发生异常", e);
        }
    }
}
```

## 5、测试发送

在工程的test文件夹中进行测试

注意使用`@SpringBootTest`

```java
@SpringBootTest
public class TestMail {
    @Autowired
    private MailServiceImpl mailService;

    public static String to = "[email protected]";
    public static String subject = "test";
    public static String content = "114514";
    @Test
    public void send() {
        mailService.sendSimpleMailMessage(to,subject,content);
    }
}
```

愉快的发送，愉快的接收

![image-20220309152806675](./images/03.webp)
