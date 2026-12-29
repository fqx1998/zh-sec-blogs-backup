---
title: WindowsAPI编程核心技术-强制性功能
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/05/30/WindowsAPI%E7%BC%96%E7%A8%8B%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF-%E5%BC%BA%E5%88%B6%E6%80%A7%E5%8A%9F%E8%83%BD
published_at: '2024-05-30'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Win内核安全
summary: WindowsAPI编程核心技术-强制性功能强制结束进程PspTerminateThreadByPointer法用未导出函数PspTerminateThreadByPointer结束一个进程的所有线程，这个进程也随之消亡了。该函数声明：
  12345NTSTATUS PspTerminateThreadByPointer...
license: 版权归原作者所有
content_hash: sha256:fd685e2b3f9a1a03ac278694904d831ce173a24edbaaebc97d70689c06400cf4
---

> **原文标题**：WindowsAPI编程核心技术-强制性功能
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/05/30/WindowsAPI%E7%BC%96%E7%A8%8B%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF-%E5%BC%BA%E5%88%B6%E6%80%A7%E5%8A%9F%E8%83%BD>
> **发布日期**：2024-05-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 强制结束进程

### `PspTerminateThreadByPointer`法

用未导出函数`PspTerminateThreadByPointer`结束一个进程的所有线程，这个进程也随之消亡了。该函数声明：

```c++
NTSTATUS PspTerminateThreadByPointer(
    PETHREAD pEThread,
    NTSTATUS ntExitCode,
    BOOLEAN bDirectTerminate
)
```

但要注意函数指针的声明的调用约定：

```c++
#ifdef _WIN64
    // 64 位
    typedef NTSTATUS(__fastcall *PSPTERMINATETHREADBYPOINTER) (PETHREAD pEThread, NTSTATUS ntExitCode, BOOLEAN bDirectTerminate);
#else
    // 32 位
    typedef NTSTATUS(*PSPTERMINATETHREADBYPOINTER) (PETHREAD pEThread, NTSTATUS ntExitCode, BOOLEAN bDirectTerminate);
#endif
```

通过导出函数`PsTerminateSystemThread`获取`PspTerminateThreadByPointer`未导出函数地址：

```
nt!PsTerminateSystemThread:
8B D1                      mov edx, ecx
65 48 8B 0C 25 88 01 00 00 mov rcx, qword ptr gs:[188h]
F7 41 74 00 08 00 00       test dword ptr[rcx+74h], 800h
74 08                      je nt!PsTerminateSystemThread+0x1C
41 B0 01                   mov r8b, 1
E9 78 D9 FC FF             jmp nt!PspTerminateThreadByPointer
B8 0D 00 00 C0             mov eax, 0C000000Dh
C3                         ret
```

总结特征码：

|  | Windows 7 | Windows 8.1 | Windows 10 |
| --- | --- | --- | --- |
| x86 | E8 | E8 | E8 |
| x64 | E8 | E9 | E9 |

获取`PspTerminateThreadByPointer`函数地址具体实现代码：

```c++
// 根据特征码获取 PspTerminateThreadByPointer 数组地址
PVOID SearchPspTerminateThreadByPointer(PUCHAR pSpecialData, ULONG ulSpecialDataSize) {
    UNICODE_STRING ustrFuncName;
    PVOID pAddress = NULL;
    LONG lOffset = 0;
    PVOID pPsTerminateSystemThread = NULL;
    PVOID pPspTerminateThreadByPointer = NULL;
    // 先获取 PsTerminateSystemThread 函数地址
    RtlInitUnicodeString(&ustrFuncName, L"PsTerminateSystemThread");
    pPsTerminateSystemThread = MmGetSystemRoutineAddress(&ustrFuncName);
    if (NULL == pPsTerminateSystemThread) {
        ShowError("MmGetSystemRoutineAddress", 0);
        return pPspTerminateThreadByPointer;
    };
    // 然后, 查找 PspTerminateThreadByPointer 函数地址
    pAddress = SearchMemory(pPsTerminateSystemThread, (PVOID)((PUCHAR)pPsTerminateSystemThread + 0xFF), pSpecialData, ulSpecialDataSize);
    if (NULL == pAddress) {
        ShowError("SearchMemory", 0);
        return pPspTerminateThreadByPointer;
    };
    // 先获取偏移, 再计算地址
    lOffset = *(PLONG)pAddress;
    pPspTerminateThreadByPointer = (PVOID)((PUCHAR)pAddress + sizeof(LONG) + lOffset);
    return pPspTerminateThreadByPointer;
};
```

强制结束指定进程具体实现代码：

```c++
// 强制结束指定进程
NTSTATUS ForceKillProcess(HANDLE hProcessId) {
    PVOID pPspTerminateThreadByPointerAddress = NULL;
    PEPROCESS pEProcess = NULL;
    PETHREAD pEThread = NULL;
    PEPROCESS pThreadEProcess = NULL;
    NTSTATUS status = STATUS_SUCCESS;
    ULONG i = 0;
#ifdef _WIN64
    // 64 位
    typedef NTSTATUS(__fastcall* PSPTERMINATETHREADBYPOINTER) (PETHREAD pEThread, NTSTATUS ntExitCode, BOOLEAN bDirectTerminate);
#else
    // 32 位
    typedef NTSTATUS(*PSPTERMINATETHREADBYPOINTER) (PETHREAD pEThread, NTSTATUS ntExitCode, BOOLEAN bDirectTerminate);
#endif
    // 获取 PspTerminateThreadByPointer 函数地址
    pPspTerminateThreadByPointerAddress = GetPspLoadImageNotifyRoutine();
    if (NULL == pPspTerminateThreadByPointerAddress) {
        ShowError("GetPspLoadImageNotifyRoutine", 0);
        return FALSE;
    };
    // 获取结束进程的进程结构对象EPROCESS
    status = PsLookupProcessByProcessId(hProcessId, &pEProcess);
    if (!NT_SUCCESS(status)) {
        ShowError("PsLookupProcessByProcessId", status);
        return status;
    };
    // 遍历所有线程, 并结束所有指定进程的线程
    for (i = 4; i < 0x80000; i = i + 4) {
        status = PsLookupThreadByThreadId((HANDLE)i, &pEThread);
        if (NT_SUCCESS(status)) {
            // 获取线程对应的进程结构对象
            pThreadEProcess = PsGetThreadProcess(pEThread);
            // 结束指定进程的线程
            if (pEProcess == pThreadEProcess) {
                ((PSPTERMINATETHREADBYPOINTER)pPspTerminateThreadByPointerAddress)(pEThread, 0, 1);
                DbgPrint("PspTerminateThreadByPointer Thread:%d\n", i);
            };
            // 凡是Lookup...，必需Dereference，否则在某些时候会造成蓝屏
            ObDereferenceObject(pEThread);
        };
    };
    // 凡是Lookup...，必需Dereference，否则在某些时候会造成蓝屏
    ObDereferenceObject(pEProcess);
    return status;
};
```

源代码：

Driver.h：

```c++
#ifndef _DRIVER_H_
#define _DRIVER_H_
#include <ntddk.h>
VOID DriverUnload(PDRIVER_OBJECT pDriverObject);
NTSTATUS DriverDefaultHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp);
#endif
```

ForceKillProcess.h：

```c++
#ifndef _FORCE_KILL_PROCESS_H_
#define _FORCE_KILL_PROCESS_H_
#include <ntifs.h>
// 强制结束指定进程
NTSTATUS ForceKillProcess(HANDLE hProcessId);
// 获取 PspTerminateThreadByPointer 函数地址
PVOID GetPspLoadImageNotifyRoutine();
// 根据特征码获取 PspTerminateThreadByPointer 数组地址
PVOID SearchPspTerminateThreadByPointer(PUCHAR pSpecialData, ULONG ulSpecialDataSize);
// 指定内存区域的特征码扫描
PVOID SearchMemory(PVOID pStartAddress, PVOID pEndAddress, PUCHAR pMemoryData, ULONG ulMemoryDataSize);
#endif
```

Driver.c：

```c++
#include "ForceKillProcess.h"
#include "Driver.h"
NTSTATUS DriverEntry(PDRIVER_OBJECT pDriverObject, PUNICODE_STRING pRegPath){
    NTSTATUS status = STATUS_SUCCESS;
    pDriverObject->DriverUnload = DriverUnload;
    for (ULONG i = 0; i < IRP_MJ_MAXIMUM_FUNCTION; i++)
        pDriverObject->MajorFunction[i] = DriverDefaultHandle;
    // 强制结束指定进程
    ForceKillProcess((HANDLE)2848);
    return status;
}
VOID DriverUnload(PDRIVER_OBJECT pDriverObject){}
NTSTATUS DriverDefaultHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp){
    NTSTATUS status = STATUS_SUCCESS;
    pIrp->IoStatus.Status = status;
    pIrp->IoStatus.Information = 0;
    IoCompleteRequest(pIrp, IO_NO_INCREMENT);
    return status;
}
```

ForceKillProcess.c：

