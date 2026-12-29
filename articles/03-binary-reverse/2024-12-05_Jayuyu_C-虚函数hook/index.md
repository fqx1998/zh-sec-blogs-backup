---
title: C++虚函数hook
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/7551
published_at: '2024-12-05'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 调用虚函数的时候，会通过虚表指针找到虚表再找到虚函数地址，可以联想IAT Hook 实现原理：1.获得虚表指针 2.修改虚表的内存保护属性为可读可写 3.修改虚表的虚函数地址为我们的函数地址 4.还原hook，也就是将原函数地址写回到虚表中去
  5.还原保护属性 完整代码#include <iostream>#inclu...
license: 版权归原作者所有
content_hash: sha256:979508ad9ddd606b51b427c87fd59426f24bf63a35f4183b431c0e7608b61018
---

> **原文标题**：C++虚函数hook
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/7551>
> **发布日期**：2024-12-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

调用虚函数的时候，会通过虚表指针找到虚表再找到虚函数地址，可以联想IAT Hook

#### 实现原理：

1.获得虚表指针

2.修改虚表的内存保护属性为可读可写

3.修改虚表的虚函数地址为我们的函数地址

4.还原hook，也就是将原函数地址写回到虚表中去

5.还原保护属性

#### 完整代码

```cpp
#include <iostream>
#include <windows.h>

uintptr_t __pOldFunction = NULL;  // 使用 uintptr_t 来存储函数地址
uintptr_t __pOldFunctionAddress = NULL;

class MyTest
{
public:
    MyTest() {
        printf("MyTest::MyTest()\r\n");
    }

    ~MyTest() {
        printf("MyTest::~MyTest()\r\n");
    }

    void print();
    virtual void Vritual();  // 虚函数声明
    int m_Number;
};

void MyTest::Vritual() {
    printf("原虚函数Vritual,未被hook\r\n\r\n");
}

void MyVirtual() {
    printf("已被hook，我们自己的函数\r\n\r\n");
}

void MyTest::print() {
    printf("void MyTest::print()\r\n");
}

int main(int argc, char* argv[])
{
    MyTest test;
    MyTest& obj = test;
    obj.Vritual();  // 虚函数调用，测试作用

    // 获取虚表指针地址
    uintptr_t* pVftableAddress = *(uintptr_t**)&test; // 获取虚表指针地址

    // 保存原虚函数地址
    __pOldFunction = *(uintptr_t*)pVftableAddress;

    // 修改虚函数表的内存保护
    DWORD OldProtect = 0;
    DWORD NewProtect = PAGE_EXECUTE_READWRITE;
    if (!VirtualProtect((void*)pVftableAddress, sizeof(uintptr_t), NewProtect, &OldProtect)) {
        printf("VirtualProtect failed\n");
        return -1;
    }

    // 将虚函数表中的第一个函数地址替换为 MyVirtual
    *(uintptr_t*)pVftableAddress = (uintptr_t)MyVirtual;

    obj.Vritual();  // 调用被 Hook 的虚函数

    // 恢复虚函数地址
    *(uintptr_t*)pVftableAddress = __pOldFunction;

    // 恢复内存保护
    VirtualProtect((void*)pVftableAddress, sizeof(uintptr_t), OldProtect, &OldProtect);

    obj.Vritual();  // 恢复后再次调用
    return 0;
}
```

#### 解读代码

```cpp
class MyTest
{
public:
    MyTest() {
        printf("MyTest::MyTest()\r\n");
    }

    ~MyTest() {
        printf("MyTest::~MyTest()\r\n");
    }

    void print();
    virtual void Vritual();  // 虚函数声明
    int m_Number;
};
```

定义一个类，

```cpp
int main(int argc, char* argv[])
{
    MyTest test;
    MyTest &obj = test;
    obj.Vritual();  // 虚函数调用，测试作用
```

这里创建了一个Mytest类型的对象test，创建了对象的应用obj，调用pbj.Vitrtual,此时会调用MyTest：：Virtual，这是正常的调用

```cpp
// 获取虚表指针地址
uintptr_t* pVftableAddress = *(uintptr_t**)&test; // 获取虚表指针地址
```

- 函数表（vtable）是编译器为每个包含虚函数的类维护的一个指针数组，数组中的每个元素指向相应的虚函数的地址。
- 这里的 `*(uintptr_t**)&test` 操作的意思是：首先将 `test` 强制转换为 `MyTest*` 类型的指针（通过 `&test`），然后解引用得到虚函数表的地址。
- `uintptr_t` 是无符号整数类型，它能正确存储指针的地址，不受平台位数限制。
- `pVftableAddress` 现在指向的是 `test` 对象的虚函数表的地址。

**这里再讲解一下，test本身是一个地址，指向对象，而虚函数表是在是在对象内存布局的第一个位置，而且存储的值是地址！，所以这里的强制转换相当于指向了虚函数表的第一个指针值，也就是虚函数表指向的地址**

---

```cpp
// 修改虚函数表的内存保护
DWORD OldProtect = 0;
DWORD NewProtect = PAGE_EXECUTE_READWRITE;
if (!VirtualProtect((void*)pVftableAddress, sizeof(uintptr_t), NewProtect, &OldProtect)) {
    printf("VirtualProtect failed\n");
    return -1;
}
```

这就是修改保护属性

```cpp
// 将虚函数表中的第一个函数地址替换为 MyVirtual
*(uintptr_t*)pVftableAddress = (uintptr_t)MyVirtual;
```

将虚函数指针替换为我们的钩子函数

通俗的讲，这里的pvftableAddress是指向虚函数表的指针，这里我们替换的是虚函数表的第一个虚函数，所以要解应用虚函数表的指针然后指向第一个函数的地址然后再修改

- 通过 `pVftableAddress` 获取虚函数表的地址。
- 通过 `*(uintptr_t*)pVftableAddress` 访问虚函数表的第一个函数地址。
- 用 `MyVirtual` 的地址（强制转换为 `uintptr_t`）替换原来虚函数表中第一个函数的地址。
