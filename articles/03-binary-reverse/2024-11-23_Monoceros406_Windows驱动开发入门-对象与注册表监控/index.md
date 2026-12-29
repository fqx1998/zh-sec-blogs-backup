---
title: Windows驱动开发入门-对象与注册表监控
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/11/23/Windows%E9%A9%B1%E5%8A%A8%E5%BC%80%E5%8F%91%E5%85%A5%E9%97%A8-%E5%AF%B9%E8%B1%A1%E4%B8%8E%E6%B3%A8%E5%86%8C%E8%A1%A8%E7%9B%91%E6%8E%A7
published_at: '2024-11-23'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Win驱动开发
summary: Windows驱动开发入门-对象与注册表监控对象通知能够再试图打开或复制特定对象类型句柄时通知感兴趣的驱动，支持进程、线程和桌面对象。桌面是个内核对象，包含在Window Station内核对象中，后者是会话的一部分。桌面包含窗口、菜单和用户模式挂钩，用户模式挂钩通过SetWindowsHookEx使用。
  当用户登录系...
license: 版权归原作者所有
content_hash: sha256:265461a7a29009202613d832bf3e6b2005f05243f463f1c053c9c2ed02a2bb20
---

> **原文标题**：Windows驱动开发入门-对象与注册表监控
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/11/23/Windows%E9%A9%B1%E5%8A%A8%E5%BC%80%E5%8F%91%E5%85%A5%E9%97%A8-%E5%AF%B9%E8%B1%A1%E4%B8%8E%E6%B3%A8%E5%86%8C%E8%A1%A8%E7%9B%91%E6%8E%A7>
> **发布日期**：2024-11-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 对象通知

能够再试图打开或复制特定对象类型句柄时通知感兴趣的驱动，支持进程、线程和桌面对象。桌面是个内核对象，包含在Window Station内核对象中，后者是会话的一部分。桌面包含窗口、菜单和用户模式挂钩，用户模式挂钩通过`SetWindowsHookEx`使用。

当用户登录系统时，会创建两个桌面。Winlogon桌面由Winlogon.exe创建，这是在按下安全注意序列SAS组合键时看到的。默认桌面是正常桌面，可以看到正常窗口。用`SwitchDesktop`切换到另一个桌面。

注册API是`ObRegisterCallbacks`：

```c++
NTSTATUS ObRegisterCallbacks(
    _In_ POB_CALLBACK_REGISTRATION CallbackRegistration,
    _Outptr_ PVOID* RegistrationHandle //成功注册后返回值
);
```

注册前先初始化一个OB_CALLBACK_REGISTRATION结构，提供驱动要针对什么进行注册。注销用`ObUnRegisterCallbacks`。

```c++
typedef struct _OB_CALLBACK_REGISTRATION {
    _In_ USHORT                     Version; //必须OB_FLT_REGISTRATION_VERSION
    _In_ USHORT                     OperationRegistrationCount; //被注册的操作OperationRegistration数量
    _In_ UNICODE_STRING             Altitude; //高度值 即优先级 越大则该驱动的回调在调用链中越早被调用
    _In_ PVOID                      RegistrationContext; //传给回调例程
    _In_ OB_OPERATION_REGISTRATION  *OperationRegistration;
} OB_CALLBACK_REGISTRATION, *POB_CALLBACK_REGISTRATION;
typedef struct _OB_OPERATION_REGISTRATION {
    _In_ POBJECT_TYPE                *ObjectType; //指向该实例注册的对象类型 PsProcessType/PsThreadType/ExDesktopObjectType
    _In_ OB_OPERATION                Operations; //创建打开OB_OPERATION_HANDLE_CREATE/复制OB_OPERATION_HANDLE_DUPLICATE
    _In_ POB_PRE_OPERATION_CALLBACK  PreOperation; //操作前回调
    _In_ POB_POST_OPERATION_CALLBACK PostOperation; //操作后回调
} OB_OPERATION_REGISTRATION, *POB_OPERATION_REGISTRATION;
```

Altitude值为字符串，实际可设为无限精度的十进制数字，不同驱动之间该值不能冲突，所以设为小数点后跟着一个随机数，如“12345.1762389”。高度冲突则注册失败并返回STATUS_FLT_INSTANCE_ALTITUDE_COLLISION，此时可重新调整高度值并重试。

OB_OPERATION_HANDLE_CREATE指用户模式`CreateProcess`、`OpenProcess`、`CreateThread`、`OpenThread`、`CreateDesktop`和`OpenDesktop`等，OB_OPERATION_HANDLE_DUPLICATE指`DuplicateHandle`等。

操作前回调是在创建/打开/复制操作完成前被调用，给驱动一个对操作结果进行修改的机会。操作前回调接受一个OB_PRE_OPERATION_INFORMATION结构。

