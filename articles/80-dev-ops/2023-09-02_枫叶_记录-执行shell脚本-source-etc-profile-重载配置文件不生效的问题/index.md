---
title: 记录：执行shell脚本'source /etc/profile'重载配置文件不生效的问题
author: 枫叶
blog_name: 枫叶
blog_url: https://blog.aqcoder.cn/
source_url: https://blog.aqcoder.cn/posts/e62374d9
published_at: '2023-09-02'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- shell
summary: 在折腾服务器时，作者自己编写脚本来安装各种环境。其中一个示例脚本是用于安装node环境。每次执行完脚本后，可以看到node的版本号，但手动运行"node -v"命令却失败。通过搜索，作者发现是因为在执行脚本时使用了"sh install-node.sh"，导致子shell无法修改父shell的环境变量。解决方法是使用"...
license: 版权归原作者所有
content_hash: sha256:28e99d78b5730280fa0f19382c3e25d06d96aba3d0bbcb3330f91c91432f9b4a
---

> **原文标题**：记录：执行shell脚本'source /etc/profile'重载配置文件不生效的问题
> **作者 / 博客**：枫叶（[枫叶](https://blog.aqcoder.cn/)）
> **原文链接**：<https://blog.aqcoder.cn/posts/e62374d9>
> **发布日期**：2023-09-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

在折腾服务器时我会自己安装一些环境，例如jdk,mysql,redis,node,docker等，这些环境我一般是自己制作一个脚本来执行它，例如node环境安装脚本：

```shell
yum install -y tar make
if type node >/dev/null 2>&1; then
  echo 'node 已安装'
else
  echo 'node 未安装'
fi
echo "----------------------------------start yum install node -----------------------------"
wget https://nodejs.org/dist/v16.14.0/node-v16.14.0-linux-x64.tar.gz
tar -xvf node-v16.14.0-linux-x64.tar.gz
mv node-v16.14.0-linux-x64 /usr/local/node

#删除配置文件中原有的环境变量
sed -ie '/NODE_HOME/d' /etc/profile
sed -ie '/cnpm/d' /etc/profile

#修改node的环境变量，直接写入配置文件
echo "export NODE_HOME=/usr/local/node" >>/etc/profile
echo "export PATH=\$NODE_HOME/bin:\$PATH" >>/etc/profile

source /etc/profile

npm install -g cnpm
echo "export PATH=/usr/local/node/lib/node_moudles/cnpm/bin:$PATH" >>/etc/profile
source /etc/profile

node -v
npm -v
cnpm -v
echo "----------------------------------yum install node success -----------------------------"
```

每次执行完也都能看到node的版本，但自己手动`node -v`就不能执行成功提示`-bash: node: command not found`，每次都要检查脚本是否有问题，误打误撞运行了source /etc/profile，就又成功安装环境，显示版本号了，后面也就不理了。这些天又出现这样的问题，我想是时候找一找根源了。

## 搜索问题

我在必应上搜索了：为什么sh脚本修改的配置文件不能source，回车就看到了类似问题的答案了：

![为什么sh脚本修改的配置文件不能source](./images/01.webp)

原文：[解决shell脚本中”source /etc/profile”重载配置文件不生效的问题-腾讯云开发者社区-腾讯云](https://cloud.tencent.com/developer/article/2161545)

## 找到原因了

是因为我使用了`sh install-node.sh`来执行脚本，这样当前shell进程会分出一个子shell进行来执行node环境安装脚本

**子shell只能继承父shell环境变量，不能修改父shell的环境变量**

这也是为什么我可以在`sh install-node.sh`能看到`node -v` 的版本号，而自己打`node -v` 提示 `command not found`

## 解决

**source install-node.sh**

凡是脚本中使用`source /etc/profile`，就要使用命令**source install-node.sh**执行

## 参考文章

[解决shell脚本中”source /etc/profile”重载配置文件不生效的问题-腾讯云开发者社区-腾讯云](https://cloud.tencent.com/developer/article/2161545)
