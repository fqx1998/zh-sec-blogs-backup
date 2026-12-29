---
title: 基于frps和http代理搭建的内网穿透
author: 2hi5hu
blog_name: 2hi5hu's Blog
blog_url: https://2hi5hu.cn/
source_url: https://2hi5hu.cn/posts/frps-intranet-proxy
published_at: '2024-12-09'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: 前言 emm因为学校里有一些服务必须用到校园网才能访问，而我有时候可能会长时间不在学校（回家啊出去玩什么的），这时候要访问这些内网服务就很麻烦~~（包括我们实验室的靶场也需要校园网西八）~~，本科期间我的舍友搭了个内网穿透，通过在浏览器中搭载一个proxy
  SwitchyOmega插件设置我们搭建好的代理服务器后，即可...
license: 版权归原作者所有
content_hash: sha256:70d03e301a8809e36a5133d5fd2de5286f05a6238d7b20ec4c9d657bf18fe3f6
---

> **原文标题**：基于frps和http代理搭建的内网穿透
> **作者 / 博客**：2hi5hu（[2hi5hu's Blog](https://2hi5hu.cn/)）
> **原文链接**：<https://2hi5hu.cn/posts/frps-intranet-proxy>
> **发布日期**：2024-12-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

emm因为学校里有一些服务必须用到校园网才能访问，而我有时候可能会长时间不在学校（回家啊出去玩什么的），这时候要访问这些内网服务就很麻烦~~（包括我们实验室的靶场也需要校园网西八）~~，本科期间我的舍友搭了个内网穿透，通过在浏览器中搭载一个`proxy SwitchyOmega`插件设置我们搭建好的代理服务器后，即可在浏览器中访问我们想要访问的内网服务了，因此这次我也照葫芦画瓢自己搭一个内网穿透。

## 知识点

**frps、socks5、http代理、云服务器、防火墙、内网穿透**

## 搭建过程

### ①前期准备

- 本实验方案需要用到一台有公网ip的云服务器（租vps一般都会有公网ip的）和一台连接了内网的设备，我这里用的是一台华为云Flexus云服务的vps和一台小工控机（就是前面做软路由用到的J1900）。**VPS的系统版本是CentOS 8.2，工控机的系统版本是Ubuntu 22.04.4**

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压

  这里用到的frp版本为0.44.0（有更高的版本，但新的版本配置语法改动较大，比较麻烦），可以在这里：https://github.com/fatedier/frp/releases
  获取对应的版本，然后放到vps和本地设备中，进行解压
  token = xxx # frp客户端连接时的密码，可以自行调整

  获取对应的版本，然后放到vps和本地设备中，进行解压
  token = xxx # frp客户端连接时的密码，可以自行调整
  dashboard_pwd = xxx # web界面的登录密码，可以自行调整
  authentication_method = token # 认证方法
  token = xxx # frp客户端连接时的密码，可以自行调整
  dashboard_pwd = xxx # web界面的登录密码，可以自行调整
  authentication_method = token # 认证方法
  token = xxx # frp客户端连接时的密码，可以自行调整
  dashboard_pwd = xxx # web界面的登录密码，可以自行调整
  ./frps -c ./frps.ini # 可以在最后面加个&实现后台运行
  token = xxx # frp客户端连接时的密码，可以自行调整
  dashboard_pwd = xxx # web界面的登录密码，可以自行调整
  ./frps -c ./frps.ini # 可以在最后面加个&实现后台运行

运行后显示如下则代表成功启动
dashboard_pwd = xxx # web界面的登录密码，可以自行调整

![image-20241210204059926](./images/01.webp)

./frps -c ./frps.ini # 可以在最后面加个&实现后台运行

````bash
配置完成后，将frps设置为系统服务
```python
新建frps服务配置文件
vim /etc/systemd/system/frps.service
运行后显示如下则代表成功启动
# 配置如下

[Unit]
Description=FRPS Server
After=network.target

[Service]
Type=simple
ExecStart=/root/data/frp/frp_0.44.0_linux_amd64/frps -c /root/data/frp/frp_0.44.0_linux_amd64/frps.ini
Restart=on-failure
StandardOutput=append:/var/log/frps.log  # 将标准输出至/var/log/frps.log
StandardError=append:/var/log/frps.log   # 将错误输出至/var/log/frps.log

[Install]
WantedBy=multi-user.target
````

配置完成后重新加载服务daemon，开启frps服务

```python
systemctl daemon-reload
systemctl start frps
systemctl status frps
```

[common]

![image-20241210204059926](./images/01.webp)

./frps -c ./frps.ini # 可以在最后面加个&实现后台运行
token = ikaros1264 # frp客户端连接时的密码，可以自行调整
运行后显示如下则代表成功启动

server_addr = xxx.xxx.xxx.xxx # 云服务器的公网IP
authentication_method = token # 认证方式
server_port = 7000 # 配置的frp的服务端口
token = xxx # 配置的frp的连接密码
dashboard_user = 2hi5hu # web界面的登录账户，可以自行调整
运行后显示如下则代表成功启动

local_ip = 127.0.0.1 # 本机的内网IP地址
local_port = 22 # ssh的端口
server_port = 7000 # 配置的frp的服务端口
token = xxx # 配置的frp的连接密码

```
运行后显示如下则代表成功启动
local_ip = 127.0.0.11	# 本机的内网IP地址
local_port = 3389		# rdp的端口
local_port = 22			# ssh的端口
server_port = 7000		# 配置的frp的服务端口
token = xxx		# 配置的frp的连接密码

remote_port = 6000		# http的代理端口
plugin = http_proxy		# 使用http代理的插件
local_port = 3389		# rdp的端口
local_port = 22			# ssh的端口
server_port = 7000		# 配置的frp的服务端口
token = xxx		# 配置的frp的连接密码
```

./frpc -c ./frpc.ini #可以在最后面加个&实现后台运行
plugin = http_proxy # 使用http代理的插件
local_port = 3389 # rdp的端口
local_port = 22 # ssh的端口
server_port = 7000 # 配置的frp的服务端口
运行后显示如下则代表成功启动，成功连接上服务端
token = xxx # 配置的frp的连接密码

![image-20241210204243041](./images/02.webp)

配置完成后，将frpc设置为系统服务

```python
新建frpc服务配置文件
vim /etc/systemd/system/frpc.service

# 配置如下

[Unit]
Description=FRPC Server
After=network.target

[Service]
Type=simple
ExecStart=/root/data/frp/frp_0.44.0_linux_amd64/frpc -c /root/data/frp/frp_0.44.0_linux_amd64/frpc.ini
Restart=on-failure
StandardOutput=append:/var/log/frpc.log  # 将标准输出至/var/log/frpc.log
StandardError=append:/var/log/frpc.log   # 将错误输出至/var/log/frpc.log

[Install]
WantedBy=multi-user.target
```

配置完成后重新加载服务daemon，开启frpc服务

```python
systemctl daemon-reload
systemctl start frpc
systemctl status frpc
```

./frpc -c ./frpc.ini #可以在最后面加个&实现后台运行
plugin = http_proxy # 使用http代理的插件
local_port = 3389 # rdp的端口
local_port = 22 # ssh的端口
这时就可以访问内网的服务啦（校园网的服务之类的）
server_port = 7000 # 配置的frp的服务端口
运行后显示如下则代表成功启动，成功连接上服务端

token = ikaros1264 # 配置的frp的连接密码

![image-20241210204243041](./images/02.webp)

```bash
+ 插件用Socks5好像不能成功代理，暂时不太清楚是为什么，有可能是因为google浏览器中`SwitchyOmega`插件本身不支持Socks5代理
+ 持久化做的有点问题，一关finalshell ftp服务就会断，暂时不知道为啥，到时候要处理一下

./frpc -c ./frpc.ini	#可以在最后面加个&实现后台运行
plugin = http_proxy		# 使用http代理的插件
local_port = 3389		# rdp的端口
local_port = 22			# ssh的端口
这时就可以访问内网的服务啦（校园网的服务之类的）
token = ikaros1264
运行后显示如下则代表成功启动，成功连接上服务端

![image-20241210204243041](./images/02.webp)
[ssh]
+ 插件用Socks5好像不能成功代理，暂时不太清楚是为什么，有可能是因为google浏览器中`SwitchyOmega`插件本身不支持Socks5代理
+ 持久化做的有点问题，一关finalshell ftp服务就会断，暂时不知道为啥，到时候要处理一下

./frpc -c ./frpc.ini	#可以在最后面加个&实现后台运行
plugin = http_proxy		# 使用http代理的插件
local_port = 3389		# rdp的端口
remote_port = 20022
这时就可以访问内网的服务啦（校园网的服务之类的）

运行后显示如下则代表成功启动，成功连接上服务端

[rdp]
![image-20241210204243041](./images/02.webp)
type = tcp
+ 插件用Socks5好像不能成功代理，暂时不太清楚是为什么，有可能是因为google浏览器中`SwitchyOmega`插件本身不支持Socks5代理
+ 持久化做的有点问题，一关finalshell ftp服务就会断，暂时不知道为啥，到时候要处理一下

./frpc -c ./frpc.ini	#可以在最后面加个&实现后台运行
plugin = http_proxy		# 使用http代理的插件
remote_port = 23389

这时就可以访问内网的服务啦（校园网的服务之类的）
[http_proxy]
运行后显示如下则代表成功启动，成功连接上服务端

type = tcp
![image-20241210204243041](./images/02.webp)
remote_port = 6000
+ 插件用Socks5好像不能成功代理，暂时不太清楚是为什么，有可能是因为google浏览器中`SwitchyOmega`插件本身不支持Socks5代理

./frpc -c ./frpc.ini	#可以在最后面加个&实现后台运行
```

配置好后执行下面的命令
这时就可以访问内网的服务啦（校园网的服务之类的）

运行后显示如下则代表成功启动，成功连接上服务端

```bash
![image-20241210204243041](./images/02.webp)
./frpc -c ./frpc.ini
+ 插件用Socks5好像不能成功代理，暂时不太清楚是为什么，有可能是因为google浏览器中`SwitchyOmega`插件本身不支持Socks5代理
```

这时就可以访问内网的服务啦（校园网的服务之类的）

最后在omega中配置好即可实现内网穿透

![image-20241209212720291](./images/03.webp)

- 插件用Socks5好像不能成功代理，暂时不太清楚是为什么，有可能是因为google浏览器中`SwitchyOmega`插件本身不支持Socks5代理

### ③遇到的问题

- 客户端连接不上服务端，显示连接超时——配置vps的安全组，将用到的端口都开放，并且要在vps里开放防火墙的用到的端口（只配置安全组不行一样会超时）