```c++
typedef struct _OB_PRE_OPERATION_INFORMATION {
    _In_ OB_OPERATION           Operation; //指明操作OB_OPERATION_HANDLE_CREATE/OB_OPERATION_HANDLE_DUPLICATE
    union {
        _In_ ULONG Flags;
        struct {
            _In_ ULONG KernelHandle:1; //指明是个内核句柄 只能由内核代码创建使用 可让驱动选择性忽略内核请求
            _In_ ULONG Reserved:31;
        };
    };
    _In_ PVOID                         Object; //指针指向正在创建/打开/复制的句柄实际对象 EPROCESS地址或PETHREAD地址
    _In_ POBJECT_TYPE                  ObjectType; //指向对象类型的指针 *PsProcessType/*PsThreadType/*ExDesktopObjectType
    _Out_ PVOID                        CallContext; //传递给该实例操作后回调的值
    _In_ POB_PRE_OPERATION_PARAMETERS  Parameters; //基于操作的附加信息
} OB_PRE_OPERATION_INFORMATION, *POB_PRE_OPERATION_INFORMATION;
typedef union _OB_PRE_OPERATION_PARAMETERS {
    _Inout_ OB_PRE_CREATE_HANDLE_INFORMATION        CreateHandleInformation;
    _Inout_ OB_PRE_DUPLICATE_HANDLE_INFORMATION     DuplicateHandleInformation;
} OB_PRE_OPERATION_PARAMETERS, *POB_PRE_OPERATION_PARAMETERS;
typedef struct _OB_PRE_CREATE_HANDLE_INFORMATION { //创建操作时 驱动收到该消息
    _Inout_ ACCESS_MASK         DesiredAccess;
    _In_ ACCESS_MASK            OriginalDesiredAccess; //调用者设置的访问掩码
} OB_PRE_CREATE_HANDLE_INFORMATION, *POB_PRE_CREATE_HANDLE_INFORMATION;
typedef struct _OB_PRE_DUPLICATE_HANDLE_INFORMATION { //复制操作时 驱动收到该消息
    _Inout_ ACCESS_MASK         DesiredAccess;
    _In_ ACCESS_MASK            OriginalDesiredAccess; //同上
    _In_ PVOID                  SourceProcess; //源进程
    _In_ PVOID                  TargetProcess; //目标进程
} OB_PRE_DUPLICATE_HANDLE_INFORMATION, * POB_PRE_DUPLICATE_HANDLE_INFORMATION;
```

对于上述的OriginalDesiredAccess字段，假设有以下用户模式代码，该字段即为访问掩码。该字段会被复制到DesiredAccess字段处

```c++
HANDLE OpenHandleToProcess(DWORD pid){
    HANDLE hProcess=OpenProcess(PROCESS_QUERY_INFORMATION|PROCESS_VM_READ,FALSE,pid);
    if(!hProcess){
        //...
    };
    return hProcess;
};
```

驱动能基于客户程序的安全上下文和进程的安全描述符确定客户程序是否能够被授予它所希望获得的访问。对DesiredAccess字段修改，例如移除某些客户程序请求的访问如下，但不能增加客户程序未曾请求的新访问掩码。

```c++
OB_PREOP_CALLBACK_STATUS OnPreOpenProcess(PVOID /*RegistrationContext*/,POB_PRE_OPERATION_INFORMATION Info){
    if(/*...*/)
        Info->Parameters->CreateHandleInformation.DesiredAccess&=~PROCESS_VM_READ;
    return OB_PREOP_SUCCESS;
};
```

操作后回调为操作完成后被调用，此时驱动不能进行任何修改，只能查看结果，收到以下结构：

```c++
typedef struct _OB_POST_OPERATION_INFORMATION { //几乎都同上
    _In_ OB_OPERATION  Operation;
    union {
        _In_ ULONG Flags;
        struct {
            _In_ ULONG KernelHandle:1;
            _In_ ULONG Reserved:31;
        };
    };
    _In_ PVOID                          Object;
    _In_ POBJECT_TYPE                   ObjectType;
    _In_ PVOID                          CallContext;
    _In_ NTSTATUS                       ReturnStatus; //操作最终状态 成功则客户程序得到合法返回句柄 可能伴随着减少的访问掩码
    _In_ POB_POST_OPERATION_PARAMETERS  Parameters; //成功状态时 授予客户程序的访问掩码
} OB_POST_OPERATION_INFORMATION,*POB_POST_OPERATION_INFORMATION;
```

## 进程保护

目的是保护某些进程不被强行终止，通过拒绝任何客户程序发出的针对受保护进程的PROCESS_TERMINATE请求。这里用一个长度有限的简单数组来保存处于驱动保护之下的进程ID。但本节有个BUG，若打开的被保护应用在单击窗口关闭按钮或菜单中关闭，不会起到保护作用，因为这时使用的`ExitProcess`，本例中无法拦截，但对于没有用户界面的进程是好用的。

```c++
#pragma once
#define DRIVER_PREFIX "ProcessProtect: "
#define PROCESS_TERMINATE 1
#include "FastMutex.h"
const int MaxPids = 256;
struct Globals {
    int PidsCount;			// currently protected process count
    ULONG Pids[MaxPids];	// protected PIDs
    FastMutex Lock;
    PVOID RegHandle;        // object registration cookie
    void Init() {
        Lock.Init();
    }
};
```

在DriverEntry例程中：