```c++
#include "ForceKillProcess.h"
VOID ShowError(PCHAR lpszText, NTSTATUS ntStatus){
    DbgPrint("%s Error[0x%X]\n", lpszText, ntStatus);
}
// 强制结束指定进程
NTSTATUS ForceKillProcess(HANDLE hProcessId){
    PVOID pPspTerminateThreadByPointerAddress = NULL;
    PEPROCESS pEProcess = NULL;
    PETHREAD pEThread = NULL;
    PEPROCESS pThreadEProcess = NULL;
    NTSTATUS status = STATUS_SUCCESS;
    ULONG i = 0;
#ifdef _WIN64
    // 64 位
    typedef NTSTATUS(__fastcall *PSPTERMINATETHREADBYPOINTER) (PETHREAD pEThread, NTSTATUS ntExitCode, BOOLEAN bDirectTerminate);
#else
    // 32 位
    typedef NTSTATUS(*PSPTERMINATETHREADBYPOINTER) (PETHREAD pEThread, NTSTATUS ntExitCode, BOOLEAN bDirectTerminate);
#endif
    // 获取 PspTerminateThreadByPointer 函数地址
    pPspTerminateThreadByPointerAddress = GetPspLoadImageNotifyRoutine();
    if (NULL == pPspTerminateThreadByPointerAddress){
        ShowError("GetPspLoadImageNotifyRoutine", 0);
        return FALSE;
    }
    // 获取结束进程的进程结构对象EPROCESS
    status = PsLookupProcessByProcessId(hProcessId, &pEProcess);
    if (!NT_SUCCESS(status)){
        ShowError("PsLookupProcessByProcessId", status);
        return status;
    }
    // 遍历所有线程, 并结束所有指定进程的线程
    for (i = 4; i < 0x80000; i = i + 4){
        status = PsLookupThreadByThreadId((HANDLE)i, &pEThread);
        if (NT_SUCCESS(status)){
            // 获取线程对应的进程结构对象
            pThreadEProcess = PsGetThreadProcess(pEThread);
            // 结束指定进程的线程
            if (pEProcess == pThreadEProcess){
                ((PSPTERMINATETHREADBYPOINTER)pPspTerminateThreadByPointerAddress)(pEThread, 0, 1);
                DbgPrint("PspTerminateThreadByPointer Thread:%d\n", i);
            }
            // 凡是Lookup...，必需Dereference，否则在某些时候会造成蓝屏
            ObDereferenceObject(pEThread);
        }
    }
    // 凡是Lookup...，必需Dereference，否则在某些时候会造成蓝屏
    ObDereferenceObject(pEProcess);
    return status;
}
// 获取 PspTerminateThreadByPointer 函数地址
PVOID GetPspLoadImageNotifyRoutine(){
    PVOID pPspTerminateThreadByPointerAddress = NULL;
    RTL_OSVERSIONINFOW osInfo = { 0 };
    UCHAR pSpecialData[50] = { 0 };
    ULONG ulSpecialDataSize = 0;
    // 获取系统版本信息, 判断系统版本
    RtlGetVersion(&osInfo);
    if (6 == osInfo.dwMajorVersion){
        if (1 == osInfo.dwMinorVersion){
            // Win7
#ifdef _WIN64
            // 64 位
            // E8
            pSpecialData[0] = 0xE8;
            ulSpecialDataSize = 1;
#else
            // 32 位
            // E8
            pSpecialData[0] = 0xE8;
            ulSpecialDataSize = 1;
#endif
        }
        else if (2 == osInfo.dwMinorVersion)
        {
            // Win8
#ifdef _WIN64
            // 64 位
#else
            // 32 位
#endif
        }
        else if (3 == osInfo.dwMinorVersion){
            // Win8.1
#ifdef _WIN64
            // 64 位
            // E9
            pSpecialData[0] = 0xE9;
            ulSpecialDataSize = 1;
#else
            // 32 位
            // E8
            pSpecialData[0] = 0xE8;
            ulSpecialDataSize = 1;
#endif
        }
    }
    else if (10 == osInfo.dwMajorVersion){
        // Win10
#ifdef _WIN64
        // 64 位
        // E9
        pSpecialData[0] = 0xE9;
        ulSpecialDataSize = 1;
#else
        // 32 位
        // E8
        pSpecialData[0] = 0xE8;
        ulSpecialDataSize = 1;
#endif
    }
    // 根据特征码获取地址
    pPspTerminateThreadByPointerAddress = SearchPspTerminateThreadByPointer(pSpecialData, ulSpecialDataSize);
    return pPspTerminateThreadByPointerAddress;
}
// 根据特征码获取 PspTerminateThreadByPointer 数组地址
PVOID SearchPspTerminateThreadByPointer(PUCHAR pSpecialData, ULONG ulSpecialDataSize){
    UNICODE_STRING ustrFuncName;
    PVOID pAddress = NULL;
    LONG lOffset = 0;
    PVOID pPsTerminateSystemThread = NULL;
    PVOID pPspTerminateThreadByPointer = NULL;
    // 先获取 PsTerminateSystemThread 函数地址
    RtlInitUnicodeString(&ustrFuncName, L"PsTerminateSystemThread");
    pPsTerminateSystemThread = MmGetSystemRoutineAddress(&ustrFuncName);
    if (NULL == pPsTerminateSystemThread){
        ShowError("MmGetSystemRoutineAddress", 0);
        return pPspTerminateThreadByPointer;
    }
    // 然后, 查找 PspTerminateThreadByPointer 函数地址
    pAddress = SearchMemory(pPsTerminateSystemThread,(PVOID)((PUCHAR)pPsTerminateSystemThread + 0xFF),pSpecialData, ulSpecialDataSize);
    if (NULL == pAddress){
        ShowError("SearchMemory", 0);
        return pPspTerminateThreadByPointer;
    }
    // 先获取偏移, 再计算地址
    lOffset = *(PLONG)pAddress;
    pPspTerminateThreadByPointer = (PVOID)((PUCHAR)pAddress + sizeof(LONG) + lOffset);
    return pPspTerminateThreadByPointer;
}
// 指定内存区域的特征码扫描
PVOID SearchMemory(PVOID pStartAddress, PVOID pEndAddress, PUCHAR pMemoryData, ULONG ulMemoryDataSize){
    PVOID pAddress = NULL;
    PUCHAR i = NULL;
    ULONG m = 0;
    // 扫描内存
    for (i = (PUCHAR)pStartAddress; i < (PUCHAR)pEndAddress; i++){
        // 判断特征码
        for (m = 0; m < ulMemoryDataSize; m++)
            if (*(PUCHAR)(i + m) != pMemoryData[m])
                break;
        // 判断是否找到符合特征码的地址
        if (m >= ulMemoryDataSize){
            // 找到特征码位置, 获取紧接着特征码的下一地址
            pAddress = (PVOID)(i + ulMemoryDataSize);
            break;
        }
    }
    return pAddress;
}
```

### `ZwTerminateProcess`法

```c++
#include <ntifs.h>
NTKERNELAPI UCHAR* PsGetProcessImageFileName(IN PEPROCESS Process);
// 根据进程ID返回进程EPROCESS结构体,失败返回NULL
PEPROCESS GetProcessNameByProcessId(HANDLE pid){
    PEPROCESS ProcessObj = NULL;
    NTSTATUS Status = STATUS_UNSUCCESSFUL;
    Status = PsLookupProcessByProcessId(pid, &ProcessObj);
    if (NT_SUCCESS(Status))
        return ProcessObj;
    return NULL;
}
// 根据ProcessName获取到进程的PID号
HANDLE GetPidByProcessName(char* ProcessName){
    PEPROCESS pCurrentEprocess = NULL;
    HANDLE pid = 0;
    for (int i = 0; i < 1000000000; i += 4){
        pCurrentEprocess = GetProcessNameByProcessId((HANDLE)i);
        if (pCurrentEprocess != NULL){
            pid = PsGetProcessId(pCurrentEprocess);
            if (strstr(PsGetProcessImageFileName(pCurrentEprocess), ProcessName)!= NULL){
                ObDereferenceObject(pCurrentEprocess);
                return pid;
            }
            ObDereferenceObject(pCurrentEprocess);
        }
    }
    return (HANDLE)-1;
}
// 传入进程名称,终止掉该进程
BOOLEAN KillProcess(PCHAR ProcessName){
    PEPROCESS pCurrentEprocess = NULL;
    HANDLE pid = 0;
    HANDLE Handle = NULL;
    OBJECT_ATTRIBUTES obj;
    CLIENT_ID cid = { 0 };
    NTSTATUS Status = STATUS_UNSUCCESSFUL;
    for (int i = 0; i < 10000000; i += 4){
        pCurrentEprocess = GetProcessNameByProcessId((HANDLE)i);
        if (pCurrentEprocess != NULL){
            pid = PsGetProcessId(pCurrentEprocess);
            // 判断当前镜像名称是否是需要结束的进程
            if (strstr(PsGetProcessImageFileName(pCurrentEprocess), ProcessName)!= NULL){
                ObDereferenceObject(pCurrentEprocess);
                // 找到后开始结束
                InitializeObjectAttributes(&obj, NULL, OBJ_KERNEL_HANDLE |OBJ_CASE_INSENSITIVE, NULL, NULL);
                cid.UniqueProcess = (HANDLE)pid;
                cid.UniqueThread = 0;
                // 打开进程
                Status = ZwOpenProcess(&Handle, GENERIC_ALL, &obj, &cid);
                if (NT_SUCCESS(Status)){
                    // 发送终止信号
                    ZwTerminateProcess(Handle, 0);
                    ZwClose(Handle);
                }
                ZwClose(Handle);
                return TRUE;
            }
            ObDereferenceObject(pCurrentEprocess);
        }
    }
    return FALSE;
}
VOID UnDriver(PDRIVER_OBJECT driver){
}
NTSTATUS DriverEntry(IN PDRIVER_OBJECT Driver, PUNICODE_STRING RegistryPath){
    BOOLEAN Retn;
    Retn = KillProcess("aaa.exe");
    DbgPrint("结束状态: %d \n", Retn);
    Driver->DriverUnload = UnDriver;
    return STATUS_SUCCESS;
}
```

### 内存清零法

打开进程，得到进程基址，通过内存填充方式将对端内存全部置0实现类似结束的效果。实现略。

