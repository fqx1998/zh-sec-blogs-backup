---
title: Windows核心编程2-丹
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/05/04/Windows%E6%A0%B8%E5%BF%83%E7%BC%96%E7%A8%8B2-%E4%B8%B9
published_at: '2024-05-04'
archived_at: '2026-12-29'
category: 13-network-system
tags:
- WinAPI
summary: Windows核心编程2-丹进程获取自身模块基地址的三种方法1234567891011121314151617181920#include <tchar.h>extern "C" const IMAGE_DOS_HEADER
  __ImageBase;VOID DumpModule(VOID) { //法一 HMODUL...
license: 版权归原作者所有
content_hash: sha256:ece54c3cd3f7d44adccb13af3146780e29bfe86da71b500aedff7cd7e82730db
---

> **原文标题**：Windows核心编程2-丹
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/05/04/Windows%E6%A0%B8%E5%BF%83%E7%BC%96%E7%A8%8B2-%E4%B8%B9>
> **发布日期**：2024-05-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 进程

### 获取自身模块基地址的三种方法

```c++
#include <tchar.h>
extern "C" const IMAGE_DOS_HEADER __ImageBase;
VOID DumpModule(VOID) {
    //法一
    HMODULE hModule = ::GetModuleHandle(NULL);
    _tprintf(TEXT("0x%x\r\n"),(LONG)hModule);
    //法二
    _tprintf(TEXT("0x%x\r\n"), (LONG)&__ImageBase);
    //法三
    hModule = NULL;
    ::GetModuleHandleEx(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS, (PCTSTR)DumpModule, &hModule);
    _tprintf(TEXT("0x%x\r\n"), hModule);
    return;
};
int _tmain(int argc,char* argv[]) {
    UNREFERENCED_PARAMETER(argc);
    UNREFERENCED_PARAMETER(argv);
    DumpModule();
    return 0;
};
```
