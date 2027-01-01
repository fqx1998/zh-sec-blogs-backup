---
title: 2025年Solar应急响应公益月赛-8月
author: butt3rf1y
blog_name: (｡･ω･｡)Welcome~
blog_url: https://buutt3rf1y.github.io/
source_url: https://buutt3rf1y.github.io/2025/09/06/2025%E5%B9%B4Solar%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%85%AC%E7%9B%8A%E6%9C%88%E8%B5%9B-8%E6%9C%88
published_at: '2025-09-06'
archived_at: '2027-01-01'
category: 07-blueteam-defense
tags:
- 应急响应
summary: 【任务1】勒索环境溯源排查12题目描述上机排查提交病毒家族的名称，可访问应急响应.com确定家族名称，以flag{xxx}提交 首字母大写。 1flag{Live} 【任务2】勒索环境溯源排查12题目描述提交勒索病毒预留的ID，以flag{xxxxxx}进行提交
  1flag{170605242653} 【任
license: 版权归原作者所有
content_hash: sha256:1d011c7c7808b6df23575dfcbe49d59024ddbbcc39d24d7eba365402d386070b
---

> **原文标题**：2025年Solar应急响应公益月赛-8月
> **作者 / 博客**：butt3rf1y（[(｡･ω･｡)Welcome~](https://buutt3rf1y.github.io/)）
> **原文链接**：<https://buutt3rf1y.github.io/2025/09/06/2025%E5%B9%B4Solar%E5%BA%94%E6%80%A5%E5%93%8D%E5%BA%94%E5%85%AC%E7%9B%8A%E6%9C%88%E8%B5%9B-8%E6%9C%88>
> **发布日期**：2025-09-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 【任务1】勒索环境溯源排查

```dust
题目描述
上机排查提交病毒家族的名称，可访问应急响应.com确定家族名称，以flag{xxx}提交 首字母大写。
```

![](./images/01.webp)

```dust
flag{Live}
```

# 【任务2】勒索环境溯源排查

```dust
题目描述
提交勒索病毒预留的ID，以flag{xxxxxx}进行提交
```

![](https://img.dkdun.cn/v1/2025/12/8bc0c5f778e92453.png)

```apache
flag{170605242653}
```

# 【任务3】勒索环境溯源排查

```dust
题目描述
解密并提交桌面中flag.txt.LIVE的flag，以flag{xxxx}提交
```

LIVE1.0 恢复工具官网地址：<https://www.solarsecurity.cn/tools?page=1&keyword=LIVE>

```cmd
.\LIVE_Decrypto.exe -path "F:\CTF question\Solar8\tools_files_LIVE_Decrypto\flag.txt.LIVE"
```

解密 flag.txt.LIVE

```llvm
flag{cf0971c1d17a03823c3db541ea3b4ec2}
```

# 【任务4】勒索环境溯源排查

```armasm
题目描述
提交Windows Defender删除攻击者C2的时间，以flag{2025.1.1_1:10}格式提交
```

查看 Defender 历史记录

![](https://img.dkdun.cn/v1/2025/12/7f2295445f98eb44.png)

```apache
flag{2025.8.25_10:43}
```

# 【任务5】勒索环境溯源排查

```css
题目描述
提交攻击者关闭Windows Defender的时间，以flag{2025.1.1_1:10}格式提交
```

![](https://img.dkdun.cn/v1/2025/12/2d2038555102cae7.png)

```apache
flag{2025.8.25_10:45}
```

# 【任务6】勒索环境溯源排查

```armasm
题目描述
提交攻击者上传C2的绝对路径，格式以flag{C:\xxx\xxx}提交
```

在下载目录中找到可疑程序

![](https://img.dkdun.cn/v1/2025/12/5279bbb6f5102f17.png)

```moonscript
flag{C:\Users\Administrator\Downloads\Wq12D.exe}
```

# 【任务7】勒索环境溯源排查

```gml
题目描述
提交攻击者C2的IP外联地址，格式以flag{xx.x.x.x}提交
```

把 Wq12D.exe 文件丢进微步沙箱查看

![](https://img.dkdun.cn/v1/2025/12/5dec5c5343e683cc.png)

```apache
flag{192.168.186.2}
```

# 【任务8】勒索环境溯源排查

```css
题目描述
提交攻击者加密器绝对路径，格式以flag{C:\xxx\xxx}提交
```

![](https://img.dkdun.cn/v1/2025/12/23b87ef582312f2a.png)

找到加密器

```moonscript
flag{C:\Users\Administrator\Documents\systime.exe}
```

# 【任务9】勒索环境溯源排查

```css
题目描述
溯源黑客攻击路径，利用的哪个漏洞并推测验证，提交起运行文件绝对路径，如：flag{C:\xxx\xxx\xxx}
```

![](https://img.dkdun.cn/v1/2025/12/e1cd573b8125db23.png)

```roboconf
flag{E:\ruoyi\ruoyi-admin.jar}
```
