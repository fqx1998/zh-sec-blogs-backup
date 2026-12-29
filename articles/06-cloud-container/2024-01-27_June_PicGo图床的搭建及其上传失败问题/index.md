---
title: PicGo图床的搭建及其上传失败问题
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/381bef64
published_at: '2024-01-27'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- 对象存储
- PicGo
- 图床
summary: 之前用的是GitHub+PicGo的图床，但是我博客图片总是加载的很慢，在听取同学的建议后，打算用GitLab搭一个，现在又转战腾讯云
license: 版权归原作者所有
content_hash: sha256:148267ce3fdc12cf0dd103a9f753f2edd62381e825a54b87b89f80a7fe39df33
---

> **原文标题**：PicGo图床的搭建及其上传失败问题
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/381bef64>
> **发布日期**：2024-01-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

​ 之前用的是GitHub+PicGo的图床，但是我博客图片总是加载的很慢，在听取同学的建议后，打算用GitLab搭一个

## 1. 搭建GitLab图床

​ 如果没有GitLab账号的话，可以用outlook邮箱注册一个。

### 参考链接

[🔗 站外链接，请注意甄别

picgo + gitlab/jihulab 搭建国内可流畅访问的图床和视频床

知乎](/go.html?u=aHR0cHM6Ly96aHVhbmxhbi56aGlodS5jb20vcC81MzA4MjQ5NTg%3D)

### 1. 创建仓库

创建一个空白项目，一定要公开，url选择`用户`即可

![](./images/01.webp)

![](./images/02.webp)

### 2. 添加令牌

进到项目主页，点击`设置`->`通用`，复制`项目ID`，等会有用。

![](./images/03.webp)

![](./images/04.webp)

然后再点击`设置`->`访问令牌`->`添加新令牌`，**添加的新令牌一定要保存好**，如果丢了就按步骤重新创建

![](./images/05.webp)

![](./images/06.webp)

### 3. 连接PicGo

没有的自行下载：[Releases · Molunerfinn/PicGo (github.com)](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL01vbHVuZXJmaW5uL1BpY0dvL3JlbGVhc2Vz)

打开`插件设置`，搜索`gitlab-files`，点击安装。下载完成后会在`图床设置`里看到`gitlab flies 图片上传`，点击新增

![](./images/07.webp)

如下图所示配置好，文件名及其路径：`/img/{year}/{month}/{day}/{fileName}`

![](./images/08.webp)

到这一步就配置好了，可以丢几张图片测试一下了。

### 4. 配置Typora

打开`文件`->`偏好设置`->`图像`->`上传服务设定`，将上传服务配置完成，点击`验证图片上传选项`，测试即可

![](./images/09.webp)

## 2. 搭建腾讯云COS图床

### 参考链接

[🔗 站外链接，请注意甄别

使用腾讯云对象存储 COS + PicGo 搭建图床服务

昆吾kw](/go.html?u=aHR0cHM6Ly9jbG91ZC50ZW5jZW50LmNvbS9kZXZlbG9wZXIvYXJ0aWNsZS8yMDY3MDQz)

### 1. 创建存储桶

先进行登录[腾讯云 - 控制台 (tencent.com)](/go.html?u=aHR0cHM6Ly9jb25zb2xlLmNsb3VkLnRlbmNlbnQuY29tLw%3D%3D)，然后搜索`对象存储`。第一次使用会有优惠（六个月50G存储容量），按提示领取即可。

然后打开`存储桶列表`->`创建存储桶`

![](./images/10.webp)

因为后面需要绑定域名，而且我的域名没有备案，所以选择国外地域（中国香港地区也不需要备案）。**存储桶的访问权限为`公有读私有写`**

![](./images/11.webp)

高级可选配置中的选项按需选择即可

![](./images/12.webp)

### 2. 创建访问密钥

点击`右上角头像`->`访问管理`->`访问密钥`->`API密钥管理`，选择`切换子账号`

![](./images/13.webp)

![](./images/14.webp)

点击`快速创建`，访问方式为`编程访问`，用户权限为`QcloudCOSFullAccess`，点击创建用户。保存好密钥

![](./images/15.webp)

![](./images/16.webp)

![](./images/17.webp)

### 3. 连接`PicGo`

没有的自行下载：[Releases · Molunerfinn/PicGo (github.com)](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL01vbHVuZXJmaW5uL1BpY0dvL3JlbGVhc2Vz)

打开`PicGo`->`PicGo设置`，勾选`腾讯云COS`

![](./images/18.webp)