```c++
// GLOBALS
Globals g_Data;
// DriverEntry
extern "C" NTSTATUS DriverEntry(PDRIVER_OBJECT DriverObject, PUNICODE_STRING) {
    KdPrint((DRIVER_PREFIX "DriverEntry entered\n"));
    g_Data.Init();
    OB_OPERATION_REGISTRATION operations[] = { {
            PsProcessType,		// object type
            OB_OPERATION_HANDLE_CREATE | OB_OPERATION_HANDLE_DUPLICATE,
            OnPreOpenProcess, nullptr	// pre, post 只需注册一个操作前回调 从任意客户程序请求DesireAccess中移除PROCESS_TERMINATE
        }
    };
    OB_CALLBACK_REGISTRATION reg = {
        OB_FLT_REGISTRATION_VERSION,
        1,				// operation count
        RTL_CONSTANT_STRING(L"12345.6171"),		// altitude
        nullptr,		// context
        operations
    };
    auto status = STATUS_SUCCESS;
    UNICODE_STRING deviceName = RTL_CONSTANT_STRING(L"\\Device\\" PROCESS_PROTECT_NAME);
    UNICODE_STRING symName = RTL_CONSTANT_STRING(L"\\??\\" PROCESS_PROTECT_NAME);
    PDEVICE_OBJECT DeviceObject = nullptr;
    do {
        status = ObRegisterCallbacks(&reg, &g_Data.RegHandle); //注册
        if (!NT_SUCCESS(status)) {
            KdPrint((DRIVER_PREFIX "failed to register callbacks (status=%08X)\n", status));
            break;
        }
        status = IoCreateDevice(DriverObject, 0, &deviceName, FILE_DEVICE_UNKNOWN, 0, FALSE, &DeviceObject);
        if (!NT_SUCCESS(status)) {
            KdPrint((DRIVER_PREFIX "failed to create device object (status=%08X)\n", status));
            break;
        }
        status = IoCreateSymbolicLink(&symName, &deviceName);
        if (!NT_SUCCESS(status)) {
            KdPrint((DRIVER_PREFIX "failed to create symbolic link (status=%08X)\n", status));
            break;
        }
    } while (false);
    if (!NT_SUCCESS(status)) {
        if (DeviceObject)
            IoDeleteDevice(DeviceObject);
        if(g_Data.RegHandle)
            ObUnRegisterCallbacks(g_Data.RegHandle);
        return status;
    }
    DriverObject->DriverUnload = ProcessProtectUnload;
    DriverObject->MajorFunction[IRP_MJ_CREATE] = DriverObject->MajorFunction[IRP_MJ_CLOSE] = ProcessProtectCreateClose;
    DriverObject->MajorFunction[IRP_MJ_DEVICE_CONTROL] = ProcessProtectDeviceControl; //处理请求
    KdPrint((DRIVER_PREFIX "DriverEntry completed successfully\n"));
    return status;
}
```

驱动暴露三个I/O控制代码：

```c++
#pragma once
#define PROCESS_PROTECT_NAME L"ProcessProtect"
#define IOCTL_PROCESS_PROTECT_BY_PID    CTL_CODE(0x8000, 0x800, METHOD_BUFFERED, FILE_ANY_ACCESS) //增加PID
#define IOCTL_PROCESS_UNPROTECT_BY_PID    CTL_CODE(0x8000, 0x801, METHOD_BUFFERED, FILE_ANY_ACCESS) //删除PID
#define IOCTL_PROCESS_PROTECT_CLEAR        CTL_CODE(0x8000, 0x802, METHOD_NEITHER, FILE_ANY_ACCESS) //清除整个列表
```

请求处理函数接受一个PID数组：

```c++
NTSTATUS ProcessProtectDeviceControl(PDEVICE_OBJECT, PIRP Irp) {
    auto stack = IoGetCurrentIrpStackLocation(Irp);
    auto status = STATUS_SUCCESS;
    auto len = 0;
    switch (stack->Parameters.DeviceIoControl.IoControlCode) {
        case IOCTL_PROCESS_PROTECT_BY_PID: {
            auto size = stack->Parameters.DeviceIoControl.InputBufferLength;
            if (size % sizeof(ULONG) != 0) {
                status = STATUS_INVALID_BUFFER_SIZE;
                break;
            }
            auto data = (ULONG*)Irp->AssociatedIrp.SystemBuffer;
            AutoLock locker(g_Data.Lock); //需要设置C++17
            for (int i = 0; i < size / sizeof(ULONG); i++) {
                auto pid = data[i];
                if (pid == 0) {
                    status = STATUS_INVALID_PARAMETER;
                    break;
                }
                if (FindProcess(pid))
                    continue;
                if (g_Data.PidsCount == MaxPids) {
                    status = STATUS_TOO_MANY_CONTEXT_IDS;
                    break;
                }
                if (!AddProcess(pid)) {
                    status = STATUS_UNSUCCESSFUL;
                    break;
                }
                len += sizeof(ULONG);
            }
            break;
        }
        case IOCTL_PROCESS_UNPROTECT_BY_PID: {
            auto size = stack->Parameters.DeviceIoControl.InputBufferLength;
            if (size % sizeof(ULONG) != 0) {
                status = STATUS_INVALID_BUFFER_SIZE;
                break;
            }
            auto data = (ULONG*)Irp->AssociatedIrp.SystemBuffer;
            AutoLock locker(g_Data.Lock);
            for (int i = 0; i < size / sizeof(ULONG); i++) {
                auto pid = data[i];
                if (pid == 0) {
                    status = STATUS_INVALID_PARAMETER;
                    break;
                }
                if (!RemoveProcess(pid))
                    continue;
                len += sizeof(ULONG);
                if (g_Data.PidsCount == 0)
                    break;
            }
            break;
        }
        case IOCTL_PROCESS_PROTECT_CLEAR: {
            AutoLock locker(g_Data.Lock);
            ::memset(&g_Data.Pids, 0, sizeof(g_Data.Pids));
            g_Data.PidsCount = 0;
            break;
        }
        default:
            status = STATUS_INVALID_DEVICE_REQUEST;
            break;
    }
    Irp->IoStatus.Status = status;
    Irp->IoStatus.Information = len;
    IoCompleteRequest(Irp, IO_NO_INCREMENT);
    return status;
}
bool FindProcess(ULONG pid) { //是否已存在
    for (int i = 0; i < MaxPids; i++)
        if (g_Data.Pids[i] == pid)
            return true;
    return false;
}
bool AddProcess(ULONG pid) { //增加PID
    for(int i = 0; i < MaxPids; i++)
        if (g_Data.Pids[i] == 0) {
            // empty slot
            g_Data.Pids[i] = pid;
            g_Data.PidsCount++;
            return true;
        }
    return false;
}
bool RemoveProcess(ULONG pid) { //删除PID
    for (int i = 0; i < MaxPids; i++)
        if (g_Data.Pids[i] == pid) {
            g_Data.Pids[i] = 0;
            g_Data.PidsCount--;
            return true;
        }
    return false;
}
```

