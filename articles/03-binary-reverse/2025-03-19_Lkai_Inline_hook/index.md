---
title: Inline_hook
author: Lkai
blog_name: Lkai
blog_url: https://lkaijl.github.io/
source_url: https://lkaijl.github.io/2025/03/20/Hook/inline_hook
published_at: '2025-03-19'
archived_at: '2027-01-02'
category: 03-binary-reverse
tags: []
summary: InlineHook原理介绍上次打考核赛的时候遇到的一道题，不过当时是全凭做题经验写出来的，现在正好实现一下（都是在32位下的，64位下的没有去实现） inline hook (内联钩子) 是一种在程序运行时修改函数执行流程的技术。他通过修改函数的原始代码，将目标函数的执行路径重定向到自定义的代码段
license: 版权归原作者所有
content_hash: sha256:a27d11331e0dd668d51c4a2f8b52ad090f99c92e2f95c2fbf385375ea4818c55
---

> **原文标题**：Inline_hook
> **作者 / 博客**：Lkai（[Lkai](https://lkaijl.github.io/)）
> **原文链接**：<https://lkaijl.github.io/2025/03/20/Hook/inline_hook>
> **发布日期**：2025-03-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Lkai2025-03-202025-04-22

# InlineHook

## 原理介绍

上次打考核赛的时候遇到的一道题，不过当时是全凭做题经验写出来的，现在正好实现一下（都是在32位下的，64位下的没有去实现）

inline hook (内联钩子) 是一种在程序运行时修改函数执行流程的技术。他通过修改函数的原始代码，将目标函数的执行路径重定向到自定义的代码段，从而实现对目标函数的拦截与修改（也就是hook）

那该如何去实现跳转呢

这里有两种方式

第一种就是用jmp，也就是相对地址的方式，

```c++
__NewCode[0] = 0xE9; // jmp 相对偏移
DWORD relativeAddr = (DWORD)fun1 - (DWORD)fun2 - 5; //计算相对地址
memcpy(&__NewCode[1], &relativeAddr, 4);
```

也就是相当于

```
jmp fun1
```

这种的话，就需要找合适的地方有5个字节的，如果长了，就会使后面的机器码，去形成指令去配对，从而就会导致后面的内容都会乱掉，所以我们通常使用**绝对寻址**的方式去实现

```c++
__NewCode[0] = 0xB8;           // mov eax, JmpAddress
memcpy(&__NewCode[1], &JmpAddress, 4);
__NewCode[5] = 0xFF;           // jmp eax
__NewCode[6] = 0xE0;           //
```

也就相当于

```
mov eax, fun1
jmp eax
```

## 代码实现

```c++
#include <iostream>
#include <windows.h>
#include <cstdio>
using namespace std;
//这段代码定义了一个函数指针类型，用于指向具有特定签名的函数
//typedef：用于创建类型别名。
//void(*PFUNMSG)(LPCWSTR szMsg, LPCWSTR Title);：
//void(*)：表示返回类型为 void 的函数指针。
//LPCWSTR szMsg 和 LPCWSTR Title：表示该函数有两个参数，都是 LPCWSTR（即 const wchar_t* ，用于表示宽字符字符串）。
//PFUNMSG：给这个函数指针类型取了一个别名，方便后续使用。

typedef VOID(*PFUNMSG)(LPCWSTR szMsg, LPCWSTR Title);
HMODULE hModule;
PFUNMSG Crypto;
BYTE _NewCode[7] = { 0xe9,0x0,0x0,0x0,0x0,0x0 };
BYTE _OldCode[7] = { 0 };
int fun2();
int fun1();
void InlineHook();
void InlineHook() {
	//读取原始的7字节以便以后恢复
	memcpy(_OldCode, fun2, 7);
	DWORD JmpAddress = (DWORD)fun1;
	//构造新指令：mov eax,fun1; jmp eax
	_NewCode[0] = 0xB8;  //mov eax,addr
	memcpy(&_NewCode[1], &JmpAddress, 4);
	_NewCode[5] = 0xff;
	_NewCode[6] = 0xE0;  //jmp eax
	DWORD dwOldProtect;
	VirtualProtect(fun2, 7, PAGE_EXECUTE_READWRITE, &dwOldProtect);
	memcpy(fun2, _NewCode, 7);
	//还原内存保护
	VirtualProtect(fun2, 7, dwOldProtect, &dwOldProtect);
}
int main() {
	InlineHook();
	fun2();
}
int fun2() {
	puts("Hello world");
	return 0;
}
int fun1() {
	puts("Obaby girl 别叫我达芬奇");
	return 0;
}
```

也正好写一下当时考核赛那道题的wp

## 写一道类似的wp

打开主函数

![image-20250319214323105](./images/01.webp)

在sub_4112B2 函数中

![image-20250319214802425](./images/02.webp)

其实我们也已经可以看见我们要自定义的代码段了，总感觉要出题的话得加点混淆

但是我们先按正常的分析，因为知道是被hook了所以我们得启用动态调试了

![image-20250319215015327](./images/03.webp)

下好断点

![image-20250319215048171](./images/04.webp)

当步入到tea这个函数时f7步入

![image-20250319215140689](./images/05.webp)

发现我们说的mov eax fun1 了（绝对寻址），然后再步入

![image-20250319215219359](./images/06.webp)

发现jmp eax ，所以下一个步入就是我们的自定义的代码段

![image-20250319215254044](./images/07.webp)

解开之后

![image-20250319215345256](./images/08.webp)

得到真正的加密的地方，然后写出代码

```c++
#include <iostream>
using namespace std;
#include <bits/stdc++.h>
void decrypt (uint32_t *v ,int *key){
	uint32_t v0=v[0]^3;
	uint32_t v1=v[1]^4;
	uint32_t delta = 0x61C88647;
	uint32_t sum= -(delta * 32) ;
	for(int i=0;i<32;i++){
		v1 -=(key[3] + (v0 >> 5)) ^ (sum + v0) ^ (key[2] + 16 * v0);
		v0 -= (key[1] + (v1 >> 5)) ^ (sum + v1) ^ (*key + 16 * v1);
		sum += delta;
	}
	v[0]=v0^1;
	v[1]=v1^2;
}
int main (){
	uint32_t enc[14]={0xBDF30C56,0x86C9E780,0xCD2D53F2,0x47FDE322,0x1F8B1C9F,0x159683FF,0x21816944,0x36850959,
		0xB8F837D1,0xFAB82602,0x471CF06D,0x4287B2DA};
//0x560CF3BD,0X80E7C986,0XF2532DCD,0X22E3FD47,0X9F1C8B1F,0XFF839615,0X44698121,0X59098536,
//	0XD137F8B8,0X0226B8FA,0X6DF01C47,0XDAB28742
	int key[4]={0x114514,0x1919810,0x5201314,0x7355608
	};//0X14451100,0X10989101,0X14132005,0x08563507
	for(int i=0;i<=10;i+=2){
		decrypt(&enc[i],key);
	}
	//for(int i=0;i<4;i++){
	//	printf("%lx",enc[i]);
//	}
	cout<<(char *)enc<<endl;
	return 0;
}
```