## 文件保护

### 基本原理

原理就是直接发送IRP对文件进行操作。

发送IRP打开文件前要先打开文件所在驱动器，并获取其文件系统驱动设备对象以及物理磁盘设备对象。

```c++
// 打开磁盘根目录并获取句柄
wcscpy(wszName, L"\\??\\A:\\");
wszName[4] = pustrFilePath->Buffer[0];
RtlInitUnicodeString(&ustrRootPath, wszName);
DbgPrint("RootPath:%wZ\n", &ustrRootPath);
InitializeObjectAttributes(&objectAttributes, &ustrRootPath, OBJ_KERNEL_HANDLE, NULL, NULL);
status = IoCreateFile(&hRootFile, GENERIC_READ | SYNCHRONIZE,&objectAttributes, IoStatusBlock, NULL, FILE_ATTRIBUTE_NORMAL,FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0, CreateFileTypeNone, NULL, IO_NO_PARAMETER_CHECKING);
if (!NT_SUCCESS(status)) {
    DbgPrint("IoCreateFile Error[0x%X]", status);
    return status;
};
// 获取磁盘根目录文件对象
status = ObReferenceObjectByHandle(hRootFile, FILE_READ_ACCESS, *IoFileObjectType, KernelMode, &pRootFileObject, NULL);
if (!NT_SUCCESS(status)) {
    ZwClose(hRootFile);
    DbgPrint("ObReferenceObjectByHandle Error[0x%X]\n", status);
    return status;
};
// 获取磁盘根目录设备对象
RootDeviceObject = pRootFileObject->Vpb->DeviceObject;
RootRealDevice = pRootFileObject->Vpb->RealDevice;
// 关闭磁盘根目录句柄和对象
ObDereferenceObject(pRootFileObject);
ZwClose(hRootFile);
```

创建IRP_MJ_CREATE消息，发送到系统中打开相应文件。用`IoAllocateIrp`根据文件系统驱动设备对象栈大小`DeviceObject->StackSize`申请一块IRP数据空间。用`KeInitializeEvent`初始化一个内核同步事件，并构造一个IRP：设置文件对象数据结构FILE_OBEJCT；用`SeCreateAccessState`创建访问状态；设置安全上下文IO_SECURITY_CONTEXT数组，用`IoGetNextIrpStackLocation`获取IRP堆栈空间数据并设置。

```c++
// 创建IRP
pIrp = IoAllocateIrp(RootDeviceObject->StackSize, FALSE);
if (NULL == pIrp) {
    ObDereferenceObject(pFileObject);
    DbgPrint("IoAllocateIrp Error!\n");
    return STATUS_UNSUCCESSFUL;
};
// 创建事件
KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);
// 创建空文件对象
InitializeObjectAttributes(&objectAttributes, NULL, OBJ_CASE_INSENSITIVE, NULL, NULL);
status = ObCreateObject(KernelMode, *IoFileObjectType, &objectAttributes, KernelMode, NULL, sizeof(FILE_OBJECT), 0, 0, &pFileObject);
if (!NT_SUCCESS(status)) {
    DbgPrint("ObCreateObject Error[0x%X]\n", status);
    return status;
};
// 设置创建的文件对象 FILE_OBJECT
RtlZeroMemory(pFileObject, sizeof(FILE_OBJECT));
pFileObject->Type = IO_TYPE_FILE;
pFileObject->Size = sizeof(FILE_OBJECT);
pFileObject->DeviceObject = RootRealDevice;
pFileObject->Flags = FO_SYNCHRONOUS_IO;
// FILE_OBJECT中的FileName最好动态创建, 否则ObDereferenceObject文件句柄的时候会蓝屏
pFileObject->FileName.Buffer = (PWCHAR)ExAllocatePool(NonPagedPool, ulFileNameMaxSize);
pFileObject->FileName.MaximumLength = (USHORT)ulFileNameMaxSize;
pFileObject->FileName.Length = pustrFilePath->Length - 4;
RtlZeroMemory(pFileObject->FileName.Buffer, ulFileNameMaxSize);
RtlCopyMemory(pFileObject->FileName.Buffer, &pustrFilePath->Buffer[2], pFileObject->FileName.Length);
DbgPrint("pFileObject->FileName:%wZ\n", &pFileObject->FileName);
KeInitializeEvent(&pFileObject->Lock, SynchronizationEvent, FALSE);
KeInitializeEvent(&pFileObject->Event, NotificationEvent, FALSE);
// 创建权限状态
RtlZeroMemory(&auxAccessData, sizeof(auxAccessData));
status = SeCreateAccessState(&accessData, &auxAccessData, DesiredAccess, IoGetFileObjectGenericMapping());
if (!NT_SUCCESS(status)) {
    IoFreeIrp(pIrp);
    ObDereferenceObject(pFileObject);
    DbgPrint("SeCreateAccessState Error[0x%X]\n", status);
    return status;
};
// 设置安全内容 IO_SECURITY_CONTEXT
ioSecurityContext.SecurityQos = NULL;
ioSecurityContext.AccessState = &accessData;
ioSecurityContext.DesiredAccess = DesiredAccess;
ioSecurityContext.FullCreateOptions = 0;
// 设置IRP
RtlZeroMemory(IoStatusBlock, sizeof(IO_STATUS_BLOCK));
pIrp->MdlAddress = NULL;
pIrp->AssociatedIrp.SystemBuffer = EaBuffer;
pIrp->Flags = IRP_CREATE_OPERATION | IRP_SYNCHRONOUS_API;
pIrp->RequestorMode = KernelMode;
pIrp->UserIosb = IoStatusBlock;
pIrp->UserEvent = &kEvent;
pIrp->PendingReturned = FALSE;
pIrp->Cancel = FALSE;
pIrp->CancelRoutine = NULL;
pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
pIrp->Tail.Overlay.AuxiliaryBuffer = NULL;
pIrp->Tail.Overlay.OriginalFileObject = pFileObject;
// 获取下一个IRP的IO_STACK_LOCATION并设置
pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
pIoStackLocation->MajorFunction = IRP_MJ_CREATE;
pIoStackLocation->DeviceObject = RootDeviceObject;
pIoStackLocation->FileObject = pFileObject;
pIoStackLocation->Parameters.Create.SecurityContext = &ioSecurityContext;
pIoStackLocation->Parameters.Create.Options = (CreateDisposition << 24) | CreateOptions;
pIoStackLocation->Parameters.Create.FileAttributes = (USHORT)FileAttributes;
pIoStackLocation->Parameters.Create.ShareAccess = (USHORT)ShareAccess;
pIoStackLocation->Parameters.Create.EaLength = EaLength;
```

用`IoSetCompletionRoutine`为IRP设置一个完成回调函数用于IRP清理工作，再用`IoCallDriver`将IRP发送到系统中处理并打开文件。

```c++
// 设置完成实例, 以便通知IRP处理完成, 释放资源
IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);
// 发送IRP
status = IoCallDriver(RootDeviceObject, pIrp);
// 等待IRP的处理
if (STATUS_PENDING == status)
    KeWaitForSingleObject(&kEvent, Executive, KernelMode, TRUE, NULL);
// 判断IRP处理结果
status = IoStatusBlock->Status;
if (!NT_SUCCESS(status)) {
    ObDereferenceObject(pFileObject);
    DbgPrint("IRP FAILED!\n");
    return status;
};
InterlockedIncrement(&pFileObject->DeviceObject->ReferenceCount);
if (pFileObject->Vpb)
    InterlockedIncrement(&pFileObject->Vpb->ReferenceCount);
// 返回文件对象
*ppFileObject = pFileObject;
return status;
```

打开文件并获得文件对象后，没有调用`ObDereferenceObject`释放文件对象前，文件一直处于打开状态，不能被删除，从而实现文件保护。

```c++
PFILE_OBJECT ProtectFile(UNICODE_STRING ustrFileName) {
    PFILE_OBJECT pFileObject = NULL;
    IO_STATUS_BLOCK iosb = { 0 };
    NTSTATUS status = STATUS_SUCCESS;
    // 创建或者打开文件
    status = IrpCreateFile(&pFileObject, DELETE | FILE_READ_ATTRIBUTES | SYNCHRONIZE, &ustrFileName, &iosb, NULL, FILE_ATTRIBUTE_NORMAL, FILE_SHARE_READ | FILE_SHARE_WRITE, FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0);
    if (!NT_SUCCESS(status))
        return pFileObject;
    return pFileObject;
};
```

关闭文件保护：

```c++
BOOLEAN UnprotectFile(PFILE_OBJECT pFileObject) {
    if (pFileObject)
        ObDereferenceObject(pFileObject);
    return TRUE;
};
```

### 源代码

Driver.h：

```c++
#ifndef _DRIVER_H_
#define _DRIVER_H_

#include <ntddk.h>

#define DEV_NAME L"\\Device\\IRP_FILE_DEV_NAME"
#define SYM_NAME L"\\DosDevices\\IRP_FILE_SYM_NAME"
#define IOCTL_TEST CTL_CODE(FILE_DEVICE_UNKNOWN, 0x800, METHOD_BUFFERED, FILE_ANY_ACCESS)

VOID DriverUnload(PDRIVER_OBJECT pDriverObject);
NTSTATUS DriverDefaultHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp);
NTSTATUS DriverControlHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp);
NTSTATUS CreateDevice(PDRIVER_OBJECT pDriverObject);

#endif
```

FileProtect.h：

```c++
#ifndef _FILE_PROTECT_H_
#define _FILE_PROTECT_H_

#include "IrpFile.h"

PFILE_OBJECT ProtectFile(UNICODE_STRING ustrFileName);
BOOLEAN UnprotectFile(PFILE_OBJECT pFileObject);

#endif
```