操作前回调，对当前受保护的PID移除PROCESS_TERMINATE访问掩码：

```c++
OB_PREOP_CALLBACK_STATUS OnPreOpenProcess(PVOID /* RegistrationContext */, POB_PRE_OPERATION_INFORMATION Info) {
    if(Info->KernelHandle) //内核句柄则正常运行
        return OB_PREOP_SUCCESS;
    auto process = (PEPROCESS)Info->Object;
    auto pid = HandleToULong(PsGetProcessId(process));
    AutoLock locker(g_Data.Lock);
    if (FindProcess(pid))
        // found in list, remove terminate access
        Info->Parameters->CreateHandleInformation.DesiredAccess &= ~PROCESS_TERMINATE;
    return OB_PREOP_SUCCESS;
}
```

客户应用写法：

```c++
int wmain(int argc, const wchar_t* argv[]) {
    if(argc < 2)
        return PrintUsage();
    enum class Options {
        Unknown, Add, Remove, Clear
    };
    Options option;
    if (::_wcsicmp(argv[1], L"add") == 0)
        option = Options::Add;
    else if (::_wcsicmp(argv[1], L"remove") == 0)
        option = Options::Remove;
    else if (::_wcsicmp(argv[1], L"clear") == 0)
        option = Options::Clear;
    else {
        printf("Unknown option.\n");
        return PrintUsage();
    }
    HANDLE hFile = ::CreateFile(L"\\\\.\\" PROCESS_PROTECT_NAME, GENERIC_WRITE | GENERIC_READ, 0, nullptr, OPEN_EXISTING, 0, nullptr);
    if (hFile == INVALID_HANDLE_VALUE)
        return Error("Failed to open device");
    std::vector<DWORD> pids;
    BOOL success = FALSE;
    DWORD bytes;
    switch (option) {
        case Options::Add:{
            pids = ParsePids(argv + 2, argc - 2);
            success = ::DeviceIoControl(hFile, IOCTL_PROCESS_PROTECT_BY_PID, pids.data(), static_cast<DWORD>(pids.size()) * sizeof(DWORD), nullptr, 0, &bytes, nullptr);
            break;
        }
        case Options::Remove:{
            pids = ParsePids(argv + 2, argc - 2);
            success = ::DeviceIoControl(hFile, IOCTL_PROCESS_UNPROTECT_BY_PID, pids.data(), static_cast<DWORD>(pids.size()) * sizeof(DWORD), nullptr, 0, &bytes, nullptr);
            break;
        }
        case Options::Clear:{
            success = ::DeviceIoControl(hFile, IOCTL_PROCESS_PROTECT_CLEAR, nullptr, 0, nullptr, 0, &bytes, nullptr);
            break;
        }
    }
    if (!success)
        return Error("Failed in DeviceIoControl");
    printf("Operation succeeded.\n");
    ::CloseHandle(hFile);
    return 0;
}
std::vector<DWORD> ParsePids(const wchar_t* buffer[], int count) {
    std::vector<DWORD> pids;
    for (int i = 0; i < count; i++)
        pids.push_back(::_wtoi(buffer[i]));
    return pids;
}
```

## 注册表通知

这里用配置管理器注册回调，以在访问注册表键值时得到通知：

```c++
NTSTATUS CmRegisterCallbackEx(
    _In_ PEX_CALLBACK_FUNCTIN Function, //回调自身
    _In_ PCUNICODE_STRING Altitude, //驱动回调高度 同上一节
    _In_ PVOID Driver, //DriverEntry的驱动对象
    _In_opt_ PVOID Context, //传给回调的值
    _Out_ PLARGE_INTEGER Cookie, //注册成功结果
    _Reserved_ PVOID Reserved
);
NTSTATUS RegistryCallback(
    _In_ PVOID CallbackContext, //Context传来的
    _In_opt_ PVOID Argument1, //导致此回调被调用的操作 表明是操作前还是操作后回调 REG_NOTIFY_CLASS枚举类
    _In_opt_ PVOID Argument2 //指向通知相关结构
);
```

