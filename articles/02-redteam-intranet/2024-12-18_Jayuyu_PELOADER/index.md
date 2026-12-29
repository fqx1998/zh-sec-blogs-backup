---
title: PELOADER
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/7ead
published_at: '2024-12-18'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags: []
summary: PELoader就是写一个加载PE文件的加载器，就是直接操作内存和文件系统记载和执行一个PE文件，不依赖操作系统的标准加载器 流程 1.先获取文件然后读取得到文件大小 2.然后检查它是否是PE文件 3.复制DOS头和NT头 4.对齐重定位表和手动导入IAT表
  相关解析CreatFile&fopenHANDLE hFil...
license: 版权归原作者所有
content_hash: sha256:1caa6ab4b7dfc4886e9028c01a687d1dcefa7838642df664a0bda5e51927dddc
---

> **原文标题**：PELOADER
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/7ead>
> **发布日期**：2024-12-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

PELoader就是写一个加载PE文件的加载器，就是直接操作内存和文件系统记载和执行一个PE文件，不依赖操作系统的标准加载器

流程

1.先获取文件然后读取得到文件大小

2.然后检查它是否是PE文件

3.复制DOS头和NT头

4.对齐重定位表和手动导入IAT表

## 相关解析

#### CreatFile&fopen

```c
HANDLE hFile = CreateFileA("你的测试程序的绝对地址", GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
```

```cpp
HANDLE CreateFileA(
    LPCSTR                lpFileName,           // 文件路径名
    DWORD                 dwDesiredAccess,      // 访问模式
    DWORD                 dwShareMode,          // 共享模式
    LPSECURITY_ATTRIBUTES lpSecurityAttributes, // 安全描述符
    DWORD                 dwCreationDisposition,// 文件创建方式
    DWORD                 dwFlagsAndAttributes, // 文件属性
    HANDLE                hTemplateFile         // 模板文件句柄
);
```

第一个参数就是所打开文件的绝对路径

第二个参数GENRIC_READ用来定义对目标文件的访问权限，这个表示只读

第三个FILE_SHARE_READ|FILE_SHARE_WRITE表示文件的共享模式，允许只读和写来共享改文件，表示程序打开这个文件的时候允许其他进程对这个文件也进行操作

第四个参数NULL表示默认的安全属性打开文件

第五个参数OPEN_EXISTING表示表示文件存在就打开

第六个参数FILE_ATTRIBUTE_NORMAL表示设定文件的属性相关标志，这里就是把它当一个普通文件去对待

第七个参数这里设置为 `NULL` 表示在当前打开已有文件的操作中，不使用模板文件，也就是不需要参照其他模板文件的属性、内容等情况来处理当前要打开的这个文件。