IrpFile.h：

```c++
#ifndef _IRP_FILE_H_
#define _IRP_FILE_H_

#include <ntifs.h>

typedef struct _AUX_ACCESS_DATA {
    PPRIVILEGE_SET PrivilegesUsed;
    GENERIC_MAPPING GenericMapping;
    ACCESS_MASK AccessesToAudit;
    ACCESS_MASK MaximumAuditMask;
    ULONG Unknown[256];
} AUX_ACCESS_DATA, *PAUX_ACCESS_DATA;

NTSTATUS SeCreateAccessState(
    PACCESS_STATE AccessState,
    PVOID AuxData,
    ACCESS_MASK DesiredAccess,
    PGENERIC_MAPPING GenericMapping
    );

NTSTATUS ObCreateObject(
    __in KPROCESSOR_MODE ProbeMode,            // 决定是否要验证参数
    __in POBJECT_TYPE ObjectType,              // 对象类型指针
    __in POBJECT_ATTRIBUTES ObjectAttributes,  // 对象的属性, 最终会转化成ObAllocateObject需要的OBJECT_CREATE_INFORMATION结构
    __in KPROCESSOR_MODE OwnershipMode,        // 内核对象?用户对象? 同上
    __inout_opt PVOID ParseContext,            // 这参数没用
    __in ULONG ObjectBodySize,                 // 对象体大小
    __in ULONG PagedPoolCharge,                // ...
    __in ULONG NonPagedPoolCharge,             // ...
    __out PVOID *Object                        // 接收对象体的指针
    );

// 完成实例, 设置事件信号量, 并释放IRP
NTSTATUS MyCompleteRoutine(
    IN PDEVICE_OBJECT DeviceObject,
    IN PIRP pIrp,
    IN PVOID Context);

// 创建或者打开文件
// ZwCreateFile
NTSTATUS IrpCreateFile(
    OUT PFILE_OBJECT *ppFileObject,
    IN ACCESS_MASK DesiredAccess,
    IN PUNICODE_STRING pustrFilePath,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PLARGE_INTEGER AllocationSize OPTIONAL,
    IN ULONG FileAttributes,
    IN ULONG ShareAccess,
    IN ULONG CreateDisposition,
    IN ULONG CreateOptions,
    IN PVOID EaBuffer OPTIONAL,
    IN ULONG EaLength);

// 文件遍历
// ZwQueryDirectoryFile
NTSTATUS IrpQueryDirectoryFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass,
    IN PUNICODE_STRING FileName OPTIONAL);

// 获取文件的信息
// ZwQueryInformationFile
NTSTATUS IrpQueryInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    );

// 设置文件信息
// ZwSetInformationFile
NTSTATUS IrpSetInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    );

// 读文件
// ZwReadFile
NTSTATUS IrpReadFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    );

// 写文件
// ZwWriteFile
NTSTATUS IrpWriteFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    );

#endif
```

Driver.c：

```c++
#include "FileProtect.h"
#include "Driver.h"

PFILE_OBJECT g_pFileObject = NULL;

NTSTATUS DriverEntry(PDRIVER_OBJECT pDriverObject, PUNICODE_STRING pRegPath)
{
    DbgPrint("Enter DriverEntry\n");
    NTSTATUS status = STATUS_SUCCESS;

    pDriverObject->DriverUnload = DriverUnload;
    pDriverObject->MajorFunction[IRP_MJ_CREATE] = DriverDefaultHandle;
    pDriverObject->MajorFunction[IRP_MJ_CLOSE] = DriverDefaultHandle;
    pDriverObject->MajorFunction[IRP_MJ_DEVICE_CONTROL] = DriverControlHandle;

    status = CreateDevice(pDriverObject);

    // 保护文件
    UNICODE_STRING ustrFileName;
    RtlInitUnicodeString(&ustrFileName, L"C:\\520.exe");
    g_pFileObject = ProtectFile(ustrFileName);

    DbgPrint("Leave DriverEntry\n");
    return status;
}

VOID DriverUnload(PDRIVER_OBJECT pDriverObject)
{
    DbgPrint("Enter DriverUnload\n");

    // 关闭保护文件
    if (g_pFileObject)
    {
        UnprotectFile(g_pFileObject);
    }

    if (pDriverObject->DeviceObject)
    {
        IoDeleteDevice(pDriverObject->DeviceObject);
    }
    UNICODE_STRING ustrSymName;
    RtlInitUnicodeString(&ustrSymName, SYM_NAME);
    IoDeleteSymbolicLink(&ustrSymName);

    DbgPrint("Leave DriverUnload\n");
}

NTSTATUS DriverDefaultHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp)
{
    DbgPrint("Enter DriverDefaultHandle\n");
    NTSTATUS status = STATUS_SUCCESS;

    pIrp->IoStatus.Status = status;
    pIrp->IoStatus.Information = 0;
    IoCompleteRequest(pIrp, IO_NO_INCREMENT);

    DbgPrint("Leave DriverDefaultHandle\n");
    return status;
}

NTSTATUS DriverControlHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp)
{
    DbgPrint("Enter DriverControlHandle\n");
    NTSTATUS status = STATUS_SUCCESS;
    PIO_STACK_LOCATION pIoStackLocation = IoGetCurrentIrpStackLocation(pIrp);
    ULONG ulInputLen = pIoStackLocation->Parameters.DeviceIoControl.InputBufferLength;
    ULONG ulOutputLen = pIoStackLocation->Parameters.DeviceIoControl.OutputBufferLength;
    ULONG ulControlCode = pIoStackLocation->Parameters.DeviceIoControl.IoControlCode;
    PVOID pBuffer = pIrp->AssociatedIrp.SystemBuffer;
    ULONG ulInfo = 0;

    switch (ulControlCode)
    {
    case IOCTL_TEST:
    {
        break;
    }
    default:
        break;
    }

    pIrp->IoStatus.Status = status;
    pIrp->IoStatus.Information = ulInfo;
    IoCompleteRequest(pIrp, IO_NO_INCREMENT);

    DbgPrint("Leave DriverControlHandle\n");
    return status;
}

NTSTATUS CreateDevice(PDRIVER_OBJECT pDriverObject)
{
    DbgPrint("Enter CreateDevice\n");
    NTSTATUS status = STATUS_SUCCESS;
    PDEVICE_OBJECT pDevObj = NULL;
    UNICODE_STRING ustrDevName, ustrSymName;
    RtlInitUnicodeString(&ustrDevName, DEV_NAME);
    RtlInitUnicodeString(&ustrSymName, SYM_NAME);

    status = IoCreateDevice(pDriverObject, 0, &ustrDevName, FILE_DEVICE_UNKNOWN, 0, FALSE, &pDevObj);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IoCreateDevice Error[0x%X]\n", status);
        return status;
    }

    status = IoCreateSymbolicLink(&ustrSymName, &ustrDevName);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IoCreateSymbolicLink Error[0x%X]\n", status);
        return status;
    }

    DbgPrint("Leave CreateDevice\n");
    return status;
}
```

FileProtect.c：

```c++
#include "FileProtect.h"

PFILE_OBJECT ProtectFile(UNICODE_STRING ustrFileName)
{
    PFILE_OBJECT pFileObject = NULL;
    IO_STATUS_BLOCK iosb = { 0 };
    NTSTATUS status = STATUS_SUCCESS;

    // 创建或者打开文件
    status = IrpCreateFile(&pFileObject, DELETE | FILE_READ_ATTRIBUTES | SYNCHRONIZE,
        &ustrFileName, &iosb, NULL, FILE_ATTRIBUTE_NORMAL,
        FILE_SHARE_READ | FILE_SHARE_WRITE, FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0);
    if (!NT_SUCCESS(status))
    {
        return pFileObject;
    }

    return pFileObject;
}

BOOLEAN UnprotectFile(PFILE_OBJECT pFileObject)
{
    if (pFileObject)
    {
        ObDereferenceObject(pFileObject);
    }
    return TRUE;
}
```

IrpFile.c：

