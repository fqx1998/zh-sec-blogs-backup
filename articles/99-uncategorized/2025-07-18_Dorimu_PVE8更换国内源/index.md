---
title: PVE8更换国内源
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/07/18/pve-yuan
published_at: '2025-07-18'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: Proxmox VE 8 (PVE8) 更换国内镜像源及删除订阅弹窗。
license: 版权归原作者所有
content_hash: sha256:bf6dcc06edbfad46902b525b1ee9c85c903de8ba243355955dfe6dd759e6a401
---

> **原文标题**：PVE8更换国内源
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/07/18/pve-yuan>
> **发布日期**：2025-07-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

104 字

1 分钟

PVE8更换国内源

2025-07-18

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [PVE](/archive/?tag=PVE)

/

 [Proxmox](/archive/?tag=Proxmox)

/

 [镜像源](/archive/?tag=%E9%95%9C%E5%83%8F%E6%BA%90)

/

 [Linux](/archive/?tag=Linux)

统计加载中...

## 1. 更新Debian源

```bash
sed -i.bak 's|^deb http://ftp.debian.org|deb https://mirrors.ustc.edu.cn|g' /etc/apt/sources.list
sed -i 's|^deb http://security.debian.org|deb https://mirrors.ustc.edu.cn/debian-security|g' /etc/apt/sources.list
```

## 2. 更新PVE软件源

### 2.1. 删除或屏蔽默认企业源

```bash
mv /etc/apt/sources.list.d/pve-enterprise.list /etc/apt/sources.list.d/pve-enterprise.list.bak# 屏蔽企业源
```

### 2.2. 更换中科大源

```bash
echo "deb https://mirrors.ustc.edu.cn/proxmox/debian/pve bookworm pve-no-subscription" > /etc/apt/sources.list.d/pve-no-subscription.list
```

## 3. 更新CEPH分布式源

```bash
echo "deb https://mirrors.ustc.edu.cn/proxmox/debian/ceph-quincy bookworm no-subscription" > /etc/apt/sources.list.d/ceph.list
 sed -i.bak "s#http://download.proxmox.com/debian#https://mirrors.ustc.edu.cn/proxmox/debian#g" /usr/share/perl5/PVE/CLI/pveceph.pm
```

## 4. 修复https证书并更新软件源

```bash
apt update && apt-get install -y apt-transport-https ca-certificates --fix-missing
```

## 5. 更新索引并升级安装软件包

```bash
apt update && apt dist-upgrade
```

## 6. 更新CT

```bash
 sed -i.bak "s#http://download.proxmox.com/images#https://mirrors.ustc.edu.cn/proxmox/images#g" /usr/share/perl5/PVE/APLInfo.pmsystemctl restart pvedaemon
```

## 7. 删除无效订阅弹窗

```bash
sed -Ezi.bak "s/(Ext.Msg.show\(\{\s+title: gettext\('No valid sub)/void\(\{ \/\/\1/g" /usr/share/javascript/proxmox-widget-toolkit/proxmoxlib.js && systemctl restart pveproxy.service
```

- 重启 `pveproxy.service` 完成后，需注销 PVE 登录后，重新启动浏览器。

PVE8更换国内源

<https://blog.dorimu.cn/2025/07/18/pve-yuan/>

作者

Dorimu

发布于

2025-07-18

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[部署k8s](/posts/install-k8s/) [Linux SSH终端显示乱码](/posts/linux-ssh-encoding/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