```cpp
lpFileName (LPCSTR):
● 指向文件的路径名，类型是 ANSI 字符串（char*）。可以是绝对路径或相对路径。
dwDesiredAccess (DWORD):
● 指定请求的访问权限，如下：
  ○ GENERIC_READ：读取权限。
  ○ GENERIC_WRITE：写入权限。
  ○ GENERIC_EXECUTE：执行权限。
  ○ GENERIC_ALL：所有权限。
  ○ 可以按位组合多个访问权限。
dwShareMode (DWORD):
● 指定文件共享模式。可以是以下组合：
  ○ FILE_SHARE_READ：允许其他进程读取文件。
  ○ FILE_SHARE_WRITE：允许其他进程写入文件。
  ○ FILE_SHARE_DELETE：允许其他进程删除文件。
  ○ 如果不允许共享，可以使用 0。
lpSecurityAttributes (LPSECURITY_ATTRIBUTES):
● 指向 SECURITY_ATTRIBUTES 结构的指针，决定文件的安全性设置。如果不需要特定的安全性，可以传 NULL。
dwCreationDisposition (DWORD):
● 文件创建方式。常见的选项有：
  ○ CREATE_NEW：如果文件已存在，则创建失败。
  ○ CREATE_ALWAYS：无论文件是否存在，都创建一个新的文件，文件会被覆盖。
  ○ OPEN_EXISTING：如果文件存在，则打开文件。如果文件不存在，操作会失败。
  ○ OPEN_ALWAYS：如果文件存在，则打开文件。如果文件不存在，则创建文件。
  ○ TRUNCATE_EXISTING：如果文件存在且可写，则将文件大小截断为 0。
dwFlagsAndAttributes (DWORD):
● 文件的属性，常见的属性有：
  ○ FILE_ATTRIBUTE_NORMAL：普通文件，没有特殊属性。
  ○ FILE_ATTRIBUTE_READONLY：只读文件。
  ○ FILE_ATTRIBUTE_HIDDEN：隐藏文件。
  ○ FILE_FLAG_RANDOM_ACCESS：随机访问文件。
  ○ FILE_FLAG_WRITE_THROUGH：数据直接写入磁盘，不使用缓存。
hTemplateFile (HANDLE):
● 用于指定一个模板文件的句柄，通常为 NULL。这个参数一般用于创建文件时参考其他文件的属性。
返回值
● 如果操作成功，返回一个 文件句柄，可以用于后续的文件操作（如读取、写入等）。
● 如果操作失败，返回 INVALID_HANDLE_VALUE，可以通过 GetLastError 函数获取详细的错误信息。
```

```c
FILE* fp = fopen(fpp, "rb");//读取文件
```

- `fopen`返回一个`FILE`类型的指针，这个指针用于后续的文件流相关操作。`CreateFile`返回一个`HANDLE`类型的值，在 Windows 系统中用于后续的文件或对象操作，并且需要配合 Windows 系统特有的其他 API 函数（如`ReadFile`、`WriteFile`等）来进行读写。

```c
#include <stdio.h>
#include <stdlib.h>
int main()
{
  FILE *fp;
  char buffer[1024];
  fp = fopen("test.txt", "r");
  if (fp == NULL)
  {
    perror("无法打开文件");
    return 1;
  }
  fgets(buffer, sizeof(buffer), fp);
    //然后使用fgets函数从文件流中读取一行内容到buffer中，并通过printf函数输出读取的内容
  printf("读取的内容：%s", buffer);
  fclose(fp);
  return 0;
}
```

#### ReadFile

```cpp
unsigned char * pBuf = new unsigned char[FileSize];
ZeroMemory(pBuf, FileSize);
int i = ReadFile(hFile, pBuf, FileSize, SizeToRead, NULL);
```

这个new跟c语言的malloc一个道理

后面的ZeroMemory就是讲这块内存清零，防止未初始化的数据

- `ReadFile`：读取文件的内容到内存中。
  - `hFile`：文件句柄。
  - `pBuf`：读取到的内容将存储到 `pBuf` 指向的内存中。
  - `FileSize`：最多读取 `FileSize` 字节。
  - `SizeToRead`：指向变量，返回实际读取的字节数。由于没有传入有效值，它在代码中没有被使用。
  - `NULL`：没有重叠的IO。

如果读取失败，`ReadFile` 会返回 0。（返回值是BOOL类型）

#### 定位DOS头和NT头

```cpp
PIMAGE_DOS_HEADER pDos = (PIMAGE_DOS_HEADER)pBuf;
PIMAGE_NT_HEADERS pNt = (PIMAGE_NT_HEADERS)(pBuf + pDos->e_lfanew);
//这里很好理解，因为DOS是PIMAGE_DOS_HEADER的指针，所以这样定义，然后e_lfanew是指向PE头的偏移量
```

#### 内存映射PE文件

```cpp
DWORD ImageSize = pNt->OptionalHeader.SizeOfImage;
LPVOID lpMemBuffer = VirtualAlloc(NULL, ImageSize, MEM_COMMIT, PAGE_EXECUTE_READWRITE);
ZeroMemory(lpMemBuffer, ImageSize);
//这里就是去映射PE文件的内存大小，这个SizeOfIMage表示PE文件的内存映射大小
//相当于用lpMemBuffer来存储内存映射
```

