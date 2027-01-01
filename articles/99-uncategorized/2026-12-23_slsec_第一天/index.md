---
title: 第一天
author: slsec
blog_name: SLsec 实验室
blog_url: https://slsec.top/
source_url: https://slsec.top/freshman/c-in-one-week/day-1.html
published_at: '2026-12-23'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 故事的开始总是美好的，C语言也一样。从刚入门的hello world，到Linux级别的巨型项目，C无处不在。它在成千上万台机器组成的集群上，也在你手边的手表里。 C可以很难，也可以很简单。它简单到只有寥寥无几的关键字，又难到一个人已完全无法读懂Linux的全部代码。
  我们的旅程也将从一个简单的hello world开...
license: 版权归原作者所有
content_hash: sha256:cefd7eefe2f213562e4c29cc586e68f1950419f85769121393c09de34f7df831
---

> **原文标题**：第一天
> **作者 / 博客**：slsec（[SLsec 实验室](https://slsec.top/)）
> **原文链接**：<https://slsec.top/freshman/c-in-one-week/day-1.html>
> **发布日期**：2026-12-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[SLsec 实验室](https://github.com/PDSU-SLsec)2026/12/23大约 7 分钟新生焚决C语言

---

故事的开始总是美好的，C语言也一样。从刚入门的hello world，到Linux级别的巨型项目，C无处不在。它在成千上万台机器组成的集群上，也在你手边的手表里。

C可以很难，也可以很简单。它简单到只有寥寥无几的关键字，又难到一个人已完全无法读懂Linux的全部代码。

我们的旅程也将从一个简单的hello world开始，一步步把它扩展成一个可以解释brainfuck ISA的哈佛架构虚拟机。

关于AI的使用

我们并不反对你在本项目中借助AI来解释代码的含义，但我们不希望你用AI来生成代码糊弄我们。你可以把代码丢给AI问这段代码在做什么，也可以让AI给你改代码甚至生成代码，但你不能直接不加以思考就把AI生成的代码复制粘贴过来用。AI会 != 你会，切记。

另外，这门课最终是期末考试，不是课设。考场上不会给你用AI，甚至连带自动补全的编辑器都不一定会给你。如果你执意要用AI一把梭的话......那祝你好运。

##

开始写代码之前，只需要准备两样东西：**一个 C 编译器**和**一个顺手的编辑器**。本课程使用 GCC + Make，后面的项目会通过 Makefile 编译。

提示

如果你已经能正常运行 `gcc --version`，可以直接跳过安装，只看后面的验证步骤。

###

Linux 下打开终端安装工具链：

```bash
# Ubuntu / Debian
sudo apt update && sudo apt install build-essential

# Arch Linux
sudo pacman -S base-devel
```

Windows 用户如果不想折腾原生环境，可以在 PowerShell 中用 `wsl --install -d Ubuntu` 安装 WSL2，然后在 Ubuntu 终端里执行上面的安装命令。建议把代码放在 Linux 自己的目录（比如 `~/brainfuck_vm`），不要放在 `/mnt/c/...` 下，可以少遇到很多路径和权限问题。

###

安装 MinGW-w64，并把 `gcc` 所在的 `bin` 目录加入系统 `PATH`。后面的项目会用到 `make`，可以安装 MSYS2 后在 MSYS2 终端里操作，或者把 MSYS2 的 `make` 也加入 `PATH`。

编辑器任选：VS Code、记事本、vim 都可以，代码本质上是纯文本。推荐用 VS Code，终端和文件管理都在一个窗口里。

###

打开终端（Windows 下可以是 PowerShell、CMD 或 MSYS2 终端），执行：

```bash
gcc --version
make --version
```

能看到版本号就说明环境已经就绪。如果提示找不到命令：

- 检查工具是否真的安装了
- 检查 `PATH` 是否包含 `gcc` / `make` 所在目录
- 修改环境变量后要重新打开终端

###

新建一个 `hello.c`：

```c
#include <stdio.h>

int main(void) {
  printf("Hello, World!\n");
  return 0;
}
```

在 Linux、WSL 或 MSYS2 中编译并运行：

```bash
gcc hello.c -o hello
./hello
```

在 Windows 原生环境中：

```powershell
gcc hello.c -o hello.exe
.\hello.exe
```

看到 `Hello, World!`，环境就算准备好了。

重要

如果代码所在的文件夹或路径里包含中文、空格，可能会遇到一些奇怪的编译或运行问题。初学阶段建议把代码放在纯英文、无空格的路径下，比如 `D:\c-course`。

##

我们的代码库非常简洁，它只需要一个Makefile，一个include文件夹用来存放头文件，一个src文件夹用来存放C代码，仅此而已。

###

在项目根目录新建一个名为 `Makefile` 的文件（注意没有后缀名），把下面内容复制进去。Makefile 的作用是告诉 `make`：用哪个编译器、编译哪些源文件、最后生成什么程序。

```makefile
ifeq ($(origin CC),default)
    CC := gcc
endif

CSTD ?= -std=c11
WARN ?= -Wall -Wextra -Wpedantic
OPT  ?= -O2

ifeq ($(DEBUG),1)
    OPT := -g -O0
endif

CPPFLAGS += -Iinclude -MMD -MP
CFLAGS   += $(CSTD) $(WARN) $(OPT)

SRC_DIR   := src
BUILD_DIR := build
OBJ_DIR   := $(BUILD_DIR)/obj

SRCS := $(wildcard $(SRC_DIR)/*.c)
OBJS := $(patsubst $(SRC_DIR)/%.c,$(OBJ_DIR)/%.o,$(SRCS))
DEPS := $(OBJS:.o=.d)

ifeq ($(OS),Windows_NT)
    EXE_EXT := .exe
    # Detect whether make is running under Windows cmd.exe or a POSIX shell (e.g. Git Bash / MSYS2)
    ifeq ($(strip $(shell echo %OS%)),Windows_NT)
        MKDIR_P = if not exist "$(subst /,\,$(1))" mkdir "$(subst /,\,$(1))"
        RM_RF   = if exist "$(subst /,\,$(1))" rmdir /s /q "$(subst /,\,$(1))"
        RUN_BIN = "$(subst /,\,$(1))"
    else
        MKDIR_P = mkdir -p "$(1)"
        RM_RF   = rm -rf "$(1)"
        RUN_BIN = ./$(1)
    endif
else
    EXE_EXT :=
    MKDIR_P = mkdir -p "$(1)"
    RM_RF   = rm -rf "$(1)"
    RUN_BIN = ./$(1)
endif

TARGET := $(BUILD_DIR)/brainfuck$(EXE_EXT)

.PHONY: all clean re run

all: $(TARGET)

$(TARGET): $(OBJS)
	@$(call MKDIR_P,$(@D))
	$(CC) $(OBJS) $(LDFLAGS) -o $@

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c
	@$(call MKDIR_P,$(@D))
	$(CC) $(CPPFLAGS) $(CFLAGS) -c $< -o $@

run: $(TARGET)
	$(call RUN_BIN,$(TARGET))

clean:
	@$(call RM_RF,$(BUILD_DIR))

re: clean all

-include $(DEPS)
```

第一次看到这么多变量和条件判断不用慌，现阶段只要会用下面几个命令就够了：

| 命令 | 作用 |
| --- | --- |
| `make` | 编译整个项目，生成 `build/brainfuck`（Windows 下是 `build/brainfuck.exe`） |
| `make run` | 编译并运行 |
| `make clean` | 删除 `build` 目录，清理编译产物 |
| `make re` | 先清理再重新编译 |

几个后面会用到的点：

- `CC`、`CFLAGS`：指定编译器和编译参数；`-Iinclude` 让 `#include "vm.h"` 能被找到。
- `SRCS`、`OBJS`：自动收集 `src/` 下所有 `.c` 文件，对应生成 `build/obj/` 下的 `.o` 文件。
- `-Wall -Wextra -Wpedantic`：打开常见警告，帮助你提前发现问题；警告不是报错。
- `-MMD -MP`：自动记录头文件依赖，以后修改 `vm.h` 再 `make`，相关源文件会重新编译。
- Windows 那一段条件判断：让 Makefile 在 CMD、PowerShell、MSYS2 / Git Bash 下都能用，现在不用深究。
- `build/` 是自动生成的，不需要手动创建，也不要提交到 Git。

###

`include/` 用来放头文件。头文件里放类型定义和函数声明，供 `src/` 里的多个 `.c` 文件共享。

在 `include/` 下创建 `vm.h`，写入：

```c
#ifndef BRAINFUCK_VM_H
#define BRAINFUCK_VM_H

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

/* 虚拟机相关的类型和函数声明会从第二天开始往这里加 */

#endif
```

逐行看：

- `#ifndef ... #define ... #endif` 是“头文件保护”，防止同一个头文件被重复包含。
- `stdbool.h` 提供 `bool`、`true`、`false`，后面 `bf_step` 的返回值会用到。
- `stddef.h` 提供 `size_t`、`NULL`，处理长度和指针判空时会用到。
- `stdint.h` 提供 `uint8_t`、`uint16_t` 这类固定宽度整数，虚拟机的寄存器、内存格子都会用到。
- 这些头文件现在还没登场，后面都会遇到，先放好即可。

###

`src/` 用来放 C 源文件。一个项目只有一个入口 `main`，所以 `main.c` 负责启动程序；虚拟机的实现放到 `vm.c` 里，避免所有代码挤在一起。

在 `src/` 下创建 `main.c`，写入：

```c
#include <stdio.h>

int main(void) {
  printf("Hello, brainfuck VM!\n");
  return 0;
}
```

这段程序现在只做一件事：在终端打印一句问候。Day 6 要支持从命令行读取 `.bf` 文件时，我们会把入口改成 `int main(int argc, char *argv[])`，现在还用不到参数，所以先写 `void`，编译时也不会出现“未使用参数”的警告。

再创建 `vm.c`，写入：

```c
#include "vm.h"
```

`#include "vm.h"` 使用双引号，表示先从自己的目录和 Makefile 通过 `-Iinclude` 指定的目录里查找头文件；标准库头文件才用尖括号，比如 `<stdio.h>`。现在 `vm.c` 里还没有函数，后面会逐步加入 `init_bf_vm`、`load_program`、`preprocess`、`bf_step`。

全部建好后，目录结构是这样：

```
brainfuck_vm/
├── Makefile
├── include/
│   └── vm.h
└── src/
    ├── main.c
    └── vm.c
```

回到项目根目录执行：

```bash
make
make run
```

看到：

```
Hello, brainfuck VM!
```

如果提示 `No targets specified and no makefile found`，通常是终端不在项目根目录，或者文件名不是 `Makefile`；如果提示 `make` 命令不存在，回到上一节检查环境安装。

第一天的项目框架就搭好了。

##

这一个页面的内容不仅仅可以供这个项目用，以后你用C语言写其他的项目也可以拿来复用。

最近更新: 2026/12/23 14:23

贡献者: kanaDE

[上一页

序章：写给零基础的你](/freshman/c-in-one-week/preface.html)[下一页

第二天](/freshman/c-in-one-week/day-2.html)
