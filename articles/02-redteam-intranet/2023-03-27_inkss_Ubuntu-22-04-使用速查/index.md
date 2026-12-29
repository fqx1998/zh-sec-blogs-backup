---
title: Ubuntu 22.04 使用速查
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/61d658fc
published_at: '2023-03-27'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Shell
- Ubuntu
- Linux
- GPG
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文是 Ubuntu 22.04 的使用速查指南，涵盖基础设置（如双系统时差、网络代理、Shell 替换等）、应用安装（中州韵输入法、系统快照工具等）、桌面扩展推荐及美化（主题、图标、光标设置等），并提供相关配置命令与操作步骤。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:44e3c39eeb02b86dfb5a445e70b7d0caa55d2179314108e2be3e13d3752a585b
---

> **原文标题**：Ubuntu 22.04 使用速查
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/61d658fc>
> **发布日期**：2023-03-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、基础

### 1. 双系统时差问题

- Windows 下管理员身份终端执行：

```powershell
Reg add HKLM\SYSTEM\CurrentControlSet\Control\TimeZoneInformation /v RealTimeIsUniversal /t REG_DWORD /d 1
```

- Linux 终端下执行：

```shell
timedatectl set-local-rtc 1 --adjust-system-clock
```

提示：**两种方案二选一**。

### 2. 网络联通性问题

