---
title: MC服务器搭建
author: St4rr
blog_name: St4rr's Blog
blog_url: https://www.blog.st4rr.top/
source_url: https://www.blog.st4rr.top/posts/9deebcb5
published_at: '2024-12-04'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- MC
- Technology
summary: 记录一下我唯一玩、最热爱的游戏MC服务器的搭建，这里使用的是MCSManager 随着使用的深入，后续会添加更多 这里使用到的：一台带有公网ip的ubuntu22.04-x64系统服务器、MCSManager面板，我们要安装的是java1.21.4-Fabric版本
  预操作先进行一些经典操作 更新软件源1apt upd...
license: 版权归原作者所有
content_hash: sha256:a944ce28c16e44a6ebf0c6a5e99b71ffefd4212675f57912931edb29b6e125ce
---

> **原文标题**：MC服务器搭建
> **作者 / 博客**：St4rr（[St4rr's Blog](https://www.blog.st4rr.top/)）
> **原文链接**：<https://www.blog.st4rr.top/posts/9deebcb5>
> **发布日期**：2024-12-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 记录一下我唯一玩、最热爱的游戏MC服务器的搭建，这里使用的是MCSManager
>
> 随着使用的深入，后续会添加更多

这里使用到的：一台带有公网ip的ubuntu22.04-x64系统服务器、[MCSManager面板](https://github.com/MCSManager/MCSManager)，我们要安装的是java1.21.4-Fabric版本

## 预操作

先进行一些经典操作

### 更新软件源

```bash
apt update
```

### 开放端口

启动防火墙，开放端口，下面我们会用到的是23333、24444和25565端口，特别要注意的是别忘了开放自己ssh所用的端口，这里我使用的是49578端口

```bash
ufw enable
ufw allow 23333/tcp 24444/tcp 25565/tcp 49578/tcp
ufw status         #检查已开放端口
```

## 安装java

由于我们要安装的是1.21.4版，因此需要安装对应的java21的环境

```bash
apt install openjdk-21-jdk
java -version      #检查是否安装成功
```

## 面板安装

### 一键安装

官方给出的一键安装方法（实测国内服务器可用）

```bash
sudo su -c "wget -qO- https://script.mcsmanager.com/setup.sh | bash"
```

![image-20241205194127608](./images/01.webp)

### 手动安装

官方给出的手动安装方法（没测过）

```bash
# Create /opt directory if not already
mkdir /opt
# Switch to /opt
cd /opt/
# Download Node.js 20.11. If you already have Node.js 16+ installed, ignore this step.
wget https://nodejs.org/dist/v20.11.0/node-v20.11.0-linux-x64.tar.xz
# Decompress Node.js source
tar -xvf node-v20.11.0-linux-x64.tar.xz
# Add Node.js to system PATH
ln -s /opt/node-v20.11.0-linux-x64/bin/node /usr/bin/node
ln -s /opt/node-v20.11.0-linux-x64/bin/npm /usr/bin/npm

# Prepare MCSM's installation directory
mkdir /opt/mcsmanager/
cd /opt/mcsmanager/

# Download MCSManager
wget https://github.com/MCSManager/MCSManager/releases/latest/download/mcsmanager_linux_release.tar.gz
tar -zxf mcsmanager_linux_release.tar.gz

# Install dependencies
./install.sh

# Please open two terminals or screens.

# Start the daemon first.
./start-daemon.sh

# Start the web interface at the second terminal or screen.
./start-web.sh

# For web access, go to http://localhost:23333/
# In general, the web interface will automatically scan and add the local daemon.
```

MCSM的启动和暂停

```bash
systemctl start mcsm-{web,daemon}
systemctl stop mcsm-{web,daemon}
```

## MC，启动！

访问23333端口，即为MCSM的面板，自己注册一个账号。

**注意：这个账号只能在这时注册一次，一旦注册成功，其用户名和密码将无法再修改！所以一定要记住账号密码！**

![image-20241205194518342](./images/02.webp)

先在[fabric的官网](https://fabricmc.net/use/server/)上下载一个服务端的核心

![image-20241205195446296](./images/03.webp)

接下来就是在面板上创建一个实例

![image-20241205195727811](./images/04.webp)

![image-20241205195802911](./images/05.webp)

![image-20241205195823300](./images/06.webp)

![image-20241205195904336](./images/07.webp)

这里的启动命令我填写的是

```bash
java -Xmx12G -server -Dfile.encoding=UTF-8 -Duser.language=zh -Duser.country=CN -jar ${ProgramName}
```

这里的`-Xmx12G`表示内存限制最大为12G，填写这个的时候根据自己的服务器实际情况来，比服务器内存小一点就行。剩下的`-Dfile.encoding=UTF-8`表示编码定义为UTF-8，`-Duser.language=zh`表示语言为中文，`-Duser.country=CN`表示国家为中国，防止后面出现乱码的问题。

![image-20241205200136679](./images/08.webp)

接下来在选择文件中上传我们刚刚下载的服务端核心，上传成功实例就会启动。

![image-20241205200644403](./images/09.webp)

接下来点击前往实例控制台，然后点击开启，等待下载一些配置，看到下面的输出即为安装成功

![image-20241205201011935](./images/10.webp)

看到说Failed to load eula.txt，往下翻，点击服务端配置文件

![image-20241205201153091](./images/11.webp)

编辑eula.txt

![image-20241205201228724](./images/12.webp)

改为是以后点击保存

![image-20241205201257796](./images/13.webp)

回到终端，再一次点击开启，看到一下输出即为启动成功

![image-20241205201510296](./images/14.webp)

至此，MC服务器已初步搭建完毕。

## 一些更多的配置

### server.properties

还是选择服务端配置文件，编辑server.properties

里面的标注其实已经很清楚了，照着按需求改就行

![image-20241205203942290](./images/15.webp)

### 模组添加

打开文件管理，找到mods文件夹，把模组放进去就行

![image-20241205212046811](./images/16.webp)