#### 复制PE头和节区表到内存

```cpp
CopyMemory(lpMemBuffer, pBuf, pNt->OptionalHeader.SizeOfHeaders);
PIMAGE_SECTION_HEADER pSec = (PIMAGE_SECTION_HEADER)(pNt + sizeof(PIMAGE_NT_HEADERS));
DWORD SecNum = pNt->FileHeader.NumberOfSections;
for (int i = 0; i < SecNum; i++)
{
    if (pSec->VirtualAddress == 0 || pSec->PointerToRawData == 0)
    {//这里表示跳过无效的节区
        pSec++;
        continue;
    }
    CopyMemory((LPBYTE)lpMemBuffer + pSec->VirtualAddress, pBuf + pSec->PointerToRawData, pSec->SizeOfRawData);
    pSec++;
}
```

`CopyMemory`：将数据从源内存区域复制到目标内存区域。首先将PE头部信息复制到 `lpMemBuffer` 中。

这里的源内存就是pBuf，里面存储了我们读取文件的数据，第三个参数表示PE的头部信息

`pSec`：指向节区头表，PE文件中的节区表记录了各个节区的详细信息，如每个节区的大小、虚拟地址等。

SecNum表示节区数量

下面的CopyMemory表示在循环中讲每一个节区表的数据复制到内存中去。

#### 修复重定位表

我们要时刻关注内存中的数据，lpMemBuffer里面已经存储了PE文件头的信息已经节区信息

下面我们的目的就是修复重定位表，PE文件格式的时候讲过，当众多dll加载到exe中的时候，需要重定位表去定位每一个内存区域方便存储DLl

```cpp
typedef struct _IMAGE_BASE_RELOCATION
{
    DWORD   VirtualAddress;                      // 需重定位数据的起始RVA
    DWORD   SizeOfBlock;                         // 本结构与TypeOffset总大小
    WORD    TypeOffset[1];                       // 原则上不属于本结构
} IMAGE_BASE_RELOCATION; typedef  IMAGE_BASE_RELOCATION UNALIGNED IMAGE_BASE_RELOCATION;
```

```cpp
//开始检测并加载重定位表
PIMAGE_BASE_RELOCATION pBaseReloc = (PIMAGE_BASE_RELOCATION)(pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].VirtualAddress + pAlloc);
int SizeOfBaseReloc = pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].Size;
if (pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].VirtualAddress != NULL)
{
    do {
        PWORD TypeOffset = (WORD*)((PBYTE)pBaseReloc + 8);
        //前8字节包含了一些关于重定位快的信息或大小，+8跳过这部分元数据，直接指向每个重定位块的数据
        num = (pBaseReloc->SizeOfBlock - 8) / 2;
        //这个SizeOfBlock表示重定位块的大小
        for (int i = 0; i < num; i++)
        {
            WORD type = TypeOffset[i] >> 12;
            //类型是高4位的
            //偏移是低12位的，表示重定位条目的偏移量，就是相对于基地址的位置
            WORD offset = TypeOffset[i] & 0x0FFF;
            int differ = 0;
            if (type == 3)
            {//这里 type == 3 通常对应 IMAGE_REL_BASED_HIGHLOW 类型，这是一种常见的 32 位地址重定位方式
                differ = *((DWORD*)(offset + (pBaseReloc->VirtualAddress) + pAlloc)) - pNTheader->OptionalHeader.ImageBase;
                //计算当前地址的偏移差
                int p = (DWORD)pAlloc + differ;

                memmove(pAlloc + offset + pBaseReloc->VirtualAddress, &p, 4);//把理论加载地址改为实际加载地址
            }

        }
        SizeOfBaseReloc -= pBaseReloc->SizeOfBlock;
        pBaseReloc = (PIMAGE_BASE_RELOCATION)((PBYTE)pBaseReloc + pBaseReloc->SizeOfBlock);

    } while (SizeOfBaseReloc);
}
```

