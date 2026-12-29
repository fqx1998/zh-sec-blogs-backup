---
title: 大湾杯线下决赛
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/7ec5
published_at: '2025-10-15'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: Re1考点：魔改SM4，间接跳转花指令，dobbyHook，frida检测 首先就是要求输入42长度的字符串，然后调用了so层的判断已经加密验证的方法 去间接跳转 一进来发现程序爆红了。分析发现是BR 寄存器这样的间接跳转，计算一下跳转到的地址
  很明显是跳转到了0000023D20地址，也就是说中间的都是JunkCod...
license: 版权归原作者所有
content_hash: sha256:76d5f984af3be322da5d304e09dda3627cb8493bb3753aaac3d5dea01ed43588
---

> **原文标题**：大湾杯线下决赛
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/7ec5>
> **发布日期**：2025-10-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Re1

考点：魔改SM4，间接跳转花指令，dobbyHook，frida检测

![](./images/01.webp)

首先就是要求输入42长度的字符串，然后调用了so层的判断已经加密验证的方法

### 去间接跳转

![](./images/02.webp)

一进来发现程序爆红了。分析发现是BR 寄存器这样的间接跳转，计算一下跳转到的地址

![](./images/03.webp)

很明显是跳转到了0000023D20地址，也就是说中间的都是JunkCode

可以nop掉

![](./images/04.webp)

简单nop一下，后面的几个都是这样的花指令

![](./images/05.webp)

分析程序发现第一个keykey函数是标准rc4，密钥是g00D_iUcL，密文是

unsigned char unk_158C7[16] = {

```
0x9A, 0xC3, 0xB3, 0xFF, 0x5A, 0x92, 0xB5, 0xC9, 0xE5, 0x26, 0xFD, 0x34, 0x50, 0x6F, 0xBF, 0x40
```

};

![](./images/06.webp)

这个得到的结果用作后面SM4加密的密钥，但是如果解密发现不对，可以查看一下init_array

![](./images/07.webp)

### DobbyHook

发现有个dobbyHook

![](./images/08.webp)

用sub_24174函数hook了keykey函数，这里hook之后也没做太多手脚，只是修改了第一个参数，也就是rc4的key，变成了G00d_1uCk

### 绕过frida检测

其实如果不知道dobbyHook的话，可以hook SM4的参数去获取key

只不过有一个frida检测在JNI_Onload那里

![](./images/09.webp)

很经典的frida检测，搓一下脚本绕过

```javascript
var soName = "libandroid0101.so";
var offset = 0x2431C;

var baseAddr = Module.findBaseAddress(soName);
if (baseAddr === null) {
	console.log("Wrong:", soName);
}

var targetAddr = baseAddr.add(offset);
console.log("Address", targetAddr);

Interceptor.replace(targetAddr, new NativeCallback(function() {
	console.log("Successfully");
	return 0;
}, 'int', []));
```

### Hook SM4函数获取key

```javascript
function check() {
  var soName = "libandroid0101.so";
  var offset = 0x002358C;
  var baseAddr = Module.findBaseAddress(soName);

  if (baseAddr) {
    var targetAddr = baseAddr.add(offset);
    console.log("function address:", targetAddr);

    Interceptor.attach(targetAddr, {
      onEnter: function (args) {
        this.arg_x1 = this.context.x1;
        console.log("key:", hexdump(this.arg_x1,{length:16}));

      },
      onLeave: function (retval) {
      }
    });
  } else {
    setTimeout(check, 100);
  }
}
//aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
check();
```

![](./images/10.webp)

得到SM4的key

### SM4改盒

观察SM4函数

![](./images/11.webp)

![](./images/12.webp)

发现S盒被改了，SM4的加解密用的是一个盒，直接写解密代码