各种注册API在注册注销方面并不一致。`CmRegisterCallbackEx`返回一个LARGE_INTEGER代表注册，`ObRegisterCallbacks`返回一个PVOID。进程线程注册函数不返回任何内容，内部用回调本身地址标识注册。完成进程和线程注销的API也不对称。

驱动通常用以下形式对通知类型进行分类：

```c++
NTSTATUS OnRegistryNotify(PVOID,PVOID Argument1,PVOID Argument2){
    switch((REG_NOTIFY_CLASS)(ULONG_PTR)Argument1){
        //...
    };
};
```

下面是一些REG_NOTIFY_CLASS枚举类型值，以及Argument2参数传递的对应结构如下。可发现所有操作后回调对应的相关结构都为REG_POST_CREATE_KEY_INFORMATION。

| 通知 | 相关结构 |
| --- | --- |
| RegNtPreDeleteKey | REG_DELETE_KEY_INFORMATION |
| RegNtPostDeleteKey | REG_POST_OPERATION_INFORMATION |
| RegNtPreSetValueKey | REG_SET_VALUE_KEY_INFORMATION |
| RegNtPostSetValueKey | REG_POST_OPERATION_INFORMATION |
| RegNtPreCreateKey | REG_PRE_CREATE_KEY_INFORMATION |
| RegNtPostCreateKey | REG_POST_CREATE_KEY_INFORMATION |

操作前通知在配置管理器进行相应操作前被调用，驱动有以下选项：

- 回调返回STATUS_SUCCESS，指示配置管理器继续正常执行操作。
- 回调返回失败状态，这时配置管理器以此状态返回到调用者，操作后回调将不被调用。
- 处理请求并返回STATUS_CALLBACK_BYPASS，配置管理器返回成功给调用者并不调用操作后回调。驱动须在回调提供的相关结构中设置正确的值。

若操作完成后，驱动没阻止操作后回调，该类回调将在配置管理器完成操作后被调用。操作后回调提供的结构为：

```c++
typedef struct _REG_POST_OPERATION_INFORMATION {
    PVOID               Object;         // IN
    NTSTATUS            Status;         // IN
    PVOID               PreInformation; // new to Windows Vista; identical with the pre information that was sent in the pre notification 指向前调用结构
    NTSTATUS            ReturnStatus;   // new to Windows Vista; callback can now change the outcome of the operation during post by returning the new status here
    PVOID               CallContext;    // new to Windows Vista
    PVOID               ObjectContext;  // new to Windows Vista
    PVOID               Reserved;       // new to Windows Vista
} REG_POST_OPERATION_INFORMATION,*PREG_POST_OPERATION_INFORMATION;
```

操作后回调有以下选项：

- 检查操作结果并做一些事。
- 修改返回状态，指设置操作后回调结构ReturnStatue字段并返回STATUS_CALLBACK_BYPASS。配置管理器将该新状态返回给调用者。
- 修改Argument2相关结构中输出参数并返回STATUS_SUCCESS。配置管理器向调用者返回新数据。

## 注册表通知

本节扩展上次的进程和线程通知程序，其中新定义一个数据结构，包括要报告的信息：

```c++
struct RegistrySetValueInfo : ItemHeader {
    ULONG ProcessId;
    ULONG ThreadId;
    WCHAR KeyName[256];        // full key name
    WCHAR ValueName[64];    // value name
    ULONG DataType;            // REG_xxx 如REG_SZ REG_DWORD REG_BINARY
    UCHAR Data[128];        // data 实际写入的数据
    ULONG DataSize;            // size of data
};
```

然后为这种通知增加一种新事件类型：

```c++
enum class ItemType : short {
    None,
    ProcessCreate,
    ProcessExit,
    ThreadCreate,
    ThreadExit,
    ImageLoad,
    RegistrySetValue //这个
};
```

在DriverEntry例程中增加注册表回调的注册：

```c++
UNICODE_STRING altitude = RTL_CONSTANT_STRING(L"7657.124");
status = CmRegisterCallbackEx(OnRegistryNotify, &altitude, DriverObject, nullptr, &g_Globals.RegCookie, nullptr);
if(!NT_SUCCESS(status)) {
    KdPrint((DRIVER_PREFIX "failed to set registry callback (status=%08X)\n", status));
    break;
}
```

驱动卸载例程中：

```c++
CmUnRegisterCallback(g_Globals.RegCookie); //注销
```

这里只涉及对HKEY_LOCAL_MACHINE的写入操作：

