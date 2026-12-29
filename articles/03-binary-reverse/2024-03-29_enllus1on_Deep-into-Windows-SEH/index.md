---
title: Deep into Windows SEH
author: enllus1on
blog_name: enllus1on's blog
blog_url: https://enllus1on.github.io/
source_url: https://enllus1on.github.io/2024/03/29/Deep-into-Windows-SEH
published_at: '2024-03-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hexo
- NexT
summary: Structured Exception Handling(结构化异常处理)也就是**SEH，是 Microsoft 对 C 和 C++ 语言的一个扩展，用于适当地处理某些异常代码情况，包括软件异常和硬件异常。由于SEH是存储在栈帧内，当我们无法直接溢出控制eip/rip，我们就可以尝试通过控制SEH来劫持程序。下文都...
license: 版权归原作者所有
content_hash: sha256:f9224ccacfd2f16dc017335eb8f9971b3c3f35542a611c9b7fa50017ee688653
---

> **原文标题**：Deep into Windows SEH
> **作者 / 博客**：enllus1on（[enllus1on's blog](https://enllus1on.github.io/)）
> **原文链接**：<https://enllus1on.github.io/2024/03/29/Deep-into-Windows-SEH>
> **发布日期**：2024-03-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

**`Structured Exception Handling`**(结构化异常处理)也就是**`SEH`**，是 Microsoft 对 C 和 C++ 语言的一个扩展，用于适当地处理某些异常代码情况，包括软件异常和硬件异常。由于`SEH`是存储在栈帧内，当我们无法直接溢出控制`eip/rip`，我们就可以尝试通过控制`SEH`来劫持程序。下文都基于32位程序的**`SEH`**。

**SEH Stack Layout**

![img](./images/01.webp)

存储在栈上的结构体是`_EH3_EXCEPTION_REGISTRATION`。

## **`_EH3_EXCEPTION_REGISTRATION`**

```c++
struct _EH3_EXCEPTION_REGISTRATION
{
  struct _EH3_EXCEPTION_REGISTRATION *Next;
  PVOID ExceptionHandler;
  PSCOPETABLE_ENTRY ScopeTable;
  DWORD TryLevel;
};
```

我们通过汇编来观察程序是如何加载这个结构体到栈上的。

程序源码

```c++
#define _CRT_SECURE_NO_WARNINGS
#include <stdio.h>
#include <stdlib.h>
#include <Windows.h>

int main()
{
	unsigned char buf[0x100] = { '\x00' };
	__try {
		int num = 0;
		scanf("%s", buf);
		scanf("%d", &num);
		int c = 5 / num;
	}
	__except (EXCEPTION_EXECUTE_HANDLER) {
		printf("exception trigger");
	}
	return 0;
}
```

![image-20240328200239243](./images/02.webp)

由于栈是从地址高处往低处增长，所以是倒着放入对应的成员变量。

## **`ScopeTable`**

![image-20240328200714687](./images/03.webp)

对应的结构体为**`_EH4_SCOPETABLE`**，也说明了`PSCOPETABLE_ENTRY`是`_EH4_SCOPETABLE`的指针。

```c++
struct _EH4_SCOPETABLE
{
  DWORD GSCookieOffset;
  DWORD GSCookieXOROffset;
  DWORD EHCookieOffset;
  DWORD EHCookieXOROffset;
  struct _EH4_SCOPETABLE_RECORD ScopeRecord[1];
};
```

### **`_EH4_SCOPETABLE_RECORD`**

```c++
struct _EH4_SCOPETABLE_RECORD
{
  int EnclosingLevel;
  void *FilterFunc;
  void *HandlerFunc;
};
```

`_EH4_SCOPETABLE_RECORD`中的`FilterFunc`对应着`__except(...)`里小括号的代码，并且`FilterFunc`的返回值必须为如下的值，是`windows`用来判断是否要执行`__except(...) {...}`大括号里的代码，也就是`HandlerFunc`、还是已经处理完异常选择继续执行发生异常后的代码、还是这个`SEH`无法处理传递到下一个`SEH`来处理

```c++
// Defined values for the exception filter expression
#define EXCEPTION_EXECUTE_HANDLER      1
#define EXCEPTION_CONTINUE_SEARCH      0
#define EXCEPTION_CONTINUE_EXECUTION (-1)
```

对应的`FilterFunc`和`HandlerFunc`

![image-20240328202123634](./images/04.png)

## **`ExceptionHandler`**

![image-20240328202828166](./images/05.webp)

### **`_EXCEPTION_RECORD`**

```c++
struct _EXCEPTION_RECORD
{
  unsigned int ExceptionCode;
  unsigned int ExceptionFlags;
  _EXCEPTION_RECORD *ExceptionRecord;
  void *ExceptionAddress;
  unsigned int NumberParameters;
  unsigned int ExceptionInformation[15];
};
```

### **`_EXCEPTION_REGISTRATION_RECORD`**

```c++
struct _EXCEPTION_REGISTRATION_RECORD
{
    struct _EXCEPTION_REGISTRATION_RECORD* Next;                            //0x0
    enum _EXCEPTION_DISPOSITION (*Handler)(struct _EXCEPTION_RECORD* arg1, VOID* arg2, struct _CONTEXT* arg3, VOID* arg4); //0x4
};
```

细心点就会发现这个`_EXCEPTION_REGISTRATION_RECORD`就是`_EH3_EXCEPTION_REGISTRATION`的前两个成员变量。

### **`_except_handler4_common`**

`_except_handler4_common`在`vcruntime140.dll`里，通过`msdn`的`pdb`和逆向还原，大致函数流程如下，无法保证正确性

```c++
int __cdecl _except_handler4_common(
        unsigned int *CookiePointer,
        void (__fastcall *CookieCheckFunction)(unsigned int),
        _EXCEPTION_RECORD *ExceptionRecord,
        _EH3_EXCEPTION_REGISTRATION *EstablisherFrame,
        _CONTEXT *ContextRecord)
{
  char *FramePointer1; // esi
  DWORD TryLevel; // edi
  DWORD v7; // eax
  DWORD EnclosingLevel; // ebx
  _EH4_SCOPETABLE_RECORD *ScopeRecord1; // eax
  int (*FilterFunc)(void); // ecx
  int v11; // eax
  char v12; // cl
  _EXCEPTION_RECORD *v14; // eax
  _EH3_EXCEPTION_REGISTRATION *v15; // eax
  _EH4_SCOPETABLE *ScopeTable1; // [esp-8h] [ebp-30h]
  _EH4_SCOPETABLE *v17; // [esp-8h] [ebp-30h]
  _EXCEPTION_POINTERS ExceptionPointers; // [esp+Ch] [ebp-1Ch] BYREF
  _EH4_SCOPETABLE_RECORD *ScopeRecord2; // [esp+14h] [ebp-14h]
  void *FramePointer2; // [esp+18h] [ebp-10h]
  int v21; // [esp+1Ch] [ebp-Ch]
  _EH4_SCOPETABLE *ScopeTable2; // [esp+20h] [ebp-8h]
  char v23; // [esp+27h] [ebp-1h]

  v23 = 0;
  FramePointer1 = (char *)&EstablisherFrame[1];
  ScopeTable1 = (_EH4_SCOPETABLE *)(*CookiePointer ^ (unsigned int)EstablisherFrame->ScopeTable); // decode ScopeTable
  v21 = 1;
  FramePointer2 = &EstablisherFrame[1];
  ScopeTable2 = ScopeTable1;
  ValidateLocalCookies(CookieCheckFunction, ScopeTable1, (char *)&EstablisherFrame[1]);
  __except_validate_context_record(ContextRecord);
  TryLevel = EstablisherFrame->TryLevel;
  if ( (ExceptionRecord->ExceptionFlags & 0x66) != 0 )
  {
    if ( TryLevel != -2 )
    {
      _EH4_LocalUnwind(EstablisherFrame, -2u, (int)FramePointer1, CookiePointer);
LABEL_14:
      ValidateLocalCookies(CookieCheckFunction, ScopeTable2, FramePointer1);
    }
  }
  else
  {
    ExceptionPointers.ExceptionRecord = ExceptionRecord;
    ExceptionPointers.ContextRecord = ContextRecord;
    EstablisherFrame[-1].TryLevel = (DWORD)&ExceptionPointers;// update ExceptionPointers
    if ( TryLevel != -2 )
    {
      do
      {
        v7 = TryLevel + 2 * (TryLevel + 2);
        EnclosingLevel = *(&ScopeTable2->GSCookieOffset + v7);
        ScopeRecord1 = (_EH4_SCOPETABLE_RECORD *)(&ScopeTable2->GSCookieOffset + v7);
        FilterFunc = (int (*)(void))ScopeRecord1->FilterFunc;
        ScopeRecord2 = ScopeRecord1;
        if ( FilterFunc )
        {
          v11 = _EH4_CallFilterFunc(FilterFunc);// execute FilterFunc
          v12 = 1;
          v23 = 1;
          if ( v11 < 0 )                        // EXCEPTION_CONTINUE_EXECUTION
          {
            v21 = 0;
            goto LABEL_14;
          }
          if ( v11 > 0 )                        // EXCEPTION_EXECUTE_HANDLER
          {
            v14 = ExceptionRecord;
            if ( ExceptionRecord->ExceptionCode == 0xE06D7363 && _pDestructExceptionObject )
            {
              if ( _IsNonwritableInCurrentImage(&_pDestructExceptionObject) )
              {
                _pDestructExceptionObject(ExceptionRecord, 1);
                FramePointer1 = (char *)FramePointer2;
              }
              v14 = ExceptionRecord;
            }
            _EH4_GlobalUnwind2(EstablisherFrame, v14);
            v15 = EstablisherFrame;
            if ( EstablisherFrame->TryLevel != TryLevel )
            {
              _EH4_LocalUnwind(EstablisherFrame, TryLevel, (int)FramePointer1, CookiePointer);
              v15 = EstablisherFrame;
            }
            v17 = ScopeTable2;
            v15->TryLevel = EnclosingLevel;
            ValidateLocalCookies(CookieCheckFunction, v17, FramePointer1);
            _EH4_TransferToHandler((int (__fastcall *)(_DWORD, _DWORD))ScopeRecord2->HandlerFunc);// execute HandlerFunc
            JUMPOUT(0x1000420A);
          }
        }
        else
        {
          v12 = v23;
        }
        TryLevel = EnclosingLevel;
      }
      while ( EnclosingLevel != -2 );
      if ( !v12 )
        return v21;
      goto LABEL_14;
    }
  }
  return v21;
}
```

`__exception_handler4_common`最终会执行`FilterFunc`和`HandlerFunc`，且没有验证这两个函数的合法性，所以我们可以通过伪造栈上的`_EH3_EXCEPTION_REGISTRATION`来实现任意函数执行。

## 异常处理流程

异常都是通过`ntdll`里的`KiUserExceptionDispatcher`函数来进行异常调度。

### **`KiUserExceptionDispatcher`**

`KiUserExceptionDispatcher`调用`RtlDispatchException`来完成实际的调度。

```c++
VOID NTAPI KiUserExceptionDispatcher (EXCEPTION_RECORD *ExceptionRecord, CONTEXT *Context)
{
    NTSTATUS Status;
    if (RtlDispatchException(ExceptionRecord, Context)) {
        /* Exception is handled, you can continue the execution */
        Status = NtContinue(Context, FALSE);
    }
    else {
        /* We are again raising an exception but, this time, without trying to find a handler */
        Status = NtRaiseException(ExceptionRecord, Context, FALSE);
    }
    ...
    RtlRaiseException(&NestedException);
}
```

### **`RtlDispatchException`**

开启`SEHOP`和`SafeSEH`会校验`ExceptionChain`和`ExceptionHandler`的合法性。

校验完后，最终执行`ExceptionHandler`。

```c++
void RtlDispatchException(...) // NT 6.3.9600
{
    /* Call the chain 'Vectored Exception Handlers' */
    if (RtlpCallVectoredHandlers(exception, 1)) return 1;
    ExceptionRegistration = RtlpGetRegistrationHead();
    /* ECV (SEHOP) */
    if (!DisableExceptionChainValidation &&
        !RtlpIsValidExceptionChain(ExceptionRegistration, ...)) {
            if (_RtlpProcessECVPolicy != 2)
                goto final;
            else
                RtlReportException();
    }
    /* Go through the handler chain until you find the right handler */
    while (ExceptionRegistration != EXCEPTION_CHAIN_END) {
        /* Check the stack limits */
        if (!STACK_LIMITS(ExceptionRegistration)) {
            ExceptionRecord->ExceptionFlags |= EXCEPTION_STACK_INVALID;
            goto final;
        }
        /* Validate the handler (SafeSEH)*/
        if (!RtlIsValidHandler(ExceptionRegistration, ProcessFlags)) goto final;
        /* Hand over control to handler */
        RtlpExecuteHandlerForException(..., ExceptionRegistration->Handler);// execute handler
        ...
        ExceptionRegistration = ExceptionRegistration->Next;
    }
    ...
    final:
    /* Call the chain 'Vectored Continue Handlers' */
    RtlpCallVectoredHandlers(exception, 1);
}
```

### **`RtlIsValidHandler`**

```c++
BOOL RtlIsValidHandler(Handler) // NT 6.3.9600
{
    if (/* Handler within the image */) {
        if (DllCharacteristics&IMAGE_DLLCHARACTERISTICS_NO_SEH)
            goto InvalidHandler;
        if (/* The image is .Net assembly, 'ILonly' flag is enabled */)
            goto InvalidHandler;
        if (/* Found 'SafeSEH' table */) {
            if (/* The image is registered in 'LdrpInvertedFunctionTable' (or its cache), or the initialization of the process is not complete */) {
                if (/* Handler found in 'SafeSEH' table */)
                    return TRUE;
                else
                    goto InvalidHandler;
            }
        return TRUE;
    } else {
        if (/* 'ExecuteDispatchEnable' and 'ImageDispatchEnable' flags are enabled in 'ExecuteOptions' of the process */)
            return TRUE;
        if (/* Handler is in non-executable area of the memory */) {
            if (ExecuteDispatchEnable) return TRUE;
        }
        else if (ImageDispatchEnable) return TRUE;
    }
    InvalidHandler:
        RtlInvalidHandlerDetected(...);
        return FALSE;
}
```

### **`RtlpIsValidExceptionChain`**

大致意思是`SEH`的地址要在栈上，`ExceptionHandler`不能在栈上，且最后一个`SEH`的`Handler`要为`RtlpFinalExceptionHandler`。

```c++
char __fastcall RtlpIsValidExceptionChain(
        _EXCEPTION_REGISTRATION_RECORD *a1,
        DWORD StackLimit,
        DWORD StackBase,
        int a4)
{
  DWORD StackBase_1; // ebx
  DWORD *StackLimit_1; // eax
  _EXCEPTION_DISPOSITION (__stdcall *Handler)(_EXCEPTION_RECORD *, void *, _CONTEXT *, void *); // edx

  StackBase_1 = StackBase;
  StackLimit_1 = (DWORD *)StackLimit;
  while ( a1 != (_EXCEPTION_REGISTRATION_RECORD *)-1 )
  {
    if ( StackLimit_1 > (DWORD *)a1 )
      return 0;
    if ( (unsigned int)a1 >= StackBase_1 - 8 )
      return 0;
    if ( ((unsigned __int8)a1 & 3) != 0 )
      return 0;
    Handler = a1->Handler;
    if ( (unsigned int)Handler < StackBase_1 && StackLimit <= (unsigned int)Handler )
      return 0;
    if ( a1->Next == (_EXCEPTION_REGISTRATION_RECORD *)-1 )
    {
      StackBase_1 = StackBase;
      if ( (NtCurrentTeb()->SameTebFlags & 0x200) != 0
        && Handler != (_EXCEPTION_DISPOSITION (__stdcall *)(_EXCEPTION_RECORD *, void *, _CONTEXT *, void *))RtlpFinalExceptionHandler )
      {
        return 0;
      }
    }
    StackLimit_1 = (DWORD *)&a1[1];
    a1 = a1->Next;
  }
  return 1;
}
```

## Reference

- [Dive into exceptions: caution, this may be hard](https://hackmag.com/uncategorized/exceptions-for-hardcore-users/)
- [Reversing Microsoft Visual C++ Part I: Exception Handling](http://www.openrce.org/articles/full_view/21)