```c
#include <stdlib.h>
#include <stdio.h>
#include <string.h>

#define u8 unsigned char
#define u32 unsigned long

/* 四字节转换成u32 */
void four_uCh2uLong(u8* in, u32* out);
/* u32转换成四字节 */
void uLong2four_uCh(u32 in, u8* out);
/* 左移，保留丢弃位放置尾部 */
unsigned long move(u32 data, int length);
/* 先使用Sbox进行非线性变化，再将线性变换L置换为L' */
unsigned long func_key(u32 input);
/* 先使用Sbox进行非线性变化，再进行线性变换L */
unsigned long func_data(u32 input);
/* 无符号字符数组转16进制打印 */
void print_hex(u8* data, int len);
/* 加密函数 */
void encode_fun(u8 len, u8* key, u8* input, u8* output);
/* 解密函数 */
void decode_fun(u8 len, u8* key, u8* input, u8* output);

/* 定义系统参数FK的取值 */
const u32 TBL_SYS_PARAMS[4] = {
	0xa3b1bac6,
	0x56aa3350,
	0x677d9197,
	0xb27022dc
};
/* 定义固定参数CK的取值 */
const u32 TBL_FIX_PARAMS[32] = {
	0x00070e15,0x1c232a31,0x383f464d,0x545b6269,
	0x70777e85,0x8c939aa1,0xa8afb6bd,0xc4cbd2d9,
	0xe0e7eef5,0xfc030a11,0x181f262d,0x343b4249,
	0x50575e65,0x6c737a81,0x888f969d,0xa4abb2b9,
	0xc0c7ced5,0xdce3eaf1,0xf8ff060d,0x141b2229,
	0x30373e45,0x4c535a61,0x686f767d,0x848b9299,
	0xa0a7aeb5,0xbcc3cad1,0xd8dfe6ed,0xf4fb0209,
	0x10171e25,0x2c333a41,0x484f565d,0x646b7279
};

/*S盒参数列表 */
const u8 TBL_SBOX[256] = {
  0x48, 0x39, 0xCB, 0xD7, 0x3E, 0x5F, 0xEE, 0x79, 0x20, 0x4D, 0xDC, 0x3A, 0xEC, 0x7D, 0xF0, 0x18,
	0x84, 0xC6, 0x6E, 0xC5, 0x09, 0xF1, 0xB9, 0x65, 0x7E, 0x77, 0x96, 0x0C, 0x4A, 0x97, 0x69, 0x89,
	0xB0, 0xB4, 0xE5, 0xB8, 0x12, 0xD0, 0x74, 0x2D, 0xBD, 0x7B, 0xCD, 0xA5, 0x88, 0x31, 0xC1, 0x0A,
	0xD8, 0x5A, 0x10, 0x1F, 0x41, 0x5C, 0xD9, 0x11, 0x7F, 0xBC, 0xDD, 0xBB, 0x92, 0xAF, 0x1B, 0x8D,
	0x51, 0x5B, 0x6C, 0x6D, 0x72, 0x6A, 0xFF, 0x03, 0x2F, 0x8E, 0xFD, 0xDE, 0x45, 0x37, 0xDB, 0xD5,
	0x6F, 0x4E, 0x53, 0x0D, 0xAB, 0x23, 0x29, 0xC0, 0x60, 0xCA, 0x66, 0x82, 0x2E, 0xE2, 0xF6, 0x1D,
	0xE3, 0xB1, 0x8C, 0xF5, 0x30, 0x32, 0x93, 0xAD, 0x55, 0x1A, 0x34, 0x9B, 0xA4, 0x5D, 0xAE, 0xE0,
	0xA1, 0x15, 0x61, 0xF9, 0xCE, 0xF2, 0xF7, 0xA3, 0xB5, 0x38, 0xC7, 0x40, 0xD2, 0x8A, 0xBF, 0xEA,
	0x9E, 0xC8, 0xC4, 0xA0, 0xE7, 0x02, 0x36, 0x4C, 0x52, 0x27, 0xD3, 0x9F, 0x57, 0x46, 0x00, 0xD4,
	0x87, 0x78, 0x21, 0x01, 0x3B, 0x7C, 0x22, 0x25, 0xA2, 0xD1, 0x58, 0x63, 0x5E, 0x0E, 0x24, 0x1E,
	0x35, 0x9D, 0x56, 0x70, 0x4B, 0x0F, 0xEB, 0xF8, 0x8B, 0xDA, 0x64, 0x71, 0xB2, 0x81, 0x6B, 0x68,
	0xA8, 0x4F, 0x85, 0xE6, 0x19, 0x3C, 0x59, 0x83, 0xBA, 0x17, 0x73, 0xF3, 0xFC, 0xA7, 0x07, 0x47,
	0xA6, 0x3F, 0x8F, 0x75, 0xFA, 0x94, 0xDF, 0x80, 0x95, 0xE8, 0x08, 0xC9, 0xA9, 0x1C, 0xB3, 0xE4,
	0x62, 0xAC, 0xCF, 0xED, 0x43, 0x0B, 0x54, 0x33, 0x7A, 0x98, 0xEF, 0x91, 0xF4, 0x50, 0x42, 0x9C,
	0x99, 0x06, 0x86, 0x49, 0x26, 0x13, 0x44, 0xAA, 0xC3, 0x04, 0xBE, 0x2A, 0x76, 0x9A, 0x67, 0x2B,
	0x05, 0x2C, 0xFB, 0x28, 0xC2, 0x14, 0xB6, 0x16, 0xB7, 0x3D, 0xE1, 0xCC, 0xFE, 0xE9, 0x90, 0xD6
};

/* 4字节无符号数组转无符号long型 */
void four_uCh2uLong(u8* in, u32* out)
{
	int i = 0;
	*out = 0;
	for (i = 0; i < 4; i++)
		*out = ((u32)in[i] << (24 - i * 8)) ^ *out;
}

/* 无符号long型转4字节无符号数组 */
void uLong2four_uCh(u32 in, u8* out)
{
	int i = 0;
	//从32位unsigned long的高位开始取
	for (i = 0; i < 4; i++)
		*(out + i) = (u32)(in >> (24 - i * 8));
}

/* 左移，保留丢弃位放置尾部 */
u32 move(u32 data, int length)
{
	u32 result = 0;
	result = (data << length) ^ (data >> (32 - length));

	return result;
}

/* 秘钥处理函数,先使用Sbox进行非线性变化，再将线性变换L置换为L' */
u32 func_key(u32 input)
{
	int i = 0;
	u32 ulTmp = 0;
	u8 ucIndexList[4] = { 0 };
	u8 ucSboxValueList[4] = { 0 };
	uLong2four_uCh(input, ucIndexList);
	for (i = 0; i < 4; i++)
	{
		ucSboxValueList[i] = TBL_SBOX[ucIndexList[i]];
	}
	four_uCh2uLong(ucSboxValueList, &ulTmp);
	ulTmp = ulTmp ^ move(ulTmp, 13) ^ move(ulTmp, 23);

	return ulTmp;
}

/* 加解密数据处理函数,先使用Sbox进行非线性变化，再进行线性变换L */
u32 func_data(u32 input)
{
	int i = 0;
	u32 ulTmp = 0;
	u8 ucIndexList[4] = { 0 };
	u8 ucSboxValueList[4] = { 0 };
	uLong2four_uCh(input, ucIndexList);
	for (i = 0; i < 4; i++)
	{
		ucSboxValueList[i] = TBL_SBOX[ucIndexList[i]];
	}
	four_uCh2uLong(ucSboxValueList, &ulTmp);
	ulTmp = ulTmp ^ move(ulTmp, 2) ^ move(ulTmp, 10) ^ move(ulTmp, 18) ^ move(ulTmp, 24);

	return ulTmp;
}

/* 加密函数（可以加密任意长度数据，16字节为一次循环，不足部分补0凑齐16字节的整数倍） */
//len:数据长度(任意长度数据) key:密钥（16字节） input:输入的原始数据 output:加密后输出数据
void encode_fun(u8 len, u8* key, u8* input, u8* output)
{
	int i = 0, j = 0;
	u8* p = (u8*)malloc(50);      //定义一个50字节缓存区
	u32 ulKeyTmpList[4] = { 0 };   //存储密钥的u32数据
	u32 ulKeyList[36] = { 0 };     //用于密钥扩展算法与系统参数FK运算后的结果存储
	u32 ulDataList[36] = { 0 };    //用于存放加密数据

	/* 开始生成子秘钥 */
	four_uCh2uLong(key, &(ulKeyTmpList[0]));
	four_uCh2uLong(key + 4, &(ulKeyTmpList[1]));
	four_uCh2uLong(key + 8, &(ulKeyTmpList[2]));
	four_uCh2uLong(key + 12, &(ulKeyTmpList[3]));

	ulKeyList[0] = ulKeyTmpList[0] ^ TBL_SYS_PARAMS[0];
	ulKeyList[1] = ulKeyTmpList[1] ^ TBL_SYS_PARAMS[1];
	ulKeyList[2] = ulKeyTmpList[2] ^ TBL_SYS_PARAMS[2];
	ulKeyList[3] = ulKeyTmpList[3] ^ TBL_SYS_PARAMS[3];

	for (i = 0; i < 32; i++) //32次循环迭代运算
	{
		//5-36为32个子秘钥
		ulKeyList[i + 4] = ulKeyList[i] ^ func_key(ulKeyList[i + 1] ^ ulKeyList[i + 2] ^ ulKeyList[i + 3] ^ TBL_FIX_PARAMS[i]);
	}
	/* 生成32轮32位长子秘钥结束 */

	for (i = 0; i < len; i++)        //将输入数据存放在p缓存区
		*(p + i) = *(input + i);
	for (i = 0; i < 16 - len % 16; i++)//将不足16位补0凑齐16的整数倍
		*(p + len + i) = 0;

	for (j = 0; j < len / 16 + ((len % 16) ? 1 : 0); j++)  //进行循环加密,并将加密后数据保存（以16字节为一次加密，进行循环，即若16字节则进行一次，17字节补0至32字节后进行加密两次，以此类推）
	{
		/*开始处理加密数据*/
		four_uCh2uLong(p + 16 * j, &(ulDataList[0]));
		four_uCh2uLong(p + 16 * j + 4, &(ulDataList[1]));
		four_uCh2uLong(p + 16 * j + 8, &(ulDataList[2]));
		four_uCh2uLong(p + 16 * j + 12, &(ulDataList[3]));
		//加密
		for (i = 0; i < 32; i++)
		{
			ulDataList[i + 4] = ulDataList[i] ^ func_data(ulDataList[i + 1] ^ ulDataList[i + 2] ^ ulDataList[i + 3] ^ ulKeyList[i + 4]);
		}
		/*将加密后数据输出*/
		uLong2four_uCh(ulDataList[35], output + 16 * j);
		uLong2four_uCh(ulDataList[34], output + 16 * j + 4);
		uLong2four_uCh(ulDataList[33], output + 16 * j + 8);
		uLong2four_uCh(ulDataList[32], output + 16 * j + 12);
	}
	free(p);
}

/* 解密函数（与加密函数基本一致，只是秘钥使用的顺序不同，即把钥匙反着用就是解密） */
//len:数据长度 key:密钥 input:输入的加密后数据 output:输出的解密后数据
void decode_fun(u8 len, u8* key, u8* input, u8* output)
{
	int i = 0, j = 0;
	u32 ulKeyTmpList[4] = { 0 };//存储密钥的u32数据
	u32 ulKeyList[36] = { 0 };  //用于密钥扩展算法与系统参数FK运算后的结果存储
	u32 ulDataList[36] = { 0 }; //用于存放加密数据

	/*开始生成子秘钥*/
	four_uCh2uLong(key, &(ulKeyTmpList[0]));
	four_uCh2uLong(key + 4, &(ulKeyTmpList[1]));
	four_uCh2uLong(key + 8, &(ulKeyTmpList[2]));
	four_uCh2uLong(key + 12, &(ulKeyTmpList[3]));

	ulKeyList[0] = ulKeyTmpList[0] ^ TBL_SYS_PARAMS[0];
	ulKeyList[1] = ulKeyTmpList[1] ^ TBL_SYS_PARAMS[1];
	ulKeyList[2] = ulKeyTmpList[2] ^ TBL_SYS_PARAMS[2];
	ulKeyList[3] = ulKeyTmpList[3] ^ TBL_SYS_PARAMS[3];

	for (i = 0; i < 32; i++)             //32次循环迭代运算
	{
		//5-36为32个子秘钥
		ulKeyList[i + 4] = ulKeyList[i] ^ func_key(ulKeyList[i + 1] ^ ulKeyList[i + 2] ^ ulKeyList[i + 3] ^ TBL_FIX_PARAMS[i]);
	}
	/*生成32轮32位长子秘钥结束*/

	for (j = 0; j < len / 16; j++)  //进行循环加密,并将加密后数据保存
	{
		/*开始处理解密数据*/
		four_uCh2uLong(input + 16 * j, &(ulDataList[0]));
		four_uCh2uLong(input + 16 * j + 4, &(ulDataList[1]));
		four_uCh2uLong(input + 16 * j + 8, &(ulDataList[2]));
		four_uCh2uLong(input + 16 * j + 12, &(ulDataList[3]));

		//解密
		for (i = 0; i < 32; i++)
		{
			ulDataList[i + 4] = ulDataList[i] ^ func_data(ulDataList[i + 1] ^ ulDataList[i + 2] ^ ulDataList[i + 3] ^ ulKeyList[35 - i]);//与加密唯一不同的就是轮密钥的使用顺序
		}
		/*将解密后数据输出*/
		uLong2four_uCh(ulDataList[35], output + 16 * j);
		uLong2four_uCh(ulDataList[34], output + 16 * j + 4);
		uLong2four_uCh(ulDataList[33], output + 16 * j + 8);
		uLong2four_uCh(ulDataList[32], output + 16 * j + 12);
	}
}

/* 无符号字符数组转16进制打印 */
void print_hex(u8* data, int len)
{
	int i = 0;
	char alTmp[16] = { '0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f' };
	for (i = 0; i < len; i++)
	{
		printf("%c", alTmp[data[i] / 16]);
		printf("%c", alTmp[data[i] % 16]);
		putchar(' ');
	}
	putchar('\n');
}
/*在主函数中实现任意字节加密与解密，并且结果正确*/
int main(void)
{
	u8 i, len;
	u8 decode_Result[50] = { 0 };    //定义解密输出缓存区
	u8 key[17] = "YesIam_1h3_K1yy1\0"; 	//定义16字节的密钥
	unsigned char encode_Result[48] = {
	0xE4, 0x30, 0x36, 0x5C, 0x3F, 0x5B, 0xFB, 0xAC, 0x60, 0xB3, 0x7D, 0xDB, 0xAE, 0x2A, 0x86, 0xBD,
	0x17, 0x70, 0x3A, 0x4E, 0xE6, 0x43, 0xD4, 0x9B, 0x30, 0x37, 0x8B, 0x0E, 0xB3, 0x40, 0xBA, 0x6B,
	0x2B, 0xDA, 0x42, 0x3C, 0xCC, 0x01, 0x5C, 0x7C, 0x7D, 0x00, 0xC2, 0x64, 0x50, 0x44, 0x09, 0x5D
	};
	len = 48;
	decode_fun(len, key, encode_Result, decode_Result);      //数据解密
	printf("解密后数据：");
	for (i = 0; i < len; i++)
	{
		if (decode_Result[i] >= 16)
		{
			printf("0x%x ", decode_Result[i]);
		}
		else {
			printf("0x0%x ", decode_Result[i]);
		}
	}
	printf("\n转成字符串：%s\n", decode_Result);
	system("pause");
	return 0;
}
```

