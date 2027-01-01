---
title: 在Linux下使用pause
author: Mivik
blog_name: Mivik的小窝
blog_url: https://mivik.moe/
source_url: https://mivik.moe/2019/tech/pause-in-linux
published_at: '2019-09-22'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- 程序
- Linux
- Ubuntu
summary: A strange place where Mivik resides.
license: 版权归原作者所有
content_hash: sha256:403ee8fd5af6af9cf9981617d88f45d877939654b0be15e9281bf6160ca2decb
---

> **原文标题**：在Linux下使用pause
> **作者 / 博客**：Mivik（[Mivik的小窝](https://mivik.moe/)）
> **原文链接**：<https://mivik.moe/2019/tech/pause-in-linux>
> **发布日期**：2019-09-22 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2019-09-22发表2026-03-26更新[编程](/categories/%E7%BC%96%E7%A8%8B/) / [项目](/categories/%E7%BC%96%E7%A8%8B/%E9%A1%B9%E7%9B%AE/) / [C](/categories/%E7%BC%96%E7%A8%8B/%E9%A1%B9%E7%9B%AE/C/)2 分钟读完 (大约247个字)

最近发现Linux中居然没有`pause`命令…于是在查阅了教程后，自己用C写了一个

## 使用方式

`pause`: 输出`Press any key to continue...`并等待用户按下任意键

`pause [字符串]`: 输出`[字符串]`并等待用户按下任意键

## 代码

```c
#include <stdio.h>
#include <stdlib.h>
#include <termios.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
	if (argc>=2) puts(argv[1]); else puts("Press any key to continue...");
	char c;
	static struct termios oldt,newt;
	tcgetattr(STDIN_FILENO,&oldt);
	newt = oldt;
	newt.c_lflag &= ~(ICANON);
	tcsetattr(STDIN_FILENO,TCSANOW,&newt);
	system("stty -echo");
	getchar();
	system("stty echo");
	tcsetattr(STDIN_FILENO,TCSANOW,&oldt);
	return 0;
}
```

## 安装方式

### 1. 下载源代码并编译安装（推荐）

```shell
wget https://mivik.gitee.io/diq/Develop/C/pause.c -O pause.c && clang -O3 -o pause pause.c && strip pause && sudo chmod +x pause && sudo mv pause /usr/bin/ && rm -rf pause.c
```

### 2. 将源代码手动复制到本地后编译安装

```shell
clang -O3 -o pause pause.c && strip pause && sudo chmod +x pause && sudo mv pause /usr/bin/ && rm -rf pause.c
```

### 3.下载预编译的amd64版本

```shell
sudo wget https://mivik.gitee.io/diq/Develop/C/pause -O /usr/bin/pause
```

在Linux下使用pause

<https://mivik.moe/2019/tech/pause-in-linux/>

###### 作者

Mivik

###### 发布于

2019-09-22

###### 更新于

2026-03-26

###### 许可协议

#[程序](/tags/%E7%A8%8B%E5%BA%8F/)[Linux](/tags/Linux/)[Ubuntu](/tags/Ubuntu/)
