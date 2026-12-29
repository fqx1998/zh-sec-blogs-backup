---
title: Inline Hook篡改指定MessageBox消息
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/43c1
published_at: '2024-12-12'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: https://bbs.kanxue.com/thread-271098.htm 这个本质就是修改函数开头的jmp，或则call后面的相对偏移地址，使被hook的函数跳转到我们的hook函数 FF 25是相对jmp， JMP
  [mem]（间接跳转） 64位架构下是后面跟8字节的偏移量。32位架构下是后面跟4字节偏移，j...
license: 版权归原作者所有
content_hash: sha256:89582d0f2b3831f8b044f2ffa35a12509af1f3d4e473aa8dded8a7cc6d93cae1
---

> **原文标题**：Inline Hook篡改指定MessageBox消息
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/43c1>
> **发布日期**：2024-12-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

<https://bbs.kanxue.com/thread-271098.htm>

这个本质就是修改函数开头的jmp，或则call后面的相对偏移地址，使被hook的函数跳转到我们的hook函数

FF 25是相对jmp， JMP [mem]（间接跳转） 64位架构下是后面跟8字节的偏移量。32位架构下是后面跟4字节偏移，jmp [mem]

FF 15间接跳转地址， CALL [mem]（间接调用） 跳转到存储在内存地址中的值，相当于指针地址

E8 call指令，相对跳转

E9 jmp指令相对跳转

## 方式

1.首先有jmp指令，机器码是一个字节，不过后面四个字节紧跟偏移量，意外着它的跳转长度也有限(**不太适用于64位的系统**) 因为32位跳转只修改5字节，而64位大跳需要修改14字节，hook时尽量减少对原函数修改。

2.push ret跳转，这个就是讲要跳转的地址入栈，然后ret指令进行跳转（68是push的机器码 ret的机器码是C3）

3.使用跳板可以回到原函数（在基于异常处理的HOOK里面有体现），本质就是保存了原本被覆盖掉的原函数的前面的指令，最后调用hook函数之后再次调用原函数

![](./images/01.webp)

## mov rax xxxx,jmp rax