flag{ab22b1da-88dd-4577-a36b-d409c87e4427}

## Re2

考点：字符串加密混淆，开发者模式检测，跨so调用，魔改sha加密得key，AES查表法，多线程frida检测

### 绕过开发者模式检测

![](./images/13.webp)

首先呢，程序在application里面检测了开发者模式，如果检测到，直接退出程序，所以一来先进行绕过

这里的frida绕过方式也很简单，直接hook这个isDeveloper方法就行，记得用spwan方式启动。

```javascript
Java.perform(function (){
  var start=Java.use("com.example.difficult.start");
  start.isDeveloper.implementation=function (){
    return false;
  }

})
```

### 分析主要逻辑

![](./images/14.webp)

之后呢看程序是加载了四个so以及调用了native层的AAAAA方法进行加密以及判断，输入是42长度，AAAAA方法是在libaaaaa.so里面动态注册的

![](./images/15.webp)

之后分析发现程序一来是调用了一个libenenc.so然后用了enenc方法对程序里面写死的常量进行调用，之后分析调用后的结果发现又被另外加载的so，libshasha.so以及libxxx.so作为方法进行调用。（字符串加密混淆）所以一来呢，我们要知道被调用的是什么函数，才方便后面执行，这里先看看一下调用的是什么方法

查看enenc函数

