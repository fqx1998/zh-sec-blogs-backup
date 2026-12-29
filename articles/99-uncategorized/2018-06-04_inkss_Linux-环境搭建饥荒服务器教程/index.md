---
title: Linux 环境搭建饥荒服务器教程
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/8fafff0e
published_at: '2018-06-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Steam
- 饥荒
- Linux
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 预告：饥荒联机版即将上线啦，欢迎各位围观，吼吼吼~ 本文章分为两部分，一部分备份记录 DST 的搭建，另一部分记录游戏订阅信息~ 服务器订阅至 2022/11 月，可放心食用且性能尚可，不用像当初那样抠抠搜搜的使用啦~
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:f66468a1c46e02567c177c354520b50607463d05c62831330ea5c26b0ef46203
---

> **原文标题**：Linux 环境搭建饥荒服务器教程
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/8fafff0e>
> **发布日期**：2018-06-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

预告：饥荒联机版即将上线啦，欢迎各位围观，吼吼吼~

本文章分为两部分，一部分备份记录 DST 的搭建，另一部分记录游戏订阅信息~

服务器订阅至 2022/11 月，可放心食用且性能尚可，不用像当初那样抠抠搜搜的使用啦~

## 一、饥荒联机版搭建

大致的流程是这样的：

![](./images/01.png)

- 1.安装 SteamCMD
- 2.安装饥荒服务端
- 3.解决依赖
- 4.上传配置文件
- 5.定制启动脚本

- **新建目录 steamcmd**

此目录用于 steam 程序的安装目录。

```sh
mkdir ~/steamcmd
```

- **下载 SteamCMD 安装文件**

```sh
wget -P ~/steamcmd https://steamcdn-a.akamaihd.net/client/installer/steamcmd_linux.tar.gz
```

- **解压压缩包**

```sh
cd ~/steamcmd
```

```sh
tar -xvzf ~/steamcmd/steamcmd_linux.tar.gz
```

- **启动 steamcmd**

```sh
./steamcmd.sh
```

- **使用公共账户登录 Steam**

```sh
login anonymous
```

- **指定游戏文件的安装目录**

```sh
force_install_dir ../dstserver
```

- **安装饥荒服务端**

```sh
app_update 343050 validate
```

- **退出 Steam 客户端**

```sh
quit
```

- **CentoS 依赖安装**

```sh
sudo yum install libcurl.i686
```

- **跳转到 DST /bin 目录**

```sh
cd ~/dstserver/bin/lib32
```

- **链接组件**

```sh
ln -s /usr/lib/libcurl.so.4 libcurl-gnutls.so.4
```

- **上传 MOD 订阅文件**

```sh
cd ~/dstserver/mods
```

```lua
ServerModSetup("362175979") -- Wormhole Marks        标记相联通的虫洞
ServerModSetup("378160973") -- Global Positions      小地图显示玩家位置 共享地图发现
ServerModSetup("385006082") -- DST Path Lights       路径灯在黄昏时开启，在黎明时关闭
ServerModSetup("396822875") -- Spike Trap            增加两个陷阱
ServerModSetup("444235588") -- Deluxe Campfires      豪华营火 增加燃烧时间
ServerModSetup("458940297") -- FFood Values          显示食物价值
ServerModSetup("462434129") -- Restart               #重生 #复活 #自杀 Y:公聊 U:私聊
ServerModSetup("623286817") -- Free transplant       移植无需施肥
ServerModSetup("661253977") -- Don't Drop Everything 死亡不掉落
ServerModSetup("663554209") -- Magic Freezer         更大个的冰箱 无损
ServerModSetup("666155465") -- Show Me               鼠标显示更多信息
ServerModSetup("659459255") -- Mandrake Tree         生成萤火虫
ServerModSetup("714712361") -- Starting NovicePacks  小橘子的新手礼包
ServerModSetup("785295023") -- Super Wall DST        超级墙DST 无敌的超级墙、自动门、栅栏和栅栏门
ServerModSetup("786556008") -- 45 Inventory Slots    45个格子
ServerModSetup("1216718131") -- 防卡两招              防卡两招
ServerModSetup("1301033176") -- Chinese Language     中文语言包 汉化了人物台词
ServerModSetup("1463539363") -- Automatic Gardener   自动园丁
ServerModSetup("1510231311") -- 人物 Ringo
ServerModSetup("1548459642") -- 人物 Hachi
ServerModSetup("1592689346") -- 人物 花花
ServerModSetup("1418746242") -- 汉化增强 Chinese++ (含中文高清字体)
ServerModSetup("572538624") --  Chinese Plus 中文汉化增强
ServerModSetup("367546858") --  Chinese Language Pack 中文语言包
```

- **上传存档配置文件**

```sh
mkdir -p ~/.klei/DoNotStarveTogether
```

- 上传存档文件至本目录，从本地饥荒客户端拿出的文件其实还是需要配置补充一番的。
- 配置补全环境可参考: [Linux 环境搭建饥荒服务器教程-配置饥荒服务端](/article/game/77face98.html#%E4%BA%94%E3%80%81%E9%85%8D%E7%BD%AE%E9%A5%A5%E8%8D%92%E6%9C%8D%E5%8A%A1%E7%AB%AF-%EF%BC%88%E4%BA%8C%EF%BC%89)
- 实际操作体验可参考: [Ubuntu Server 搭建饥荒联机版服务端](/link.html?target=https://cloud.tencent.com/developer/labs/lab/10382)

- **创建启动脚本**

```sh
cd ~ && touch startDST.sh
```

```sh
#!/bin/bash
steamcmd_dir="$HOME/steamcmd"
install_dir="$HOME/dstserver"
dontstarve_dir="$HOME/.klei/DoNotStarveTogether"
cluster_name="Cluster_1"

cd "$steamcmd_dir" || fail "Missing $steamcmd_dir directory!"
cd "$install_dir/bin" || fail

run_shared=(./dontstarve_dedicated_server_nullrenderer)
run_shared+=(-console)
run_shared+=(-cluster "$cluster_name")
run_shared+=(-monitor_parent_process $$)

"${run_shared[@]}" -shard Caves  | sed 's/^/Caves:  /' &
"${run_shared[@]}" -shard Master | sed 's/^/Master: /'
```

- **添加执行权限**

```sh
chmod u+x ./startDST.sh
```

## 二、服务器信息

Don’t Starve Together

服务器名称：inkss 服务器密码：inkss.cn

额外添加了三个人物

[![饥荒](./images/02.webp)](https://cdn.jsdelivr.net/gh/inkss/inkss-cdn@main/img/article/20-07@DSTGame/image-20200718164133476.avif)饥荒