```c
#include <windows.h>
#include <stdio.h>
#include <iostream>
#include <tchar.h>

// 修改API入口为 mov rax, JmpAddr;jmp rax 是程序能跳转到自己的函数
BYTE __NewCode[14] = { 0x48, 0xB8 };  // mov rax, JmpAddr 和 jmp rax
BYTE __OldCode[14] = { 0 };  // 存储MessageBoxA原始代码

FARPROC __MessageBoxAddress;

int WINAPI MyMessageBoxA(
    HWND hWnd,        // handle to owner window
    LPCTSTR lpText,   // text in message box
    LPCTSTR lpCaption, // message box title
    UINT uType        // message box style
);

void InlineHook();

void main()
{
    InlineHook();

    // 调用MessageBoxA测试一下。
    MessageBoxA(NULL, "Hello World", "Title", MB_OK);
}

void InlineHook()
{
    HMODULE hModule_User32 = LoadLibrary(L"user32.dll");
    __MessageBoxAddress = GetProcAddress(hModule_User32, "MessageBoxA");

    // 打印MessageBoxA的地址
    printf("__MessageBoxAddress is %p\n", __MessageBoxAddress);
    // MyMessageBoxA的地址
    printf("MyMessageBoxA Addr is %p\n", MyMessageBoxA);

    // 读MessageBoxA函数的前6个字节
    HANDLE hProcess = OpenProcess(PROCESS_VM_READ | PROCESS_VM_WRITE | PROCESS_VM_OPERATION, FALSE, GetCurrentProcessId());
    if (ReadProcessMemory(hProcess, __MessageBoxAddress, __OldCode, 14, NULL) == 0)
    {
        printf("ReadProcessMemory error\n");
        CloseHandle(hProcess);
        return;
    }

    // 打印原始MessageBoxA的代码
    printf("__OldCode is ");
    for (int i = 0; i < 14; i++) {
        printf("%02X ", __OldCode[i]);
    }
    printf("\n");

    DWORD64 JmpAddress = (DWORD64)MyMessageBoxA;  // 64 位地址
    // 构造新头部代码
    __NewCode[0] = 0x48;  // 64 位操作的前缀，which means the next order is 64  bits
    __NewCode[1] = 0xB8;  // mov rax, [JmpAddr] 0xB8 is the machine order which place the 64 bit address into the rax
    memcpy(&__NewCode[2], &JmpAddress, 8);   // 将 64 位地址写入
    __NewCode[10] = 0xFF;  // jmp rax
    __NewCode[11] = 0xE0;  // jmp rax

    // 打印新代码
    printf("NewBytes are ");
    for (int i = 0; i < 14; i++) {
        printf("%02X ", __NewCode[i]);
    }
    printf("\n");

    DWORD dwOldProtect = 0;
    // 去内存保护
    VirtualProtectEx(hProcess, (LPVOID)__MessageBoxAddress, 14, PAGE_EXECUTE_READWRITE, &dwOldProtect);
    //execute means do something
    // 写入跳转，开始Hook
    if (!WriteProcessMemory(hProcess, __MessageBoxAddress, __NewCode, 14, NULL)) {
        printf("WriteProcessMemory error\n");
        CloseHandle(hProcess);
        return;
    }

    // 恢复内存保护
    VirtualProtectEx(hProcess, (LPVOID)__MessageBoxAddress, 14, dwOldProtect, &dwOldProtect);

    CloseHandle(hProcess);
}

int WINAPI MyMessageBoxA(
    HWND hWnd,        // handle to owner window
    LPCTSTR lpText,   // text in message box
    LPCTSTR lpCaption, // message box title
    UINT uType        // message box style
)
{
    printf("MessageBoxA 已经被Hook\r\n");

    // 恢复原始的API代码
    HANDLE hProcess = OpenProcess(PROCESS_VM_WRITE | PROCESS_VM_OPERATION, FALSE, GetCurrentProcessId());
    DWORD dwOldProtect = 0;
    VirtualProtectEx(hProcess, (LPVOID)__MessageBoxAddress, 14, PAGE_EXECUTE_READWRITE, &dwOldProtect);
    WriteProcessMemory(hProcess, (LPVOID)__MessageBoxAddress, (LPVOID)__OldCode, 14, NULL);
    VirtualProtectEx(hProcess, (LPVOID)__MessageBoxAddress, 14, dwOldProtect, &dwOldProtect);
    // 调用正确的函数
    int ret = MessageBoxA(NULL, "I am hacker", "Title", MB_OK);

    // 写入跳转语句，继续Hook
    WriteProcessMemory(hProcess, (LPVOID)__MessageBoxAddress, (LPVOID)__NewCode, 14, NULL);

    CloseHandle(hProcess);
    return ret;
}
```

### 1.ReadProcessMemory

```c
BOOL ReadProcessMemory(
  HANDLE  hProcess,      // 目标进程的句柄
  LPCVOID lpBaseAddress, // 目标内存的起始地址
  LPVOID  lpBuffer,      // 存储读取数据的缓冲区
  SIZE_T  nSize,         // 要读取的字节数
  SIZE_T *lpNumberOfBytesRead // 实际读取的字节数
);
```

### 2.OpenProcess

```c
HANDLE hProcess = OpenProcess(PROCESS_VM_READ | PROCESS_VM_WRITE | PROCESS_VM_OPERATION, FALSE, GetCurrentProcessId());
```

windows API函数，打开一个现有进程并且返回一个句柄

**1.PROCESS_VM_RAED|PROCESS_VM_WRITE|PROCESS_VM_OPERATION**，这是指定dwDesiredAccess参数的值，可以指定访问权限。第一个是可读，第二个是可写，第三个是允许对目标进程执行内存操作，组合一起就是读取修改操作目标进程

2**.FALSE **表示当前进程获取的句柄不被其他子进程继承

2**.Get CurrentProcessId（）**是获取进程ID

### 3.VirtualProtectEx

```c
VirtualProtectEx(hProcess, (LPVOID)__MessageBoxAddress, 14, PAGE_EXECUTE_READWRITE, &dwOldProtect);
```

```c
BOOL VirtualProtectEx(
    HANDLE hProcess,           // 目标进程的句柄
    LPVOID lpAddress,          // 目标内存区域的起始地址
    SIZE_T dwSize,             // 目标内存区域的大小（字节）
    DWORD flNewProtect,        // 新的内存保护属性
    PDWORD lpflOldProtect     // 用于存储原来的内存保护属性
);
```

