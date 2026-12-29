---
title: Redmi AX6000 刷 OpenWrt
author: enoch
blog_name: ENOCH-lyn Blog
blog_url: https://enoch.host/
source_url: https://enoch.host/archives/redmi-ax6000
published_at: '2026-12-08'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- 记录
summary: 前言 买了个无线中继用的 Redmi AX6000（型号 RB06），想着刷个 OpenWrt 挂透明代理，即可无缝直连 网上有现成的教程，但是因为我之前用的 无线中继模式 ，因此按照网上教程竟然没效果，故开始了一晚上的研究
  这告诉我们：要在中午刷机，因为早晚会出事 文章由我提供原始数据，极其猫（G
license: 版权归原作者所有
content_hash: sha256:cf23338455a5edf3dbba07ac79448c1983e4435f2ce7135a9b3cc69b1e15bae6
---

> **原文标题**：Redmi AX6000 刷 OpenWrt
> **作者 / 博客**：enoch（[ENOCH-lyn Blog](https://enoch.host/)）
> **原文链接**：<https://enoch.host/archives/redmi-ax6000>
> **发布日期**：2026-12-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*21天前*

更新于
*21天前*

作者
*ENOCH*

*52~68 分钟*
阅读

## **前言**

买了个无线中继用的 Redmi AX6000（型号 RB06），想着刷个 OpenWrt 挂透明代理，~~即可无缝直连~~

网上有现成的教程，但是因为我之前用的 无线中继模式 ，因此按照网上教程竟然没效果，故开始了一晚上的研究

这告诉我们：要在中午刷机，因为早晚会出事

> 文章由我提供原始数据，极其猫（Gemini）负责主要攥写以及润色

## **一、前期准备**

### **1. 固件与文件下载**

首先需要准备三个固件文件：

- 小米原厂 `1.0.48` 固件：`miwifi_rb06_firmware_847e9_1.0.48.bin`（高版本原厂固件封堵了开启调试的接口，需要先在小米后台手动升级页面降级到这个版本）
- OpenWrt 过渡固件：`openwrt-24.10.5-mediatek-filogic-xiaomi_redmi-router-ax6000-stock-initramfs-factory.ubi`
- OpenWrt 正式固件：`openwrt-24.10.5-mediatek-filogic-xiaomi_redmi-router-ax6000-stock-squashfs-sysupgrade.bin`

两个 OpenWrt 固件都可以直接在官方源 `https://downloads.openwrt.org/releases/24.10.5/targets/mediatek/filogic/` 下载

这里会看到 `stock` 和 `ubootmod` 两种分区布局：

- `stock` 布局：不修改原厂 Bootloader（保留 `BL2`、`FIP`、`Factory` 分区），刷入风险低，万一刷坏还能用小米官方修复工具救砖，缺点是刷完 `/overlay` 可用空间只有 59MB 左右
- `ubootmod` 布局：需要重刷大分区 U-Boot，刷完可用空间能到 80MB 以上，但动引导分区一旦断电有变砖风险

求稳直接选 `stock` 即可，但是后面要装代理没空间，因此需要一定的优化（

### **2. 双网卡不断网配置（针对无有线 WAN 环境）**

如果路由器在刷机期间它的 WAN 口能直接插网线上网，这步可以跳过

但我房间的环境比较特殊，没有从上级路由拉过来的网线，平时全靠无线中继上网。一旦刷机过程中把路由器恢复出厂或者刷入初始 OpenWrt，插在路由器 LAN 口上的电脑网线就会处于没外网的状态

而 Windows 默认给有线网卡分配的路由跃点（metric）低于无线网卡，会导致电脑默认路由被没网的路由器抢走，整台电脑直接断网

因此让电脑 Wi-Fi 连上级路由（或者手机热点）保住外网，网线插在 AX6000 的 LAN 口专门做管理通道，然后用管理员身份打开 PowerShell 把有线网卡的优先级调低：

```powershell
Set-NetIPInterface -InterfaceAlias "以太网" -InterfaceMetric 9000
```

同时，因为小米原厂后台在 `192.168.31.1`，而刷入 OpenWrt 后默认会变成 `192.168.1.1`，为了避免刷机中途来回改网卡地址失联，可以直接在管理员命令行下给有线网卡同时绑上两个网段的无网关静态 IP：

```powershell
netsh interface ipv4 set address name="以太网" static 192.168.1.10 255.255.255.0
netsh interface ipv4 add address name="以太网" address=192.168.31.10 mask=255.255.255.0
```

## **二、降级与开启 Telnet**

### **1. 标准开启步骤**

先按常规顺序走（参考 BongXin 的红米 AX6000 刷机文档 `https://docs.bongxin.com.cn/ops/openwrt/红米AX6000刷固件/`）：

1. 登录小米路由器后台，在系统升级页面手动上传 `miwifi_rb06_firmware_847e9_1.0.48.bin` 完成降级
2. 如果这台路由器是无线中继模式，降级后务必先长按 Reset 键（或在后台点恢复出厂设置），然后浏览器访问 `http://192.168.31.1` 按普通路由模式走完初始化向导（上网方式选 DHCP 即可，不插 WAN 口网线也能完成初始化）
   **务必不能使用无线中继模式进行后续的操作！**
3. 登录后台后，从浏览器地址栏复制出 `stok=<STOK>` 这一串会话凭证
4. 按照上述刷机文档中的 URL 模板，依次调用 `/cgi-bin/luci/;stok=<STOK>/api/misystem/set_sys_time` 接口写入 `crash` 分区调试标记（`A5 5A 00 00`，即 Base64 `pVoAAA==`）并重启，随后设置 `bdata set telnet_en=1`、`bdata set ssh_en=1`、`bdata commit` 再次重启
5. 重启完成后，通过 Telnet 连接 `192.168.31.1` 的 `23` 端口（免密直接进 root 命令行）

### **2. 踩坑记录：无线中继模式**

在无线中继模式下折腾了半个小时， `23` 端口依然是关的。从后台导出日志包看 `tmp/bdata.txt` 里 `telnet_en` 一直是 `0`

而且，往 `set_sys_time` 传正常的 `time` 参数，系统时间确实会在 3 秒后改变，说明接口没问题。但是按照教程修改 `timezone` 来注入并开启调试的请求则完全不生效

因此让 DeepSeek 大人直接把 `miwifi_rb06_firmware_847e9_1.0.48.bin` 逆向了来看原因：

> 固件开头有 `0x2A8` 字节的 `HDR1` 头部，后面就是 UBI 镜像（PEB 大小 `0x20000`，页大小 4KB，因此 VID 头偏移 `+0x800`，数据偏移 `+0x1000`）。可以用下面这段 Python 脚本直接把 UBI 里的卷提取出来：
>
> ```python
> import os, struct
> ​
> SRC = "miwifi_rb06_firmware_847e9_1.0.48.bin"
> OUT = "fw_out"
> BIN_OFFSET, PEB, VID_OFF, DATA_OFF = 0x2A8, 0x20000, 0x800, 0x1000
> LEB = PEB - DATA_OFF
> ​
> os.makedirs(OUT, exist_ok=True)
> body = open(SRC, "rb").read()[BIN_OFFSET:]
> ​
> vols = {}
> for i in range(len(body) // PEB):
>     base = i * PEB
>     if body[base:base+4] != b"UBI#" or body[base+VID_OFF:base+VID_OFF+4] != b"UBI!":
>         continue
>     vol_id, lnum = struct.unpack(">II", body[base+VID_OFF+8:base+VID_OFF+16])
>     vols.setdefault(vol_id, {})[lnum] = body[base+DATA_OFF:base+PEB]
> ​
> for vol_id, lebs in sorted(vols.items()):
>     if vol_id >= 0x7fffffff:
>         continue
>     with open(os.path.join(OUT, f"vol{vol_id}.bin"), "wb") as fh:
>         for l in range(max(lebs) + 1):
>             fh.write(lebs.get(l) or b"\x00" * LEB)
> ```
>
> 跑完生成的 `vol1.bin` 就是 SquashFS 4.0 根文件系统，直接用 7z 解压就能拿到完整目录
>
> `/usr/lib/lua` 下的代码全编译成了定制字节码，文件头是 `\x1bFate/Z\x1bQ`，字符串常量也全加密了。但是固件里自带了同版本的 `/usr/bin/luac`，直接用 `qemu-aarch64-static` 调固件自己的 `luac -l`，虚拟机加载时就会自动把加密字符串还原打印出来：
>
> ```shellscript
> mkdir -p /tmp/sr/lib
> cp -L rootfs/lib/libc.so /tmp/sr/lib/ld-musl-aarch64.so.1
> cp -L rootfs/lib/libc.so /tmp/sr/lib/libc.so
> cp -L rootfs/lib/liblua.so.5.1.5 /tmp/sr/lib/
> ​
> qemu-aarch64-static -L /tmp/sr rootfs/usr/bin/luac -l \
>   rootfs/usr/lib/lua/xiaoqiang/util/XQSysUtil.lua
> ```

通过反汇编出来的常量表还原 `XQSysUtil.setSysTime`，发现：

1. 模式守卫拦截：`timezone` 常规路径只调 `uci` API 写配置，不经过 shell；`time` 参数拼进 `date -s` 前有严格的正则 `^%d+%-%d+%-%d+ %d+:%d+:%d+$` 校验。唯一把 `timezone` 拼进单引号传给 `/sbin/whc_to_re_common_api.sh` 的分支，外层包了一个 `isMeshCap()` 判断，要求 `uci get xiaoqiang.common.NETMODE` 必须匹配 `^whc_cap`。而无线中继模式下 `NETMODE` 是 `wifiapmode`，整段分支直接跳过
2. 网页切模式存在状态锁：发现是中继模式的问题后，如果直接调后台的退出中继接口（`disable_ap` / `disable_lan_ap`）切回普通路由模式，那么管理 IP 虽然变回了 `192.168.31.1`，但日志显示 `NETMODE` 变成了空值。查 `/lib/mimesh/mimesh_init.sh` 发现从中继往回切会被残留的 `CAP_MODE=ap` 卡住，不会写入 `whc_cap`。所以只要当过中继，最省事的办法就是直接恢复出厂再按普通路由初始化
3. 引号配对问题：后台拼接脚本调用时的模板外层是一对单引号包裹 JSON，教程给的参数自身带了 3 个单引号，拼进去总数变成 5 个单引号导致语法报错，实际传参需要保证前面的单引号闭合后，用偶数引号配平或者在末尾加 `#` 注释掉后半截 JSON

## **三、刷入 OpenWrt 24.10.5**

连上 `192.168.31.1` 的 Telnet 拿到原厂 root 命令行后，就可以正式刷入 OpenWrt 了

### **1. 确认当前启动分区槽位**

小米采用双系统分区（`mtd8` 对应 `ubi`，`mtd9` 对应 `ubi1`），刷写前必须先看当前运行在哪个槽位，不能盲目照搬别人的分区号：

```shellscript
cat /proc/cmdline
```

看输出里的 `firmware=` 字段：

- 如果显示 `firmware=1`，后续刷入目标是 `/dev/mtd8`
- 如果显示 `firmware=0`，后续刷入目标是 `/dev/mtd9`

我这台显示的是 `firmware=1`，所以下面以 `/dev/mtd8` 为例

### **2. 传入并刷写 initramfs 过渡固件**

在自己电脑存放固件的目录下起一个临时 HTTP 服务：

```shellscript
python -m http.server 8000
```

回到路由器的 Telnet 终端，把过渡固件拉到内存盘 `/tmp` 并核对一下文件大小或 MD5：

```shellscript
cd /tmp
wget http://192.168.31.10:8000/openwrt-24.10.5-mediatek-filogic-xiaomi_redmi-router-ax6000-stock-initramfs-factory.ubi
md5sum openwrt-24.10.5-mediatek-filogic-xiaomi_redmi-router-ax6000-stock-initramfs-factory.ubi
```

确认无误后，设置 `nvram` 启动标志位，再用 `ubiformat` 刷入对应分区（刷写过程大约半分钟，期间千万不能断电）：

```shellscript
nvram set boot_wait=on
nvram set uart_en=1
nvram set flag_boot_rootfs=0
nvram set flag_last_success=0
nvram set flag_boot_success=1
nvram set flag_try_sys1_failed=0
nvram set flag_try_sys2_failed=0
nvram commit
​
ubiformat /dev/mtd8 -y -f /tmp/openwrt-24.10.5-mediatek-filogic-xiaomi_redmi-router-ax6000-stock-initramfs-factory.ubi
sync
reboot -f
```

### **3. 刷入 sysupgrade 正式固件**

等待一两分钟重启完成后，路由器就已经跑在 `192.168.1.1` 的 OpenWrt 内存过渡系统上了

直接用 `scp` 把正式包传上去执行升级，或者打开 `http://192.168.1.1` 在网页后台刷入都可以：

```shellscript
# 新版 Windows/macOS 自带的 OpenSSH 建议加上 -O 参数走传统 SCP 协议，因为精简版 Dropbear 默认没装 sftp-server
scp -O openwrt-24.10.5-mediatek-filogic-xiaomi_redmi-router-ax6000-stock-squashfs-sysupgrade.bin root@192.168.1.1:/tmp/firmware.bin

ssh root@192.168.1.1 "sysupgrade -n /tmp/firmware.bin"
```

等它再次重启重新上线，正式版 OpenWrt 24.10.5 就刷好了

### **4. 恢复电脑网卡 DHCP**

如果和我一样配置了双网卡不断网配置的，则需要在系统刷完后，把之前绑的临时静态 IP 清掉改回自动获取

```shellscript
netsh interface ipv4 delete address name="以太网" address=192.168.31.10
netsh interface ipv4 set address name="以太网" source=dhcp
netsh interface ipv4 set interface name="以太网" metric=automatic
```

## **四、基础配置：无线中继、中文包与主题**

### **1. 修改密码与开启无线中继**

先 SSH 连上 `root@192.168.1.1` 执行 `passwd` 设好管理员密码（同时也是网页 LuCI 登录密码）

然后按照教程配置网络即可。例如我需要用 5G 频段做无线中继：

1. 浏览器进 `http://192.168.1.1`
2. 进入 `Network -> Wireless`，找到 5GHz 对应的 `MediaTek MT7986 802.11ax`（通常是 `radio1`），点击 `Scan` 扫描上级路由的 5G 信号
3. 点击上级信号右侧的 `Join Network`，填入上级 Wi-Fi 密码，防火墙区域分配到 `wan`，保存应用后会自动创建一个 `wan` 接口通过 DHCP 从上级拿 IP
4. 接着在 `radio1`（5G）和 `radio0`（2.4G）上分别点 `Add` 新建 `Access Point`（主模式 AP），设置自己的 SSID、加密方式 `WPA2-PSK` 和密码，网络绑定到 `lan`，并点 `Enable` 开启

> 注意：单颗 5G 射频同时跑 `Client (STA)` 和 `Master (AP)` 时，两个接口必须工作在同一信道。因此 `/etc/config/wireless` 里 `radio1` 的 `channel` 建议设为 `auto`，让它自动跟随上级路由的信道，否则一旦上级路由重启换了信道，本地 5G AP 就会起不来

### **2. 安装中文语言包与 Argon 主题**

确认路由器已经能通过中继正常联网后，可以 SSH 进去安装核心界面的中文翻译包：

```shellscript
opkg update
opkg install luci-i18n-base-zh-cn luci-i18n-firewall-zh-cn luci-i18n-package-manager-zh-cn
uci set luci.main.lang='zh_cn'
uci commit luci
rm -rf /tmp/luci-*
/etc/init.d/rpcd restart
/etc/init.d/uhttpd restart
```

Argon 主题还算好看，但是在官方源里没有，需要去 GitHub 下载适配新版 24.10 LuCI 的 `v3.2.0` 版本（`luci-theme-argon`、`luci-app-argon-config`、`luci-i18n-argon-config-zh-cn` 三个 `.ipk` 包，加起来不到 1MB），传到 `/tmp` 用 `opkg install /tmp/luci-*argon*.ipk` 装上即可

## **五、在 59MB 空间里部署 Nikki 透明代理**

### **1. 空间压缩思路**

`stock` 布局刷完 `/overlay` 只剩约 59MB，而现在的 `mihomo` 核心（如 `v1.19.34`）单个二进制解压出来就有 56.6MB。如果直接照常规方式装核心再加 `OpenClash`，闪存完全不够用

好在 AX6000 有 512MB 内存，挂载在内存里的 `/tmp` 有两百多兆空闲。因此我们可以：

- 面板选用轻量的 `luci-app-nikki`（Nikki 本体脚本加前端页面一共 350KB 左右）
- `mihomo` 核心保持 `gzip` 压缩状态存放在闪存 `/etc/nikki/mihomo.gz`（20.7MB）
- 写一个早于 Nikki 启动的开机脚本，每次启动把核心解压到内存 `/tmp/mihomo`，再软链接到 `/usr/bin/mihomo`

这样整套代理加上主题、语言包和 Geo 数据库，`/overlay` 总共只用掉 35MB 左右，还剩二十多兆余量

### **2. 安装依赖与 Nikki 本体**

因为核心由我们自己通过压缩包提供，不装体积庞大的 `mihomo` ipk 包，所以需要先手工把 Nikki 依赖的运行工具和透明代理内核模块一次性装齐：

```shellscript
opkg update
opkg install curl yq kmod-nft-tproxy kmod-nft-socket kmod-nft-dummy
```

从 Nikki 的 GitHub Release 下载对应 `aarch64_cortex-a53`（`openwrt-24.10`）架构的 `nikki`、`luci-app-nikki`、`luci-i18n-nikki-zh-cn` 三个 `.ipk` 包传到路由器 `/tmp`

由于 `opkg install` 会强校验虚拟依赖 `mihomo`，可以把这三个纯脚本/前端的 `.ipk` 解包写入根目录并执行初始化脚本：

```shellscript
cd /tmp
for pkg in nikki_*.ipk luci-app-nikki_*.ipk luci-i18n-nikki-zh-cn_*.ipk; do
    mkdir -p /tmp/unpack && tar -xzf "$pkg" -C /tmp/unpack
    tar -xzf /tmp/unpack/data.tar.gz -C /
    rm -rf /tmp/unpack
done

for f in /etc/uci-defaults/99_init_nikki /etc/uci-defaults/99_firewall_nikki /etc/uci-defaults/99_migrate_nikki; do
    [ -f "$f" ] && sh "$f"
done
```

### **3. 配置核心开机解压到内存**

从 MetaCubeX 官方 Release 下载 `mihomo-linux-arm64-v1.19.34.gz`（保留 `.gz` 不要解压），上传到路由器的 `/etc/nikki/mihomo.gz`

接着新建开机服务脚本 `/etc/init.d/nikki-core`（注意 `START=98` 必须比 `/etc/init.d/nikki` 的 `99` 小，保证先解压核心再开代理）：

```shellscript
cat << 'EOF' > /etc/init.d/nikki-core
#!/bin/sh /etc/rc.common
START=98

boot() {
    start
}

start() {
    if [ ! -x /tmp/mihomo ]; then
        gzip -dc /etc/nikki/mihomo.gz > /tmp/mihomo
        chmod +x /tmp/mihomo
    fi
    ln -sf /tmp/mihomo /usr/bin/mihomo
}
EOF

chmod +x /etc/init.d/nikki-core
/etc/init.d/nikki-core enable
/etc/init.d/nikki-core start
```

运行 `/usr/bin/mihomo -v`，能正常打印出版本号说明核心就位了

### **4. 导入订阅的坑**

在 LuCI 的 `服务 -> Nikki` 里填入订阅链接启动时，很容易遇到：

1. `geoip.metadb` 下载超时损坏：首次启动还没挂上代理，路由器去 GitHub 拉取 MMDB 很容易超时并在 `/etc/nikki/run/geoip.metadb` 留下一个残缺文件，导致自检一直报 `MMDB invalid`
   建议直接在电脑上先下载好完整的 `geoip.metadb` 并传到 `/etc/nikki/run/geoip.metadb`
2. 订阅自带的 `proxy-server-nameserver` 导致所有节点解析失败：具体情况为：服务显示 `running`，但日志里所有节点域名全部报 `dns resolve failed`。排查合并后的配置发现，有些机场或订阅转换生成的 YAML 会自带配置 `proxy-server-nameserver: udp://127.0.0.1:7874`，指向本地不存在的端口，而 Nikki 默认关闭了 DNS 覆写
   解决办法是在 Nikki 的覆写设置里开启 Nameserver 覆盖，把解析节点域名用的 `proxy-server-nameserver` 显式改成 `223.5.5.5` 和 `119.29.29.29`：

```shellscript
uci set nikki.mixin.dns_nameserver='1'
uci commit nikki
```

3. 重启后节点选择重置：每次重启重新合并配置后，手动选好的地区节点可能跳回默认第一项，需要在 Mixin 里加上 `store-selected: true` 持久化节点选择

## **最后**

刷完之后，连接 WiFi ，测试神秘不存在的网站，一切正常

然而却花了一整个晚上

但是看到赏心悦目的 openwrt 配置页，哪怕花一整个晚上又如何呢

毕竟已经很久没有酣畅淋漓的研究什么东西了

![](./images/01.webp)

[记录](/categories/record)

[记录](/tags/record)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[12月 8, 2026

#### Redmi AX6000 刷 OpenWrt

前言 买了个无线中继用的 Redmi AX6000（型号 RB06），想着刷个 OpenWrt 挂透明代理，即可无缝直连 网上有现成的教程，但是因为我之前用的 无线中继模式 ，因此按照网上教程竟然没效果，故开始了一晚上的研究 这告诉我们：要在中午刷机，因为早晚会出事 文章由我提供原始数据，极其猫（G](/archives/redmi-ax6000)

[7月 2, 2026

#### 大二总结

emmm，按理说其实应该上学期就写一篇总结（队友都写了） 但是我有点懒，所有大二过完了才来写（ 流水账警告 7月 这时候刚刚考完大一下的期末考试，迎来了我的暑假 刚到家第二天便去朋友家里弹琴，碰下很久没碰过的真钢 第三天便迎来了比赛，L3hCTF，战绩还行 然后在CTF，钢琴，羽毛球，游戏的循环中，](/archives/sophomore-summary)

[4月 17, 2026

#### 记第二届腾讯云智能渗透挑战赛

前言 最近打了第二届腾讯云智能渗透挑战赛 我们写的agent第一天非常猛，最强的时候冲到了第四，第一天结束后是第五 可惜设计时没怎么考虑多点渗透和域渗透，因此后面几天较为乏力，最终只拿到了第19名的名次 开源链接如下，仅保留了核心部分，删除了比赛定制功能（比赛API等） ENOCH-lyn/tenc](/archives/tencent-pentration)

[下一篇](#)
[上一篇

如何 FIRE](/archives/how-to-fire)
