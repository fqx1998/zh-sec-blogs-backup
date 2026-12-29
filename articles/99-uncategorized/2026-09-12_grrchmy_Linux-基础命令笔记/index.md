---
title: Linux 基础命令笔记
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/09/12/linux-ji-chu-ming-ling-bi-ji
published_at: '2026-09-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Linux 基础命令笔记 一、系统信息类 命令 功能描述 date 显示当前日期…
license: 版权归原作者所有
content_hash: sha256:2095fab5762b731292a625801bf7d7c60f03ddd4efee431e912b973ceae455de
---

> **原文标题**：Linux 基础命令笔记
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/09/12/linux-ji-chu-ming-ling-bi-ji>
> **发布日期**：2026-09-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年9月12日2026年9月12日[工具与笔记](https://grrchmy.cn/category/%e5%b7%a5%e5%85%b7%e4%b8%8e%e7%ac%94%e8%ae%b0/)

# Linux 基础命令笔记

## 一、系统信息类

| 命令 | 功能描述 |
| --- | --- |
| `date` | 显示当前日期和时间 |
| `cal` | 显示当月的日历 |
| `uptime` | 显示系统从开机到现在所运行的时间 |
| `w` | 显示登录的用户 |
| `whoami` | 查看你的当前用户名 |
| `uname -a` | 显示内核信息 |
| `cat /proc/cpuinfo` | 查看 cpu 信息 |
| `cat /proc/meminfo` | 查看内存信息 |
| `df` | 显示磁盘占用情况 |
| `du` | 显示目录空间占用情况 |
| `free` | 显示内存及交换区占用情况 |

---

## 二、基础文件 / 目录操作

| 命令 | 功能描述 |
| --- | --- |
| `pwd` | 查看当前所在目录 |
| `ls` | 查看当前目录下的文件和文件夹 |
| `ls -a` | 查看详细文件（包含隐藏文件） |
| `ls --all` | 显示详细的信息 |
| `cd ..` | 回到当前目录的上一级目录 |
| `cd -` | 回到上一次所在的目录 |
| `mkdir` | 创建一个目录 |
| `mkdir -p` | 递归式创建嵌套目录 |
| `rmdir 空目录名` | 删除空目录 |
| `rm -rf 文件名` | 删除一个或多个文件 / 目录 |
| `cat 文件名` | 一屏查看文件内容 |
| `more 文件名` | 分页查看文件内容 |
| `less 文件名` | 可控分页查看文件内容 |
| `touch file1 file2` | 创建多个文件 |
| `mv 路径/文件 /路径/文件` | 移动文件到目标路径 |
| `mv 文件名 新名称` | 在当前目录下改名 |
| `cp /路径/文件 ./` | 复制文件到当前目录 |

---

## 三、文件查找类

| 命令 | 功能描述 |
| --- | --- |
| `find [目录] [规则] [action]` | find 命令基础格式 |
| `*.txt` | 模糊查询 txt 后缀文件 |
| `-iname` | 不区分大小写的文件名匹配 |
| `-name` | 区分大小写的文件名匹配 |
| `find / -mtime 1` | 查找根目录下最后 1 天修改的文件 |
| `find / -atime 1` | 查找根目录下最后 1 天访问的文件 |
| `find / -mtime +50 -mtime -100` | 查找根目录下 50~100 天内修改的文件 |
| `find / -cmin -60` | 查找过去 1 小时内改变的文件 |
| `find / -mmin -60` | 查找过去 1 小时内修改的文件 |
| `find / -amin -60` | 查找过去 1 小时内访问的文件 |
| `find . -name test.txt` | 在当前目录查找 test.txt |
| `find /home/ -name test.txt` | 在 /home 目录查找 test.txt |

---

## 四、文件压缩与解压

### zip 格式

| 命令 | 说明 |
| --- | --- |
| `zip 压缩文件名 源文件` | 压缩文件 |
| `zip -r 压缩文件名 源目录` | 压缩目录 |
| `unzip 压缩文件` | 解压缩文件 |

### .gz 格式

| 命令 | 说明 |
| --- | --- |
| `gzip 源文件` | 压缩为 .gz 格式，源文件消失 |
| `gzip -c 源文件 > 压缩文件` | 压缩为 .gz 格式，保留源文件 |
| `gzip -r 目录` | 压缩目录下所有子文件（不压缩目录本身） |
| `gzip -d 压缩文件` | 解压缩文件 |
| `gunzip 压缩文件` | 解压缩文件 |
| `gunzip -r 目录` | 解压缩目录下子文件 |

### .tar.bz2 格式

| 命令 | 说明 |
| --- | --- |
| `tar -jcvf 压缩包名.tar.bz2 源文件` | 压缩为 .tar.bz2 格式 |
| `tar -jxvf 压缩包名.tar.bz2 [-C 解压位置]` | 解压缩，可指定解压目录 |

---

## 五、端口查看

| 命令 | 功能描述 |
| --- | --- |
| `netstat -nupl` | 查看 UDP 类型的端口 |
| `netstat -ntpl` | 查看 TCP 类型的端口 |

| 参数 | 含义 |
| --- | --- |
| `a` | 显示所有 |
| `n` | 不查询 dns |
| `t` | 表示 tcp 协议 |
| `u` | 表示 udp 协议 |
| `p` | 显示占用的程序 |
| `l` | 显示正在监听的程序 |

---

## 六、进程管理

### 进程查询

| 命令 | 功能描述 |  |
| --- | --- | --- |
| `ps a` | 显示现行终端下的所有进程（含其他用户） |  |
| `ps U` | 以用户为主的格式显示进程 |  |
| `ps x` / `ps A` / `ps e` | 显示所有进程 |  |
| `ps f` | 完整输出进程信息 |  |
| `ps aux` | 以用户格式显示所有进程 |  |
| `ps aux | grep tomcat` | 搜索含 tomcat 的进程 |  |
| `ps aux | less` | 分页显示所有进程 |  |
| `ps -A` | 显示所有进程信息 |  |
| `ps -u root` | 显示 root 用户的进程 |  |
| `ps -ef` | 显示所有命令及命令行 |  |

### 终止进程

| 命令 | 功能描述 |
| --- | --- |
| `kill -15 pid` | 发送 SIGTERM 信号，优雅终止进程（默认行为） |
| `kill -9 pid` | 发送 SIGKILL 信号，强制终止进程 |

---

## 七、文件权限与属性

### 权限基础

| 权限符号 | 含义 | 数值 |
| --- | --- | --- |
| `r` | 可读 | 4 |
| `w` | 可写 | 2 |
| `x` | 可执行 | 1 |
| `-` | 无权限 | 0 |

### 权限赋予

| 命令 | 示例 | 说明 |
| --- | --- | --- |
| `chmod 属主:属组:其他用户 文件/目录` | `chmod 777 test.php` | 为所有用户赋予读 + 写 + 执行权限 |

### 更改文件属性

| 命令 | 功能 | 格式示例 |
| --- | --- | --- |
| `chgrp` | 更改文件属组 | `chgrp [-R] 属组名 文件名` |
| `chown` | 更改文件属主 / 属组 | ``` chown [-R] 属主名 文件名``chown [-R] 属主名:属组名 文件名 ``` |

---

## 八、用户管理

### CentOS vs Ubuntu

| 发行版 | 命令 | 行为差异 | 密码设置 |
| --- | --- | --- | --- |
| CentOS | `useradd` / `adduser` | 无区别，自动在 `/home` 建目录 | 需用 `passwd` 单独设置 |
| Ubuntu | `useradd` | 不自动建目录，不选 Shell | 需用 `passwd` 单独设置 |
| Ubuntu | `adduser` | 自动建目录，选 Shell，友好提示 | 创建时提示输入密码 |

### 用户删除

| 命令 | 功能描述 |
| --- | --- |
| `userdel 用户名` | 仅删除用户，保留目录 |
| `userdel -r 用户名` | 删除用户及相关目录 |

[Linux 基础命令笔记](https://grrchmy.cn/2026/09/12/linux-ji-chu-ming-ling-bi-ji/)
<https://grrchmy.cn/2026/09/12/linux-ji-chu-ming-ling-bi-ji/>

作者
:   清屿

发布于
:   2026年9月12日

更新于
:   2026年9月12日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#Linux](https://grrchmy.cn/tag/linux/)