也是修改目标进程的一种方法，不过如果我们要修改目标进程的一段内存使用时候。必须先使用OpenProcess修改目标进程的保护属性之后再去使用这个函数，因为这个函数是去修改目标进程的一段地址的保护属性并且存储原本的保护属性

## HotPatch Hook(还不能运行)

这个其实相当于也是Inline Hook的一种形式，

![](./images/02.webp)

这里我们看到API上面有一大段int3中断，我们可以这样搞，先往上短跳5字节，就是在F0地址那里改机器码为EB E 9

![](./images/03.webp)

然后把这5个字节改为长跳指令，也就是 E9+地址

![](./images/04.webp)

```cpp
// HotPatch.cpp : 定义控制台应用程序的入口点。
//

//#include "stdafx.h"
#include <Windows.h>
#include<stdio.h>
typedef BOOL(WINAPI* pfnCreateprocessW)(
LPCTSTR lpApplicationName,
LPTSTR lpCommandLine,
LPSECURITY_ATTRIBUTES lpProcessAttributes,
LPSECURITY_ATTRIBUTES lpThreadAttributes,
BOOL bInheritHandles,
DWORD dwCreationFlags,
LPVOID lpEnvironment,
LPCTSTR lpCurrentDirectory,
LPSTARTUPINFO lpStartupInfo,
LPPROCESS_INFORMATION lpProcessInformation
);

BOOL SetPrivilege(LPCTSTR lpszPrivilege, BOOL bEnablePrivilege);
BOOL HOOKByHotpatch(LPWSTR wzDllName, LPCSTR szFuncName, PROC pfnNewFunc);
BOOL UnhookByHotpatch(LPWSTR wzDllName, LPCSTR szFuncName);
BOOL WINAPI NewCreateProcessW(
LPCTSTR lpApplicationName,
LPTSTR lpCommandLine,
LPSECURITY_ATTRIBUTES lpProcessAttributes,
LPSECURITY_ATTRIBUTES lpThreadAttributes,
BOOL bInheritHandles,
DWORD dwCreationFlags,
LPVOID lpEnvironment,
LPCTSTR lpCurrentDirectory,
LPSTARTUPINFO lpStartupInfo,
LPPROCESS_INFORMATION lpProcessInformation
);
int main()
{
    SetPrivilege(SE_DEBUG_NAME, TRUE);

    //hook
    wchar_t moduleName[] = L"kernel32.dll";  // 创建一个非常量的数组
    HOOKByHotpatch(moduleName, "CreateProcessW", (PROC)NewCreateProcessW);

    Sleep(1000);

    STARTUPINFO si = { 0 };
    si.cb = sizeof(si);
    si.dwFlags = STARTF_USESHOWWINDOW;
    si.wShowWindow = SW_SHOW;
    PROCESS_INFORMATION pi;

    //创建进程
    TCHAR cmdLine[MAXBYTE] = L"notepad.exe";
    BOOL bOk = CreateProcess(NULL, cmdLine,
    NULL, NULL, FALSE, NULL,
    NULL, NULL, &si, &pi);

    Sleep(1000);

    wchar_t wzDllName[] = L"kernel32.dll";  // 创建一个非常量宽字符数组
    UnhookByHotpatch(wzDllName, "CreateProcessW");
    return 0;
}

//设置权限
BOOL SetPrivilege(LPCTSTR lpszPrivilege, BOOL bEnablePrivilege)
{
    TOKEN_PRIVILEGES TokenPrivileges;//权限令牌
    HANDLE TokenHandle = NULL;       //权限令牌句柄
    LUID   Luid;

    if (!OpenProcessToken(GetCurrentProcess(),
        TOKEN_ADJUST_PRIVILEGES | TOKEN_QUERY,
        &TokenHandle))
    {
        printf("OpenProcessToken error: %u\n", GetLastError());
        return FALSE;
    }

    if (!LookupPrivilegeValue(NULL,             // lookup privilege on local system
        lpszPrivilege,    // privilege to lookup
        &Luid))           // receives LUID of privilege
    {
        printf("LookupPrivilegeValue error: %u\n", GetLastError());
        return FALSE;
    }

    TokenPrivileges.PrivilegeCount = 1;
    TokenPrivileges.Privileges[0].Luid = Luid;
    if (bEnablePrivilege)
        TokenPrivileges.Privileges[0].Attributes = SE_PRIVILEGE_ENABLED;
    else
        TokenPrivileges.Privileges[0].Attributes = 0;

    // Enable the privilege or disable all privileges.
    //调整权限
    if (!AdjustTokenPrivileges(TokenHandle,
        FALSE,
        &TokenPrivileges,
        sizeof(TOKEN_PRIVILEGES),
        (PTOKEN_PRIVILEGES)NULL,
        (PDWORD)NULL))
    {
        printf("AdjustTokenPrivileges error: %u\n", GetLastError());
        return FALSE;
    }

    if (GetLastError() == ERROR_NOT_ALL_ASSIGNED)
    {
        printf("The token does not have the specified privilege. \n");
        return FALSE;
    }

    return TRUE;
}

//Hootpatch，将函数首字节改为 short jmp（EB F9）
BOOL HOOKByHotpatch(LPWSTR wzDllName, LPCSTR szFuncName, PROC pfnNewFunc)
{
    PVOID pOrgFuncAddr = NULL;
    DWORD dwOldProtect, dwAddress;
    BYTE pBuf[5] = { 0xE9, 0, 0, 0, 0 };  // 适用于64位系统的跳转指令
    PBYTE pByte;

    // 获取目标函数地址
    pOrgFuncAddr = (PVOID)GetProcAddress(GetModuleHandle(wzDllName), szFuncName);
    pByte = (PBYTE)pOrgFuncAddr;

    if (pByte[0] == 0xEB)  // 判断是否已经钩住
        return FALSE;

    // 修改目标函数的前五字节为可写
    VirtualProtect((LPVOID)pOrgFuncAddr, 7, PAGE_EXECUTE_READWRITE, &dwOldProtect);

    // 计算跳转地址
    dwAddress = (DWORD64)pfnNewFunc - (DWORD64)pOrgFuncAddr;
    memcpy(&pBuf[1], &dwAddress, sizeof(DWORD64));  // 使用64位地址

    // 安装钩子
    memcpy((LPVOID)pOrgFuncAddr, pBuf, 5);  // 替换前5个字节
    printf("2");

    // 恢复内存保护
    VirtualProtect((LPVOID)pOrgFuncAddr, 7, dwOldProtect, &dwOldProtect);

    return TRUE;
}
BOOL UnhookByHotpatch(LPWSTR wzDllName, LPCSTR szFuncName)
{
    FARPROC pHookFunc = NULL;
    DWORD   dwOldProtect;
    PBYTE   pByte;
    BYTE    pBuf[5] = { 0x90, 0x90, 0x90, 0x90, 0x90 };
    BYTE    pBuf2[2] = { 0x8B, 0xFF };

    pHookFunc = (FARPROC)GetProcAddress(GetModuleHandle(wzDllName), szFuncName);
    pByte = (PBYTE)pHookFunc;
    if (pByte[0] != 0xEB)
        return FALSE;

    VirtualProtect((LPVOID)pHookFunc, 5, PAGE_EXECUTE_READWRITE, &dwOldProtect);

    // 1. NOP (0x90)
    memcpy((LPVOID)((DWORD)pHookFunc - 5), pBuf, 5);

    // 2. MOV EDI, EDI (0x8BFF)
    memcpy(pHookFunc, pBuf2, 2);

    VirtualProtect((LPVOID)pHookFunc, 5, dwOldProtect, &dwOldProtect);

    return TRUE;
}

BOOL WINAPI NewCreateProcessW(
    LPCTSTR lpApplicationName,
    LPTSTR lpCommandLine,
    LPSECURITY_ATTRIBUTES lpProcessAttributes,
    LPSECURITY_ATTRIBUTES lpThreadAttributes,
    BOOL bInheritHandles,
    DWORD dwCreationFlags,
    LPVOID lpEnvironment,
    LPCTSTR lpCurrentDirectory,
    LPSTARTUPINFO lpStartupInfo,
    LPPROCESS_INFORMATION lpProcessInformation
)
{
    MessageBox(NULL, L"Hook", L"", 0);
    return TRUE;
}
```

