---
title: IATHOOK
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/69b4
published_at: '2024-12-02'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: IAT HOOK的原理IAT（Import Address Table，导入地址表）是PE文件结构中的一部分，它用于保存程序运行时从动态链接库（DLL）中导入函数的实际地址。当程序调用某个动态链接函数时，会通过IAT访问对应的函数地址。
  IAT Hook的核心原理是修改IAT中的函数地址，将其指向一个“替代函数”（ho...
license: 版权归原作者所有
content_hash: sha256:d04b651ef1de6f9aa5eccb6b52c996ef6e321e5c7a0119c6ce81b26b13f6a66e
---

> **原文标题**：IATHOOK
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/69b4>
> **发布日期**：2024-12-02 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## IAT HOOK的原理

IAT（Import Address Table，导入地址表）是PE文件结构中的一部分，它用于保存程序运行时从动态链接库（DLL）中导入函数的实际地址。当程序调用某个动态链接函数时，会通过IAT访问对应的函数地址。

**IAT Hook**的核心原理是修改IAT中的函数地址，将其指向一个“替代函数”（hook函数）。这样，当程序调用目标函数时，会跳转到我们的hook函数，从而实现对函数行为的拦截和修改。

**这里必须介绍一下IAT表的基本结构**

**IMAGE_IMPORT_DESCRIPTOR**：

```
 每个动态链接库对应一个导入描述符，描述了从该库导入的函数。

 包含一个 `FirstThunk` 字段，指向当前模块中对应 DLL 的 Import Address Table（IAT）。
```

**FirstThunk 和 OriginalFirstThunk**：

```
 `FirstThunk`：运行时 IAT 表的基址，保存导入函数的实际地址。

 `OriginalFirstThunk`：初始化时的函数表，用于保存导入函数的原始信息（部分情况下不可用）。
```

### **什么是 Thunk 表**

Thunk 表是导入地址表（IAT）的核心部分，用于映射导入的动态链接库函数地址。

#### Thunk 表的作用

1. **运行时动态映射**：
   - 程序运行时，IAT 通过 Thunk 表指向导入函数的实际地址。
2. **延迟加载**：
   - 允许程序在运行时动态加载函数，而无需在编译时绑定。

#### Thunk 表结构

- Thunk 表是一个连续的 `IMAGE_THUNK_DATA` 数组。
- 每个 `IMAGE_THUNK_DATA` 是一个联合体，常用字段为 `u1.Function`，保存导入函数的地址。

#### **Thunk 表与 Hook**

- IAT Hook 修改的是 Thunk 表中的函数地址。
- 改写 `Thunk 表` 的地址后，程序调用目标函数时会跳转到新的 Hook 函数，从而实现拦截

### 1. 遍历IAT

代码中通过`ImageDirectoryEntryToData`获取IAT起始地址，并遍历表中的函数地址。这里先是遍历导入表的DLL描述符，寻找到与目标模块名匹配之后，再遍历这个IAT寻找目标函数，本质就是修改函数的地址为我们的hook函数。

1. 首先加载指定的DLL句柄并找到函数，获取模块的导入表。
2. 遍历导入表，找到目标 DLL 的描述符。（找到DLL）（用imageDirectoryEntryToData函数）
3. 从描述符中提取 Trunk 表。
4. 遍历 Trunk 表，找到目标函数的地址。
5. 修改内存保护，将目标地址替换为 Hook 函数地址。
6. 恢复内存保护，返回结果。