```c++
#include "IrpFile.h"

// 完成实例, 设置事件信号量, 并释放IRP
NTSTATUS MyCompleteRoutine(
    IN PDEVICE_OBJECT DeviceObject,
    IN PIRP pIrp,
    IN PVOID Context)
{
    *pIrp->UserIosb = pIrp->IoStatus;

    // 设置事件信号
    if (pIrp->UserEvent)
    {
        KeSetEvent(pIrp->UserEvent, IO_NO_INCREMENT, FALSE);
    }

    // 释放MDL
    if (pIrp->MdlAddress)
    {
        IoFreeMdl(pIrp->MdlAddress);
        pIrp->MdlAddress = NULL;
    }

    // 释放IRP
    IoFreeIrp(pIrp);
    pIrp = NULL;

    return STATUS_MORE_PROCESSING_REQUIRED;
}

// 创建或者打开文件
// ZwCreateFile
NTSTATUS IrpCreateFile(
    OUT PFILE_OBJECT *ppFileObject,
    IN ACCESS_MASK DesiredAccess,
    IN PUNICODE_STRING pustrFilePath,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PLARGE_INTEGER AllocationSize OPTIONAL,
    IN ULONG FileAttributes,
    IN ULONG ShareAccess,
    IN ULONG CreateDisposition,
    IN ULONG CreateOptions,
    IN PVOID EaBuffer OPTIONAL,
    IN ULONG EaLength)
{
    NTSTATUS status = STATUS_SUCCESS;
    ULONG ulFileNameMaxSize = 512;
    WCHAR wszName[100] = { 0 };
    UNICODE_STRING ustrRootPath;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    HANDLE hRootFile = NULL;
    PFILE_OBJECT pRootFileObject = NULL, pFileObject = NULL;
    PDEVICE_OBJECT RootDeviceObject = NULL, RootRealDevice = NULL;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    ACCESS_STATE accessData = { 0 };
    AUX_ACCESS_DATA auxAccessData = { 0 };
    IO_SECURITY_CONTEXT ioSecurityContext = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;

    // 打开磁盘根目录并获取句柄
    wcscpy(wszName, L"\\??\\A:\\");
    wszName[4] = pustrFilePath->Buffer[0];
    RtlInitUnicodeString(&ustrRootPath, wszName);
    DbgPrint("RootPath:%wZ\n", &ustrRootPath);
    InitializeObjectAttributes(&objectAttributes, &ustrRootPath, OBJ_KERNEL_HANDLE, NULL, NULL);
    status = IoCreateFile(&hRootFile, GENERIC_READ | SYNCHRONIZE,
        &objectAttributes, IoStatusBlock, NULL, FILE_ATTRIBUTE_NORMAL,
        FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
        FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0, CreateFileTypeNone,
        NULL, IO_NO_PARAMETER_CHECKING);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IoCreateFile Error[0x%X]", status);
        return status;
    }

    // 获取磁盘根目录文件对象
    status = ObReferenceObjectByHandle(hRootFile, FILE_READ_ACCESS, *IoFileObjectType, KernelMode, &pRootFileObject, NULL);
    if (!NT_SUCCESS(status))
    {
        ZwClose(hRootFile);
        DbgPrint("ObReferenceObjectByHandle Error[0x%X]\n", status);
        return status;
    }

    // 获取磁盘根目录设备对象
    RootDeviceObject = pRootFileObject->Vpb->DeviceObject;
    RootRealDevice = pRootFileObject->Vpb->RealDevice;

    // 关闭磁盘根目录句柄和对象
    ObDereferenceObject(pRootFileObject);
    ZwClose(hRootFile);

    // 创建IRP
    pIrp = IoAllocateIrp(RootDeviceObject->StackSize, FALSE);
    if (NULL == pIrp)
    {
        ObDereferenceObject(pFileObject);
        DbgPrint("IoAllocateIrp Error!\n");
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 创建空文件对象
    InitializeObjectAttributes(&objectAttributes, NULL, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ObCreateObject(KernelMode, *IoFileObjectType, &objectAttributes, KernelMode, NULL, sizeof(FILE_OBJECT), 0, 0, &pFileObject);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("ObCreateObject Error[0x%X]\n", status);
        return status;
    }

    // 设置创建的文件对象 FILE_OBJECT
    RtlZeroMemory(pFileObject, sizeof(FILE_OBJECT));
    pFileObject->Type = IO_TYPE_FILE;
    pFileObject->Size = sizeof(FILE_OBJECT);
    pFileObject->DeviceObject = RootRealDevice;
    pFileObject->Flags = FO_SYNCHRONOUS_IO;

    // FILE_OBJECT中的FileName最好动态创建, 否则ObDereferenceObject文件句柄的时候会蓝屏
    pFileObject->FileName.Buffer = (PWCHAR)ExAllocatePool(NonPagedPool, ulFileNameMaxSize);
    pFileObject->FileName.MaximumLength = (USHORT)ulFileNameMaxSize;
    pFileObject->FileName.Length = pustrFilePath->Length - 4;
    RtlZeroMemory(pFileObject->FileName.Buffer, ulFileNameMaxSize);
    RtlCopyMemory(pFileObject->FileName.Buffer, &pustrFilePath->Buffer[2], pFileObject->FileName.Length);
    DbgPrint("pFileObject->FileName:%wZ\n", &pFileObject->FileName);
    KeInitializeEvent(&pFileObject->Lock, SynchronizationEvent, FALSE);
    KeInitializeEvent(&pFileObject->Event, NotificationEvent, FALSE);

    // 创建权限状态
    RtlZeroMemory(&auxAccessData, sizeof(auxAccessData));
    status = SeCreateAccessState(&accessData, &auxAccessData, DesiredAccess, IoGetFileObjectGenericMapping());
    if (!NT_SUCCESS(status))
    {
        IoFreeIrp(pIrp);
        ObDereferenceObject(pFileObject);
        DbgPrint("SeCreateAccessState Error[0x%X]\n", status);
        return status;
    }

    // 设置安全内容 IO_SECURITY_CONTEXT
    ioSecurityContext.SecurityQos = NULL;
    ioSecurityContext.AccessState = &accessData;
    ioSecurityContext.DesiredAccess = DesiredAccess;
    ioSecurityContext.FullCreateOptions = 0;

    // 设置IRP
    RtlZeroMemory(IoStatusBlock, sizeof(IO_STATUS_BLOCK));
    pIrp->MdlAddress = NULL;
    pIrp->AssociatedIrp.SystemBuffer = EaBuffer;
    pIrp->Flags = IRP_CREATE_OPERATION | IRP_SYNCHRONOUS_API;
    pIrp->RequestorMode = KernelMode;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->UserEvent = &kEvent;
    pIrp->PendingReturned = FALSE;
    pIrp->Cancel = FALSE;
    pIrp->CancelRoutine = NULL;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.AuxiliaryBuffer = NULL;
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_CREATE;
    pIoStackLocation->DeviceObject = RootDeviceObject;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.Create.SecurityContext = &ioSecurityContext;
    pIoStackLocation->Parameters.Create.Options = (CreateDisposition << 24) | CreateOptions;
    pIoStackLocation->Parameters.Create.FileAttributes = (USHORT)FileAttributes;
    pIoStackLocation->Parameters.Create.ShareAccess = (USHORT)ShareAccess;
    pIoStackLocation->Parameters.Create.EaLength = EaLength;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(RootDeviceObject, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, TRUE, NULL);
    }

    // 判断IRP处理结果
    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        ObDereferenceObject(pFileObject);
        DbgPrint("IRP FAILED!\n");
        return status;
    }

    InterlockedIncrement(&pFileObject->DeviceObject->ReferenceCount);
    if (pFileObject->Vpb)
    {
        InterlockedIncrement(&pFileObject->Vpb->ReferenceCount);
    }

    // 返回文件对象
    *ppFileObject = pFileObject;

    return status;
}

// 文件遍历
// ZwQueryDirectoryFile
NTSTATUS IrpQueryDirectoryFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass,
    IN PUNICODE_STRING FileName OPTIONAL)
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    RtlZeroMemory(FileInformation, Length);
    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->UserBuffer = FileInformation;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;
    pIrp->Overlay.AsynchronousParameters.UserApcRoutine = NULL;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_DIRECTORY_CONTROL;
    pIoStackLocation->MinorFunction = IRP_MN_QUERY_DIRECTORY;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Flags = SL_RESTART_SCAN;
    pIoStackLocation->Parameters.QueryDirectory.Length = Length;
    pIoStackLocation->Parameters.QueryDirectory.FileName = FileName;
    pIoStackLocation->Parameters.QueryDirectory.FileInformationClass = FileInformationClass;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 获取文件的信息
// ZwQueryInformationFile
NTSTATUS IrpQueryInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    RtlZeroMemory(FileInformation, Length);
    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->AssociatedIrp.SystemBuffer = FileInformation;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_QUERY_INFORMATION;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.QueryFile.Length = Length;
    pIoStackLocation->Parameters.QueryFile.FileInformationClass = FileInformationClass;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 设置文件信息
// ZwSetInformationFile
NTSTATUS IrpSetInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->AssociatedIrp.SystemBuffer = FileInformation;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_SET_INFORMATION;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.SetFile.Length = Length;
    pIoStackLocation->Parameters.SetFile.FileInformationClass = FileInformationClass;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 读文件
// ZwReadFile
NTSTATUS IrpReadFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 调整参数
    if (NULL == ByteOffset)
    {
        if (0 == (FO_SYNCHRONOUS_IO & pFileObject->Flags))
        {
            return STATUS_INVALID_PARAMETER;
        }
        ByteOffset = &pFileObject->CurrentByteOffset;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    RtlZeroMemory(Buffer, Length);
    pIrp->MdlAddress = MmCreateMdl(NULL, Buffer, Length);
    if (NULL == pIrp->MdlAddress)
    {
        IoFreeIrp(pIrp);
        return STATUS_INSUFFICIENT_RESOURCES;
    }
    MmBuildMdlForNonPagedPool(pIrp->MdlAddress);

    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->Flags = IRP_READ_OPERATION;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_READ;
    pIoStackLocation->MinorFunction = IRP_MN_NORMAL;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.Read.Length = Length;
    pIoStackLocation->Parameters.Read.ByteOffset = *ByteOffset;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 写文件
// ZwWriteFile
NTSTATUS IrpWriteFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 调整参数
    if (NULL == ByteOffset)
    {
        if (0 == (FO_SYNCHRONOUS_IO & pFileObject->Flags))
        {
            return STATUS_INVALID_PARAMETER;
        }
        ByteOffset = &pFileObject->CurrentByteOffset;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    pIrp->MdlAddress = MmCreateMdl(NULL, Buffer, Length);
    if (NULL == pIrp->MdlAddress)
    {
        IoFreeIrp(pIrp);
        return STATUS_INSUFFICIENT_RESOURCES;
    }
    MmBuildMdlForNonPagedPool(pIrp->MdlAddress);

    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->Flags = IRP_WRITE_OPERATION;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_WRITE;
    pIoStackLocation->MinorFunction = IRP_MN_NORMAL;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.Write.Length = Length;
    pIoStackLocation->Parameters.Write.ByteOffset = *ByteOffset;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}
```

## 文件强删