#### 修复IAT表

```cpp
//导入表的处理
PIMAGE_IMPORT_DESCRIPTOR pImport = (PIMAGE_IMPORT_DESCRIPTOR)(pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_IMPORT].VirtualAddress + pAlloc);

if (pImport != NULL)
{
    while (pImport->Name != NULL)
    {
        char DLLname[50];
        strncpy(DLLname, (char*)(pImport->Name + pAlloc), 49);
        //RVA+pAlloc然后解引用
        HMODULE hProcess = LoadLibrary(DLLname);//dll的名称

        if (!hProcess)
        {
            char err[100];

            sprintf(err, "未找到%s", DLLname);
            MessageBox(NULL, err, "Error", MB_OKCANCEL);

            return false;
        }

        PIMAGE_THUNK_DATA32 pINT = (PIMAGE_THUNK_DATA32)(pImport->OriginalFirstThunk + pAlloc);
        //OringinalFirstThunk存储的是导入函数的地址信息，后面的FirstThunk是实际函数地址表的起始地址
        PIMAGE_THUNK_DATA32 pIAT = (PIMAGE_THUNK_DATA32)(pImport->FirstThunk + pAlloc);

        while ((DWORD)(pINT->u1.AddressOfData) != NULL)
        {
            //这个AddressOfData是指向IMAGE_IMPORT_BY_NAME结构体，这个结构体存储的是函数的名称
            PIMAGE_IMPORT_BY_NAME pFucname = (PIMAGE_IMPORT_BY_NAME)(pINT->u1.AddressOfData + pAlloc);
            if (pINT->u1.AddressOfData & IMAGE_ORDINAL_FLAG32)
                //如果低位设置了IMAGE_ORDINAL_FLAG32标志，表示导入项是按序号导入的，而不是名称
            {
                pIAT->u1.AddressOfData = (DWORD)(GetProcAddress(hProcess, (LPCSTR)(pINT->u1.AddressOfData)));
            }
                //（LPCSTR）是指向常量字符的指针。是const char*的宏定义
            else
            {
                pIAT->u1.AddressOfData = (DWORD)(GetProcAddress(hProcess, pFucname->Name));
            }
            pINT++;
            pIAT++;
        }

        pImport++;
    }
}
```

```cpp
typedef union _IMAGE_THUNK_DATA32 {
    struct {
        DWORD ForwarderString;
        DWORD Function;
        DWORD Ordinal;
        DWORD AddressOfData;
    } u1;
} IMAGE_THUNK_DATA32;
```

## 源码