```c++
NTSTATUS OnRegistryNotify(PVOID context, PVOID arg1, PVOID arg2) {
    UNREFERENCED_PARAMETER(context);
    static const WCHAR machine[] = L"\\REGISTRY\\MACHINE\\"; //注册表内部路径
    switch ((REG_NOTIFY_CLASS)(ULONG_PTR)arg1) {
        case RegNtPostSetValueKey:{
            auto args = static_cast<REG_POST_OPERATION_INFORMATION*>(arg2);
            if (!NT_SUCCESS(args->Status)) //若操作本身就不成功 直接退出
                break;
            PCUNICODE_STRING name;
            if (NT_SUCCESS(CmCallbackGetKeyObjectIDEx(&g_Globals.RegCookie, args->Object, nullptr, &name, 0))) { //键值路径不存在操作前后结构中 需要CmCallbackGetKeyObjectIDEx取出键值名称
                // filter out none-HKLM writes
                if (::wcsncmp(name->Buffer, machine, ARRAYSIZE(machine) - 1) == 0) { //键值是否在HKLM下 不是则跳过
                    auto preInfo = (REG_SET_VALUE_KEY_INFORMATION*)args->PreInformation;
                    NT_ASSERT(preInfo);
                    auto size = sizeof(FullItem<RegistrySetValueInfo>);
                    auto info = (FullItem<RegistrySetValueInfo>*)ExAllocatePoolWithTag(PagedPool, size, DRIVER_TAG);
                    if (info == nullptr)
                        break;
                    RtlZeroMemory(info, size);
                    auto& item = info->Data;
                    KeQuerySystemTimePrecise(&item.Time);
                    item.Size = sizeof(item);
                    item.Type = ItemType::RegistrySetValue;
                    ::wcsncpy_s(item.KeyName, name->Buffer, name->Length / sizeof(WCHAR) - 1);
                    ::wcsncpy_s(item.ValueName, preInfo->ValueName->Buffer, preInfo->ValueName->Length / sizeof(WCHAR) - 1);
                    item.DataType = preInfo->Type;
                    item.DataSize = preInfo->DataSize;
                    item.ProcessId = HandleToULong(PsGetCurrentProcessId());
                    item.ThreadId = HandleToULong(PsGetCurrentThreadId());
                    ::memcpy(item.Data, preInfo->Data, min(item.DataSize, sizeof(item.Data)));
                    PushItem(&info->Entry);
                }
                CmCallbackReleaseKeyObjectIDEx(name); //键值名称显式释放
            }
            break;
        }
    }
    return STATUS_SUCCESS;
}
```

接着修改客户程序代码，以支持该新事件类型：

```c++
case ItemType::RegistrySetValue: {
    DisplayTime(header->Time);
    auto info = (RegistrySetValueInfo*)buffer;
    printf("Registry write PID=%d: %ws\\%ws type: %d size: %d data: ", info->ProcessId, info->KeyName, info->ValueName, info->DataType, info->DataSize);
    switch (info->DataType) {
        case REG_DWORD:
            printf("0x%08X\n", *(DWORD*)info->Data);
            break;
        case REG_SZ:
        case REG_EXPAND_SZ:
            printf("%ws\n", (WCHAR*)info->Data);
            break;
        case REG_BINARY:
            DisplayBinary(info->Data, min(info->DataSize, sizeof(info->Data)));
            break;
        default:
            DisplayBinary(info->Data, min(info->DataSize, sizeof(info->Data)));
            break;
    }
    break;
}
void DisplayBinary(const UCHAR* buffer, DWORD size) {
    for (DWORD i = 0; i < size; i++)
        printf("%02X ", buffer[i]);
    printf("\n");
}
```

## 源码

### 进程保护

#### 驱动

AutoLock.h：

```c++
#pragma once
template<typename TLock>
struct AutoLock {
    AutoLock(TLock& lock) : _lock(lock) {
        _lock.Lock();
    }
    ~AutoLock() {
        _lock.Unlock();
    }
private:
    TLock& _lock;
};
```

FastMutex.cpp：

```c++
#include "pch.h"
#include "FastMutex.h"
void FastMutex::Init() {
    ExInitializeFastMutex(&_mutex);
}
void FastMutex::Lock() {
    ExAcquireFastMutex(&_mutex);
}
void FastMutex::Unlock() {
    ExReleaseFastMutex(&_mutex);
}
```

FastMutex.h：

```c++
#pragma once
class FastMutex {
public:
    void Init();
    void Lock();
    void Unlock();
private:
    FAST_MUTEX _mutex;
};
```

pch.cpp：

```c++
#include "pch.h"
```

pch.h：

```c++
#pragma once
#include <ntddk.h>
```

ProcessProtect.cpp：