Clash for windows 有 Linux 打包，下载对应版本即可：[Releases](https://github.com/Fndroid/clash_for_windows_pkg/releases) 。

设置-网络-网络代理-手动： HTTP 代理/Socks 主机： `127.0.0.1` `7890`

### 3. 终端下 Github 拒绝连接

利用 [whatsmydns](/link.html?target=https://www.whatsmydns.net/) 检查 `raw.githubusercontent.com` 的解析地址。

修改该域名的 hosts 解析：

```shell
sudo gedit /etc/hosts
```

```
185.199.110.133 raw.githubusercontent.com
```

### 4. 替换默认 Shell

将默认的 Bash 替换为 Zsh, oh-my-zsh 。

```shell
sudo apt install git zsh
sh -c "$(wget -O- https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
chsh -s /usr/bin/zsh
```

提示：切换没有生效可以重启。

### 5. 替换 deb 包安装器

还在为环境依赖犯愁吗，那么替换 `dpkg` 命令为 `gdebi` 吧。

```shell
sudo apt install gdebi
```

### 6. 恢复已拥有的 SSH 密钥

将相关文件拷贝到 `~/.ssh/` 目录中，调整相关文件的权限。

```shell
chmod 700 ~/.ssh
```

目录权限表

| 目录 | 文件 | 权限 |
| --- | --- | --- |
| .ssh |  | 700 |
|  | authorized_keys | 600 |
|  | id_rsa / id_ed25519 | 600 |
|  | id_rsa.pub / id_ed25519.pub | 644 |

### 7. 恢复已拥有的 GPG 密钥

在密钥文件处打开终端，假设文件为 `gpg-private.key` ：

```shell
gpg --import gpg-private.key
```

配置密钥并开启全局签名验证

```shell
➜  ~ git config --global user.signingkey xxxxxxxxxxxxxxxx
➜  ~ git config --global commit.gpgsign true
```

### 8. 解决可能的语言翻译不全

移步到 **所有软件**→**设置**→**区域和语言**→**管理已安装的语言** ，完成语言列表的更新。

### 9. 中文环境下调整目录为英文

为了便于终端下进出目录；在弹出页面点击更新名称，记得勾选 *Don’t ask me again.*

```shell
export LANG=en_US
xdg-user-dirs-gtk-update
export LANG=zh_CN
```

## 二、应用

### 1. 中州韵输入法

```shell
sudo apt install ibus-rime
```

```shell
gedit ~/.config/ibus/rime/build/default.yaml
```

在文件中查找 `schema_list`，将 `luna_pinyin_simp` 提到最前列，最后重新部署即可。

提示：搜狗和百度输入法有基于 Fcitx 方案的中文输入法，可自行尝试。

提示：百度输入法提供的安装包中有一份相当详细的安装文档，如需使用可去查阅。

### 2. 应用启动器

[Albert](/link.html?target=https://albertlauncher.github.io/)，产品定位类似于 Utools(*支持 Ubuntu*)，更轻量，萝卜白菜各有所爱。

```shell
echo 'deb http://download.opensuse.org/repositories/home:/manuelschneid3r/xUbuntu_22.10/ /' | sudo tee /etc/apt/sources.list.d/home:manuelschneid3r.list
curl -fsSL https://download.opensuse.org/repositories/home:manuelschneid3r/xUbuntu_22.10/Release.key | gpg --dearmor | sudo tee /etc/apt/trusted.gpg.d/home_manuelschneid3r.gpg > /dev/null
sudo apt update
sudo apt install albert
```

### 3. 图形化应用图标管理软件

相比于终端/文本编辑器，Arronax 的图形化界面使用更方便。

```shell
sudo add-apt-repository ppa:diesch/stable
sudo apt update
sudo apt install arronax
```

- 另一方案：官网下载安装包安装 [Arronax-Download](/link.html?target=https://www.florian-diesch.de/software/arronax/#download) 。

### 4. 系统快照备份恢复

[Timeshift](https://github.com/linuxmint/timeshift)：为作死的你提供一份回滚能力。

```shell
sudo apt install timeshift
```

### 5. 提供原生支持国产软件

- [微信](/link.html?target=https://www.ubuntukylin.com/applications/106-cn.html)：来源优麒麟商店，没有托盘，无法后台。
- [QQ](/link.html?target=https://im.qq.com/linuxqq/download.html)：全新重构，各项功能可正常使用，点个赞。
- [QQ 音乐](/link.html?target=https://y.qq.com/download/download.html)：功能上和 Windwos 版本类似。

  - Ubuntu 22.04 目前打开崩溃，修改启动命令去掉沙盒。

    ```shell
    sudo gedit /usr/share/applications/qqmusic.desktop
    ```

    ```
    Exec=/opt/qqmusic/qqmusic --no-sandbox %U
    ```
  - （说来搞笑，最先支持的网易云反而在官网把 Linux 应用的下载链接去掉了）
- [腾讯视频](/link.html?target=https://v.qq.com/download.html#Linux)：腾讯视频 Linux 客户端，其实网页看也不是说不可以。
- [WPS](/link.html?target=https://www.wps.cn/product/wpslinux)：2019 版本，满足轻度办公，另 PDF 可以使用 [福昕阅读器](/link.html?target=https://www.foxitsoftware.cn/downloads/)。
- [CAJViewer](/link.html?target=http://cajviewer.cnki.net/download.html)：支持 CAJ、PDF、KDH、NH、CAA、TEB 文件类型。
- [百度网盘](/link.html?target=https://pan.baidu.com/download#linux)：在限速这块儿，是不分平台拿捏的死死的。
- [坚果云](/link.html?target=https://www.jianguoyun.com/s/downloads)：同步盘，价格不菲，优势是速度很快。
- [钉钉](/link.html?target=https://www.dingtalk.com/download?source=1121&isLite=0#/)：钉钉 Linux 版本客户端。
- [有道](/link.html?target=http://cidian.youdao.com/multi.html)：有道词典 Linux 版。
- [Xmind](/link.html?target=https://xmind.cn/download/)：思维导图。

## 三、桌面

```shell
sudo apt install chrome-gnome-shell
```

---

[GNOME Shell](/link.html?target=https://extensions.gnome.org/) [[1]](#fn1)扩展推荐及介绍：

- [Add to Desktop](/link.html?target=https://extensions.gnome.org/extension/3240/add-to-desktop/)：在概览页面中的应用增加添加到桌面的右键菜单；
- [Application Volume Mixer](/link.html?target=https://extensions.gnome.org/extension/3499/application-volume-mixer/)：在系统菜单位置添加控制不同应用的音量大小输出按钮；
- [ArcMenu](/link.html?target=https://extensions.gnome.org/extension/3628/arcmenu/)：在面板处添加应用菜单功能，可实现多种样式的菜单，比如 Windows11 风格；
- [Autohide Battery](/link.html?target=https://extensions.gnome.org/extension/595/autohide-battery/)：根据设置电池电量的大小决定是否隐藏面板处的电池图标显示；
- [Big Avatar](/link.html?target=https://extensions.gnome.org/extension/3488/big-avatar/)：在系统菜单位置添加用户头像，点击可执行所设定的功能；
- [Bluetooth battery indicator](/link.html?target=https://extensions.gnome.org/extension/3991/bluetooth-battery/)：在面板处添加显示蓝牙设备剩余电量的图标；
- [Bluetooth Quick Connect](/link.html?target=https://extensions.gnome.org/extension/1401/bluetooth-quick-connect/)：在系统菜单位置添加快速链接蓝牙设备的选项；
- [Blur my Shell](/link.html?target=https://extensions.gnome.org/extension/3193/blur-my-shell/)：为面板/概览/Dash/应用/锁屏/截图等添加毛玻璃特效[[2]](#fn2)；
- [Burn My Windows](/link.html?target=https://extensions.gnome.org/extension/4679/burn-my-windows/)：为窗口添加超级超级超级炫酷打开/关闭动画；
- [Caffeine](/link.html?target=https://extensions.gnome.org/extension/517/caffeine/)：在面板处添加一个动态控制屏幕挂起和锁屏的开关；
- [Clipboard Indicator](/link.html?target=https://extensions.gnome.org/extension/779/clipboard-indicator/)：在面板处添加一个剪切板指示器，能否存储历史复制数据；
- [Color App Menu Icon for GNOME 40+](/link.html?target=https://extensions.gnome.org/extension/5473/color-app-menu-icon-for-gnome-40/)：使面板的应用菜单处图标显示为常规图标[[3]](#fn3)；
- [Coverflow Alt-Tab](/link.html?target=https://extensions.gnome.org/extension/97/coverflow-alt-tab/)：替换 `Alt` + `Tab` 切换窗口时的动画效果及显示内容；
- [Customize IBus](/link.html?target=https://extensions.gnome.org/extension/4112/customize-ibus/)：为基于 IBus 的输入法添加自定义外观/行为/托盘/指示器等设置；
- [Dash to Dock](/link.html?target=https://extensions.gnome.org/extension/307/dash-to-dock/)：将概览页面的 Dash 调整为 Dock 使用，可固定于左侧/底部；
- [Dash to Panel](/link.html?target=https://extensions.gnome.org/extension/1160/dash-to-panel/)：将概览页面的 Dash 调整到面板，另可调整面板处图标位置等[[4]](#fn4)；
- [Desktop Icons NG (DING)](/link.html?target=https://extensions.gnome.org/extension/2087/desktop-icons-ng-ding/)：为桌面图标添加控制功能，可设置图标显示/位置等功能；
- [Extension List](/link.html?target=https://extensions.gnome.org/extension/3088/extension-list/)：在面板处添加一个控制所有 Gnome Shell 插件的图标；
- [Extensions Sync](/link.html?target=https://extensions.gnome.org/extension/1486/extensions-sync/)：在面板处添加爱一个基于 Gits 的 Gnome Shell 备份同步图标；
- [Hide Lock item in System Menu](/link.html?target=https://extensions.gnome.org/extension/5091/hide-lock-item-in-system-menu/)：在系统菜单的位置隐藏「锁定」选项；
- [Just Perfection](/link.html?target=https://extensions.gnome.org/extension/3843/just-perfection/)：为 Gnome Shell 添加定制能力，比如将首次启动行为由概述调整为桌面；
- [Lock Keys](/link.html?target=https://extensions.gnome.org/extension/36/lock-keys/)：在面板处添加一个 Numlock & Capslock 是否锁定的指示图标；
- [Media Controls](/link.html?target=https://extensions.gnome.org/extension/4470/media-controls/)：在面板处添加一个媒体控制图标，可显示歌曲信息、切换歌曲等；
- [NoAnnoyance v2](/link.html?target=https://extensions.gnome.org/extension/2182/noannoyance/)：去除窗口打开时显示的「已就绪」提示，并直接获得焦点置顶显示；
- [Notification Banner Reloaded](/link.html?target=https://extensions.gnome.org/extension/4651/notification-banner-reloaded/)：为通知提醒添加弹出位置/动画调整功能；
- [One Drive Resurrect](/link.html?target=https://extensions.gnome.org/extension/5428/one-drive-resurrect/)：在面板处添加一个指示 OneDrive 同步状态的图标[[5]](#fn5)；
- [OpenWeather](/link.html?target=https://extensions.gnome.org/extension/750/openweather/)：在面板处添加一个可显示制定位置天气状态信息的图标；
- [Pano - Clipboard Manager](/link.html?target=https://extensions.gnome.org/extension/5278/pano/)：另一款剪切板管理应用，卡片式结构显示；
- [Places Status Indicator](/link.html?target=https://extensions.gnome.org/extension/8/places-status-indicator/)：在面板处添加一个用于显示文件目录导航的快捷菜单；
- [Recent Items](/link.html?target=https://extensions.gnome.org/extension/72/recent-items/)：在面板处添加一个用于显示最近使用文件的图标；
- [Removable Drive Menu](/link.html?target=https://extensions.gnome.org/extension/7/removable-drive-menu/)：在面板处添加一个用于访问和卸载可移动设备的图标；
- [Screenshot Tool](/link.html?target=https://extensions.gnome.org/extension/1112/screenshot-tool/)：在面板处添加一个快捷截图功能的图标，可自定义 Imgur 上传；
- [Toggle Night Light](/link.html?target=https://extensions.gnome.org/extension/3933/toggle-night-light/)：在面板处添加一个快捷切换夜灯状态的快捷图标[[6]](#fn6)；
- [Top Bar Organizer](/link.html?target=https://extensions.gnome.org/extension/4356/top-bar-organizer/)：为面板处图标显示顺序提供组织功能，强烈推荐，拯救强迫症；
- [User Themes](/link.html?target=https://extensions.gnome.org/extension/19/user-themes/)：允许从用户目录加载 shell 主题，美化必备插件；
- [User Theme X](/link.html?target=https://extensions.gnome.org/extension/3019/user-themes-x/)：根据夜灯状态调整主题及背景配置，间接实现日/夜间模式切换；
- [Vitals](/link.html?target=https://extensions.gnome.org/extension/1460/vitals/)：在面板处添加一个用于显示系统温度/电压/内存/电量/网速等系统信息的图标；

## 四、美化

### 0. 优化

安装 Gnome tweaks，之后可在应用列表中找到名如「优化[[7]](#fn7)」的应用。

```shell
sudo apt install gnome-tweaks
```

### 1. 主题

GTK3/4 主题下载：[GTK3/4 Themes](/link.html?target=https://www.opendesktop.org/browse?cat=135&ord=latest)；安装于：`~/.themes`

- [WhiteSur Gtk Theme](/link.html?target=https://www.opendesktop.org/p/1403328/)：MacOS Big Sur like theme for Gnome desktops

### 2. 图标

图标下载：[Icons](/link.html?target=https://www.opendesktop.org/browse?cat=386&ord=latest)；安装于：`~/.icons`

[gusbemacbe](https://github.com/gusbemacbe)/**[suru-plus](https://github.com/gusbemacbe/suru-plus)**：Ubuntu 18 时代就在用，蛮久没更新了，凑或者将就吧。

### 3. 光标

图标下载：[Cursors](/link.html?target=https://www.opendesktop.org/browse?cat=107&ord=latest)；安装于：`~/.icons`

[Oxygen Neon Large](/link.html?target=https://www.opendesktop.org/p/1312616/)：本站同款，同样用了很久了。

### 4. 字体

字体文件安装于：`~/.fonts`

- 文泉驿字体 微米黑/正黑

  ```shell
  sudo apt install fonts-wqy-microhei fonts-wqy-zenhei
  ```
- OPPO Sans：[OPPO Sans，用文字探索科技美感](/link.html?target=https://open.oppomobile.com/bbs/forum.php?mod=viewthread&tid=2274)
- JetBrains Mono：[JetBrains Mono. A typeface for developers](/link.html?target=https://www.jetbrains.com/lp/mono/)
- WPS 缺失字体：[wps-fonts.zip](/link.html?target=https://cloud.adc.ink/#s/9HLRceDg)

### 5. Gurb 启动项

主题包下载：[GRUB Themes](/link.html?target=https://www.gnome-look.org/browse?cat=109&ord=latest)

[shvchk](https://github.com/shvchk)/**[fallout-grub-theme](https://github.com/shvchk/fallout-grub-theme)**：一个仿辐射外观的引导主题。

利用 Grub Customizer 调整 Gurb 主题和相关配置项：

```shell
sudo add-apt-repository ppa:danielrichter2007/grub-customizer
sudo apt update
sudo apt install grub-customizer
```

### 6. GDM 登录项

[PRATAP-KUMAR](https://github.com/PRATAP-KUMAR)/**[ubuntu-gdm-set-background](https://github.com/PRATAP-KUMAR/ubuntu-gdm-set-background)**：修改登录页面的背景图。

```shell
wget -q https://raw.githubusercontent.com/PRATAP-KUMAR/ubuntu-gdm-set-background/main/ubuntu-gdm-set-background && chmod +x ubuntu-gdm-set-background
```

```shell
sudo ./ubuntu-gdm-set-background --image /home/user/backgrounds/image.jpg
```

## 五、资料

### 1. 主题图标字体

安装目录有两种，区别上类似于 Windows 环境变量里的个人和系统。

1. 主题存放目录：`/usr/share/themes` 或 `~/.themes`
2. 图标存放目录：`/usr/share/icons` 或 `~/.icons`
3. 字体存放目录：`/usr/share/fonts` 或 `~/.fonts`

其中 */usr/share* 目录需要 root 权限才能修改，可以对文件管理提权后打开：

```shell
sudo nautilus
```

### 2. Node.js | Hexo

- 安装 NVM ：`wget -qO- https://raw.github.com/creationix/nvm/master/install.sh | sh`
- 安装 Node：`nvm install stable`
- 安装 Hexo：`npm install -g hexo-cli`

### 3. Git 配置

- 配置用户名：`git config --global user.name "Your Name"`
- 配置邮箱：`git config --global user.email "email@example.com"`
- 测试 Github 联通：`ssh -T git@github.com`
- 将公钥提取出来命名为：`authorized_keys` 扔到服务器的 `~/.ssh` 目录就可以免密登录
- 访问远程主机：`ssh 用户名@域名/IP`

### 4. 应用图标存储位置

`/usr/share/applications` # 大部分启动图标都在此

`~/.local/share/applications` # 一部分本地图标

`/var/lib/snapd/desktop/applications` # snap 类软件在此

对于 **.desktop* 文件，可以使用文本编辑器对图标或名称之类的进行修改。

### 5. 环境变量的写法

```shell
export PATH=$PATH:变量1:变量2:变量3
```

## 六、展示

个人用操作系统展示页面。

![桌面](./images/01.webp)

![概览](./images/02.webp)

![本文编辑环境](./images/03.webp)

![一些窗口](./images/04.webp)

![仿 Windows11 风格的开始菜单](./images/05.webp)

---

1. 该页面提供了对应浏览器插件的下载地址，扩展名：GNOME Shell 集成。 [↩︎](#fnref1)
2. 强烈建议为概览（OverView）页面添加，默认的黑色背景太丑了。 [↩︎](#fnref2)
3. 一般情况下，主题提供的菜单图标为灰色，替换为彩色常规图标。 [↩︎](#fnref3)
4. 可与 Dash to Dock 共用，在设置中勾选保留 Gnome Dash 即可。 [↩︎](#fnref4)
5. 基于项目 [abraunegg](https://github.com/abraunegg)/**[onedrive](https://github.com/abraunegg/onedrive)**，第三方的 OneDrive Linux 客户端。 [↩︎](#fnref5)
6. 注意：夜灯状态不是指夜间模式，而是调整色温，位于：设置-显示器-夜灯。 [↩︎](#fnref6)
7. 通过该应用调整主题/图标/光标/字体/窗口等功能样式的设定。 [↩︎](#fnref7)