```cpp
#include <stdio.h>
#include <windows.h>
#include <stdbool.h>

PBYTE GetAddress(char* file);
bool CheckPE(PBYTE pBuf);
bool LoadPE(PBYTE pBuf);
DWORD Alignment(DWORD Start, DWORD Align);

typedef   BOOL(__cdecl* ProcMain)();

bool LoadPE(PBYTE pBuf)
{
    //这个就是分配内存存储PE文件头和数据
    //还有处理重定位表和处理导入表执行文件的入口点
    PIMAGE_DOS_HEADER pDOSheader = (PIMAGE_DOS_HEADER)pBuf;//赋值DOS头
    PIMAGE_NT_HEADERS32 pNTheader = (PIMAGE_NT_HEADERS32)(pBuf + pDOSheader->e_lfanew);//赋值NT头
    PIMAGE_SECTION_HEADER pSecheader = (PIMAGE_SECTION_HEADER)((PBYTE)(pNTheader)+0x18 + (pNTheader->FileHeader.SizeOfOptionalHeader));//赋值节区头
    //上面相当于定位节区表的起始地址，这里的pNTheader是NT头的地址，0x18是文件头IMAGE_FILE_HEADER的大小，后面就是可选头的大小
    DWORD SecAlign = pNTheader->OptionalHeader.SectionAlignment;//赋值内存偏移
    //SectionAlignment，FileAlignment分别表示节区在内存和文件中的对齐方式
    DWORD FileAlign = pNTheader->OptionalHeader.FileAlignment;//赋值文件偏移

    int VAD;

    //给内存分配空间，并对pAlloc进行初始化
    PBYTE pAlloc = (PBYTE)VirtualAlloc(NULL, pNTheader->OptionalHeader.SizeOfImage, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    //这里分配内存的大小是SizeOfImage是整个PE文件的大小，权限是可读可写课执行

    if (pAlloc == NULL)
    {
        printf("Dump Error");
        return -1;
    }
    memset(pAlloc, 0, pNTheader->OptionalHeader.SizeOfImage);
    //初始化

    //复制头信息
    DWORD dwSizeOfHeader = pNTheader->OptionalHeader.SizeOfHeaders;
    //SizeOfHeaders 字段表示头部的大小，这部分内存包括 DOS 头、NT 头和节区表的内容
    memmove(pAlloc, pBuf, dwSizeOfHeader);

    //开始循环加载Section节区
    if (pNTheader->OptionalHeader.SectionAlignment < pNTheader->OptionalHeader.FileAlignment) {
        printf("File structure Error");
        //判断对齐是否合理
        return -1;
    }
    int num = pNTheader->FileHeader.NumberOfSections;
    while (num)
    {
        DWORD dwVirSize = Alignment(pSecheader->Misc.VirtualSize, SecAlign);
        //这个Alignment就是返回对齐后的大小，这里的第一个参数表示节区的原始大小或虚拟大小，第二个参数表示节区的对齐要求
        DWORD dwRealSize = pSecheader->SizeOfRawData > dwVirSize ? dwVirSize : pSecheader->SizeOfRawData;
        //较小的那个作为实际需要复制到内存的大小

        memmove(pAlloc + pSecheader->VirtualAddress, pBuf + pSecheader->PointerToRawData, dwRealSize);
        //这里的VirtualAddress表示节区加载到内存的位置（加上pAlloc之后哈）
        //memmove() 是一个内存拷贝函数，它会将文件中指定位置的节区数据（pBuf + pSecheader->PointerToRawData）复制到目标内存（pAlloc + pSecheader->VirtualAddress）。
        pSecheader = (PIMAGE_SECTION_HEADER)((PBYTE)pSecheader + (BYTE)(sizeof(IMAGE_SECTION_HEADER)));
        //指向下一个节区头
        num--;
    }//更推荐用VirtualSize来memmove，我这样怪怪的不好

    //RVA TO RAW 这个是没有必要的转换
    /*pSecheader = (PIMAGE_SECTION_HEADER)((PBYTE)(pNTheader)+0x18 + (pNTheader->FileHeader.SizeOfOptionalHeader));
    for (num = 0; num <= pNTheader->FileHeader.NumberOfSections; num++)
    {
        if (pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].VirtualAddress > pSecheader->VirtualAddress) {
            pSecheader = (PIMAGE_SECTION_HEADER)((PBYTE)pSecheader + (BYTE)(sizeof(IMAGE_SECTION_HEADER)));
            continue;
        }

        //pSecheader = (PIMAGE_SECTION_HEADER)((PBYTE)pSecheader - (BYTE)(sizeof(IMAGE_SECTION_HEADER)));
        pBaseReloc = (PIMAGE_BASE_RELOCATION)((PBYTE)(pBaseReloc) - pSecheader->VirtualAddress + pSecheader->PointerToRawData);

        break;
    }
    */

    //开始检测并加载重定位表
    PIMAGE_BASE_RELOCATION pBaseReloc = (PIMAGE_BASE_RELOCATION)(pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].VirtualAddress + pAlloc);
    int SizeOfBaseReloc = pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].Size;
    if (pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_BASERELOC].VirtualAddress != NULL)
    {
        do {
            PWORD TypeOffset = (WORD*)((PBYTE)pBaseReloc + 8);
            //前8字节包含了一些关于重定位快的信息或大小，+8跳过这部分元数据，直接指向每个重定位块的数据
            num = (pBaseReloc->SizeOfBlock - 8) / 2;
            //这个SizeOfBlock表示重定位块的大小
            for (int i = 0; i < num; i++)
            {
                WORD type = TypeOffset[i] >> 12;
                //类型是高4位的
                //偏移是低12位的，表示重定位条目的偏移量，就是相对于基地址的位置
                WORD offset = TypeOffset[i] & 0x0FFF;
                int differ = 0;
                if (type == 3)
                {//这里 type == 3 通常对应 IMAGE_REL_BASED_HIGHLOW 类型，这是一种常见的 32 位地址重定位方式
                    differ = *((DWORD*)(offset + (pBaseReloc->VirtualAddress) + pAlloc)) - pNTheader->OptionalHeader.ImageBase;
                    //计算当前地址的偏移差
                    int p = (DWORD)pAlloc + differ;

                    memmove(pAlloc + offset + pBaseReloc->VirtualAddress, &p, 4);//把理论加载地址改为实际加载地址
                }

            }
            SizeOfBaseReloc -= pBaseReloc->SizeOfBlock;
            pBaseReloc = (PIMAGE_BASE_RELOCATION)((PBYTE)pBaseReloc + pBaseReloc->SizeOfBlock);

        } while (SizeOfBaseReloc);
    }

    //导入表的处理
    PIMAGE_IMPORT_DESCRIPTOR pImport = (PIMAGE_IMPORT_DESCRIPTOR)(pNTheader->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_IMPORT].VirtualAddress + pAlloc);

    if (pImport != NULL)
    {
        while (pImport->Name != NULL)
        {
            char DLLname[50];
            strncpy(DLLname, (char*)(pImport->Name + pAlloc), 49);
            HMODULE hProcess = LoadLibrary(DLLname);//这个name是名称

            if (!hProcess)
            {
                char err[100];

                sprintf(err, "未找到%s", DLLname);
                MessageBox(NULL, err, "Error", MB_OKCANCEL);

                return false;
            }

            PIMAGE_THUNK_DATA32 pINT = (PIMAGE_THUNK_DATA32)(pImport->OriginalFirstThunk + pAlloc);
            PIMAGE_THUNK_DATA32 pIAT = (PIMAGE_THUNK_DATA32)(pImport->FirstThunk + pAlloc);

            while ((DWORD)(pINT->u1.AddressOfData) != NULL)
            {
                PIMAGE_IMPORT_BY_NAME pFucname = (PIMAGE_IMPORT_BY_NAME)(pINT->u1.AddressOfData + pAlloc);
                if (pINT->u1.AddressOfData & IMAGE_ORDINAL_FLAG32)
                {
                    pIAT->u1.AddressOfData = (DWORD)(GetProcAddress(hProcess, (LPCSTR)(pINT->u1.AddressOfData)));
                }
                else
                {
                    pIAT->u1.AddressOfData = (DWORD)(GetProcAddress(hProcess, pFucname->Name));
                }
                pINT++;
                pIAT++;
            }

            pImport++;
        }
    }

    //进入EP执行main函数
    //ProMain pMain = (ProMain)(pNTheader->OptionalHeader.AddressOfEntryPoint + pAlloc);
    //pMain();
    ProcMain MMain = NULL;

    MMain = (ProcMain)(pNTheader->OptionalHeader.AddressOfEntryPoint + pAlloc);

    MMain();

    return true;
}

DWORD Alignment(DWORD Start, DWORD Align)
{
    int t = Start % Align;
    if (t != 0)
    {
        t = (Start / Align) + 1;
    }
    else
    {
        t = Start / Align;
    }

    return t * Align;
}

bool CheckPE(PBYTE pBuf)
{
    PIMAGE_DOS_HEADER pDOSheader = (PIMAGE_DOS_HEADER)pBuf;
    PIMAGE_NT_HEADERS32 pNTheader = (PIMAGE_NT_HEADERS32)(pBuf + pDOSheader->e_lfanew);

    if (pDOSheader->e_magic == IMAGE_DOS_SIGNATURE) {
        if (pNTheader->Signature == IMAGE_NT_SIGNATURE) {
            return true;
        }
    }

    return false;
}

PBYTE GetAddress(char* file)
//也就是打开文件读取该文件的内容并存储在内存里面
//返回一个指向该内存区域的指针
{
    FILE* fp;
    int last, fsize;
    PBYTE pBuf;
    //PBYTR相当于unsigned char*

    if ((fp = fopen(file, "rb")) == NULL)
    {
        printf("Open file fail");
        exit(1);
    }

    //计算文件大小
    fseek(fp, 0, SEEK_END);
    //fseek表示文件指针移动到文件的末尾，fseek用来定位文件指针的位置
    last = ftell(fp);
    //返回当前的文件指针位置，也就是文件的大小
    fsize = last;

    //把文件内容复制到分配的内存区域
    fseek(fp, 0, SEEK_SET);
    //文件指针移动到文件的开始位置
    pBuf = (PBYTE)malloc(fsize);
    fread(pBuf, fsize, 1, fp);
  /*  fread(pBuf, fsize, 1, fp)：从文件 fp 中读取数据，读取的字节数为 fsize。
        第一个参数 pBuf：表示读取的数据将存放到这个内存区域。
        第二个参数 fsize：表示每次读取的字节数，即文件的总大小。
        第三个参数 1：表示读取次数，这里是一次读取 fsize 字节的数据。
        第四个参数 fp：表示文件指针，指定从哪个文件中读取数据。*/

    return pBuf;
}
int main()
{
    //char file[100] = "F:\\Visual Studio\\practice\\myPEloader\\notepad.exe";
    char file[100] = "D:\\下载\\ctf题目\\Dirty_flowers.exe";
    //puts("Enter the name of the file to be processed: ");
    //gets(file);

    PBYTE pBuf = GetAddress(file);

    if (!pBuf)
    {
        printf("Get address Error");

        return -1;
    }

    if (!CheckPE(pBuf))
    {
        printf("PE structure Error");

        return -1;
    }

    if (!LoadPE(pBuf))
    {
        printf("Load PE Error");

        return -1;
    }

    printf("运行起来了(吗？");

    return 0;
}
```