```c++
#include "pch.h"
#include "ProcessProtectCommon.h"
#include "ProcessProtect.h"
#include "AutoLock.h"
// PROTOTYPES
DRIVER_UNLOAD ProcessProtectUnload;
DRIVER_DISPATCH ProcessProtectCreateClose, ProcessProtectDeviceControl;
OB_PREOP_CALLBACK_STATUS OnPreOpenProcess(PVOID RegistrationContext, POB_PRE_OPERATION_INFORMATION Info);
bool FindProcess(ULONG pid);
bool AddProcess(ULONG pid);
bool RemoveProcess(ULONG pid);
// GLOBALS
Globals g_Data;
// DriverEntry
extern "C" NTSTATUS DriverEntry(PDRIVER_OBJECT DriverObject, PUNICODE_STRING) {
    KdPrint((DRIVER_PREFIX "DriverEntry entered\n"));
    g_Data.Init();
    OB_OPERATION_REGISTRATION operations[] = { {
            PsProcessType,		// object type
            OB_OPERATION_HANDLE_CREATE | OB_OPERATION_HANDLE_DUPLICATE,
            OnPreOpenProcess, nullptr	// pre, post
        }
    };
    OB_CALLBACK_REGISTRATION reg = {
        OB_FLT_REGISTRATION_VERSION,
        1,				// operation count
        RTL_CONSTANT_STRING(L"12345.6171"),		// altitude
        nullptr,		// context
        operations
    };
    auto status = STATUS_SUCCESS;
    UNICODE_STRING deviceName = RTL_CONSTANT_STRING(L"\\Device\\" PROCESS_PROTECT_NAME);
    UNICODE_STRING symName = RTL_CONSTANT_STRING(L"\\??\\" PROCESS_PROTECT_NAME);
    PDEVICE_OBJECT DeviceObject = nullptr;
    do {
        status = ObRegisterCallbacks(&reg, &g_Data.RegHandle);
        if (!NT_SUCCESS(status)) {
            KdPrint((DRIVER_PREFIX "failed to register callbacks (status=%08X)\n", status));
            break;
        }
        status = IoCreateDevice(DriverObject, 0, &deviceName, FILE_DEVICE_UNKNOWN, 0, FALSE, &DeviceObject);
        if (!NT_SUCCESS(status)) {
            KdPrint((DRIVER_PREFIX "failed to create device object (status=%08X)\n", status));
            break;
        }
        status = IoCreateSymbolicLink(&symName, &deviceName);
        if (!NT_SUCCESS(status)) {
            KdPrint((DRIVER_PREFIX "failed to create symbolic link (status=%08X)\n", status));
            break;
        }
    } while (false);
    if (!NT_SUCCESS(status)) {
        if (DeviceObject)
            IoDeleteDevice(DeviceObject);
        if(g_Data.RegHandle)
            ObUnRegisterCallbacks(g_Data.RegHandle);
        return status;
    }
    DriverObject->DriverUnload = ProcessProtectUnload;
    DriverObject->MajorFunction[IRP_MJ_CREATE] = DriverObject->MajorFunction[IRP_MJ_CLOSE] = ProcessProtectCreateClose;
    DriverObject->MajorFunction[IRP_MJ_DEVICE_CONTROL] = ProcessProtectDeviceControl;
    KdPrint((DRIVER_PREFIX "DriverEntry completed successfully\n"));
    return status;
}
void ProcessProtectUnload(PDRIVER_OBJECT DriverObject) {
    ObUnRegisterCallbacks(g_Data.RegHandle);
    UNICODE_STRING symName = RTL_CONSTANT_STRING(L"\\??\\" PROCESS_PROTECT_NAME);
    IoDeleteSymbolicLink(&symName);
    IoDeleteDevice(DriverObject->DeviceObject);
}
NTSTATUS ProcessProtectCreateClose(PDEVICE_OBJECT, PIRP Irp) {
    Irp->IoStatus.Status = STATUS_SUCCESS;
    Irp->IoStatus.Information = 0;
    IoCompleteRequest(Irp, IO_NO_INCREMENT);
    return STATUS_SUCCESS;
}
NTSTATUS ProcessProtectDeviceControl(PDEVICE_OBJECT, PIRP Irp) {
    auto stack = IoGetCurrentIrpStackLocation(Irp);
    auto status = STATUS_SUCCESS;
    auto len = 0;
    switch (stack->Parameters.DeviceIoControl.IoControlCode) {
        case IOCTL_PROCESS_PROTECT_BY_PID: {
            auto size = stack->Parameters.DeviceIoControl.InputBufferLength;
            if (size % sizeof(ULONG) != 0) {
                status = STATUS_INVALID_BUFFER_SIZE;
                break;
            }
            auto data = (ULONG*)Irp->AssociatedIrp.SystemBuffer;
            AutoLock locker(g_Data.Lock);
            for (int i = 0; i < size / sizeof(ULONG); i++) {
                auto pid = data[i];
                if (pid == 0) {
                    status = STATUS_INVALID_PARAMETER;
                    break;
                }
                if (FindProcess(pid))
                    continue;
                if (g_Data.PidsCount == MaxPids) {
                    status = STATUS_TOO_MANY_CONTEXT_IDS;
                    break;
                }
                if (!AddProcess(pid)) {
                    status = STATUS_UNSUCCESSFUL;
                    break;
                }
                len += sizeof(ULONG);
            }
            break;
        }
        case IOCTL_PROCESS_UNPROTECT_BY_PID: {
            auto size = stack->Parameters.DeviceIoControl.InputBufferLength;
            if (size % sizeof(ULONG) != 0) {
                status = STATUS_INVALID_BUFFER_SIZE;
                break;
            }
            auto data = (ULONG*)Irp->AssociatedIrp.SystemBuffer;
            AutoLock locker(g_Data.Lock);
            for (int i = 0; i < size / sizeof(ULONG); i++) {
                auto pid = data[i];
                if (pid == 0) {
                    status = STATUS_INVALID_PARAMETER;
                    break;
                }
                if (!RemoveProcess(pid))
                    continue;
                len += sizeof(ULONG);
                if (g_Data.PidsCount == 0)
                    break;
            }
            break;
        }
        case IOCTL_PROCESS_PROTECT_CLEAR: {
            AutoLock locker(g_Data.Lock);
            ::memset(&g_Data.Pids, 0, sizeof(g_Data.Pids));
            g_Data.PidsCount = 0;
            break;
        }
        default:
            status = STATUS_INVALID_DEVICE_REQUEST;
            break;
    }
    Irp->IoStatus.Status = status;
    Irp->IoStatus.Information = len;
    IoCompleteRequest(Irp, IO_NO_INCREMENT);
    return status;
}
OB_PREOP_CALLBACK_STATUS OnPreOpenProcess(PVOID /* RegistrationContext */, POB_PRE_OPERATION_INFORMATION Info) {
    if(Info->KernelHandle) //内核句柄则正常运行
        return OB_PREOP_SUCCESS;
    auto process = (PEPROCESS)Info->Object;
    auto pid = HandleToULong(PsGetProcessId(process));
    AutoLock locker(g_Data.Lock);
    if (FindProcess(pid))
        // found in list, remove terminate access
        Info->Parameters->CreateHandleInformation.DesiredAccess &= ~PROCESS_TERMINATE;
    return OB_PREOP_SUCCESS;
}
bool FindProcess(ULONG pid) {
    for (int i = 0; i < MaxPids; i++)
        if (g_Data.Pids[i] == pid)
            return true;
    return false;
}
bool AddProcess(ULONG pid) {
    for(int i = 0; i < MaxPids; i++)
        if (g_Data.Pids[i] == 0) {
            // empty slot
            g_Data.Pids[i] = pid;
            g_Data.PidsCount++;
            return true;
        }
    return false;
}
bool RemoveProcess(ULONG pid) {
    for (int i = 0; i < MaxPids; i++)
        if (g_Data.Pids[i] == pid) {
            g_Data.Pids[i] = 0;
            g_Data.PidsCount--;
            return true;
        }
    return false;
}
```