![](./images/16.webp)

![](./images/17.webp)

这其实是chacha20算法，这里可以本地实现然后自行解密得到调用的方法名，也可以选择直接frida hook得到

```javascript
function enenc(){
	var soname="libenenc.so";
	var base=Module.findBaseAddress(soname);
	if(base) {
		var enenc = base.add(0x00250C8);
		Interceptor.attach(enenc, {
			onEnter: function (args) {
				console.log(args[0]);
				this.arg = args[0];
				console.log("input01", hexdump(this.arg,{length:100}));
			},
			onLeave: function (retval) {
				console.log("retval", hexdump(retval,{length:100}));
				console.log("return args0",  hexdump(this.arg,{length:100}));
			}
		})
	}else{
		setTimeout(enenc, 100);
	}
}
enenc();
```

![](./images/18.webp)

![](./images/19.webp)

得到了后面调用so的函数名

分析一下input

![](./images/20.webp)

后面对输入进行了调用，sub_265E0

![](./images/21.webp)

这是一个AES查表法的实现，查表法的速度优于一般的AES，并没有进行魔改

### KEY以及frida检测

分析出是AES之后可以先找到key

![](./images/22.webp)

顺着AES的key向上找，这里有个赋值key的操作，以及被v17方法调用了，刚刚解密得到的是libshasha.so的OOOneway方法，只不过这里我设置了一个frida检测，如果用户处于frida的状态下。Key就会被赋值为错误的key然后加密得到错误的AES的key