### 基本原理

在删除运行的文件或加载的DLL文件时，系统调用`MmFlushImageSection`检测文件是否处于运行状态，若是则拒绝删除操作。这主要是检查文件对象中PSECTION_OBJECT_POINTERS结构数据来判断该文件是否处于运行状态、是否可以删除。

先发送IRP打开删除文件并获取文件对象。发送IRP设置文件属性类型为FileBasicInformation，文件属性为FILE_ATTRIBUTE_NORMAL，以防原来属性为只读。保存并清空PSECTION_OBJECT_POINTERS结构。发送IRP设置文件属性类型为FileDispositionInformation删除文件，这样即使文件运行中也能被强删。

最后还原文件对象的PSECTION_OBJECT_POINTERS结构并用`ObDereferenceObject`释放文件对象完成清理工作。

```c++
// 强制删除文件
NTSTATUS ForceDeleteFile(UNICODE_STRING ustrFileName) {
    NTSTATUS status = STATUS_SUCCESS;
    PFILE_OBJECT pFileObject = NULL;
    IO_STATUS_BLOCK iosb = { 0 };
    FILE_BASIC_INFORMATION fileBaseInfo = { 0 };
    FILE_DISPOSITION_INFORMATION fileDispositionInfo = { 0 };
    PVOID pImageSectionObject = NULL;
    PVOID pDataSectionObject = NULL;
    PVOID pSharedCacheMap = NULL;
    // 发送IRP打开文件
    status = IrpCreateFile(&pFileObject, GENERIC_READ | GENERIC_WRITE, &ustrFileName, &iosb, NULL, FILE_ATTRIBUTE_NORMAL, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0);
    if (!NT_SUCCESS(status)) {
        DbgPrint("IrpCreateFile Error[0x%X]\n", status);
        return FALSE;
    };
    // 发送IRP设置文件属性, 去掉只读属性, 修改为 FILE_ATTRIBUTE_NORMAL
    RtlZeroMemory(&fileBaseInfo, sizeof(fileBaseInfo));
    fileBaseInfo.FileAttributes = FILE_ATTRIBUTE_NORMAL;
    status = IrpSetInformationFile(pFileObject, &iosb, &fileBaseInfo, sizeof(fileBaseInfo), FileBasicInformation);
    if (!NT_SUCCESS(status)) {
        DbgPrint("IrpSetInformationFile[SetInformation] Error[0x%X]\n", status);
        return status;
    };
    // 清空PSECTION_OBJECT_POINTERS结构
    if (pFileObject->SectionObjectPointer) {
        // 保存旧值
        pImageSectionObject = pFileObject->SectionObjectPointer->ImageSectionObject;
        pDataSectionObject = pFileObject->SectionObjectPointer->DataSectionObject;
        pSharedCacheMap = pFileObject->SectionObjectPointer->SharedCacheMap;
        // 置为空
        pFileObject->SectionObjectPointer->ImageSectionObject = NULL;
        pFileObject->SectionObjectPointer->DataSectionObject = NULL;
        pFileObject->SectionObjectPointer->SharedCacheMap = NULL;
    };
    // 发送IRP设置文件属性, 设置删除文件操作
    RtlZeroMemory(&fileDispositionInfo, sizeof(fileDispositionInfo));
    fileDispositionInfo.DeleteFile = TRUE;
    status = IrpSetInformationFile(pFileObject, &iosb, &fileDispositionInfo, sizeof(fileDispositionInfo), FileDispositionInformation);
    if (!NT_SUCCESS(status)) {
        DbgPrint("IrpSetInformationFile[DeleteFile] Error[0x%X]\n", status);
        return status;
    };
    //还原旧值
    if (pFileObject->SectionObjectPointer) {
        pFileObject->SectionObjectPointer->ImageSectionObject = pImageSectionObject;
        pFileObject->SectionObjectPointer->DataSectionObject = pDataSectionObject;
        pFileObject->SectionObjectPointer->SharedCacheMap = pSharedCacheMap;
    };
    // 关闭文件对象
    ObDereferenceObject(pFileObject);
    return status;
};
```

### 源代码

Driver.h：

```c++
#ifndef _DRIVER_H_
#define _DRIVER_H_

#include <ntddk.h>

#define DEV_NAME L"\\Device\\IRP_FILE_DEV_NAME"
#define SYM_NAME L"\\DosDevices\\IRP_FILE_SYM_NAME"
#define IOCTL_TEST CTL_CODE(FILE_DEVICE_UNKNOWN, 0x800, METHOD_BUFFERED, FILE_ANY_ACCESS)

VOID DriverUnload(PDRIVER_OBJECT pDriverObject);
NTSTATUS DriverDefaultHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp);
NTSTATUS DriverControlHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp);
NTSTATUS CreateDevice(PDRIVER_OBJECT pDriverObject);

#endif
```

ForceDelete.h：

```c++
#ifndef _FORCE_DELETE_H_
#define _FORCE_DELETE_H_

#include "IrpFile.h"

// 强制删除文件
NTSTATUS ForceDeleteFile(UNICODE_STRING ustrFileName);

#endif
```

IrpFile.h：

```c++
#ifndef _IRP_FILE_H_
#define _IRP_FILE_H_

#include <ntifs.h>

typedef struct _AUX_ACCESS_DATA {
    PPRIVILEGE_SET PrivilegesUsed;
    GENERIC_MAPPING GenericMapping;
    ACCESS_MASK AccessesToAudit;
    ACCESS_MASK MaximumAuditMask;
    ULONG Unknown[256];
} AUX_ACCESS_DATA, *PAUX_ACCESS_DATA;

NTSTATUS SeCreateAccessState(
    PACCESS_STATE AccessState,
    PVOID AuxData,
    ACCESS_MASK DesiredAccess,
    PGENERIC_MAPPING GenericMapping
    );

NTSTATUS ObCreateObject(
    __in KPROCESSOR_MODE ProbeMode,            // 决定是否要验证参数
    __in POBJECT_TYPE ObjectType,              // 对象类型指针
    __in POBJECT_ATTRIBUTES ObjectAttributes,  // 对象的属性, 最终会转化成ObAllocateObject需要的OBJECT_CREATE_INFORMATION结构
    __in KPROCESSOR_MODE OwnershipMode,        // 内核对象?用户对象? 同上
    __inout_opt PVOID ParseContext,            // 这参数没用
    __in ULONG ObjectBodySize,                 // 对象体大小
    __in ULONG PagedPoolCharge,                // ...
    __in ULONG NonPagedPoolCharge,             // ...
    __out PVOID *Object                        // 接收对象体的指针
    );

// 完成实例, 设置事件信号量, 并释放IRP
NTSTATUS MyCompleteRoutine(
    IN PDEVICE_OBJECT DeviceObject,
    IN PIRP pIrp,
    IN PVOID Context);

// 创建或者打开文件
// ZwCreateFile
NTSTATUS IrpCreateFile(
    OUT PFILE_OBJECT *ppFileObject,
    IN ACCESS_MASK DesiredAccess,
    IN PUNICODE_STRING pustrFilePath,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PLARGE_INTEGER AllocationSize OPTIONAL,
    IN ULONG FileAttributes,
    IN ULONG ShareAccess,
    IN ULONG CreateDisposition,
    IN ULONG CreateOptions,
    IN PVOID EaBuffer OPTIONAL,
    IN ULONG EaLength);

// 文件遍历
// ZwQueryDirectoryFile
NTSTATUS IrpQueryDirectoryFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass,
    IN PUNICODE_STRING FileName OPTIONAL);

// 获取文件的信息
// ZwQueryInformationFile
NTSTATUS IrpQueryInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    );

// 设置文件信息
// ZwSetInformationFile
NTSTATUS IrpSetInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    );

// 读文件
// ZwReadFile
NTSTATUS IrpReadFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    );

// 写文件
// ZwWriteFile
NTSTATUS IrpWriteFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    );

#endif
```

Driver.c：