```c
	pImportDescriptor = (PIMAGE_IMPORT_DESCRIPTOR)ImageDirectoryEntryToData(hModToHook, TRUE,IMAGE_DIRECTORY_ENTRY_IMPORT, &ulSize);;
	printf("[*]Find ImportTable,Address:0x%p\n",pImportDescriptor);
	while (pImportDescriptor->FirstThunk)
	{
        //hModToHook 是模块基地址（通过 GetModuleHandle 或 LoadLibrary 获得）。
        //FirstThunk：指向 IAT 表（Thunk 表）的起始地址。
        //这里的hmodToHook相当于一个基地址，后面的相当于偏移量
		szModName = (char*)((PBYTE)hModToHook+pImportDescriptor->Name) ;
		printf("[*]Cur Module Name:%s\n",szModName);
		if (stricmp(szModName,szModuleName) != 0)
		{
			printf("[*]Module Name does not match, search next...\n");
			pImportDescriptor++;
			continue;
		}
		//程序的导入表处理完毕后OriginalFirstThunk可能是无效的，不能再根据名称来查找，而是遍历FirstThunk直接根据地址判断
		pThunkData = (PIMAGE_THUNK_DATA)((BYTE *)hModToHook + pImportDescriptor->FirstThunk);
		//pThunkData 是一个数组，每个元素对应一个导入的函数。
        while(pThunkData->u1.Function)
		{
			lpAddr = (ULONG_PTR*)pThunkData;
			//找到了地址
			if((*lpAddr) == TargetFunAddr)
			{
				printf("[*]Find target address!\n");
				//通常情况下导入表所在内存页都是只读的，因此需要先修改内存页的属性为可写
				DWORD dwOldProtect;
				MEMORY_BASIC_INFORMATION  mbi;
				VirtualQuery(lpAddr,&mbi,sizeof(mbi));
//VirtualQuery函数是获取当前页的内存信息，将保护属性修改为可写
				bRetn = VirtualProtect(mbi.BaseAddress,mbi.RegionSize,PAGE_EXECUTE_READWRITE,&dwOldProtect);
				if (bRetn)
				{
					//内存页属性修改成功,继续下一步操作,先保存原始数据
					if (pThunkPointer != NULL)
					{
						*pThunkPointer = lpAddr ;
//*pThunkPointer：保存指向 IAT 条目的指针。
					}
					if (pOriginalFuncAddr != NULL)
					{
						*pOriginalFuncAddr = *lpAddr ;
//*pOriginalFuncAddr：保存目标函数的原始地址。
					}
					//修改地址
					*lpAddr = (ULONG_PTR)DetourFunc;
					result = TRUE ;
					//恢复内存页的属性，避免被其他代码误操作
					VirtualProtect(mbi.BaseAddress,mbi.RegionSize,dwOldProtect,0);
					printf("[*]Hook ok.\n");
				}

				break;
			}
			//---------
			pThunkData++;
		}
		pImportDescriptor++;
	}

	FreeLibrary(hModule);
	return result;
}
//这个循环就是遍历导入的模块，找到user32.dll的描述符
```

- 如果找到目标函数地址，则进入Hook流程。
- 否则继续寻找，直到遍历完整个IAT。
- 基地址是模块的内存起始点，而句柄是系统分配的标识符。

### 2. 替换函数地址

找到目标函数地址后，将其替换为自定义的hook函数地址。在此之前，需要修改内存页属性，使IAT所在区域可写。

### 3. 保存原始函数地址

为了保持程序的正常功能，在替换前保存原始函数地址，hook函数中可调用原始函数以实现正常的逻辑补充。