这里还是讲解涉及到的函数

#### 1.setPeivilege

这个相当于设置权限函数（如果直接运行会输出没有权限，我们必须以以文件管理者身份打开这个文件）

函数的作用是设置当前进程的权限，特别是授予进程 “调试权限”（`SE_DEBUG_NAME`），这通常用于需要修改其他进程行为或者访问其他进程的内部数据时。 核心目的就是启动或禁用当前程序的某个权限，这里是调试权限

```cpp
BOOL SetPrivilege(LPCTSTR lpszPrivilege, BOOL bEnablePrivilege)
{
    //lpszPrivilege：这是我们需要启用或禁用的权限名称，例如 SE_DEBUG_NAME。
    //bEnablePrivilege：一个布尔值，表示是否启用该权限。如果是 TRUE，则启用该权限；如果是 FALSE，则禁用该权限。
    //LookupPrivilegeValue 此函数查询系统中特定权限的 LUID。LUID 是 Windows 用来唯一标识权限的一个值。
    TOKEN_PRIVILEGES TokenPrivileges;//权限令牌
    HANDLE TokenHandle = NULL;       //权限令牌句柄
    LUID   Luid;

    if (!OpenProcessToken(GetCurrentProcess(),
        TOKEN_ADJUST_PRIVILEGES | TOKEN_QUERY,
        &TokenHandle))
    {
        printf("OpenProcessToken error: %u\n", GetLastError());
        return FALSE;
    }

    if (!LookupPrivilegeValue(NULL,             // lookup privilege on local system
        lpszPrivilege,    // privilege to lookup
        &Luid))           // receives LUID of privilege
    {
        printf("LookupPrivilegeValue error: %u\n", GetLastError());
        return FALSE;
    }

    TokenPrivileges.PrivilegeCount = 1;
    TokenPrivileges.Privileges[0].Luid = Luid;
    if (bEnablePrivilege)
        TokenPrivileges.Privileges[0].Attributes = SE_PRIVILEGE_ENABLED;
    else
        TokenPrivileges.Privileges[0].Attributes = 0;
    /*TOKEN_PRIVILEGES 结构体：它用来表示要调整的权限。
        PrivilegeCount：表示权限的数量，这里是 1。
        Privileges[0]：表示第一个权限。
        Luid：前面查询到的权限标识符。
        Attributes：权限的状态，SE_PRIVILEGE_ENABLED 表示启用该权限。如果 bEnablePrivilege 为 FALSE，则禁用该权限（即设置为 0）。
        4. 调整权限*/

    // Enable the privilege or disable all privileges.
    //调整权限
    if (!AdjustTokenPrivileges(TokenHandle,
        FALSE,
        &TokenPrivileges,
        sizeof(TOKEN_PRIVILEGES),
        (PTOKEN_PRIVILEGES)NULL,
        (PDWORD)NULL))
    {
        printf("AdjustTokenPrivileges error: %u\n", GetLastError());
        return FALSE;
    }

    if (GetLastError() == ERROR_NOT_ALL_ASSIGNED)
    {
        printf("The token does not have the specified privilege. \n");
        return FALSE;
    }

    return TRUE;
}
```