```c++
#include "ForceDelete.h"
#include "Driver.h"

NTSTATUS DriverEntry(PDRIVER_OBJECT pDriverObject, PUNICODE_STRING pRegPath)
{
    DbgPrint("Enter DriverEntry\n");
    NTSTATUS status = STATUS_SUCCESS;

    pDriverObject->DriverUnload = DriverUnload;
    pDriverObject->MajorFunction[IRP_MJ_CREATE] = DriverDefaultHandle;
    pDriverObject->MajorFunction[IRP_MJ_CLOSE] = DriverDefaultHandle;
    pDriverObject->MajorFunction[IRP_MJ_DEVICE_CONTROL] = DriverControlHandle;

    status = CreateDevice(pDriverObject);

    // 强制删除文件
    UNICODE_STRING ustrFileName;
    RtlInitUnicodeString(&ustrFileName, L"C:\\520.exe");
    status = ForceDeleteFile(ustrFileName);

    DbgPrint("Leave DriverEntry\n");
    return status;
}

VOID DriverUnload(PDRIVER_OBJECT pDriverObject)
{
    DbgPrint("Enter DriverUnload\n");

    if (pDriverObject->DeviceObject)
    {
        IoDeleteDevice(pDriverObject->DeviceObject);
    }
    UNICODE_STRING ustrSymName;
    RtlInitUnicodeString(&ustrSymName, SYM_NAME);
    IoDeleteSymbolicLink(&ustrSymName);

    DbgPrint("Leave DriverUnload\n");
}

NTSTATUS DriverDefaultHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp)
{
    DbgPrint("Enter DriverDefaultHandle\n");
    NTSTATUS status = STATUS_SUCCESS;

    pIrp->IoStatus.Status = status;
    pIrp->IoStatus.Information = 0;
    IoCompleteRequest(pIrp, IO_NO_INCREMENT);

    DbgPrint("Leave DriverDefaultHandle\n");
    return status;
}

NTSTATUS DriverControlHandle(PDEVICE_OBJECT pDevObj, PIRP pIrp)
{
    DbgPrint("Enter DriverControlHandle\n");
    NTSTATUS status = STATUS_SUCCESS;
    PIO_STACK_LOCATION pIoStackLocation = IoGetCurrentIrpStackLocation(pIrp);
    ULONG ulInputLen = pIoStackLocation->Parameters.DeviceIoControl.InputBufferLength;
    ULONG ulOutputLen = pIoStackLocation->Parameters.DeviceIoControl.OutputBufferLength;
    ULONG ulControlCode = pIoStackLocation->Parameters.DeviceIoControl.IoControlCode;
    PVOID pBuffer = pIrp->AssociatedIrp.SystemBuffer;
    ULONG ulInfo = 0;

    switch (ulControlCode)
    {
    case IOCTL_TEST:
    {
        break;
    }
    default:
        break;
    }

    pIrp->IoStatus.Status = status;
    pIrp->IoStatus.Information = ulInfo;
    IoCompleteRequest(pIrp, IO_NO_INCREMENT);

    DbgPrint("Leave DriverControlHandle\n");
    return status;
}

NTSTATUS CreateDevice(PDRIVER_OBJECT pDriverObject)
{
    DbgPrint("Enter CreateDevice\n");
    NTSTATUS status = STATUS_SUCCESS;
    PDEVICE_OBJECT pDevObj = NULL;
    UNICODE_STRING ustrDevName, ustrSymName;
    RtlInitUnicodeString(&ustrDevName, DEV_NAME);
    RtlInitUnicodeString(&ustrSymName, SYM_NAME);

    status = IoCreateDevice(pDriverObject, 0, &ustrDevName, FILE_DEVICE_UNKNOWN, 0, FALSE, &pDevObj);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IoCreateDevice Error[0x%X]\n", status);
        return status;
    }

    status = IoCreateSymbolicLink(&ustrSymName, &ustrDevName);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IoCreateSymbolicLink Error[0x%X]\n", status);
        return status;
    }

    DbgPrint("Leave CreateDevice\n");
    return status;
}
```

ForceDelete.c：

```c++
#include "ForceDelete.h"

// 强制删除文件
NTSTATUS ForceDeleteFile(UNICODE_STRING ustrFileName)
{
    NTSTATUS status = STATUS_SUCCESS;
    PFILE_OBJECT pFileObject = NULL;
    IO_STATUS_BLOCK iosb = { 0 };
    FILE_BASIC_INFORMATION fileBaseInfo = { 0 };
    FILE_DISPOSITION_INFORMATION fileDispositionInfo = { 0 };
    PVOID pImageSectionObject = NULL;
    PVOID pDataSectionObject = NULL;
    PVOID pSharedCacheMap = NULL;

    // 发送IRP打开文件
    status = IrpCreateFile(&pFileObject, GENERIC_READ | GENERIC_WRITE, &ustrFileName,
        &iosb, NULL, FILE_ATTRIBUTE_NORMAL, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
        FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IrpCreateFile Error[0x%X]\n", status);
        return FALSE;
    }

    // 发送IRP设置文件属性, 去掉只读属性, 修改为 FILE_ATTRIBUTE_NORMAL
    RtlZeroMemory(&fileBaseInfo, sizeof(fileBaseInfo));
    fileBaseInfo.FileAttributes = FILE_ATTRIBUTE_NORMAL;
    status = IrpSetInformationFile(pFileObject, &iosb, &fileBaseInfo, sizeof(fileBaseInfo), FileBasicInformation);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IrpSetInformationFile[SetInformation] Error[0x%X]\n", status);
        return status;
    }

    // 清空PSECTION_OBJECT_POINTERS结构
    if (pFileObject->SectionObjectPointer)
    {
        // 保存旧值
        pImageSectionObject = pFileObject->SectionObjectPointer->ImageSectionObject;
        pDataSectionObject = pFileObject->SectionObjectPointer->DataSectionObject;
        pSharedCacheMap = pFileObject->SectionObjectPointer->SharedCacheMap;
        // 置为空
        pFileObject->SectionObjectPointer->ImageSectionObject = NULL;
        pFileObject->SectionObjectPointer->DataSectionObject = NULL;
        pFileObject->SectionObjectPointer->SharedCacheMap = NULL;
    }

    // 发送IRP设置文件属性, 设置删除文件操作
    RtlZeroMemory(&fileDispositionInfo, sizeof(fileDispositionInfo));
    fileDispositionInfo.DeleteFile = TRUE;
    status = IrpSetInformationFile(pFileObject, &iosb, &fileDispositionInfo, sizeof(fileDispositionInfo), FileDispositionInformation);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IrpSetInformationFile[DeleteFile] Error[0x%X]\n", status);
        return status;
    }

    //还原旧值
    if (pFileObject->SectionObjectPointer)
    {
        pFileObject->SectionObjectPointer->ImageSectionObject = pImageSectionObject;
        pFileObject->SectionObjectPointer->DataSectionObject = pDataSectionObject;
        pFileObject->SectionObjectPointer->SharedCacheMap = pSharedCacheMap;
    }

    // 关闭文件对象
    ObDereferenceObject(pFileObject);

    return status;
}
```

IrpFile.c：

