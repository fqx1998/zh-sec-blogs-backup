---
title: 一探短文件名
author: gh0st
blog_name: Chen's Blog
blog_url: https://gh0st.cn/
source_url: https://gh0st.cn/archives/2018-11-14/1
published_at: '2018-11-14'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 短文件名
summary: 短文件名
license: 版权归原作者所有
content_hash: sha256:7250bbc5083d44ceedc09e400b9a07e4cee9464d44d5af70f03342884a2338c8
---

> **原文标题**：一探短文件名
> **作者 / 博客**：gh0st（[Chen's Blog](https://gh0st.cn/)）
> **原文链接**：<https://gh0st.cn/archives/2018-11-14/1>
> **发布日期**：2018-11-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

November 14, 2018

> **免责声明**
>  本文仅用于技术分享与学习交流，文中涉及的技术、工具及思路仅供安全研究与合法授权测试使用。
>  任何个人或组织不得将本文内容用于非法用途，因滥用本文信息所产生的一切后果由使用者自行承担，笔者不承担任何直接或间接责任。
>  如需转载或引用，请注明出处并保持文章完整性，未经许可不得用于商业用途。

# 短文件名

最近看见一些漏洞利用到了短文件名回想到之前发现的漏洞，发现自己对短文件名的原理一无所知，现在来一探究竟。

## 什么是短文件名

> windows下的文件短名是dos+fat12/fat16时代的产物，又称为8dot3命名法，类似于PROGRA~1（目录）或者元素周~1.exe（文件）这样的名称。 8是指文件名或目录名的主体部分小于等于8个字符 ; 3是指文件名或目录名的扩展部分小于等于3个字符 ;中间以 `.` 作为分割在FAT16文件系统中，由于FDT中的文件目录登记项只为文件名保留了8个字节，为扩展名保留了3个字节，所以DOS和Windows的用户为文件起名字时要受到8.3格式的限制。

查看Windows下的短文件名：

![windows](./images/01.webp)

可以看见图中的`123123~1.TXT`，就是`1231231231231231232.txt`的短文件名表示。

**为什么现在Windows系统还存在短文件名这种表示？**

> 从win95开始，采用fat32已经支持长文件名，但是为了保持兼容性，保证低版本的程序能正确读取长文件名文件，每当创建新文件或新目录时，系统自动为所有长文件名文件创建了一个对应的短文件名。使这个文件既可以用长文件名寻址，也可以用短文件名寻址。

## 短文件名命名方式

知道了什么是短文件名，再看如上文所贴图，图中文件`1231231231231231232.txt`的短文件名就是`123123~1.TXT`

**Windows短文件名8dot3命名规则**：

- 符合DOS短文件名规则的Windows下的长文件名不变
- 长文件名中的空格，在短文件名中被删除
- 删除空格后的长文件名，若长度大于8个字符，则取前6个字符，后两个字符以`~#`代替，其中 **#** 为数字，数字根据前六个字符相同的文件名的个数顺延。若个数超过10个则取前5个字符，后三个字符以`~##`代替，其中 **##** 为两位数字，若个数大于100也依此规则替换。
- 对使用多个`.`隔开的长文件名，取最左端一段转换为短文件名，取最右一段前三个字符为扩展名
- 如果存在老 OS 或程序无法读取的字符，用`_`替换

![windows](./images/02.webp)

## 关闭短文件名

将Windows注册表（`HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem`）中的`NtfsDisable8dot3NameCreation`这一项的值设为 1

CMD实现关闭短文件名：

```cmd
reg add "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem" /v NtfsDisable8dot3NameCreation /d 1 /t REG_DWORD /f
```

如果想开启（将值设为0）：

```cmd
reg add "HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem" /v NtfsDisable8dot3NameCreation /d 0 /t REG_DWORD /f
```

**需要注意**：即使关闭了短文件名功能，也不会删除原有创建过的短文件名
