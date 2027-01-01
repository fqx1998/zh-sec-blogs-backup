---
title: Root DevEco-Studio OpenHarmonyOS Emulator on macOS
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/root-deveco-studio-openharmonyos-emulator-on-macos
published_at: '2025-08-24'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 逆向工程
summary: 修改 system.img 本节内容参考自：https://wuxianlin.com/2024/10/27/root-harmonyos-next-emultor/ 挂载 system.img sudo mount -o rw,loop
  system.img ~/system_oho 修改 system/etc/pa...
license: 版权归原作者所有
content_hash: sha256:d48e24e48e22a2c0d66560ddc70cfa01f66f24fe1ba8503b358ee0db1727eb09
---

> **原文标题**：Root DevEco-Studio OpenHarmonyOS Emulator on macOS
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/root-deveco-studio-openharmonyos-emulator-on-macos>
> **发布日期**：2025-08-24 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 修改 system.img

> 本节内容参考自：<https://wuxianlin.com/2024/10/27/root-harmonyos-next-emultor/>

1. 挂载 system.img

   `sudo mount -o rw,loop system.img ~/system_oho`
2. 修改 system/etc/param/ohos.para

   `const.secure=1` -> `const.secure=0`

   `const.debuggable=0` -> `const.debuggable=1`
3. 修改 system/etc/param/hdc.para

   参考 [非root版本文件内容](https://gitee.com/openharmony/developtools_hdc/blob/OpenHarmony-5.0.1-Release/src/daemon/etc/hdc.para) 和 [root版本文件内容](https://gitee.com/openharmony/developtools_hdc/blob/OpenHarmony-5.0.1-Release/src/daemon/etc/hdc.root.para) 修改即可
4. 修改 system/etc/init/hdcd.cfg

   参考 [非root版本文件内容](https://gitee.com/openharmony/developtools_hdc/blob/OpenHarmony-5.0.1-Release/src/daemon/etc/hdcd.cfg) 和 [root版本文件内容](https://gitee.com/openharmony/developtools_hdc/blob/OpenHarmony-5.0.1-Release/src/daemon/etc/hdcd.root.cfg) 修改即可，其中 hdcd 的 selinux 上下文设置为 `u:r:hdcd:s0` ， 也就是不改。
5. 修改 system/etc/selinux/system_common.cil

   `(type sh)` -> `(typepermissive sh)`
6. 取消挂载

## Patch emulator

按照上面的方法对 system.img 进行 patch 后，发现镜像文件检验失败无法启动镜像（我镜像你也要校验，真下头

![image.png](./images/01.webp)

对 Emulator 文件进行逆向后发现，校验的实现在 `CheckImage::CheckSign` 函数

![image.png](./images/02.webp)

patch 也比较简单 `VerifyReleaseCmsFile` 函数修改为 `return 0` 即可。 然后重新签名一下

```bash
sudo codesign -s - --entitlements app.entitlements --force  Emulator_patched
```

其中 app.entitlements 的内容为

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "<http://www.apple.com/DTDs/PropertyList-1.0.dtd>">
<plist version="1.0">
<dict>
    <key>com.apple.security.hypervisor</key>
    <true/>
</dict>
</plist>
```

![image.png](./images/03.webp)

签名部分参考自：<https://stackoverflow.com/questions/64642062/apple-hypervisor-is-completely-broken-on-macos-big-sur-beta-11-0-1>