在init_array

![](./images/23.webp)

这里加载了两个线程

![](./images/24.webp)

经典的frida检测

![](./images/25.webp)

另外一个线程是实时监听，从另外一个frida检测得到的结果如果是有frida的痕迹就给初始key赋不同的值

写一个绕过frida检测的脚本

```javascript
function detect(){
	var soname="libaaaa.so";
	var base=Module.findBaseAddress(soname);
	if(base) {
		var enenc = base.add(0x0000027A5C);
		Interceptor.attach(enenc, {
			onEnter: function (args) {
			},
			onLeave: function (retval) {
				retval.replace(0);
				console.log(retval);
			}
		})
	}else{
		setTimeout(detect, 100);
	}
}
detect();
```

绕过之后可以先分析一下调用的是什么方法

![](./images/26.webp)

![](./images/27.webp)

这其实是一个魔改的sha256算法，

调用完之后接着看主要逻辑下面的两个函数

![](./images/28.webp)

![](./images/29.webp)

这里是一个hex转bytes的逻辑

![](./images/30.webp)

这个就是AES的key的初始化逻辑

总结一下，frida检测会替换掉初始key，初始key被魔改sha256进行加密得到的转换成了unsigned char类型作为AES的key

那我们可以在绕过frida检测之后呢直接去hook得到真正的加密用的AES key

