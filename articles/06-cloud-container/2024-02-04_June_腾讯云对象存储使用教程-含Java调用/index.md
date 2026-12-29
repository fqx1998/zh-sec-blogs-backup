---
title: 腾讯云对象存储使用教程（含Java调用）
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/28cd0a34
published_at: '2024-02-04'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Java
- 对象存储
summary: 毕设的系统原本的文件存储是直接放在服务器里面的，每次复现图片或视频的时候都贼慢，就打算将这一块直接搬到云端上去（反正可以报销😋），加上服务器是腾讯云的，就想着直接用腾讯云的对象存储搞这个事情了。
license: 版权归原作者所有
content_hash: sha256:3689e8cf54715650c5f58f4cb6b8d476061436b08e188b2cf78a9c7a004bca53
---

> **原文标题**：腾讯云对象存储使用教程（含Java调用）
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/28cd0a34>
> **发布日期**：2024-02-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

​ 毕设的系统原本的文件存储是直接放在服务器里面的，每次复现图片或视频的时候都贼慢，就打算将这一块直接搬到云端上去（反正可以报销😋），加上服务器是腾讯云的，就想着直接用腾讯云的对象存储搞这个事情了。

## 参考链接

[🔗 站外链接，请注意甄别

使用腾讯云COS对象存储（详细流程）

零](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L3Bva2VyX3plcm8vYXJ0aWNsZS9kZXRhaWxzLzEyNTc4MDc0Nw%3D%3D)

[🔗 站外链接，请注意甄别

对象存储 快速入门-SDK 文档-文档中心-腾讯云 (tencent.com)

腾讯云](/go.html?u=aHR0cHM6Ly9jbG91ZC50ZW5jZW50LmNvbS9kb2N1bWVudC9wcm9kdWN0LzQzNi8xMDE5OQ%3D%3D)

## 1. 腾讯云对象存储

没有账号的先去创建个账号，[注册 - 腾讯云 (tencent.com)](/go.html?u=aHR0cHM6Ly9jbG91ZC50ZW5jZW50LmNvbS9yZWdpc3Rlcg%3D%3D)

### 1. 开通对象存储

`控制台`->`搜索`->`对象存储`

![](./images/01.webp)

点击开通，新用户会有时期`180天`的`50G`存储容量，底下的`新用户专享`里面有些不错的优惠，我写的时候有`1元一年50G`的存储容量

![](./images/02.webp)

### 2. 创建存储桶

依次填写好基本信息，一些增值的服务对我没啥用就没选了。

**这里的`访问权限`我设置成`公有读私有写`，因为项目要上线用的，这里的设置也要看个人需求了**

> `公有读`可能会造成收费哦

![](./images/03.webp)

![](./images/04.webp)

![](./images/05.webp)

![](./images/06.webp)

### 3. 测试

创建好存储桶后，就可以测试一下能不能用啦

![](./images/07.webp)

### 4. 创建访问密钥

`用户`->`访问管理`->`访问密钥`->`API密钥管理`

![](./images/08.webp)

这里会有高风险提示，选择`切换使用子账号密钥`，然后就`快速创建`就行

![](./images/09.webp)

![](./images/10.webp)

`访问方式`要选择`编程访问`，`用户权限`选择`QcloudCOSFullAccess`，创建好后记得要复制好信息，保存好`Id`和`Key`

![](./images/11.webp)

![](./images/12.webp)

## 2. Java API访问

### 1. 复制存储桶信息

`控制台`->`搜索`->`对象存储` ->`存储桶列表`，选择刚刚创建的存储桶

复制下面圈起的信息

![](./images/13.webp)

### 2. 引入依赖

依赖坐标可能并非最新版本，请 [单击此处](/go.html?u=aHR0cHM6Ly9tdm5yZXBvc2l0b3J5LmNvbS9hcnRpZmFjdC9jb20ucWNsb3VkL2Nvc19hcGk%3D) 获取最新版本。

```xml
<!-- 腾讯云对象存储依赖 -->
<dependency>
    <groupId>com.qcloud</groupId>
    <artifactId>cos_api</artifactId>
    <version>5.6.191</version>
</dependency>
```

### 3. 添加配置

下面的配置就是之前提到信息

- properties
- yaml

```properties
# 腾讯云对象存储配置
tencent.cos.secretId=
tencent.cos.secretKey=
tencent.cos.bucketName=
tencent.cos.region=
tencent.cos.url=
```

```yaml
# 腾讯云对象存储配置
tencent:
  cos:
    secretId:
    secretKey:
    bucketName:
    region:
```

### 4. 创建`TencentCosConfig`配置类

```java
import com.qcloud.cos.COSClient;
import com.qcloud.cos.ClientConfig;
import com.qcloud.cos.auth.BasicCOSCredentials;
import com.qcloud.cos.auth.COSCredentials;
import com.qcloud.cos.region.Region;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class TencentCosConfig {
    @Value("${tencent.cos.secretId}")
    private String secretId;

    @Value("${tencent.cos.secretKey}")
    private String secretKey;

    @Value("${tencent.cos.region}")
    private String region;

    @Bean
    public COSClient cosClient() {
        // 1 初始化用户身份信息（secretId, secretKey）。
        COSCredentials cred = new BasicCOSCredentials(this.secretId, this.secretKey);
        // 2 设置 bucket 的区域, COS 地域的简称请参照
        Region region = new Region(this.region);
        ClientConfig clientConfig = new ClientConfig(region);
        // 3 生成 cos 客户端。
        COSClient cosClient = new COSClient(cred, clientConfig);
        return cosClient;
    }
}
```

### 5. 直接注入使用

图省事就没创建`service`[doge]，自己定义返回类

```java
import com.qcloud.cos.COSClient;
import com.qcloud.cos.model.PutObjectRequest;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestPart;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import javax.validation.constraints.NotNull;
import java.io.InputStream;
import java.util.Date;

@RestController
@RequestMapping("/system/CosFile")
@RequiredArgsConstructor
@Slf4j
public class CosFileController {
    @Value("${tencent.cos.bucketName}")
    private String bucketName;

    @Value("${tencent.cos.url}")
    private String url;

    @NotNull
    private final COSClient cosClient;

    @RequestMapping("/upload")
    public String upload(@NotNull @RequestPart("file") MultipartFile file) {
        try {
            // 获得文件流
            InputStream inputStream = file.getInputStream();

            //设置文件key
            String filePath = new Date().getTime() + "@" + file.getOriginalFilename();

            // 上传文件
            cosClient.putObject(new PutObjectRequest(bucketName, filePath, inputStream, null));

            return url + "/" + filePath;
        } catch (Exception e) {
            String message = e.getMessage();
            log.error(message);
            return message;
        }
    }
}
```
