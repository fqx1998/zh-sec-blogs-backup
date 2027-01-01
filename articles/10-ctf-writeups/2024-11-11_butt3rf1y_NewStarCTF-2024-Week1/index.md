---
title: NewStarCTF 2024 Week1
author: butt3rf1y
blog_name: (｡･ω･｡)Welcome~
blog_url: https://buutt3rf1y.github.io/
source_url: https://buutt3rf1y.github.io/2024/11/11/%E5%A4%8D%E7%8E%B01
published_at: '2024-11-11'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF
summary: 复现复现！猫猫虫真可爱捏 :)
license: 版权归原作者所有
content_hash: sha256:658d79ae4476e35ec43bb0b78302a9c30f006661bcc104e8674de36e41b2512f
---

> **原文标题**：NewStarCTF 2024 Week1
> **作者 / 博客**：butt3rf1y（[(｡･ω･｡)Welcome~](https://buutt3rf1y.github.io/)）
> **原文链接**：<https://buutt3rf1y.github.io/2024/11/11/%E5%A4%8D%E7%8E%B01>
> **发布日期**：2024-11-11 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

复现复现！猫猫虫真可爱捏 :)

# Simple_encryption

ida 打开

![](./images/01.webp)

主要逻辑是根据输入的字符串长度，如果`j%3==0` ，那么就将输入的索引为`j` 的值减去 `31`，如果 `j%3==1`，加上`41`,如果 `j%3==2`，那么和 `0x55` 异或。然后值与 `buffer` 数组相比较，一样就成功，所以点进数组提取数据。

![](https://img.dkdun.cn/v1/2024/12/71cd4fc66d472b65.png)

可以写出 python 脚本

```python
buffer = [0x47, 0x95, 0x34, 0x48, 0xA4, 0x1C, 0x35, 0x88, 0x64, 0x16,
          0x88, 0x07, 0x14, 0x6A, 0x39, 0x12, 0xA2, 0x0A, 0x37, 0x5C,
          0x07, 0x5A, 0x56, 0x60, 0x12, 0x76, 0x25, 0x12, 0x8E, 0x28,
          0x00, 0x00]
for i in range(len(buffer)):
    if i % 3 == 0:
        buffer[i] += 0x1f
    if i % 3 == 1:
        buffer[i] -= 0x29
    if i % 3 == 2:
        buffer[i] ^= 0x55
    print(chr(buffer[i]), end='')
```

# ezAndroidStudy

我记得之前在哪个师傅博客看到过说先看 `.xml` 文件的 `activity` 可以快速找到。

对于 apk 文件可以先拖进模拟器运行看看里面是什么样的，然后看看提示

![](https://img.dkdun.cn/v1/2024/12/1225907047cea4d6.png)

所以查看 `AndroidManifest.xml`，看见 `activity` 只有 `work.pangbai.ezandroidstudy.Homo` 和 `work.pangbai.ezandroidstudy.MainActivity`

![](./images/02.webp)

拿到 flag1

![](./images/03.webp)

看下一个

![](./images/04.webp)

在 `resources.arsc/res/value/string.xml` 找到了

![](https://img.dkdun.cn/v1/2024/12/cdf9036f6f299c85.png)

继续看下一个

![](./images/05.webp)

`/layout/activity_main.xml` 里的 `activity_main.xml`

![](./images/06.webp)

查找 flag4

![](https://img.dkdun.cn/v1/2024/12/fd86d0f76ba83a70.png)

打开 `/res/raw` 发现目录下有个 `flag4.txt`

![](./images/07.webp)

flag 5

![](https://img.dkdun.cn/v1/2024/12/6f609d03f4d2cc66.png)

需要逆向 so 层，那么将 `.so` 提取出来，可以使用`apktool`

```nginx
apktool d ezAndroidStudy.apk -o "需要生成的文件夹"
```

将`"/lib/x86_64/libezandroidstudy.so"`丢进 ida 反编译就出来了

![](https://img.dkdun.cn/v1/2024/12/94ea73f36dd81624.png)

# ez_debug

根据题目丢进 `x64dbg` 动调

首先查找字符串，看看有没有可以字符串，可以发现有一些 `flag` 字样

![](./images/08.webp)

在 `Decrypted flag` 处下个断点运行，得到结果

![](https://img.dkdun.cn/v1/2024/12/be3f66141d6c7ac6.png)

![](./images/09.webp)

太喜欢逆向了有种做不出来但又想做的崩溃感
