---
title: Windows驱动开发入门-注册表管理技术
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/05/12/Windows%E9%A9%B1%E5%8A%A8%E5%BC%80%E5%8F%91%E5%85%A5%E9%97%A8-%E6%B3%A8%E5%86%8C%E8%A1%A8%E7%AE%A1%E7%90%86%E6%8A%80%E6%9C%AF
published_at: '2024-05-12'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Win驱动开发
summary: Windows驱动开发入门-注册表管理技术创建注册表键ZwCreateKey创建一个新的注册表项或打开一个现有注册表项。 12345678910111213NTSTATUS ZwCreateKey( _Out_ PHANDLE
  KeyHandle, _In_ ACCESS_MASK DesiredAccess, //K...
license: 版权归原作者所有
content_hash: sha256:7ec0530a8936bdcd5b30332a70ed0ba24026943b184eb12dcdaaa477e9184fde
---

> **原文标题**：Windows驱动开发入门-注册表管理技术
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/05/12/Windows%E9%A9%B1%E5%8A%A8%E5%BC%80%E5%8F%91%E5%85%A5%E9%97%A8-%E6%B3%A8%E5%86%8C%E8%A1%A8%E7%AE%A1%E7%90%86%E6%8A%80%E6%9C%AF>
> **发布日期**：2024-05-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 创建注册表键

### ZwCreateKey

创建一个新的注册表项或打开一个现有注册表项。

```c++
NTSTATUS ZwCreateKey(
    _Out_ PHANDLE KeyHandle,
    _In_ ACCESS_MASK DesiredAccess,
    //KEY_ALL_ACCESS所有访问权限 KEY_READ通用读权限 KEY_WRITE通用写权限
    //KEY_QUERY_VALUE读键值 KEY_SET_VALUE取键值 KEY_CREATE_SUB_KEY生成子键 KEY_ENUMERATE_SUB_KEYS枚举子键
    _In_ POBJECT_ATTRIBUTES ObjectAttributes,
    _Reserved_ ULONG TitleIndex,
    _In_opt_ PUNICODE_STRING Class,
    _In_ ULONG CreateOptions,
    //系统重启时注册表键不保留REG_OPTION_VOLATILE 保留REG_OPTION_NON_VOLATILE
    _Out_opt_ PULONG Disposition
    //指示创建了新注册表键REG_CREATED_NEW_KEY 打开一个存在的注册表键REG_OPENED_EXISTING_KEY
)//NTSTATUS码
```

### ZwOpenKey

打开注册表键，也能被上面那个替代。

```c++
NTSTATUS ZwOpenKey(
    _Out_ PHANDLE KeyHandle,
    _In_ ACCESS_MASK DesiredAccess,
    _In_ POBJECT_ATTRIBUTES ObjectAttributes
)
```

### 例子

内核中，注册表路径以\\Registry开头，HKEY_LOCAL_MACHINE表示为\Registry\Machine，HKEY_USER表示为\Registry\User，其他根键没有对应路径。

```c++
BOOLEAN MyCreateRegistryKey(UNICODE_STRING ustrRegistry) { //例如传参\\Registry\\Machine\\Software\\DemonGan
    HANDLE hRegister = NULL;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    ULONG ulResult = 0;
    NTSTATUS status = STATUS_SUCCESS;
    // 创建或者打开已存在注册表键
    InitializeObjectAttributes(&objectAttributes, &ustrRegistry, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ZwCreateKey(&hRegister, KEY_ALL_ACCESS, &objectAttributes, 0, NULL, REG_OPTION_NON_VOLATILE, &ulResult);
    if (!NT_SUCCESS(status))
        return FALSE;
    if (REG_CREATED_NEW_KEY == ulResult)
        DbgPrint("The register item is createed!\n");
    else if (REG_OPENED_EXISTING_KEY == ulResult)
        DbgPrint("The register item has been created, and now is opened!\n");
    // 关闭注册表键句柄
    ZwClose(hRegister);
    return TRUE;
};
```

`ZwOpenKey`只能打开但用着方便，这里不讲直接上代码：

```c++
BOOLEAN MyOpenRegistryKey(UNICODE_STRING ustrRegistry) {
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    HANDLE hRegister = NULL;
    NTSTATUS status = STATUS_SUCCESS;
    // 打开注册表键
    InitializeObjectAttributes(&objectAttributes, &ustrRegistry, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ZwOpenKey(&hRegister, KEY_ALL_ACCESS, &objectAttributes);
    if (!NT_SUCCESS(status))
        return FALSE;
    DbgPrint("Open register successfully!\n");
    // 关闭注册表键句柄
    ZwClose(hRegister);
    return TRUE;
};
```

## 删除注册表键/键值

### ZwDeleteKey

删除一个已打开的注册表键。

```c++
NTSTATUS ZwDeletekey(
    _In_ HANDLE KeyHandle
)
```

### ZwDeleteValueKey

从已打开的注册表键中删除名称匹配的键值。

```c++
NTSTATUS ZwDeleteValueKey(
    _In_ HANDLE KeyHandle,
    _In_ PUNICODE_STRING ValueName
)
```

### 例子

删除注册表键：

```c++
BOOLEAN MyDeleteRegistryKey(UNICODE_STRING ustrRegistry) {
    HANDLE hRegister = NULL;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    NTSTATUS status = STATUS_SUCCESS;
    // 打开注册表键
    InitializeObjectAttributes(&objectAttributes, &ustrRegistry, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ZwOpenKey(&hRegister, KEY_ALL_ACCESS, &objectAttributes);
    if (!NT_SUCCESS(status))
        return FALSE;
    // 删除注册表键
    status = ZwDeleteKey(hRegister);
    if (!NT_SUCCESS(status)) {
        ZwClose(hRegister);
        return FALSE;
    };
    // 关闭注册表键句柄
    ZwClose(hRegister);
    return TRUE;
};
```

删除注册表键值：

```c++
BOOLEAN MyDeleteRegistryKeyValue(UNICODE_STRING ustrRegistry, UNICODE_STRING ustrKeyValueName) {
    HANDLE hRegister = NULL;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    NTSTATUS status = STATUS_SUCCESS;
    // 打开注册表键
    InitializeObjectAttributes(&objectAttributes, &ustrRegistry, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ZwOpenKey(&hRegister, KEY_ALL_ACCESS, &objectAttributes);
    if (!NT_SUCCESS(status))
        return FALSE;
    // 删除注册表键
    status = ZwDeleteValueKey(hRegister, &ustrKeyValueName);
    if (!NT_SUCCESS(status)) {
        ZwClose(hRegister);
        return FALSE;
    };
    // 关闭注册表键句柄
    ZwClose(hRegister);
    return TRUE;
};
```

## 添加/修改注册表键值

### ZwSetValueKey

创建或替换注册表键值。

```c++
NTSTATUS ZwSetValueKey(
    _In_ HANDLE KeyHandle,
    _In_ PUNICODE_STRING ValueName,
    _In_opt_ ULONG TitleIndex,
    _In_ ULONG Type,
    //要写入的数据类型 二进制REG_BINARY 4字节REG_DWORD NULL结尾Unicode字符串REG_SZ 同上带环境变量扩展REG_EXPAND_SZ如%PATH%等
    _In_opt_ PVOID Data,
    _In_ ULONG DataSize
)
```

### 例子

```c++
BOOLEAN MySetRegistryKeyValue(UNICODE_STRING ustrRegistry, UNICODE_STRING ustrKeyValueName, ULONG ulKeyValueType, PVOID pKeyValueData, ULONG ulKeyValueDataSize) {
    HANDLE hRegister = NULL;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    NTSTATUS status = STATUS_SUCCESS;
    // 打开注册表键
    InitializeObjectAttributes(&objectAttributes, &ustrRegistry, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ZwOpenKey(&hRegister, KEY_ALL_ACCESS, &objectAttributes);
    if (!NT_SUCCESS(status))
        return FALSE;
    // 添加或者修改键值
    status = ZwSetValueKey(hRegister, &ustrKeyValueName, 0, ulKeyValueType, pKeyValueData, ulKeyValueDataSize);
    if (!NT_SUCCESS(status)) {
        ZwClose(hRegister);
        return FALSE;
    };
    // 关闭注册表键句柄
    ZwClose(hRegister);
    return TRUE;
};
```

## 查询注册表键值

### ZwQueryValueKey

获取注册表键值。

```c++
NTSTATUS ZwQueryValueKey(
    _In_ HANDLE KeyHandle,
    _In_ PUNICODE_STRING ValueName,
    _In_ KEY_VALUE_INFORMATION_CLASS KeyValueInformationClass,
    _Out_opt_ PVOID KeyValueInformation,
    _In_ ULONG Length,
    _Out_ PULONG ResultLength
)
```

### KEY_VALUE_PARTIAL_INFORMATION

```c++
typedef struct _KEY_VALUE_PARTIAL_INFORMATION{
    ULONG TitleIndex;
    ULONG Type;
    ULONG DataLength;
    UCHAR Data[1];
}KEY_VALUE_PARTIAL_INFORMATION,*PKEY_VALUE_PARTIAL_INFORMATION;
```

### 例子

```c++
BOOLEAN MyQueryRegistryKeyValue(UNICODE_STRING ustrRegistry, UNICODE_STRING ustrKeyValueName) {
    HANDLE hRegister = NULL;
    OBJECT_ATTRIBUTES objectAttributes = { 0 };
    NTSTATUS status = STATUS_SUCCESS;
    ULONG ulBufferSize = 0;
    PKEY_VALUE_PARTIAL_INFORMATION pKeyValuePartialInfo = NULL;
    // 打开注册表键
    InitializeObjectAttributes(&objectAttributes, &ustrRegistry, OBJ_CASE_INSENSITIVE, NULL, NULL);
    status = ZwOpenKey(&hRegister, KEY_ALL_ACCESS, &objectAttributes);
    if (!NT_SUCCESS(status))
        return FALSE;
    // 先获取查询注册表键值所需缓冲区的大小
    status = ZwQueryValueKey(hRegister, &ustrKeyValueName, KeyValuePartialInformation, NULL, 0, &ulBufferSize);
    if (0 == ulBufferSize) {
        ZwClose(hRegister);
        return FALSE;
    };
    // 申请缓冲区
    pKeyValuePartialInfo = (PKEY_VALUE_PARTIAL_INFORMATION)ExAllocatePool(NonPagedPool, ulBufferSize);
    // 查询注册表键值并获取查询结果
    status = ZwQueryValueKey(hRegister, &ustrKeyValueName, KeyValuePartialInformation, pKeyValuePartialInfo, ulBufferSize, &ulBufferSize);
    if (!NT_SUCCESS(status)) {
        ExFreePool(pKeyValuePartialInfo);
        ZwClose(hRegister);
        return FALSE;
    };
    // 显示查询结果
    DbgPrint("KeyValueName=%wZ, KeyValueType=%d, KeyValueData=%S\n", &ustrKeyValueName, pKeyValuePartialInfo->Type, pKeyValuePartialInfo->Data);
    // 释放内存, 关闭句柄
    ExFreePool(pKeyValuePartialInfo);
    ZwClose(hRegister);
    return TRUE;
};
```
