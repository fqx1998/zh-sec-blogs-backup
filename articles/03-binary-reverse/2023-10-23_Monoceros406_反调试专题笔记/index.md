---
title: 反调试专题笔记
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/10/23/%E6%9E%81%E5%AE%89%E5%BE%A1%E4%BF%A1-%E5%8F%8D%E8%B0%83%E8%AF%95%E4%B8%93%E9%A2%98%E7%AC%94%E8%AE%B0
published_at: '2023-10-23'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: 反调试专题笔记Windows下反调试123456789101112131415#include <iostream>#include <Windows.h>DWORD AntiDebugCallBack(LPVOID lpThreadParameter){
  while(true) if(IsDebuggerPresen...
license: 版权归原作者所有
content_hash: sha256:8dc3894445bfb8646c58557c95de9ec70a6bc10f1a0b5e3065759c5e03ef9691
---

> **原文标题**：反调试专题笔记
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/10/23/%E6%9E%81%E5%AE%89%E5%BE%A1%E4%BF%A1-%E5%8F%8D%E8%B0%83%E8%AF%95%E4%B8%93%E9%A2%98%E7%AC%94%E8%AE%B0>
> **发布日期**：2023-10-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Windows下反调试

```c++
#include <iostream>
#include <Windows.h>
DWORD AntiDebugCallBack(LPVOID lpThreadParameter){
    while(true)
        if(IsDebuggerPresent()){
            MessageBox(NULL,"被调试了","Debug",MB_OK);
            //...
        };
};
int main(void){
    HANDLE hThread=CreateThread(NULL,NULL,(LPTHREAD_START_ROUTINE)AntiDebugCallBack,NULL,NULL,NULL);
    WaitForSingleObject(hThread,-1);
    system("pause");
    return 0;
};
```

## Linux下反调试

```c++
#include <sys/ptrace.h>
if(ptrace(PTRACE_TRACEME,0,0,0)==-1){
    //被调试
};
```
