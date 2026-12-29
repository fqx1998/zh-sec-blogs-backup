---
title: OSCP学习笔记（1）——Linux基础
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/03/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%881%EF%BC%89-linux%E5%9F%BA%E7%A1%80
published_at: '2023-03-26'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- OSCP
- 渗透
summary: 查询指令的若干方法 tldr too long don’t read tldr [command]…
license: 版权归原作者所有
content_hash: sha256:b8d21dce104c96b92b582530c830a867fe7b73ac6c309242ffe7a6178f65bf80
---

> **原文标题**：OSCP学习笔记（1）——Linux基础
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/03/oscp%E5%AD%A6%E4%B9%A0%E7%AC%94%E8%AE%B0%EF%BC%881%EF%BC%89-linux%E5%9F%BA%E7%A1%80>
> **发布日期**：2023-03-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 查询指令的若干方法

1. tldr
   too long don’t read

```bash
tldr [command]
tldr --update
```

2. man系统手册

```bash
man [-k]/[N] [command]
```

3. which/whereis/whatis/locate
   查询指令所在目录，如果不存在可以先执行
   “`updatedb“`更新文件目录

### systemctl

启用或关闭系统服务

```bash
systemctl start/enable/stop/disable [service]
```

列出所有服务

```bash
systemctl list-unit-files
```

### ss

查询所有tcp套接字

```bash
ss -anltp
```

### ENV

```bash
$SHELL #使用的shell类型
$USER #当前用户
$PWD #当前目录
$PATH #程序目录
$$ #当前shell的pid
export a=b #定义全局环境变量
env #查看所有环境变量
```

### 管道(|)&重定向(><)

1. 标准输入(STDIN-O)：向程序输入数据
   > <从某文件输入
2. 标准输出(STDOUT-1)：程序的输出（默认输出到当前终端）
   > > 输出到某文件
   > >>追加输出到某文件
3. 标准报错(STDERR-2)：报错消息（默认输出到当前终端）
   > \2>/dev/null将错误输出丢弃
4. 管道[command1] | [command2]
   > 指令1的标准输出传输至指令2的标准输入

### grep

```bash
grep [-R递归搜索] [-i忽略大小写] [-E正则表达式] [目标] [目录/文件]
```

### find

```bash
find [目录] [-regex '正则表达式']
```

### sed

替换

```bash
sed [-i替换文件] 's/REPLACE/TARGET/g' [FILENAME(ONLY -i)]
```

### cut/awk

内容提取单个分隔符

```bash
cut [-d '分隔符'（单个字符）] [-f NUM（取第NUM部分）]
```

多个字符

```bash
awf [-F "分隔符"] '{print $NUM1"\n"$NUM2}'（输出格式）
```

### sort/uniq

去除重复的

```bash
sort -u
```

倒序排序

```bash
sort -run
```

去重并且显示数量

```bash
uniq -c
```

### openssl

生成Linux用户密码

```bash
openssl passwd [-1 MD5加密] [PASSWORD]
```

### comm

comm，分别会显示A B AB

```bash
comm [-123 不显示哪些行数] [file1] [file2]
```

diff

```bash
diff [-c上下文格式] [-u统一格式] [file1] [file2]
```

vimdiff交互界面

```bash
vimdiff [file1] [file2]
```

### ps

```bash
ps [-e所有进程] [-f全部格式]
ps [aux（显示BSD格式）]
```

### kill

```bash
kill [-9强制kill] [pid]
```

### tail

```bash
tail [-f实时监控] [-n NUM（显示结尾NUM行）] [file]
```

### wget/curl/axel

wget支持http/https/ftp

```bash
wget -O [NEW_NAME] [URL]
```

curl支持IMAP/S,POP3/S,SCP,SFTP,SMB/S,SMTP/S,TELNET,TFTP,执行下载、上传等操作

```bash
curl -o [NEW_NAME] [URL]
```

axel支持FTP/HTTP加速下载，分片断点续传

```bash
axel -a [-n NUM（分片NUM）] -o [NEW_NAME] [URL]
```

### alias

别名，重复指令简化
例如将
“`lsa“`设置为“`ls -la“`

```bash
alias lsa='ls -la'
unalias lsa
```

别名持久化
“`/etc/bash.bashrc“`和“`~/.bashrc“`

### 文件属性

查看文件属性

```bash
lsattr
```

修改属性（只需要可写）

```bash
chattr [-i修改只读i属性]
```