```c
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
//程序功能:为本进程的exe模块安装IAT Hook，目标函数是MessageBoxA

#include <windows.h>
#include <stdio.h>
#include <imagehlp.h>
#pragma comment(lib,"imagehlp.lib")
//imagehlp.h这个库是用来处理PE文件的库（如导入IAT表）

//以MessageBoxA的原型定义一个函数指针类型
typedef int
(WINAPI *PFN_MessageBoxA)(
	HWND hWnd,          // handle of owner window
	LPCTSTR lpText,     // address of text in message box
	LPCTSTR lpCaption,  // address of title of message box
	UINT uType          // style of message box
	);

//以MessageBoxA的原型定义一个函数来替代原始的MessageBoxA
int WINAPI My_MessageBoxA(
	HWND hWnd,          // handle of owner window
	LPCTSTR lpText,     // address of text in message box
	LPCTSTR lpCaption,  // address of title of message box
	UINT uType          // style of message box
	);

//存在以下关系
//*(*pThunkPointer) == *pOriginalFuncAddr ;
BOOL InstallModuleIATHook(
	HMODULE hModToHook,
	char *szModuleName,
	char *szFuncName,
	PVOID ProxyFunc,
	PULONG_PTR *pThunkPointer,
	ULONG_PTR *pOriginalFuncAddr
	);

VOID ShowMsgBox(char *szMsg);
BOOL IAT_InstallHook();
VOID IAT_UnInstallHook();
BOOL IsWow64();
//保存原始MessageBoxA的地址
PFN_MessageBoxA OldMessageBox=NULL;
//指向IAT中pThunk的地址
PULONG_PTR g_PointerToIATThunk = NULL;

int main(int argc, char *argv[ ])
{
	BOOL bIsWow64 = IsWow64();
	printf("IsWow64 = %d\n",bIsWow64);
	ShowMsgBox("Before IAT Hook");
	IAT_InstallHook();
	ShowMsgBox("After  IAT Hook");
	IAT_UnInstallHook();
	ShowMsgBox("After  IAT Hook UnHooked");
	return 0;
}

//之所以把这个调用单独放在一个函数中，是因为Release模式下对调用进行了优化,第二次调用时直接采用了寄存器寻址而不是导入表
//因此，单独放在一个函数中可以避免这个情况。

VOID ShowMsgBox(char *szMsg)
{
	MessageBoxA(NULL,szMsg,"Test",MB_OK);
}

int WINAPI My_MessageBoxA(
	HWND hWnd,          // handle of owner window
	LPCTSTR lpText,     // address of text in message box
	LPCTSTR lpCaption,  // address of title of message box
	UINT uType          // style of message box
	)
{
	//在这里，你可以对原始参数进行任意操作
	int ret;
	char newText[1024]={0};
	char newCaption[256]="pediy.com";
	printf("有人调用MessageBox!\n");
	//在调用原函数之前，可以对IN(输入类)参数进行干涉
	lstrcpy(newText,lpText);//为防止原函数提供的缓冲区不够，这里复制到我们自己的一个缓冲区中再进行操作
	lstrcat(newText,"\n\tMessageBox Hacked by pediy.com!");//篡改消息框内容
	uType|=MB_ICONERROR;//增加一个错误图标
	ret = OldMessageBox(hWnd,newText,newCaption,uType);//调用原MessageBox，并保存返回值
	//调用原函数之后，可以继续对OUT(输出类)参数进行干涉,比如网络函数的recv，可以干涉返回的内容
	return ret;//这里你还可以干涉原始函数的返回值

}

BOOL IAT_InstallHook()
{
	BOOL bResult = FALSE ;
	HMODULE hCurExe = GetModuleHandle(NULL);
	PULONG_PTR pt ;
	ULONG_PTR OrginalAddr;
	bResult = InstallModuleIATHook(hCurExe,"user32.dll","MessageBoxA",(PVOID)My_MessageBoxA,&pt,&OrginalAddr);
	if (bResult)
	{
		printf("[*]Hook安装完毕! pThunk=0x%p  OriginalAddr = 0x%p\n",pt,OrginalAddr);
		g_PointerToIATThunk = pt ;
		OldMessageBox = (PFN_MessageBoxA)OrginalAddr ;
	}
	return bResult;

}

VOID IAT_UnInstallHook()
{

	DWORD dwOLD;
	MEMORY_BASIC_INFORMATION  mbi;
	if (g_PointerToIATThunk)
	{
		//查询并修改内存页的属性
		VirtualQuery((LPCVOID)g_PointerToIATThunk,&mbi,sizeof(mbi));
		VirtualProtect(mbi.BaseAddress,mbi.RegionSize,PAGE_EXECUTE_READWRITE,&dwOLD);
		//将原始的MessageBoxA地址填入IAT中
		*g_PointerToIATThunk = (ULONG)OldMessageBox;
		//恢复内存页的属性
		VirtualProtect(mbi.BaseAddress,mbi.RegionSize,dwOLD,0);
	}

}

//************************************
// FullName:    InstallModuleIATHook
// Description: 为指定模块安装IAT Hook
// Access:      public
// Returns:     BOOL
// Parameter:   HMODULE hModToHook , 待Hook的模块基址
// Parameter:   char * szModuleName , 目标函数所在模块的名字
// Parameter:   char * szFuncName , 目标函数的名字
// Parameter:   PVOID DetourFunc , Detour函数地址
// Parameter:   PULONG * pThunkPointer , 用以接收指向修改的位置的指针
// Parameter:   ULONG * pOriginalFuncAddr , 用以接收原始函数地址
//************************************
BOOL InstallModuleIATHook(
	HMODULE hModToHook,// IN
	char *szModuleName,// IN
	char *szFuncName,// IN
	PVOID DetourFunc,// IN
	PULONG_PTR *pThunkPointer,//OUT
	ULONG_PTR *pOriginalFuncAddr//OUT
	)
{
	PIMAGE_IMPORT_DESCRIPTOR  pImportDescriptor;
	PIMAGE_THUNK_DATA         pThunkData;
	ULONG ulSize;
	HMODULE hModule=0;
	ULONG_PTR TargetFunAddr;
	PULONG_PTR lpAddr;
	char *szModName;
	BOOL result = FALSE ;
	BOOL bRetn = FALSE;

	hModule = LoadLibrary(szModuleName);
    //LoadLibrary(szModuleName)：加载指定名称的DLL文件，并返回模块的句柄（hModule）。
	TargetFunAddr = (ULONG_PTR)GetProcAddress(hModule,szFuncName);
	printf("[*]Address of %s:0x%p\n",szFuncName,TargetFunAddr);
	printf("[*]Module To Hook at Base:0x%p\n",hModToHook);
   // ImageDirectoryEntryToData：这是Windows API函数，用于获取PE文件的特定数据目录（例如导入表、导出表等）的地址。
	pImportDescriptor = (PIMAGE_IMPORT_DESCRIPTOR)ImageDirectoryEntryToData(hModToHook, TRUE,IMAGE_DIRECTORY_ENTRY_IMPORT, &ulSize);;
	printf("[*]Find ImportTable,Address:0x%p\n",pImportDescriptor);
	while (pImportDescriptor->FirstThunk)
	{
		szModName = (char*)((PBYTE)hModToHook+pImportDescriptor->Name) ;
		printf("[*]Cur Module Name:%s\n",szModName);
		if (stricmp(szModName,szModuleName) != 0)
		{
			printf("[*]Module Name does not match, search next...\n");
			pImportDescriptor++;
			continue;
		}
		//程序的导入表处理完毕后OriginalFirstThunk可能是无效的，不能再根据名称来查找，而是遍历FirstThunk直接根据地址判断
		pThunkData = (PIMAGE_THUNK_DATA)((BYTE *)hModToHook + pImportDescriptor->FirstThunk);
		while(pThunkData->u1.Function)
		{
			lpAddr = (ULONG_PTR*)pThunkData;
			//找到了地址
			if((*lpAddr) == TargetFunAddr)
			{
				printf("[*]Find target address!\n");
				//通常情况下导入表所在内存页都是只读的，因此需要先修改内存页的属性为可写
				DWORD dwOldProtect;
				MEMORY_BASIC_INFORMATION  mbi;
				VirtualQuery(lpAddr,&mbi,sizeof(mbi));
				bRetn = VirtualProtect(mbi.BaseAddress,mbi.RegionSize,PAGE_EXECUTE_READWRITE,&dwOldProtect);
				if (bRetn)
				{
					//内存页属性修改成功,继续下一步操作,先保存原始数据
					if (pThunkPointer != NULL)
					{
						*pThunkPointer = lpAddr ;
					}
					if (pOriginalFuncAddr != NULL)
					{
						*pOriginalFuncAddr = *lpAddr ;
					}
					//修改地址
					*lpAddr = (ULONG_PTR)DetourFunc;
					result = TRUE ;
					//恢复内存页的属性
					VirtualProtect(mbi.BaseAddress,mbi.RegionSize,dwOldProtect,0);
					printf("[*]Hook ok.\n");
				}

				break;
			}
			//---------
			pThunkData++;
		}
		pImportDescriptor++;
	}

	FreeLibrary(hModule);
	return result;
}
typedef BOOL (WINAPI *LPFN_ISWOW64PROCESS) (HANDLE, PBOOL);

LPFN_ISWOW64PROCESS fnIsWow64Process;

BOOL IsWow64()
{
    //IsWow64 函数用于判断当前进程是否在 64 位环境下运行。如果是 64 位系统，函数会返回 TRUE，否则返回 FALSE。
	BOOL bIsWow64 = FALSE;

	fnIsWow64Process = (LPFN_ISWOW64PROCESS)GetProcAddress(
		GetModuleHandle(TEXT("kernel32")),"IsWow64Process");

	if (NULL != fnIsWow64Process)
	{
		if (!fnIsWow64Process(GetCurrentProcess(),&bIsWow64))
		{
			// handle error
		}
	}
	return bIsWow64;
}
```