回到对象存储，选择刚刚创建的存储桶，点击概览，然后再回到`PicGo`

![](./images/19.webp)

点击`图床设置`->`腾讯云COS`，将上述信息填写好。AppId为Bucket后面的数字

![](./images/20.webp)

到这一步就配置好了，可以丢几张图片测试一下了。

### 4. 配置Typora

打开`文件`->`偏好设置`->`图像`->`上传服务设定`，将上传服务配置完成，点击`验证图片上传选项`，测试即可

![](./images/09.webp)

### 5. 存储桶配置

回到存储桶，进入左侧菜单的防盗链设置中。空referer设置为允许，这样Typora的图片才能加载出来。底下的Referer，把自己的域名和localhost也添加上

![](./images/21.webp)

 绑定二级域名（未备案）

打开左侧菜单，进入`自定义源站域名`，点击`添加域名`

![](./images/22.webp)

选择`自定义域名`，填入二级域名，去自己的域名商添加解析，类型选择`CNAME`，记录值就是我打码的内容

![](./images/23.webp)

添加完后就像下面一样，HTTPS证书显示未上传

![](./images/24.webp)

未上传证书的话，你用二级域名访问图片的时候会有警告

![](./images/25.webp)

这时候点击旁边的`绑定证书`，然后去申请一个免费的证书

![](./images/26.webp)

点击`申请免费证书`

![](./images/27.webp)

我图省事，用的是`自动DNS验证`，不用自己去解析了

![](./images/28.webp)

因为是自动的，就不需要再去解析了

![](./images/29.webp)

- 非腾讯云域名
- 腾讯云域名

返回列表后，点击`下载`，下载`其他`和`根证书`，下载好后解压，文件可以用`VSCode`打开

![](./images/30.webp)

返回`自定义源站域名`->`绑定证书`，选择`新上传证书`。`证书内容`为`根证书`里的内容，`密钥内容`为`其他`里后缀`pem`的文件内容。依次填入后点击确定即可

![](./images/31.webp)

添加完成后返回`自定义源站域名`->`绑定证书`，选择`已托管证书`，选择刚刚添加的证书即可

![](./images/32.webp)

添加完证书就可以了，不过要等段时间证书才能认证好

![](./images/33.webp)

## 3. PicGo推荐插件

### 1. super-prefix

这款插件能按时间重命名上传的路径和名称

[🔗 站外链接，请注意甄别

picgo-plugin-super-prefix: A PicGo plugin for elegant file name prefix

gclove](/go.html?u=aHR0cHM6Ly9naXRodWIuY29tL2djbG92ZS9waWNnby1wbHVnaW4tc3VwZXItcHJlZml4)

![](./images/34.webp)

### 2. webp

![](./images/35.webp)

## 4. 上传失败问题

### 1. Token过期

![](./images/36.webp)

#### 解决方案

先去看`Picgo`的日志文件，在`C:\Users\June\AppData\Roaming\picgo`目录下，找到`picgo.log`文件，看到下面的错误。

看到报错`Unauthorized`，发现没授权，于是就去仓库看`token`

![](./images/37.png)

因为`token`不是永久的，所以会过期，按上面教程重新创建后再修改`Picgo`的配置就行了

### 2. 网络问题

最近在用GitLab＋PicGo搭建的图床时，总是上传失败，开了魔法也不行。

![](./images/38.webp)

#### 参考链接

[🔗 站外链接，请注意甄别

Picgo+Github图床时候上传报错：Error connect ETIMEDOUT 20.205.243.168443n at TCPConnectWrap.afterConnect_error: connect etimedout 20.205.243.168:443

CSDN博客](/go.html?u=aHR0cHM6Ly9ibG9nLmNzZG4ubmV0L20wXzczMTI5NTA0L2FydGljbGUvZGV0YWlscy8xMzIzOTQ0MDM%3D)

#### 解决方案

设置PicGo代理地址，`PicGo设置`->`设置代理和镜像地址`->`上传代理`，输入`http://127.0.0.1:7890`

![](./images/39.webp)

![](./images/40.webp)

### 题外话

我在访问图片的时候一直在加载，解决方法：`win + i`->`网络和Internet`->`代理`->`手动设置代理`，打开`使用代理服务器`即可。

![](./images/41.webp)

## 5. 小技巧

有多台设备的时候，配置的`key`可能没有保存，这时候可以打开已配置设备的`C:\Users\你的用户\AppData\Roaming\picgo`，打开`data.json`，找到对应的图床配置就行了
