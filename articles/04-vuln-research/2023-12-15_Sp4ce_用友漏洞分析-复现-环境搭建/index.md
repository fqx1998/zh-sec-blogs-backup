---
title: 用友漏洞分析+复现-环境搭建
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/b1f2.html
published_at: '2023-12-15'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- 代码审计
- 漏洞分析
summary: '代码获取略 环境部署 OS: Server 2022DB: 08R2 步骤 解压获取的代码，获得如下目录 解压NC6.5到任意目录 双击setup后安装过程略 装完后配置数据库初始化 USE mastergoIF DB_ID
  (N''NC65'') IS NOT NULLDROP DATABASE [NC65]goCREA...'
license: 版权归原作者所有
content_hash: sha256:9e9c4777d0b25536ce334e59fc9b156e4c4a4101ec009adc2973b557fe831379
---

> **原文标题**：用友漏洞分析+复现-环境搭建
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/b1f2.html>
> **发布日期**：2023-12-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 代码获取

略

# 环境部署

> OS: Server 2022
> DB: 08R2

## 步骤

1. 解压获取的代码，获得如下目录

   ![](./images/01.webp)
2. 解压NC6.5到任意目录

   ![](./images/02.webp)

   ![](./images/03.webp)

   ![](./images/04.webp)
3. 双击setup后安装过程略
4. 装完后配置

   ![](./images/05.webp)

   数据库初始化

   ![](./images/06.webp)

```sql
USE master
go
IF DB_ID (N'NC65') IS NOT NULL
DROP DATABASE [NC65]
go
CREATE DATABASE [NC65]
go
ALTER DATABASE [NC65] ADD FILEGROUP [NNC_DATA01]
go
ALTER DATABASE [NC65] ADD FILEGROUP [NNC_DATA02]
go
ALTER DATABASE [NC65] ADD FILEGROUP [NNC_DATA03]
go
ALTER DATABASE [NC65] ADD FILEGROUP [NNC_INDEX01]
go
ALTER DATABASE [NC65] ADD FILEGROUP [NNC_INDEX02]
go
ALTER DATABASE [NC65] ADD FILEGROUP [NNC_INDEX03]
go
ALTER DATABASE [NC65] ADD FILE(NAME = N'nnc_data01', FILENAME = N'C:\NC\nnc_data01_Data.NDF' , SIZE = 500, FILEGROWTH = 200) TO FILEGROUP [NNC_DATA01]
go
ALTER DATABASE [NC65] ADD FILE(NAME = N'nnc_data02', FILENAME = N'C:\NC\nnc_data02_Data.NDF' , SIZE = 500, FILEGROWTH = 200) TO FILEGROUP [NNC_DATA02]
go
ALTER DATABASE [NC65] ADD FILE(NAME = N'nnc_data03', FILENAME = N'C:\NC\nnc_data03_Data.NDF' , SIZE = 500, FILEGROWTH = 200) TO FILEGROUP [NNC_DATA03]
go
ALTER DATABASE [NC65] ADD FILE(NAME = N'nnc_index01', FILENAME = N'C:\NC\nnc_index01_Data.NDF' , SIZE = 500, FILEGROWTH = 100) TO FILEGROUP [NNC_INDEX01]
go
ALTER DATABASE [NC65] ADD FILE(NAME = N'nnc_index02', FILENAME = N'C:\NC\nnc_index02_Data.NDF' , SIZE = 500, FILEGROWTH = 100) TO FILEGROUP [NNC_INDEX02]
go
ALTER DATABASE [NC65] ADD FILE(NAME = N'nnc_index03', FILENAME = N'C:\NC\nnc_index03_Data.NDF' , SIZE = 500, FILEGROWTH = 100) TO FILEGROUP [NNC_INDEX03]
go
```

调整临时表空间

```sql
declare @name char(50)
       declare @sql nvarchar(500)
       select @name=rtrim(name) from tempdb.dbo.sysfiles where status & 0x40 != 0x40
       set @sql='alter database tempdb modify file ( name='+@name+',size=600mb,filegrowth=10mb)'
       exec master.dbo.sp_executesql @sql
```

配置数据源、文件服务器等，然后关闭

![](./images/07.webp)

![](./images/08.webp)

这里的服务器配置只生效第一条

![](./images/09.webp)

5. 获取license
进入`C:\yonyou\home\bin\sysConfig.bat`

![](./images/10.webp)

按照文档步骤生成license

![](./images/11.webp)

6. 重启服务后即可使用

![](./images/12.webp)

7. 安装各类模块

![](./images/13.webp)

## 调试配置

idea新建JVM远程调试

![](./images/14.webp)

用友配置工具里最后加上这段然后启动

![](./images/15.webp)

随便断个点

![](./images/16.webp)

成功断下

## 坑

1. 在模块安装后不能中途取消，否则数据库会出错
2. 双网卡需先配置成单网卡后再启动