## 2.MessageBox

```c
MessageBox(NULL, lpText, lpCaption, MB_OK | MB_ICONINFORMATION);
```

- `**NULL**`
- 这是消息框的父窗口句柄（`hWnd`）。
- 传入 `NULL` 表示消息框是无主窗口的，也就是说它不依附于任何窗口，可以独立弹出。
- `**lpText**`
- 这是消息框中显示的主要文本内容。
- 通常是一个字符串，用于提示用户或显示信息。例如 `"Operation completed successfully!"`。
- `**lpCaption**`
- 这是消息框标题栏中的文本。
- 它通常用于说明消息的类型或功能，比如 `"Information"` 或 `"Warning"`。
- `**MB_OK | MB_ICONINFORMATION**`
- 这是消息框的样式标志，组合了两个常量：
  - `MB_OK`：表示消息框包含一个“确定”（OK）按钮。
  - `MB_ICONINFORMATION`：表示消息框的图标是一个信息提示图标（带圆圈的字母“i”）。
- 这些常量可以通过“按位或”（`|`）操作符组合使用，决定消息框的外观和行为。

## 3.ImageDirectoryEntryToData

查找并获取导入表（Import Table）

使用方式

```c
pImportDescriptor = (PIMAGE_IMPORT_DESCRIPTOR)ImageDirectoryEntryToData(hModToHook, TRUE, IMAGE_DIRECTORY_ENTRY_IMPORT, &ulSize);
```