ProcessProtect.h：

```c++
#pragma once
#define DRIVER_PREFIX "ProcessProtect: "
#define PROCESS_TERMINATE 1
#include "FastMutex.h"
const int MaxPids = 256;
struct Globals {
    int PidsCount;			// currently protected process count
    ULONG Pids[MaxPids];	// protected PIDs
    FastMutex Lock;
    PVOID RegHandle;
    void Init() {
        Lock.Init();
    }
};
```

ProcessProtectCommon.h：

```c++
#pragma once
#define PROCESS_PROTECT_NAME L"ProcessProtect"
#define IOCTL_PROCESS_PROTECT_BY_PID    CTL_CODE(0x8000, 0x800, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define IOCTL_PROCESS_UNPROTECT_BY_PID    CTL_CODE(0x8000, 0x801, METHOD_BUFFERED, FILE_ANY_ACCESS)
#define IOCTL_PROCESS_PROTECT_CLEAR        CTL_CODE(0x8000, 0x802, METHOD_NEITHER, FILE_ANY_ACCESS)
```

#### 用户模式

pch.cpp：

```c++
#include "pch.h"
```

pch.h：

```c++
#ifndef PCH_H
#define PCH_H
#include <Windows.h>
#include <stdio.h>
#include <vector>
#endif //PCH_H
```

Protect.cpp：

```c++
#include "pch.h"
#include "..\ProcessProtect\ProcessProtectCommon.h"
int Error(const char* msg) {
    printf("%s (Error: %d)\n", msg, ::GetLastError());
    return 1;
}
int PrintUsage() {
    printf("Protect [add | remove | clear] [pid] ...\n");
    return 0;
}
std::vector<DWORD> ParsePids(const wchar_t* buffer[], int count) {
    std::vector<DWORD> pids;
    for (int i = 0; i < count; i++)
        pids.push_back(::_wtoi(buffer[i]));
    return pids;
}
int wmain(int argc, const wchar_t* argv[]) {
    if(argc < 2)
        return PrintUsage();
    enum class Options {
        Unknown,
        Add, Remove, Clear
    };
    Options option;
    if (::_wcsicmp(argv[1], L"add") == 0)
        option = Options::Add;
    else if (::_wcsicmp(argv[1], L"remove") == 0)
        option = Options::Remove;
    else if (::_wcsicmp(argv[1], L"clear") == 0)
        option = Options::Clear;
    else {
        printf("Unknown option.\n");
        return PrintUsage();
    }
    HANDLE hFile = ::CreateFile(L"\\\\.\\" PROCESS_PROTECT_NAME, GENERIC_WRITE | GENERIC_READ, 0, nullptr, OPEN_EXISTING, 0, nullptr);
    if (hFile == INVALID_HANDLE_VALUE)
        return Error("Failed to open device");
    std::vector<DWORD> pids;
    BOOL success = FALSE;
    DWORD bytes;
    switch (option) {
        case Options::Add:{
            pids = ParsePids(argv + 2, argc - 2);
            success = ::DeviceIoControl(hFile, IOCTL_PROCESS_PROTECT_BY_PID, pids.data(), static_cast<DWORD>(pids.size()) * sizeof(DWORD), nullptr, 0, &bytes, nullptr);
            break;
        }
        case Options::Remove:{
            pids = ParsePids(argv + 2, argc - 2);
            success = ::DeviceIoControl(hFile, IOCTL_PROCESS_UNPROTECT_BY_PID, pids.data(), static_cast<DWORD>(pids.size()) * sizeof(DWORD), nullptr, 0, &bytes, nullptr);
            break;
        }
        case Options::Clear:{
            success = ::DeviceIoControl(hFile, IOCTL_PROCESS_PROTECT_CLEAR, nullptr, 0, nullptr, 0, &bytes, nullptr);
            break;
        }
    }
    if (!success)
        return Error("Failed in DeviceIoControl");
    printf("Operation succeeded.\n");
    ::CloseHandle(hFile);
    return 0;
}
```

### 注册表通知

上一节有了。
