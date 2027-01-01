---
title: Nixos+Hyprland安装与配置美化记录
author: Himekawa
blog_name: Himekawaの小屋
blog_url: https://himekawa.top/
source_url: https://himekawa.top/2026/01/nixos-install
published_at: '2026-01-24'
archived_at: '2027-01-01'
category: 14-hardware-iot-ics
tags: []
summary: 这篇文章还在更新中，有的部分已经写了一些，但还没有写完（部分会被隐藏）。本文最终目的是为看到这篇文章的访客提供完整可用的 configuration & dotfiles 与详细的踩坑记录 Nixos 是什么？ Nixos是一个基于
  Nix 的 Linux 发行版，它最大的特点是系统通过 Nix 语言编写的中心化的配置...
license: 版权归原作者所有
content_hash: sha256:d56e84242b45352238e07f9b93a7d66b0448214fa7d3cc132d5a34dad64165ce
---

> **原文标题**：Nixos+Hyprland安装与配置美化记录
> **作者 / 博客**：Himekawa（[Himekawaの小屋](https://himekawa.top/)）
> **原文链接**：<https://himekawa.top/2026/01/nixos-install>
> **发布日期**：2026-01-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

*这篇文章还在更新中，有的部分已经写了一些，但还没有写完（部分会被隐藏）。本文最终目的是为看到这篇文章的访客提供完整可用的 configuration & dotfiles 与详细的踩坑记录*

> Nixos 是什么？

[Nixos](https://nixos.org/)是一个基于 Nix 的 Linux 发行版，它最大的特点是系统通过 Nix 语言编写的中心化的配置文件进行管理，几乎一切都是可声明的。这也意味着你可以很轻松地迁移或复现某一状态——只需要确保配置文件相同再`sudo nixos-rebuild switch`即可。Nixos 在安装或升级一个软件包不会破坏其他软件包，同时也在启动时提供了回滚机制，从而确保了系统可靠性

## 前置条件

本次安装将使用ASUS Zenbook 14，搭载AMD Ryzen AI 7 H 350。同时我还将使用一块致态 Ti600 500GB PCle4.0的 m2 硬盘，出于可移动性考虑将安置在一个使用 RTL9210 主控的 ITGZ 硬盘盒内(实测在使用雷电 4 接口时传输速率可达 700MB/S)，作为随身Linux使用(参考NixOS Manual)

安装 iso 镜像来自[NixOS 官网](https://nixos.org/download/)，由于使用图形化安装时提供了KDE Plasma选项，其中部分组件恰好是我需要的，故不使用最小化安装，同时避免了繁琐的分区等操作。本次将安装的版本为**25.11**

## 安装 NixOS

首先格式化硬盘，使用 balenaEtcher 刷入iso镜像，随后进入UEFI设置面板关闭安全启动，在CSM设置中将USB设备启动优先级提至最前，或在Boot menu选择硬盘并引导

启动图形化安装界面后，选择Plasma桌面+Linux LTS，安装时需要连接电源并连接网络。在网卡正常的情况下（联发科网卡小概率驱动异常）可以直接连接WiFi，或使用USB共享网络。**值得一提的是，由于KDE一开始会启用KDE Wallet的Secret Service，你可能需要关掉这个服务甚至整个subsystem，并选择Store password for all users才能正常连接无线网**

连接后就可以正常访问互联网了。选择自己想要的配置，依据引导完成安装。我在初次安装时选择了使用整块硬盘，如果你打算安装Win+Linux双系统，也可以指定想安装的空闲分区，注意不要破坏`Windows Boot Manager`

重启电脑，利用Kate编辑器修改初步的`/etc/nixos/configuration.nix`如下：

```
{ config, pkgs, ... }:

{
  imports =
    [
      ./hardware-configuration.nix
    ];

  boot.loader.systemd-boot.enable = true;
  boot.loader.efi.canTouchEfiVariables = true;

  networking.hostName = "nixos";
  networking.networkmanager.enable = true;

  time.timeZone = "Asia/Shanghai";

  i18n.defaultLocale = "zh_CN.UTF-8";

  i18n.inputMethod = {
    enable = true;
    type = "fcitx5";
    fcitx5 = {
      waylandFrontend = true;
      addons = with pkgs; [
        qt6Packages.fcitx5-chinese-addons
        fcitx5-rime
        qt6Packages.fcitx5-configtool
      ];
    };
  };

  fonts.packages = with pkgs; [
    noto-fonts-cjk-sans
    noto-fonts-cjk-serif
    sarasa-gothic
  ];

  i18n.extraLocaleSettings = {
    LC_ADDRESS = "zh_CN.UTF-8";
    LC_IDENTIFICATION = "zh_CN.UTF-8";
    LC_MEASUREMENT = "zh_CN.UTF-8";
    LC_MONETARY = "zh_CN.UTF-8";
    LC_NAME = "zh_CN.UTF-8";
    LC_NUMERIC = "zh_CN.UTF-8";
    LC_PAPER = "zh_CN.UTF-8";
    LC_TELEPHONE = "zh_CN.UTF-8";
    LC_TIME = "zh_CN.UTF-8";
  };

  programs.hyprland = {
    enable = true;
    withUWSM = true;
    xwayland.enable = true;
  };

  services.xserver.enable = true;
  services.displayManager.sddm = {
    enable = true;
    wayland.enable = true;
    theme = "breeze";
  };

  services.greetd = {
    enable = true;
    settings = {
      default_session = {
        command = "uwsm app -- hyprland";
        user = "himekawa";
      };
    };
  };

  console.keyMap = "us";

  services.pulseaudio.enable = false;
  security.rtkit.enable = true;
  services.pipewire = {
    enable = true;
    alsa.enable = true;
    alsa.support32Bit = true;
    pulse.enable = true;
  };

  users.users.himekawa = {
    isNormalUser = true;
    description = "Himekawa";
    extraGroups = [ "networkmanager" "wheel" "video" "audio" ];
    packages = with pkgs; [
      kdePackages.kate
      kdePackages.konsole
      kitty
      rofi
      waybar
      mako
      swaybg
      brightnessctl
      pavucontrol
      networkmanagerapplet
      xfce.thunar
      gvfs
      nano
      hyprpaper
      python314
      gdb
      gnumake
      binutils
      glibc.dev
      patchelf
      file
      strace
      ltrace
      vscode
      docker
      tty-clock
      fastfetch
      clipse
      netease-cloud-music-gtk
      clash-verge-rev
      microsoft-edge
      obs-studio
      # obsidian
    ];
  };

  programs.firefox.enable = true;
  nixpkgs.config.allowUnfree = true;

  environment.sessionVariables = {
    GTK_IM_MODULE = "fcitx";
    QT_IM_MODULE = "fcitx";
    XMODIFIERS = "@im=fcitx";
    SDL_IM_MODULE = "fcitx";
    XDG_SESSION_TYPE = "wayland";
    XDG_SESSION_DESKTOP = "hyprland";
  };

  environment.systemPackages = with pkgs; [
    wget
    curl
    git
    libnotify
    grim
    slurp
    wl-clipboard
    noto-fonts
    font-awesome
    vim
    unzip
    zip
    gcc
  ];
  nix.settings.experimental-features = [
    "nix-command"
    "flakes"
  ];

  system.stateVersion = "25.11";
}
```

这里主要做了如下配置：

1. 配置了中文以及`Fcitx5`中文输入法
2. 使用了Hyprland作为桌面环境
3. 配置了VSCode、Docker、Python、Clash、OBS、Spotify、网易云等常用的软件/工具
4. 启用了`nix-command`和`flakes`实验特性

## 关于Niri

Niri是另一个平铺窗口管理器，窗口可以在无限的水平画布上排成列，新窗口向右延伸，不挤压现有窗口，通过滚动查看。某种意义上来说，它的设计理念比Hyprland更先进，而且似乎很适合带鱼屏。但我最后还是出于生态原因选择了Hyprland

## 配置Hyprland与对应的生态

在`NixOS`中启用`Hyprland`只是第一步。想要得到一个不错的桌面体验，需要自行配置一系列生态组件。我使用的大致配置如下

| 组件 | 功能 |
| --- | --- |
| **Hyprland** | Wayland 合成器 |
| **Waybar** | 状态栏 |
| **Mako** | 通知 Daemon |
| **Rofi** | 应用启动器 |
| **Hyprpaper/wpaperd** | 壁纸管理 |
| **nm-applet** | NetworkManager 托盘 |
| **wl-clipboard / clipse** | 剪贴板 |

想要配置Hyprland，只需编辑`~/.config/hypr/hyprland.conf`并保存即可

例如，你可以尝试着修改配置第一行为：

```
monitor=, preferred, auto, 1.6
```

这一行的含义是：

- 第一个参数`Name`，留空，匹配所有显示器
- 第二个参数`Resolution`，`preferred`，使用原生分辨率
- 第三个参数`Position`，`auto`，自动决定显示器位置
- 第四个参数`Scale`，`1.6`，使用160%缩放，对于2.5K显示器观感较佳

## 快捷键设置

既然使用Hyprland，大部分鼠标操作就可以摒弃了，部分需要的操作也可以由触摸板替代。我设置了如下快捷键，其中很多是自己的习惯与Windows风格，便于Win用户迁移。例如Win+R是运行，Super+R对应的就是打开启动器

```

```

## 进一步美化

## nix的基本概念与使用

## 使用dotfiles

## 中文输入法

## 网络配置

## 开发环境配置

## 常用软件包

## 配置管理的哲学

## 疑难杂症Q&A

持续更新，记录一些可能会遇到的问题与我的解决方案

### 无法安装opencode/claudecode-cli等？

### 无法安装服务/使用TUN？

### 没有蓝牙，或TWS无法连接？