### 1.`MMain = (ProcMain)(pNTheader->OptionalHeader.AddressOfEntryPoint + pAlloc);`

- `pNTheader->OptionalHeader.AddressOfEntryPoint` 是 PE 文件的入口点（Entry Point）的虚拟地址，它指示程序开始执行时要跳转到的代码地址。这个地址通常存储在 PE 文件的 NT 头部中的 `AddressOfEntryPoint` 字段。
- `pAlloc` 是分配的内存区域的基址，即将 PE 文件加载到内存中的起始地址。

在这一行中，代码通过将 `pNTheader->OptionalHeader.AddressOfEntryPoint` 和 `pAlloc` 相加来获取 PE 文件的实际入口点地址。这里的 `pAlloc` 是加载到内存中的偏移量，它让入口点地址转换为在内存中的实际位置。

这行代码的作用是：

- 获取程序在内存中的入口点地址。
- 将这个地址转换为 `ProcMain` 类型的函数指针（`ProcMain` 是一个函数指针类型，表示没有参数并返回 `BOOL` 的函数）。

### 2. `MMain();`

这一行代码通过之前获取到的 `MMain` 函数指针调用 PE 文件的入口点，即执行程序的主函数。

在 `MMain` 被赋值为入口点地址之后，通过 `MMain()` 调用实际的入口点。这相当于执行 PE 文件的 `main` 函数或其他初始化函数，开始程序的执行。
