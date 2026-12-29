---
title: 基础栈溢出复习 之基础 // Swings' Blog 浮生若梦
author: Swing
blog_name: Swings' Blog 浮生若梦
blog_url: https://bestwing.me/
source_url: https://bestwing.me/stack-overflow-one.html
published_at: '2017-03-17'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 最近在准备面试 所以在复习一些东西!
license: 版权归原作者所有
content_hash: sha256:281f09ac34994e23c527255b72ffc34ab8638118a5c0ec1462dcac6d14636462
---

> **原文标题**：基础栈溢出复习 之基础 // Swings' Blog 浮生若梦
> **作者 / 博客**：Swing（[Swings' Blog 浮生若梦](https://bestwing.me/)）
> **原文链接**：<https://bestwing.me/stack-overflow-one.html>
> **发布日期**：2017-03-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

BEGIN_PAYLOAD20170318

栈与系统栈

栈:一种先进先出的数据结构。常见操作有两种，进栈(PUSH) 和弹栈(POP),用于标识栈的属性有两个，一个是栈顶(TOP)，一个是栈底(BASE
程序中的栈:

- 内存中的一块区域，用栈的结构来管理，从高地址向低地址增长
- 寄存器esp代表栈顶（即最低栈地址）
- 栈操作
  - 压栈（入栈）push sth-> [esp]=sth,esp=esp-4
  - 弹栈（出栈）pop sth-> sth=[esp],esp=esp+4
- 栈用于保存函数调用信息和局部变量

  ##### 函数调用

  如何通过系统栈进行函数的调用和递归

  ```c
  int fun_b(x,y){
      int var_b1,var_b2;

      rutrun var_b1 * var_b2 ;
  }
  int fun_a(a,b){
      int var_a;
      var_a = fun_b(a*b)

  }
  int main(int argc,chr **argv,chr **envp)
  {
      int var_main;
      var_main = func_a{5,5};
      rutrun var_main;

  }
  ```

  函数的分布应当是:
  [![](./images/01.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/bof-01-01.png)
  当CPU调用func_A函数，会从main函数对应的机器指令跳转到func_A，取值在执行，执行结束后，需要返回又会进行跳转…….以此类似的跳转过程。

##### 函数调用指令: call ret

大致过程:

- 参数入栈
- 返回地址入栈
- 代码区块跳转
- 栈帧调整:
   保存当前栈帧的状态值，为了后面恢复本栈帧时使用(EBP入栈)；
  将当前的栈帧切换到新栈帧(ESP值装入EBP，更新栈帧底部)
  给新栈帧分配空间(ESP减去所需要空间的大小，抬高栈顶)
  相关指令:
- Call func -> push pc, jmp func
- Leave ->mov esp,ebp, pop ebp
- Ret -> pop pc

##### 函数约定:

- __stdcall，__cdecl，__fastcall，__thiscall，__nakedcall，__pascal
  以 __fastcall为例子:

  ```
  push  参数 3               #参数由右向左入栈
  push 参数 2
  push 参数 1
  call 函数地址    #push当前指令位置，跳转到所调用函数的入口地址

  push ebp         #保存旧栈帧的底部
  mov ebp,esp    #设置新栈帧底部
  sub esp ,xxx      #设置新栈帧顶部
  ```

  ##### 参数传参:取决于调用约定，一般情况下:
- X86 从右向左入栈，X64 优先寄存器，参数过多时才入栈

##### 寄存器

重要的寄存器：rsp/esp, pc, rbp/ebp, rax/eax, rdi, rsi, rdx, rcx
ESP: 栈指针寄存器，内存存放着一个指针，指针指向系统栈最上面一个栈帧的底部
EBP:基址指针寄存器，存放着一个指针，指针指向系统栈最上面的一个栈帧底部

[![](./images/02.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/bof-01-02.png)

#### 堆栈溢出原理

通俗的讲，栈溢出的原理就是不顾堆栈中分配的局部数据块大小，向该数据快写入了过多的数据，导致数据越界，结果覆盖来看老的堆栈数据。

#### 栈溢出的保护机制

##### 栈上的数据无法被当作指令来执行

- 数据执行保护(NX/DEP)
- 绕过方法ROP

  ##### 难以找到想要找的地址
- 地址空间布局随机化(ASLR)
- 绕过方法:infoleak 、retdlresolve 、ROP

  ##### 检测栈数据是否被修改
- Stack Canary/ Cookie
- 绕过方法: infoleak
  [![](./images/03.webp)](https://blog-1252049492.cos.ap-hongkong.myqcloud.com/img/bof-01-03.png)
- **如今 计算机保护 基本上都是NX+Stack Canary +ASLR**

  ###### CTF 常用套路: 栈溢出的利用方法
- 现代栈溢出利用技术基础：ROP
- 利用signal机制的ROP技术：SROP
- 没有binary怎么办：BROP 、dump bin
- 劫持栈指针：stack pivot
- 利用动态链接绕过ASLR：ret2dl resolve、fake linkmap
- 利用地址低12bit绕过ASLR：Partial Overwrite
- 绕过stack canary：改写指针与局部变量、leak canary、overwrite canary
- 溢出位数不够怎么办：覆盖ebp，Partial Overwrite

  #### 现代栈溢出利用技术基础:ROP

  讲道理学习ROP ，看蒸米的[文章](http://wooyun.bestwing.top:5000/search?keywords=rop&content_search_by=by_drops)是最实在的。蒸米的一步一步学ROP简直是经典篇目。

ROP的基础学习可以看我翻译的一篇[文章](http://m.bobao.360.cn/learning/appdetail/3569.html)

EOFCHECKSUM_OK