后面的钩子函数就跟前文的很想了，不过在这里加了一个判断，这个判断的作用是用来判读是否被钩住，只有不被钩住的函数才能安装钩子。

## Call hook

不能运行的原因是64位架构之下，call的指令是FF 15或E8，后面都跟的相对地址，只有32位架构下的FF 15可以是跳转到绝对地址。

```cpp
/////////////////////////////////////////////////////////////////
//         第13章  Hook技术 《加密与解密（第四版）》           //
//                                                             //
//         Author: achillis(黑月教主)                          //
//         Blog  : http://www.cnblogs.com/achillis/            //
//         QQ    : 344132161                                   //
//         Email : achillis@126.com                            //
//         转载请保留作者信息                                  //
//         (c)  看雪学院 www.kanxue.com 2000-2018              //
/////////////////////////////////////////////////////////////////
//程序功能:Hook本进程的TestHook函数对VirtualAlloc函数的调用

#include <windows.h>
#include <stdio.h>
#include <CONIO.H>

ULONG g_PointerToHook = 0;
ULONG g_RawIATThunk = 0;

LPVOID GetAddress(char*, char*);
LPVOID WINAPI DetourVirtualAlloc(
	LPVOID lpAddress, // desired starting address of allocation
	DWORD dwSize,     // size, in bytes, of region to allocate
	DWORD flAllocationType, // type of allocation
	DWORD flProtect   // type of access protection
);
BOOL Inline_InstallHook(void);
BOOL Inline_UnInstallHook();
VOID TestHook();

int main(int argc, char* argv[])
{
	Inline_InstallHook();
	TestHook();
	Inline_UnInstallHook();
	getchar();
	return 0;
}

VOID TestHook()
{
	LPVOID lpAddr = VirtualAlloc(NULL, 0x1000, MEM_COMMIT, PAGE_READWRITE);
}

LPVOID WINAPI DetourVirtualAlloc(
	LPVOID lpAddress, // desired starting address of allocation
	DWORD dwSize,     // size, in bytes, of region to allocate
	DWORD flAllocationType,// type of allocation
	DWORD flProtect   // type of access protection
)
{
	LPVOID lpAddr = NULL;
	printf("[DetourVirtualAllocEx] VirtualAllocEx called.\n");
	lpAddr = VirtualAlloc(lpAddress, dwSize, flAllocationType, flProtect);
	printf("[DetourVirtualAllocEx] Alloced Buffer = 0x%X\n", lpAddr);
	return lpAddr;
}

/*
00401040  /$  6A 04              push 4                                                            ; /Protect = PAGE_READWRITE
00401042  |.  68 00100000        push 1000                                                         ; |AllocationType = MEM_COMMIT
00401047  |.  68 00100000        push 1000                                                         ; |Size = 1000 (4096.)
0040104C  |.  6A 00              push 0                                                            ; |Address = NULL
0040104E  |.  FF15 00604000      call dword ptr ds:[<&KERNEL32.VirtualAlloc>]                      ; \VirtualAlloc
00401054  \.  C3                 retn
*/
BOOL Inline_InstallHook()
{
	//准备Hook
	BOOL bFound = FALSE;
	BOOL bResult = FALSE;
	ULONG addrTemp = 0;
	ULONG addrTargetFun = (ULONG)GetAddress("kernel32.dll", "VirtualAlloc");
	PBYTE pFun = (PBYTE)TestHook;
	PULONG pOldThunk = NULL;
	int i = 0;

	for (i = 0; i < 0x30; i++, pFun++)
	{
		//FF15 00604000      call dword ptr ds:[<&KERNEL32.VirtualAlloc>]
		if (pFun[0] == 0xFF && pFun[1] == 0x15) //call dword ptr:ds[xxxxx]
		{
			pOldThunk = (PULONG) * (ULONG*)(pFun + 2);
			printf("h9aufh");
			if (*pOldThunk == addrTargetFun) //判断目标函数是不是VirtualAlloc
			{
				bResult = TRUE;
				break;
			}
		}
	}

	if (bResult)
	{
		//开始Hook
		g_PointerToHook = (ULONG)pFun + 2;
		g_RawIATThunk = *(ULONG*)(pFun + 2);
		PULONG pNewThunk = (PULONG)malloc(sizeof(ULONG));//申请一块内存，作为ThunkData使用
		*pNewThunk = (ULONG)DetourVirtualAlloc;

		addrTemp = (ULONG)pNewThunk;
		bResult = WriteProcessMemory(GetCurrentProcess(), (LPVOID)g_PointerToHook, &addrTemp, sizeof(LONG), NULL);
	}

	return bResult;
}

BOOL Inline_UnInstallHook()
{
	DWORD addrTemp = g_RawIATThunk;
	return WriteProcessMemory(GetCurrentProcess(), (LPVOID)g_PointerToHook, &addrTemp, sizeof(LONG), NULL);
}

//获取指定模块中指定API的地址
LPVOID GetAddress(char* dllname, char* funname)
{
	HMODULE hMod = 0;
	if (hMod = GetModuleHandle(dllname))
	{
		return GetProcAddress(hMod, funname);
	}
	else
	{
		hMod = LoadLibrary(dllname);
		return GetProcAddress(hMod, funname);
	}

}
```

这里留个疑惑，为什么是找不到call指令
