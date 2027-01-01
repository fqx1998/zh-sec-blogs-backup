---
title: IDA Pro 9.0 ARM64 调试 WZR 寄存器崩溃问题
author: s1nk
blog_name: s1nk != sink
blog_url: https://blog.gaoyucan.site/
source_url: https://blog.gaoyucan.site/posts/ida-pro-9-0-arm64-%E8%B0%83%E8%AF%95-wzr-%E5%AF%84%E5%AD%98%E5%99%A8%E5%B4%A9%E6%BA%83%E9%97%AE%E9%A2%98
published_at: '2024-12-25'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- IDA Pro
- 逆向工程
summary: 问题描述IDA Pro 9.0 （截止至2024年12月26日最新版本，SP1）在调试 ARM64 程序时，鼠标点击或者悬浮在 WZR 寄存器上，如图所示弹框。点击 OK 或 关闭 均导致 IDA Pro 卡死。 问题分析Mac
  上 IDA 的 arm.dylib inline 有点严重不太好看，这里以 Windows...
license: 版权归原作者所有
content_hash: sha256:dc65051b9ff64fadf26a4c243c621d945d3c7cf1b9da4f899d342533a22d6b88
---

> **原文标题**：IDA Pro 9.0 ARM64 调试 WZR 寄存器崩溃问题
> **作者 / 博客**：s1nk（[s1nk != sink](https://blog.gaoyucan.site/)）
> **原文链接**：<https://blog.gaoyucan.site/posts/ida-pro-9-0-arm64-%E8%B0%83%E8%AF%95-wzr-%E5%AF%84%E5%AD%98%E5%99%A8%E5%B4%A9%E6%BA%83%E9%97%AE%E9%A2%98>
> **发布日期**：2024-12-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## **问题描述**

IDA Pro 9.0 （截止至2024年12月26日最新版本，SP1）在调试 ARM64 程序时，鼠标点击或者悬浮在 WZR 寄存器上，如图所示弹框。点击 `OK` 或 `关闭` 均导致 IDA Pro 卡死。

![image.png](./images/01.webp)

## 问题分析

Mac 上 IDA 的 arm.dylib inline 有点严重不太好看，这里以 Windows 的为例报错的地方代码如下，确实是没有针对 WZR 寄存器 160 的处理逻辑，导致会弹出这个框。

![image.png](./images/02.webp)

调试发现点击这个框的 OK，如果再次进入这个弹框的逻辑，就会导致IDA卡死；反之如果OK后没有再次走到这个弹框的逻辑，就没事。所以，应该是UI框架的问题？直接把这个框的显示调用全都NOP 掉就好了。

附上 SP1 版本 ARM IDA Pro 的 Patch 脚本

```python
import re

def main():
    with open('/Users/gaoyucan/Documents/CTF/arm.dylib', 'rb') as fp:
        content = fp.read()
        pattern = re.compile(b'\x00\xD4\x3C\x91....')
        content = pattern.sub(b'\x00\xD4\x3C\x91\x1F\x20\x03\xD5', content)
    with open('/Users/gaoyucan/Documents/CTF/arm_patched.dylib', 'wb') as fp:
        fp.write(content)

if __name__ == '__main__':
    main()
```
