---
title: 【比赛】拔尖人才选拔班考试（取证部分）
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/dc55355e
published_at: '2026-10-23'
archived_at: '2027-01-01'
category: 07-blueteam-defense
tags:
- y2026
- 取证
- 完结
- 比赛
summary: '检材密码: @#@20251210@#@KAOshiXuanBa%%&&@#@ 检材链接: https://pan.baidu.com/s/10PLPNBZlezoXluwDsgJfLA?pwd=es26 提取码: es26
  部分题目和 26 e 证个人一样，题目一样的会进行标注，解析中提到 w'
license: 版权归原作者所有
content_hash: sha256:021d8a4daf88373fe2dbae75c3348b3d1f448bfef1f82c6ce1df904655d90932
---

> **原文标题**：【比赛】拔尖人才选拔班考试（取证部分）
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/dc55355e>
> **发布日期**：2026-10-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
检材密码: @#@20251210@#@KAOshiXuanBa%%&&@#@
检材链接: https://pan.baidu.com/s/10PLPNBZlezoXluwDsgJfLA?pwd=es26 提取码: es26
```

> 部分题目和 26 e 证个人一样，题目一样的会进行标注，解析中提到 wp 指 e 证提供 wp 因此部分题目存疑无官方解析仅为公众号文章说法

- 致谢公众号文章：<https://mp.weixin.qq.com/s/tbhr9NX-kQfkCAVZtNelhA>

![dc55355e-3.png](./images/01.webp)

### 1. 嫌疑人在2025-12-03 17:15下载过一个文件，请找到该文件，计算器 SHA1值，写出其后6位（答案格式：字母大写）【26e 证个人】

![dc55355e-2.png](./images/02.webp)

```
EA2FC53AEFBC71EDAFF35C15F4E529A015E56252
E56252
```

### 2. 嫌疑人加密磁盘的 BitLocker 恢复密钥后6位是多少？【26e 证个人】

![dc55355e-1.png](./images/03.webp)

```
655930-061281-378136-142109-145530-498135-596057-692560
692560
```

### 3. 请问考试时间是哪一天？（答案格式：1990.10.10）【26e 证个人】

> 知识点：npbk 夜神模拟器的备份, 实际上是一个 PKZIP 压缩包, 导出并解压即可得到虚拟机的虚拟磁盘文件，使用 FTK Imager 打开虚拟磁盘—— [npbk](/posts/b4596e72/#8-%E5%9C%A8%E6%89%8B%E6%9C%BA%E6%A8%A1%E6%8B%9F%E5%99%A8%E4%B8%AD%E5%8B%92%E7%B4%A2%E8%BD%AF%E4%BB%B6-apk-%E5%8C%85%E7%9A%84-sha256-%E5%80%BC)

- 嵌套 npbk 文件改后缀后得到虚拟磁盘文件导入火眼

![dc55355e-4.png](./images/04.webp)

![dc55355e-5.png](./images/05.webp)

```
2025.12.06
```

### 4. 嫌疑人知乎账号的密码是多少？（答案格式：按实际值填写）【26e 证个人】

![dc55355e-6.png](./images/06.webp)

```
lee@456123
```

> 这道题需要解密开机密码才可以做，然而在考核中明令禁止不能连接互联网，所以火眼梭不了，只能考虑 nthash 爆破，然而比赛中，提供给我们的电脑没有安装 hashcat 等，所以出不来，赛后也是感慨万分。

### 5. 接上题，该考生（邓博）的座位号是多少？（答案格式：纯数字）

![dc55355e-9.png](./images/07.webp)

![dc55355e-10.png](./images/08.webp)

- 最近项目发现屏幕截图↑，考场安排.rar 的密码：苗老师这是你要的上午考场安排表
- 得知习惯：密码是文件后一句话

![dc55355e-14.png](./images/09.webp)

- 按习惯，密码为：这是周六的座位安排有几个人你到时候搞一下

![dc55355e-12.png](./images/10.webp)

- 疑似密码：haohaokanyixia

![dc55355e-41.png](./images/11.webp)

- 通过时间戳定位图片名

![dc55355e-13.png](./images/12.webp)

- 得到重点对象文件：

```
这次帮助的重点对象：
赵兵
高帆
邓博
刘龙
```

> 这里直接认定嫌疑人叫邓博了【应该是题目顺序错了根据 e 证的题目可以判断】所以题干改了一下

![dc55355e-18.png](./images/13.webp)

```
2
```

### 6. 请找到考试培训视频，写出其培训内容（答案格式：按实际值填写）【26e 证个人】

> 用 xways 及火眼打开后没发现有视频，于是在 xways 里面对其进行磁盘快照（胡佬教（一）中的两个是和数据恢复有关的，并且胡佬推荐做数据恢复用 ufs，尤其涉及*nix 文件系统的话 ufs 更好）

> 一般使用X-ways司法分析软件案件加载证据文件或磁盘以后，首先要对磁盘进行磁盘快照，经过磁盘快照以后，它会把案件中的压缩文件、电子邮件以及附件解开，删除的数据恢复出来。经过磁盘快照的数据会比未经过磁盘快照时的文件数量更多，此时进行搜索得到的结果也会更准确

![dc55355e-19.png](./images/14.webp)

- 原有20.0 xwf 无法加载资料.vhd 通过20.5成功加载

![dc55355e-27.png](./images/15.webp)

![dc55355e-28.png](./images/16.webp)

![dc55355e-26.png](./images/17.webp)

- 使用 potplayer 或者 mplayer 打开

![dc55355e-25.png](./images/18.webp)

![dc55355e-24.png](./images/19.webp)

```
朗读与表达能力训练
```

### 7. 嫌疑人电脑曾经被哪个 IP 远程连接过？（答案格式：192.168.1.1）

![dc55355e-15.png](./images/20.webp)

```
58.220.67.210
```

### 8. 请计算检材源盘的 SHA1值后6位（答案格式：字母大写）

```
F98790BD49A2EDE6DF3EE16D4533F0AADE7BDBBF
7BDBBF
```

### 9. 请找到嫌疑人电脑上的学习资料，写出其一共有多少份？（答案格式：纯数字）

![dc55355e-20.png](./images/21.webp)

- 添加为新检材

![dc55355e-21.png](./images/22.webp)

```
18 #标答没有算入第一个
```

### 10. 嫌疑人安装在考试机上的远控软件的默认密码是多少？【26e 证个人】

![dc55355e-16.png](./images/23.webp)

```
lee@202512031500
```

![dc55355e-23.png](./images/24.webp)

- 仿真看到 foxmail 邮件

![dc55355e-29.png](./images/25.webp)

![dc55355e-30.png](./images/26.webp)

![dc55355e-40.png](./images/27.webp)

- vc 挂载疑似容器的现场工具.exe，密码是`lee@202512031500`，密匙文件是 key.txt，得到：

![dc55355e-31.png](./images/28.webp)

![dc55355e-32.png](./images/29.webp)

```
admin@8099
```

### 11. 嫌疑人考试作弊帮助的重点考生中，第三个考生的身份证号是多少？（答案格式：按实际值填写）【26e 证个人】

- 邓博+考生信息

![dc55355e-38.png](./images/30.webp)

```
652701198512112035
```

### 12. 嫌疑人在2025-12-03 17:15使用 AI 智能工作台开启了什么标题内容的话题？（答案格式：按实际值填写）[26e 证个人](/posts/fc69f381/#12-%E9%80%9A%E8%BF%87%E5%AF%B9%E8%AE%A1%E7%AE%97%E6%9C%BA%E5%88%86%E6%9E%90%E5%AB%8C%E7%96%91%E4%BA%BA%E5%9C%A82025-12-03-1715%E4%BD%BF%E7%94%A8-ai-%E6%99%BA%E8%83%BD%E5%B7%A5%E4%BD%9C%E5%8F%B0%E5%BC%80%E5%90%AF%E4%BA%86%E4%BB%80%E4%B9%88%E6%A0%87%E9%A2%98%E5%86%85%E5%AE%B9%E7%9A%84%E8%AF%9D%E9%A2%98%E7%AD%94%E6%A1%88%E6%A0%BC%E5%BC%8F%E6%8C%89%E5%AE%9E%E9%99%85%E5%80%BC%E5%A1%AB%E5%86%99-%E6%8B%94%E5%B0%96%E7%8F%ADpostsdc55355e12-%E5%AB%8C%E7%96%91%E4%BA%BA%E5%9C%A82025-12-03-1715%E4%BD%BF%E7%94%A8-ai-%E6%99%BA%E8%83%BD%E5%B7%A5%E4%BD%9C%E5%8F%B0%E5%BC%80%E5%90%AF%E4%BA%86%E4%BB%80%E4%B9%88%E6%A0%87%E9%A2%98%E5%86%85%E5%AE%B9%E7%9A%84%E8%AF%9D%E9%A2%98%E7%AD%94%E6%A1%88%E6%A0%BC%E5%BC%8F%E6%8C%89%E5%AE%9E%E9%99%85%E5%80%BC%E5%A1%AB%E5%86%9926e-%E8%AF%81%E4%B8%AA%E4%BA%BA)

- 仿真可以简单发现 ai 智能工作台是 ima

![dc55355e-17.png](./images/31.webp)

![dc55355e-22.png](./images/32.webp)

```
考试作弊的案例
```

> 法2：定位到ima软件，查看其历史数据文件Users/lee/AppData/Local/ima.copilot/User Data/Default/History。查看数据库，找到对应记录，转换时间戳，找到对应的标题。

![dc55355e-34.png](./images/33.webp)

![dc55355e-35.png](./images/34.webp)

### 13. 请问考试当天上午开放了几个考场？（答案格式：纯数字）【26e 证个人】

> 官方 wp 答案是 6，就是考场信息.zip 的内容而不是考场信息_完整.zip 的内容
> 原因应该是：苗老师这是你要的上午考场安排表
> 问的是上午而不是完整的

### 14. 请找到考生“萧淑英”的手机号（答案格式：11位数字）【26e 证个人】

![dc55355e-36.png](./images/35.webp)

![dc55355e-37.png](./images/36.webp)

```
18101386948
```
