---
title: 公费生项目部署文档
author: June
blog_name: June's Blog
blog_url: https://blog.june-pj.cn/
source_url: https://blog.june-pj.cn/posts/e0d16c24
published_at: '2023-09-20'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- Docker
- 湖师大
summary: 准备工作1. 后端打包（单体）通过maven的packge或者install命令将项目打包后，将其jar包与项目的Dockerfile放在同级目录下 123456789101112131415FROM anapsix/alpine-java:8_server-jre_unlimitedMAINTAINER
  jeecgo...
license: 版权归原作者所有
content_hash: sha256:b42ff271bf18041c6ebdcbf88635bb9370dc5f10b26a2ef22c2d1b346e597773
---

> **原文标题**：公费生项目部署文档
> **作者 / 博客**：June（[June's Blog](https://blog.june-pj.cn/)）
> **原文链接**：<https://blog.june-pj.cn/posts/e0d16c24>
> **发布日期**：2023-09-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 准备工作

### 1. 后端打包（单体）

通过maven的packge或者install命令将项目打包后，将其jar包与项目的Dockerfile放在同级目录下

```dockerfile
FROM anapsix/alpine-java:8_server-jre_unlimited

MAINTAINER jeecgos@163.com

RUN ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime

RUN mkdir -p /jeecg-boot

WORKDIR /jeecg-boot

EXPOSE 8080

ADD ./jeecg-boot-module-system-2.4.5.jar ./

CMD sleep 60;java -Djava.security.egd=file:/dev/./urandom -jar jeecg-boot-module-system-2.4.5.jar
```

如图所示

![](./images/01.webp)

### 2. 前端打包

通过npm或yarn的install或packge命令打包前端工程，将生产的dist文件夹与前端的Dockerfile也放在同级目录中

```dockerfile
FROM nginx
MAINTAINER jeecgos@163.com
VOLUME /tmp
ENV LANG en_US.UTF-8
RUN echo "server {  \
                      listen       80; \
                      location ^~ /jeecg-boot { \
                      proxy_pass              http://jeecg-boot-system:8080/jeecg-boot/; \
                      proxy_set_header        Host jeecg-boot-system; \
                      proxy_set_header        X-Real-IP \$remote_addr; \
                      proxy_set_header        X-Forwarded-For \$proxy_add_x_forwarded_for; \
                  } \
                  #解决Router(mode: 'history')模式下，刷新路由地址不能找到页面的问题 \
                  location / { \
                     root   /var/www/html/; \
                      index  index.html index.htm; \
                      if (!-e \$request_filename) { \
                          rewrite ^(.*)\$ /index.html?s=\$1 last; \
                          break; \
                      } \
                  } \
                  access_log  /var/log/nginx/access.log ; \
              } " > /etc/nginx/conf.d/default.conf \
    &&  mkdir  -p  /var/www \
    &&  mkdir -p /var/www/html

ADD dist/ /var/www/html/
EXPOSE 80
EXPOSE 443
```

其中，`jeecg-boot-system`为后端项目地址，`8080`为后端端口，根据实际情况进行修改

如图所示

![](./images/02.webp)

### 3. war包部署

打包完成的warbao，与其Dockerfile放入同级文件夹下

```dockerfile
FROM tomcat:8.5

# 将 myapp.war 复制到 tomcat 的 webapps 目录
ADD gfs.war /usr/local/tomcat/webapps/

# 在容器内解压 myapp.war
RUN unzip /usr/local/tomcat/webapps/gfs.war -d /usr/local/tomcat/webapps/gfs/

# 暴露 tomcat 的默认端口 8080
EXPOSE 80

# 启动 tomcat
CMD ["catalina.sh", "run"]
```

如图所示

![](./images/03.webp)

### 4. 创建项目

在**校园网**内登录[https://harbor.hunnu.edu.cn](/go.html?u=aHR0cHM6Ly9oYXJib3IuaHVubnUuZWR1LmNu)

![](./images/04.webp)

![](./images/05.webp)

## 部署

### 1. 打包成镜像

将项目文件上传到机房服务器（**处在校园网内的设备**）

在与Dockerfile同级目录下，输入指令

```shell
docker build -t 镜像名 .

# 以后端为例
docker build -t jssj-back .
```

如图所示

镜像构建完成后，通过 `docker images` 查看镜像是否构建成功

### 2. push镜像

将该镜像进行标记

```shell
docker tag 源镜像[:tag] harbor.hunnu.edu.cn/jssj/REPOSITORY[:TAG]

# 以后端为例
docker tag jssj-back harbor.hunnu.edu.cn/jssj/jssj-back
```

再将进行推送到远程仓库

```shell
docker push harbor.hunnu.edu.cn/jssj/REPOSITORY[:TAG]

# 以后端为例
docker tag jssj-back harbor.hunnu.edu.cn/jssj/jssj-back
```

![](./images/06.webp)