那可以直接hook掉sub_260A0函数的参数就可以拿到key了

```javascript
function ooway(){
	var soname="libaaaa.so";
	var base=Module.findBaseAddress(soname);
	var arry=[];
	if(base) {
		var enenc = base.add(0x000000260A0);
		Interceptor.attach(enenc, {
			onEnter: function (args) {
				console.log(args[0]);
				console.log("input",hexdump(args[0],{length:100}));
				for(var i=0;i<32;i++){
					arry.push(args[0].add(i).readU8());
				}
				console.log("Array:", arry);
			},
			onLeave: function (retval) {

			}
		})
	}else{
		setTimeout(ooway, 100);
	}
}
ooway();
```

![](./images/31.webp)

得到key之后对输入进行AES加密，之后的结果被前面解密出的XXX方法调用进行了第二次加密

![](./images/32.webp)

###

![](./images/33.webp)

这个可以看出只是一个简单的异或循环，密钥没有反编译出来。看汇编能看到

![](./images/34.webp)

### 总结

整个加密流程就这样，先对输入进行AES加密，之后调用so进行了一个简单的异或操作，完整解密脚本如下

```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

flag=bytearray([0x82, 0x4A, 0x5D, 0x1B, 0xDE, 0x38, 0x92, 0xDA, 0x88, 0xF5, 0xED, 0xE5, 0xC3, 0xAE, 0x0C, 0x2F, 0xB0, 0x93, 0xA0, 0x67, 0xE3, 0xDD, 0xAD, 0x70, 0xD3, 0xD4, 0xCC, 0x4F, 0xDF, 0xA1, 0x6A, 0xDB, 0x32, 0x64, 0x36, 0x6A, 0xA4, 0xE5, 0x22, 0xC6, 0xB8, 0x53, 0xF5, 0x83, 0xA2, 0xC8, 0x98, 0x46])
key=b"mysecret"
for i in range(len(flag)):
    flag[i]^=key[i%len(key)]

AESkey=bytearray([123,81,127,249,72,80,211,229,93,42,192,26,108,112,200,224,110,135,250,68,224,243,81,112,233,190,215,69,249,82,104,151])#hook得到的密钥

cipher=AES.new(AESkey,AES.MODE_ECB)
input=cipher.decrypt(bytes(flag))
input = unpad(input, AES.block_size)
print(input.decode('utf-8',errors='ignore'))
```

最终flag是

flag{f6ce23ac-f554-4c57-9004-3075845be121}