```c++
#include "IrpFile.h"

// 完成实例, 设置事件信号量, 并释放IRP
NTSTATUS MyCompleteRoutine(
    IN PDEVICE_OBJECT DeviceObject,
    IN PIRP pIrp,
    IN PVOID Context)
{
    *pIrp->UserIosb = pIrp->IoStatus;

    // 设置事件信号
    if (pIrp->UserEvent)
    {
        KeSetEvent(pIrp->UserEvent, IO_NO_INCREMENT, FALSE);
    }

    // 释放MDL
    if (pIrp->MdlAddress)
    {
        IoFreeMdl(pIrp->MdlAddress);
        pIrp->MdlAddress = NULL;
    }

    // 释放IRP
    IoFreeIrp(pIrp);
    pIrp = NULL;

    return STATUS_MORE_PROCESSING_REQUIRED;
}

// 创建或者打开文件
// ZwCreateFile
NTSTATUS IrpCreateFile(
    OUT PFILE_OBJECT *ppFileObject,
    IN ACCESS_MASK DesiredAccess,
    IN PUNICODE_STRING pustrFilePath,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PLARGE_INTEGER AllocationSize OPTIONAL,
    IN ULONG FileAttributes,
    IN ULONG ShareAccess,
    IN ULONG CreateDisposition,
    IN ULONG CreateOptions,
    IN PVOID EaBuffer OPTIONAL,
    IN ULONG EaLength)
{
    NTSTATUS status = STATUS_SUCCESS;
    ULONG ulFileNameMaxSize = 512;
    WCHAR wszName[100] = { 0 };
    UNICODE_STRING ustrRootPath;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    HANDLE hRootFile = NULL;
    PFILE_OBJECT pRootFileObject = NULL, pFileObject = NULL;
    PDEVICE_OBJECT RootDeviceObject = NULL, RootRealDevice = NULL;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    ACCESS_STATE accessData = { 0 };
    AUX_ACCESS_DATA auxAccessData = { 0 };
    IO_SECURITY_CONTEXT ioSecurityContext = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;

    // 打开磁盘根目录并获取句柄
    wcscpy(wszName, L"\\??\\A:\\");
    wszName[4] = pustrFilePath->Buffer[0];
    RtlInitUnicodeString(&ustrRootPath, wszName);
    DbgPrint("RootPath:%wZ\n", &ustrRootPath);
    InitializeObjectAttributes(&objectAttributes, &ustrRootPath, OBJ_KERNEL_HANDLE, NULL, NULL);
    status = IoCreateFile(&hRootFile, GENERIC_READ | SYNCHRONIZE,
        &objectAttributes, IoStatusBlock, NULL, FILE_ATTRIBUTE_NORMAL,
        FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
        FILE_OPEN, FILE_SYNCHRONOUS_IO_NONALERT, NULL, 0, CreateFileTypeNone,
        NULL, IO_NO_PARAMETER_CHECKING);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("IoCreateFile Error[0x%X]", status);
        return status;
    }

    // 获取磁盘根目录文件对象
    status = ObReferenceObjectByHandle(hRootFile, FILE_READ_ACCESS, *IoFileObjectType, KernelMode, &pRootFileObject, NULL);
    if (!NT_SUCCESS(status))
    {
        ZwClose(hRootFile);
        DbgPrint("ObReferenceObjectByHandle Error[0x%X]\n", status);
        return status;
    }

    // 获取磁盘根目录设备对象
    RootDeviceObject = pRootFileObject->Vpb->DeviceObject;
    RootRealDevice = pRootFileObject->Vpb->RealDevice;

    // 关闭磁盘根目录句柄和对象
    ObDereferenceObject(pRootFileObject);
    ZwClose(hRootFile);

    // 创建IRP
    pIrp = IoAllocateIrp(RootDeviceObject->StackSize, FALSE);
    if (NULL == pIrp)
    {
        ObDereferenceObject(pFileObject);
        DbgPrint("IoAllocateIrp Error!\n");
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 创建空文件对象
    InitializeObjectAttributes(&objectAttributes, NULL, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ObCreateObject(KernelMode, *IoFileObjectType, &objectAttributes, KernelMode, NULL, sizeof(FILE_OBJECT), 0, 0, &pFileObject);
    if (!NT_SUCCESS(status))
    {
        DbgPrint("ObCreateObject Error[0x%X]\n", status);
        return status;
    }

    // 设置创建的文件对象 FILE_OBJECT
    RtlZeroMemory(pFileObject, sizeof(FILE_OBJECT));
    pFileObject->Type = IO_TYPE_FILE;
    pFileObject->Size = sizeof(FILE_OBJECT);
    pFileObject->DeviceObject = RootRealDevice;
    pFileObject->Flags = FO_SYNCHRONOUS_IO;

    // FILE_OBJECT中的FileName最好动态创建, 否则ObDereferenceObject文件句柄的时候会蓝屏
    pFileObject->FileName.Buffer = (PWCHAR)ExAllocatePool(NonPagedPool, ulFileNameMaxSize);
    pFileObject->FileName.MaximumLength = (USHORT)ulFileNameMaxSize;
    pFileObject->FileName.Length = pustrFilePath->Length - 4;
    RtlZeroMemory(pFileObject->FileName.Buffer, ulFileNameMaxSize);
    RtlCopyMemory(pFileObject->FileName.Buffer, &pustrFilePath->Buffer[2], pFileObject->FileName.Length);
    DbgPrint("pFileObject->FileName:%wZ\n", &pFileObject->FileName);
    KeInitializeEvent(&pFileObject->Lock, SynchronizationEvent, FALSE);
    KeInitializeEvent(&pFileObject->Event, NotificationEvent, FALSE);

    // 创建权限状态
    RtlZeroMemory(&auxAccessData, sizeof(auxAccessData));
    status = SeCreateAccessState(&accessData, &auxAccessData, DesiredAccess, IoGetFileObjectGenericMapping());
    if (!NT_SUCCESS(status))
    {
        IoFreeIrp(pIrp);
        ObDereferenceObject(pFileObject);
        DbgPrint("SeCreateAccessState Error[0x%X]\n", status);
        return status;
    }

    // 设置安全内容 IO_SECURITY_CONTEXT
    ioSecurityContext.SecurityQos = NULL;
    ioSecurityContext.AccessState = &accessData;
    ioSecurityContext.DesiredAccess = DesiredAccess;
    ioSecurityContext.FullCreateOptions = 0;

    // 设置IRP
    RtlZeroMemory(IoStatusBlock, sizeof(IO_STATUS_BLOCK));
    pIrp->MdlAddress = NULL;
    pIrp->AssociatedIrp.SystemBuffer = EaBuffer;
    pIrp->Flags = IRP_CREATE_OPERATION | IRP_SYNCHRONOUS_API;
    pIrp->RequestorMode = KernelMode;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->UserEvent = &kEvent;
    pIrp->PendingReturned = FALSE;
    pIrp->Cancel = FALSE;
    pIrp->CancelRoutine = NULL;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.AuxiliaryBuffer = NULL;
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_CREATE;
    pIoStackLocation->DeviceObject = RootDeviceObject;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.Create.SecurityContext = &ioSecurityContext;
    pIoStackLocation->Parameters.Create.Options = (CreateDisposition << 24) | CreateOptions;
    pIoStackLocation->Parameters.Create.FileAttributes = (USHORT)FileAttributes;
    pIoStackLocation->Parameters.Create.ShareAccess = (USHORT)ShareAccess;
    pIoStackLocation->Parameters.Create.EaLength = EaLength;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(RootDeviceObject, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, TRUE, NULL);
    }

    // 判断IRP处理结果
    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        ObDereferenceObject(pFileObject);
        DbgPrint("IRP FAILED!\n");
        return status;
    }

    InterlockedIncrement(&pFileObject->DeviceObject->ReferenceCount);
    if (pFileObject->Vpb)
    {
        InterlockedIncrement(&pFileObject->Vpb->ReferenceCount);
    }

    // 返回文件对象
    *ppFileObject = pFileObject;

    return status;
}

// 文件遍历
// ZwQueryDirectoryFile
NTSTATUS IrpQueryDirectoryFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass,
    IN PUNICODE_STRING FileName OPTIONAL)
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    RtlZeroMemory(FileInformation, Length);
    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->UserBuffer = FileInformation;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;
    pIrp->Overlay.AsynchronousParameters.UserApcRoutine = NULL;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_DIRECTORY_CONTROL;
    pIoStackLocation->MinorFunction = IRP_MN_QUERY_DIRECTORY;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Flags = SL_RESTART_SCAN;
    pIoStackLocation->Parameters.QueryDirectory.Length = Length;
    pIoStackLocation->Parameters.QueryDirectory.FileName = FileName;
    pIoStackLocation->Parameters.QueryDirectory.FileInformationClass = FileInformationClass;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 获取文件的信息
// ZwQueryInformationFile
NTSTATUS IrpQueryInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    RtlZeroMemory(FileInformation, Length);
    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->AssociatedIrp.SystemBuffer = FileInformation;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_QUERY_INFORMATION;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.QueryFile.Length = Length;
    pIoStackLocation->Parameters.QueryFile.FileInformationClass = FileInformationClass;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 设置文件信息
// ZwSetInformationFile
NTSTATUS IrpSetInformationFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID FileInformation,
    IN ULONG Length,
    IN FILE_INFORMATION_CLASS FileInformationClass
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->AssociatedIrp.SystemBuffer = FileInformation;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_SET_INFORMATION;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.SetFile.Length = Length;
    pIoStackLocation->Parameters.SetFile.FileInformationClass = FileInformationClass;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 读文件
// ZwReadFile
NTSTATUS IrpReadFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    OUT PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 调整参数
    if (NULL == ByteOffset)
    {
        if (0 == (FO_SYNCHRONOUS_IO & pFileObject->Flags))
        {
            return STATUS_INVALID_PARAMETER;
        }
        ByteOffset = &pFileObject->CurrentByteOffset;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    RtlZeroMemory(Buffer, Length);
    pIrp->MdlAddress = MmCreateMdl(NULL, Buffer, Length);
    if (NULL == pIrp->MdlAddress)
    {
        IoFreeIrp(pIrp);
        return STATUS_INSUFFICIENT_RESOURCES;
    }
    MmBuildMdlForNonPagedPool(pIrp->MdlAddress);

    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->Flags = IRP_READ_OPERATION;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_READ;
    pIoStackLocation->MinorFunction = IRP_MN_NORMAL;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.Read.Length = Length;
    pIoStackLocation->Parameters.Read.ByteOffset = *ByteOffset;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}

// 写文件
// ZwWriteFile
NTSTATUS IrpWriteFile(
    IN PFILE_OBJECT pFileObject,
    OUT PIO_STATUS_BLOCK IoStatusBlock,
    IN PVOID Buffer,
    IN ULONG Length,
    IN PLARGE_INTEGER ByteOffset OPTIONAL
    )
{
    NTSTATUS status = STATUS_SUCCESS;
    PIRP pIrp = NULL;
    KEVENT kEvent = { 0 };
    PIO_STACK_LOCATION pIoStackLocation = NULL;
    PDEVICE_OBJECT pDevObj = NULL;

    // 判断参数是否有效
    if ((NULL == pFileObject) ||
        (NULL == pFileObject->Vpb) ||
        (NULL == pFileObject->Vpb->DeviceObject))
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 调整参数
    if (NULL == ByteOffset)
    {
        if (0 == (FO_SYNCHRONOUS_IO & pFileObject->Flags))
        {
            return STATUS_INVALID_PARAMETER;
        }
        ByteOffset = &pFileObject->CurrentByteOffset;
    }

    // 获取设备对象
    pDevObj = pFileObject->Vpb->DeviceObject;

    // 创建IRP
    pIrp = IoAllocateIrp(pDevObj->StackSize, FALSE);
    if (NULL == pIrp)
    {
        return STATUS_UNSUCCESSFUL;
    }

    // 创建事件
    KeInitializeEvent(&kEvent, SynchronizationEvent, FALSE);

    // 设置IRP
    pIrp->MdlAddress = MmCreateMdl(NULL, Buffer, Length);
    if (NULL == pIrp->MdlAddress)
    {
        IoFreeIrp(pIrp);
        return STATUS_INSUFFICIENT_RESOURCES;
    }
    MmBuildMdlForNonPagedPool(pIrp->MdlAddress);

    pIrp->UserEvent = &kEvent;
    pIrp->UserIosb = IoStatusBlock;
    pIrp->Flags = IRP_WRITE_OPERATION;
    pIrp->RequestorMode = KernelMode;
    pIrp->Tail.Overlay.Thread = PsGetCurrentThread();
    pIrp->Tail.Overlay.OriginalFileObject = pFileObject;

    // 获取下一个IRP的IO_STACK_LOCATION并设置
    pIoStackLocation = IoGetNextIrpStackLocation(pIrp);
    pIoStackLocation->MajorFunction = IRP_MJ_WRITE;
    pIoStackLocation->MinorFunction = IRP_MN_NORMAL;
    pIoStackLocation->DeviceObject = pDevObj;
    pIoStackLocation->FileObject = pFileObject;
    pIoStackLocation->Parameters.Write.Length = Length;
    pIoStackLocation->Parameters.Write.ByteOffset = *ByteOffset;

    // 设置完成实例, 以便通知IRP处理完成, 释放资源
    IoSetCompletionRoutine(pIrp, MyCompleteRoutine, NULL, TRUE, TRUE, TRUE);

    // 发送IRP
    status = IoCallDriver(pDevObj, pIrp);

    // 等待IRP的处理
    if (STATUS_PENDING == status)
    {
        KeWaitForSingleObject(&kEvent, Executive, KernelMode, FALSE, NULL);
    }

    status = IoStatusBlock->Status;
    if (!NT_SUCCESS(status))
    {
        return status;
    }
    return status;
}
```