```c
PVOID ImageDirectoryEntryToData(
  PVOID   BaseAddress,        // PE文件基址（通常是加载的模块的基址）
  BOOLEAN MappedAsImage,      // 是否将文件作为内存映像加载
  DWORD   DirectoryEntry,     // 要查找的数据目录（如IMAGE_DIRECTORY_ENTRY_IMPORT表示导入表）
  PDWORD Size                 // 目录的大小
);
```

**.**`**pImportDescriptor**`：这是一个指向 `IMAGE_IMPORT_DESCRIPTOR` 结构的指针，表示导入表的起始位置。导入表记录了程序所依赖的外部库及其符号（函数、变量等）。

`**hModToHook**`：表示模块的句柄或基地址，通常是加载的可执行文件（EXE）或动态链接库（DLL）的基地址。通过这个基地址，`ImageDirectoryEntryToData` 可以定位到PE文件中的数据目录。

`**TRUE**`：表示文件已映射为内存映像（即已经加载进内存）。这个标志告诉 `ImageDirectoryEntryToData` 使用内存映像的方式来查找数据。

`**IMAGE_DIRECTORY_ENTRY_IMPORT**`：这是一个常量，表示PE文件中的导入表。它指定要查找的是导入表目录。

`**&ulSize**`：这是一个指向 `ulSize` 变量的指针，用于接收导入表的大小。这个参数可以帮助你了解导入表的长度。

## 4.ReadProcessMemory

```c
BOOL ReadProcessMemory(
  HANDLE  hProcess,      // 目标进程的句柄
  LPCVOID lpBaseAddress, // 目标内存的起始地址
  LPVOID  lpBuffer,      // 存储读取数据的缓冲区
  SIZE_T  nSize,         // 要读取的字节数
  SIZE_T *lpNumberOfBytesRead // 实际读取的字节数
);
```
