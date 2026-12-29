---
title: TGCTF
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/9e6b
published_at: '2025-04-14'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'Base64经过分析发现就是一个魔改的base64变表，直接解密 #include <stdio.h>#include <string.h>#include <stdlib.h>// 自定义的 Base64 映射表（实际使用前
  64 个字符有效）unsigned char custom_map[] = "GLp/+Wn...'
license: 版权归原作者所有
content_hash: sha256:151b7ab1f7961ef836e1bc61be3864e6cc398c3520f930686c10da100e91f172
---

> **原文标题**：TGCTF
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/9e6b>
> **发布日期**：2025-04-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Base64

经过分析发现就是一个魔改的base64变表，直接解密

```c
#include <stdio.h>
#include <string.h>
#include <stdlib.h>

// 自定义的 Base64 映射表（实际使用前 64 个字符有效）
unsigned char custom_map[] = "GLp/+Wn7uqX8FQ2JDR1c0M6U53sjBwyxglmrCVdSThAfEOvPHaYZNzo4ktK9iebI";

// 对于魔改版，编码时的偏移量
#define ENCODE_OFFSET 24
// 解码时要恢复的偏移量 (64 - ENCODE_OFFSET) = 40
#define DECODE_OFFSET 40

// 魔改版 Base64 加密函数
unsigned char* custom_base64_encode(const char* str0)
{
    unsigned char* str = (unsigned char*)str0;    //转为unsigned char，便于位操作
    long str_len = strlen((const char*)str);
    long flag;                // 用于标识余数情况
    long len;                 // 加密后的字符串长度（不含结尾的'\0'）

    // 判断余数情况，并计算输出长度
    switch (str_len % 3)
    {
        case 0: flag = 0; len = str_len / 3 * 4; break;
        case 1: flag = 1; len = (str_len / 3 + 1) * 4; break;
        case 2: flag = 2; len = (str_len / 3 + 1) * 4; break;
    }

    unsigned char* res = (unsigned char*)malloc(len + 1);
    if (!res) return NULL;

    int i = 0, j = 0;
    // 处理整组，每3个字节生成4个6位数
    for (; j < str_len - flag; j += 3, i += 4)
    {
        unsigned char a = str[j];
        unsigned char b = str[j + 1];
        unsigned char c = str[j + 2];

        // 分别得到四个6位值
        unsigned char index0 = a >> 2;
        unsigned char index1 = ((a & 0x3) << 4) | (b >> 4);
        unsigned char index2 = ((b & 0xF) << 2) | (c >> 6);
        unsigned char index3 = c & 0x3F;

        // 对每个6位值加上偏移后取模64，然后查映射表
        res[i] = custom_map[(index0 + ENCODE_OFFSET) < 64 ? (index0 + ENCODE_OFFSET) : (index0 + ENCODE_OFFSET - 64)];
        res[i + 1] = custom_map[(index1 + ENCODE_OFFSET) < 64 ? (index1 + ENCODE_OFFSET) : (index1 + ENCODE_OFFSET - 64)];
        res[i + 2] = custom_map[(index2 + ENCODE_OFFSET) < 64 ? (index2 + ENCODE_OFFSET) : (index2 + ENCODE_OFFSET - 64)];
        res[i + 3] = custom_map[(index3 + ENCODE_OFFSET) < 64 ? (index3 + ENCODE_OFFSET) : (index3 + ENCODE_OFFSET - 64)];
    }

    // 处理最后不足3字节的情况
    switch (flag)
    {
        case 0:
            break;
        case 1: {
            // 仅有1字节：取高6位，并补 '='
            unsigned char a = str[str_len - 1];
            unsigned char index0 = a >> 2;
            unsigned char index1 = (a & 0x3) << 4; // 低位自动补0

            res[len - 4] = custom_map[(index0 + ENCODE_OFFSET) < 64 ? (index0 + ENCODE_OFFSET) : (index0 + ENCODE_OFFSET - 64)];
            res[len - 3] = custom_map[(index1 + ENCODE_OFFSET) < 64 ? (index1 + ENCODE_OFFSET) : (index1 + ENCODE_OFFSET - 64)];
            res[len - 2] = '=';
            res[len - 1] = '=';
            break;
        }
        case 2: {
            // 有2字节：取高6位、及剩下部分补位
            unsigned char a = str[str_len - 2];
            unsigned char b = str[str_len - 1];
            unsigned char index0 = a >> 2;
            unsigned char index1 = ((a & 0x3) << 4) | (b >> 4);
            unsigned char index2 = (b & 0xF) << 2;

            res[len - 4] = custom_map[(index0 + ENCODE_OFFSET) < 64 ? (index0 + ENCODE_OFFSET) : (index0 + ENCODE_OFFSET - 64)];
            res[len - 3] = custom_map[(index1 + ENCODE_OFFSET) < 64 ? (index1 + ENCODE_OFFSET) : (index1 + ENCODE_OFFSET - 64)];
            res[len - 2] = custom_map[(index2 + ENCODE_OFFSET) < 64 ? (index2 + ENCODE_OFFSET) : (index2 + ENCODE_OFFSET - 64)];
            res[len - 1] = '=';
        break;
    }
    }

    res[len] = '\0';
    return res;
}

// 用于在自定义映射表中查找字符对应的下标
unsigned char findCustomPos(unsigned char c)
{
    int i;
    int tableLen = 64; // 自定义映射表中有效字符长度是64个
    for (i = 0; i < tableLen; i++)
    {
        if (custom_map[i] == c)
            return i;
    }
    return 0; // 若找不到返回0（或考虑报错处理）
}

// 魔改版 Base64 解密函数
unsigned char* custom_base64_decode(const char* code0)
{
    unsigned char* code = (unsigned char*)code0;
    long len = strlen((const char*)code);
    long flag = 0;  // 标志 '=' 的个数
    long str_len;   // 解密后原始数据长度

    // 根据结尾 '=' 确定数据真实长度
    if (code[len - 1] == '=')
    {
        if (code[len - 2] == '=')
        {
            flag = 1;
            str_len = len / 4 * 3 - 2;
        }
        else
        {
            flag = 2;
            str_len = len / 4 * 3 - 1;
        }
    }
    else
    {
        str_len = len / 4 * 3;
    }

    unsigned char* res = (unsigned char*)malloc(str_len + 1);
    if (!res) return NULL;

    int i = 0, j = 0;
    // 解密整组数据（每4字符解出3字节）
    for (; i < len - 4; i += 4, j += 3)
    {
        // 从自定义映射表中查找字符对应的“魔改后”索引
        unsigned char e0 = findCustomPos(code[i]);
        unsigned char e1 = findCustomPos(code[i + 1]);
        unsigned char e2 = findCustomPos(code[i + 2]);
        unsigned char e3 = findCustomPos(code[i + 3]);

        // 还原为原始 Base64 的 6 位数值：
        // 原始值 = (魔改值 + DECODE_OFFSET) mod 64
        unsigned char index0 = (e0 + DECODE_OFFSET) < 64 ? (e0 + DECODE_OFFSET) : (e0 + DECODE_OFFSET - 64);
        unsigned char index1 = (e1 + DECODE_OFFSET) < 64 ? (e1 + DECODE_OFFSET) : (e1 + DECODE_OFFSET - 64);
        unsigned char index2 = (e2 + DECODE_OFFSET) < 64 ? (e2 + DECODE_OFFSET) : (e2 + DECODE_OFFSET - 64);
        unsigned char index3 = (e3 + DECODE_OFFSET) < 64 ? (e3 + DECODE_OFFSET) : (e3 + DECODE_OFFSET - 64);

        // 利用还原后的 6 位数值合成原始3个字节
        res[j] = (index0 << 2) | (index1 >> 4);
        res[j + 1] = ((index1 & 0xF) << 4) | (index2 >> 2);
        res[j + 2] = ((index2 & 0x3) << 6) | index3;
    }

    // 处理最后不完整的4字符情况
    if (flag == 1) // 最后有2个 '='
    {
        unsigned char e0 = findCustomPos(code[len - 4]);
        unsigned char e1 = findCustomPos(code[len - 3]);
        unsigned char index0 = (e0 + DECODE_OFFSET) < 64 ? (e0 + DECODE_OFFSET) : (e0 + DECODE_OFFSET - 64);
        unsigned char index1 = (e1 + DECODE_OFFSET) < 64 ? (e1 + DECODE_OFFSET) : (e1 + DECODE_OFFSET - 64);
        res[str_len - 1] = (index0 << 2) | (index1 >> 4);
    }
    else if (flag == 2) // 最后有1个 '='
    {
        unsigned char e0 = findCustomPos(code[len - 4]);
        unsigned char e1 = findCustomPos(code[len - 3]);
        unsigned char e2 = findCustomPos(code[len - 2]);
        unsigned char index0 = (e0 + DECODE_OFFSET) < 64 ? (e0 + DECODE_OFFSET) : (e0 + DECODE_OFFSET - 64);
        unsigned char index1 = (e1 + DECODE_OFFSET) < 64 ? (e1 + DECODE_OFFSET) : (e1 + DECODE_OFFSET - 64);
        unsigned char index2 = (e2 + DECODE_OFFSET) < 64 ? (e2 + DECODE_OFFSET) : (e2 + DECODE_OFFSET - 64);
        res[str_len - 2] = (index0 << 2) | (index1 >> 4);
        res[str_len - 1] = ((index1 & 0xF) << 4) | (index2 >> 2);
    }

    res[str_len] = '\0';
    return res;
}

int main()
{
    char str[100]="AwLdOEVEhIWtajB2CbCWCbTRVsFFC8hirfiXC9gWH9HQayCJVbB8CIF=";
    int flag;

        unsigned char* dec = custom_base64_decode(str);
        if (dec) {
            printf("解密后的字符串是: %s\n", dec);
            free(dec);
        }

    return 0;
}
```

### Xtea

![](./images/01.webp)

一个附件txt，txt里面的是一个值，经过题目提示misc，猜测这个解压密码就是delta

![](./images/02.webp)

发现密钥就是伪随机数，只不过前面有一个反调试给个假种子

![](./images/03.webp)

注意到这里的步进是1，一般的xtea步进是2，每次进一组，这里的一组有一个数是重复的了，所以解密的时候需要逆向（md，当时卡了一会）

![](./images/04.webp)

这里就是一个普通的xtea了

```c
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>

// 加密函数（不变）
void encrypt(unsigned int num_rounds, uint32_t v[2], uint32_t const key[4]) {
    unsigned int i;
    uint32_t v0 = v[0], v1 = v[1], sum = 0, delta = 0x9E3779B9;
    for (i = 0; i < num_rounds; i++) {
        v0 += (((v1 << 4) ^ (v1 >> 5)) + v1) ^ (sum + key[sum & 3]);
        sum -= delta;
        v1 += (((v0 << 4) ^ (v0 >> 5)) + v0) ^ (sum + key[(sum >> 11) & 3]);
    }
    v[0] = v0;
    v[1] = v1;
}

// 修正后的解密函数
// 注意：加密中 sum 初始为 0，每轮执行 sum -= delta，故解密时应初始化为 -delta * num_rounds
// 解密时，每轮先还原 v1，然后将 sum 逆向回退（加上 delta），再还原 v0
void decrypt(unsigned int num_rounds, uint32_t v[2], uint32_t const key[4]) {
    unsigned int i;
    uint32_t delta = 0x9E3779B9;
    // 无符号运算，自动做模 2^32 计算
    uint32_t sum = (uint32_t)(0 - (delta * num_rounds));
    uint32_t v0 = v[0], v1 = v[1];
    for (i = 0; i < num_rounds; i++) {
        v1 -= (((v0 << 4) ^ (v0 >> 5)) + v0) ^ (sum + key[(sum >> 11) & 3]);
        sum += delta;  // 改为加 delta 以逆转加密时的减 delta
        v0 -= (((v1 << 4) ^ (v1 >> 5)) + v1) ^ (sum + key[sum & 3]);
    }
    v[0] = v0;
    v[1] = v1;
}

int main(void)
{
    // v 为加解密的数据：8 个 32 位数字，总共 32 字节
    uint32_t v[8] = {
        0x8CCB2324, 0x09A7741A, 0xFB3C678D, 0xF6083A79,
        0xF1CC241B, 0x39FA59F2, 0xF2ABE1CC, 0x17189F72
    };

    // 固定密钥（确保与加密时一致）
    uint32_t k[4];
    int n = sizeof(v) / sizeof(uint32_t);
    srand(0x7E8u);
    for (int i = 0; i < 4; ++i)
        k[i] = rand();

    unsigned int r = 32;  // 轮数
    unsigned int temp[2];

    // 如果你已经有加密后的数据，并且需要解密，把之前的加密部分注释掉。
    // 此处我们直接对加密后的数据进行解密处理
    // 注意：因为加密是以链式方式进行的，解密必须从最后一个区块开始逆序还原
    for (int i = 6; i >= 0; i--) {
        temp[0] = v[i];
        temp[1] = v[i + 1];
        decrypt(r, temp, k);
        v[i] = temp[0];
        v[i + 1] = temp[1];
    }

    // 输出解密后的数据
    printf("解密后的数据：0x%x 0x%x\n", v[0], v[1]);

    // 输出解密内容（假设与IDA显示的格式相同，这里使用大端字节序输出）
    for (int i = 0; i < n; i++) {
        for (int j = (sizeof(uint32_t) / sizeof(uint8_t)) - 1; j >= 0; j--) {
            printf("%c", (v[i] >> (j * 8)) & 0xFF);
        }
    }
    printf("\n");

    return 0;
}
```

### 水果忍者

直接找源代码的判断逻辑

![](./images/05.webp)

![](./images/06.webp)

发现是AES，这里直接解密就可以了

### 蛇的本命年

```python
# uncompyle6 version 3.7.4
# Python bytecode 3.8 (3413)
# Decompiled from: Python 3.8.10 (tags/v3.8.10:3d8993a, May  3 2021, 11:48:03) [MSC v.1928 64 bit (AMD64)]
# Embedded file name: output.py
from collections import Counter
print('Welcome to HZNUCTF!!!')
print('Plz input the flag:')
ooo0oOoooOOO0 = input()
oOO0OoOoo000 = Counter(ooo0oOoooOOO0)
O0o00 = ''.join((str(oOO0OoOoo000[oOooo0OOO]) for oOooo0OOO in ooo0oOoooOOO0))
print('ans1: ', end='')
print(O0o00)
#HZNUCTF{}
if O0o00 != '111111116257645365477364777645752361':
    print('wrong_wrong!!!')
    exit(1)
iiIII = ''
for oOooo0OOO in ooo0oOoooOOO0:
    if oOO0OoOoo000[oOooo0OOO] > 0:
        iiIII += oOooo0OOO + str(oOO0OoOoo000[oOooo0OOO])
        oOO0OoOoo000[oOooo0OOO] = 0
    else:
        i11i1Iii1I1 = [ord(oOooo0OOO) for oOooo0OOO in iiIII]
        ii1iIi1i11i = [
         7 * i11i1Iii1I1[0] == 504,
         9 * i11i1Iii1I1[0] - 5 * i11i1Iii1I1[1] == 403,
         2 * i11i1Iii1I1[0] - 5 * i11i1Iii1I1[1] + 10 * i11i1Iii1I1[2] == 799,
         3 * i11i1Iii1I1[0] + 8 * i11i1Iii1I1[1] + 15 * i11i1Iii1I1[2] + 20 * i11i1Iii1I1[3] == 2938,
         5 * i11i1Iii1I1[0] + 15 * i11i1Iii1I1[1] + 20 * i11i1Iii1I1[2] - 19 * i11i1Iii1I1[3] + 1 * i11i1Iii1I1[4] == 2042,
         7 * i11i1Iii1I1[0] + 1 * i11i1Iii1I1[1] + 9 * i11i1Iii1I1[2] - 11 * i11i1Iii1I1[3] + 2 * i11i1Iii1I1[4] + 5 * i11i1Iii1I1[5] == 1225,
         11 * i11i1Iii1I1[0] + 22 * i11i1Iii1I1[1] + 33 * i11i1Iii1I1[2] + 44 * i11i1Iii1I1[3] + 55 * i11i1Iii1I1[4] + 66 * i11i1Iii1I1[5] - 77 * i11i1Iii1I1[6] == 7975,
         21 * i11i1Iii1I1[0] + 23 * i11i1Iii1I1[1] + 3 * i11i1Iii1I1[2] + 24 * i11i1Iii1I1[3] - 55 * i11i1Iii1I1[4] + 6 * i11i1Iii1I1[5] - 7 * i11i1Iii1I1[6] + 15 * i11i1Iii1I1[7] == 229,
         2 * i11i1Iii1I1[0] + 26 * i11i1Iii1I1[1] + 13 * i11i1Iii1I1[2] + 0 * i11i1Iii1I1[3] - 65 * i11i1Iii1I1[4] + 15 * i11i1Iii1I1[5] + 29 * i11i1Iii1I1[6] + 1 * i11i1Iii1I1[7] + 20 * i11i1Iii1I1[8] == 2107,
         10 * i11i1Iii1I1[0] + 7 * i11i1Iii1I1[1] + -9 * i11i1Iii1I1[2] + 6 * i11i1Iii1I1[3] + 7 * i11i1Iii1I1[4] + 1 * i11i1Iii1I1[5] + 22 * i11i1Iii1I1[6] + 21 * i11i1Iii1I1[7] - 22 * i11i1Iii1I1[8] + 30 * i11i1Iii1I1[9] == 4037,
         15 * i11i1Iii1I1[0] + 59 * i11i1Iii1I1[1] + 56 * i11i1Iii1I1[2] + 66 * i11i1Iii1I1[3] + 7 * i11i1Iii1I1[4] + 1 * i11i1Iii1I1[5] - 122 * i11i1Iii1I1[6] + 21 * i11i1Iii1I1[7] + 32 * i11i1Iii1I1[8] + 3 * i11i1Iii1I1[9] - 10 * i11i1Iii1I1[10] == 4950,
         13 * i11i1Iii1I1[0] + 66 * i11i1Iii1I1[1] + 29 * i11i1Iii1I1[2] + 39 * i11i1Iii1I1[3] - 33 * i11i1Iii1I1[4] + 13 * i11i1Iii1I1[5] - 2 * i11i1Iii1I1[6] + 42 * i11i1Iii1I1[7] + 62 * i11i1Iii1I1[8] + 1 * i11i1Iii1I1[9] - 10 * i11i1Iii1I1[10] + 11 * i11i1Iii1I1[11] == 12544,
         23 * i11i1Iii1I1[0] + 6 * i11i1Iii1I1[1] + 29 * i11i1Iii1I1[2] + 3 * i11i1Iii1I1[3] - 3 * i11i1Iii1I1[4] + 63 * i11i1Iii1I1[5] - 25 * i11i1Iii1I1[6] + 2 * i11i1Iii1I1[7] + 32 * i11i1Iii1I1[8] + 1 * i11i1Iii1I1[9] - 10 * i11i1Iii1I1[10] + 11 * i11i1Iii1I1[11] - 12 * i11i1Iii1I1[12] == 6585,
         223 * i11i1Iii1I1[0] + 6 * i11i1Iii1I1[1] - 29 * i11i1Iii1I1[2] - 53 * i11i1Iii1I1[3] - 3 * i11i1Iii1I1[4] + 3 * i11i1Iii1I1[5] - 65 * i11i1Iii1I1[6] + 0 * i11i1Iii1I1[7] + 36 * i11i1Iii1I1[8] + 1 * i11i1Iii1I1[9] - 15 * i11i1Iii1I1[10] + 16 * i11i1Iii1I1[11] - 18 * i11i1Iii1I1[12] + 13 * i11i1Iii1I1[13] == 6893,
         29 * i11i1Iii1I1[0] + 13 * i11i1Iii1I1[1] - 9 * i11i1Iii1I1[2] - 93 * i11i1Iii1I1[3] + 33 * i11i1Iii1I1[4] + 6 * i11i1Iii1I1[5] + 65 * i11i1Iii1I1[6] + 1 * i11i1Iii1I1[7] - 36 * i11i1Iii1I1[8] + 0 * i11i1Iii1I1[9] - 16 * i11i1Iii1I1[10] + 96 * i11i1Iii1I1[11] - 68 * i11i1Iii1I1[12] + 33 * i11i1Iii1I1[13] - 14 * i11i1Iii1I1[14] == 1883,
         69 * i11i1Iii1I1[0] + 77 * i11i1Iii1I1[1] - 93 * i11i1Iii1I1[2] - 12 * i11i1Iii1I1[3] + 0 * i11i1Iii1I1[4] + 0 * i11i1Iii1I1[5] + 1 * i11i1Iii1I1[6] + 16 * i11i1Iii1I1[7] + 36 * i11i1Iii1I1[8] + 6 * i11i1Iii1I1[9] + 19 * i11i1Iii1I1[10] + 66 * i11i1Iii1I1[11] - 8 * i11i1Iii1I1[12] + 38 * i11i1Iii1I1[13] - 16 * i11i1Iii1I1[14] + 15 * i11i1Iii1I1[15] == 8257,
         23 * i11i1Iii1I1[0] + 2 * i11i1Iii1I1[1] - 3 * i11i1Iii1I1[2] - 11 * i11i1Iii1I1[3] + 12 * i11i1Iii1I1[4] + 24 * i11i1Iii1I1[5] + 1 * i11i1Iii1I1[6] + 6 * i11i1Iii1I1[7] + 14 * i11i1Iii1I1[8] - 0 * i11i1Iii1I1[9] + 1 * i11i1Iii1I1[10] + 68 * i11i1Iii1I1[11] - 18 * i11i1Iii1I1[12] + 68 * i11i1Iii1I1[13] - 26 * i11i1Iii1I1[14] + 15 * i11i1Iii1I1[15] - 16 * i11i1Iii1I1[16] == 5847,
         24 * i11i1Iii1I1[0] + 0 * i11i1Iii1I1[1] - 1 * i11i1Iii1I1[2] - 15 * i11i1Iii1I1[3] + 13 * i11i1Iii1I1[4] + 4 * i11i1Iii1I1[5] + 16 * i11i1Iii1I1[6] + 67 * i11i1Iii1I1[7] + 146 * i11i1Iii1I1[8] - 50 * i11i1Iii1I1[9] + 16 * i11i1Iii1I1[10] + 6 * i11i1Iii1I1[11] - 1 * i11i1Iii1I1[12] + 69 * i11i1Iii1I1[13] - 27 * i11i1Iii1I1[14] + 45 * i11i1Iii1I1[15] - 6 * i11i1Iii1I1[16] + 17 * i11i1Iii1I1[17] == 18257,
         25 * i11i1Iii1I1[0] + 26 * i11i1Iii1I1[1] - 89 * i11i1Iii1I1[2] + 16 * i11i1Iii1I1[3] + 19 * i11i1Iii1I1[4] + 44 * i11i1Iii1I1[5] + 36 * i11i1Iii1I1[6] + 66 * i11i1Iii1I1[7] - 150 * i11i1Iii1I1[8] - 250 * i11i1Iii1I1[9] + 166 * i11i1Iii1I1[10] + 126 * i11i1Iii1I1[11] - 11 * i11i1Iii1I1[12] + 690 * i11i1Iii1I1[13] - 207 * i11i1Iii1I1[14] + 46 * i11i1Iii1I1[15] + 6 * i11i1Iii1I1[16] + 7 * i11i1Iii1I1[17] - 18 * i11i1Iii1I1[18] == 12591,
         5 * i11i1Iii1I1[0] + 26 * i11i1Iii1I1[1] + 8 * i11i1Iii1I1[2] + 160 * i11i1Iii1I1[3] + 9 * i11i1Iii1I1[4] - 4 * i11i1Iii1I1[5] + 36 * i11i1Iii1I1[6] + 6 * i11i1Iii1I1[7] - 15 * i11i1Iii1I1[8] - 20 * i11i1Iii1I1[9] + 66 * i11i1Iii1I1[10] + 16 * i11i1Iii1I1[11] - 1 * i11i1Iii1I1[12] + 690 * i11i1Iii1I1[13] - 20 * i11i1Iii1I1[14] + 46 * i11i1Iii1I1[15] + 6 * i11i1Iii1I1[16] + 7 * i11i1Iii1I1[17] - 18 * i11i1Iii1I1[18] + 19 * i11i1Iii1I1[19] == 52041,
         29 * i11i1Iii1I1[0] - 26 * i11i1Iii1I1[1] + 0 * i11i1Iii1I1[2] + 60 * i11i1Iii1I1[3] + 90 * i11i1Iii1I1[4] - 4 * i11i1Iii1I1[5] + 6 * i11i1Iii1I1[6] + 6 * i11i1Iii1I1[7] - 16 * i11i1Iii1I1[8] - 21 * i11i1Iii1I1[9] + 69 * i11i1Iii1I1[10] + 6 * i11i1Iii1I1[11] - 12 * i11i1Iii1I1[12] + 69 * i11i1Iii1I1[13] - 20 * i11i1Iii1I1[14] - 46 * i11i1Iii1I1[15] + 65 * i11i1Iii1I1[16] + 0 * i11i1Iii1I1[17] - 1 * i11i1Iii1I1[18] + 39 * i11i1Iii1I1[19] - 20 * i11i1Iii1I1[20] == 20253,
         45 * i11i1Iii1I1[0] - 56 * i11i1Iii1I1[1] + 10 * i11i1Iii1I1[2] + 650 * i11i1Iii1I1[3] - 900 * i11i1Iii1I1[4] + 44 * i11i1Iii1I1[5] + 66 * i11i1Iii1I1[6] - 6 * i11i1Iii1I1[7] - 6 * i11i1Iii1I1[8] - 21 * i11i1Iii1I1[9] + 9 * i11i1Iii1I1[10] - 6 * i11i1Iii1I1[11] - 12 * i11i1Iii1I1[12] + 69 * i11i1Iii1I1[13] - 2 * i11i1Iii1I1[14] - 406 * i11i1Iii1I1[15] + 651 * i11i1Iii1I1[16] + 2 * i11i1Iii1I1[17] - 10 * i11i1Iii1I1[18] + 69 * i11i1Iii1I1[19] - 0 * i11i1Iii1I1[20] + 21 * i11i1Iii1I1[21] == 18768,
         555 * i11i1Iii1I1[0] - 6666 * i11i1Iii1I1[1] + 70 * i11i1Iii1I1[2] + 510 * i11i1Iii1I1[3] - 90 * i11i1Iii1I1[4] + 499 * i11i1Iii1I1[5] + 66 * i11i1Iii1I1[6] - 66 * i11i1Iii1I1[7] - 610 * i11i1Iii1I1[8] - 221 * i11i1Iii1I1[9] + 9 * i11i1Iii1I1[10] - 23 * i11i1Iii1I1[11] - 102 * i11i1Iii1I1[12] + 6 * i11i1Iii1I1[13] + 2050 * i11i1Iii1I1[14] - 406 * i11i1Iii1I1[15] + 665 * i11i1Iii1I1[16] + 333 * i11i1Iii1I1[17] + 100 * i11i1Iii1I1[18] + 609 * i11i1Iii1I1[19] + 777 * i11i1Iii1I1[20] + 201 * i11i1Iii1I1[21] - 22 * i11i1Iii1I1[22] == 111844,
         1 * i11i1Iii1I1[0] - 22 * i11i1Iii1I1[1] + 333 * i11i1Iii1I1[2] + 4444 * i11i1Iii1I1[3] - 5555 * i11i1Iii1I1[4] + 6666 * i11i1Iii1I1[5] - 666 * i11i1Iii1I1[6] + 676 * i11i1Iii1I1[7] - 660 * i11i1Iii1I1[8] - 22 * i11i1Iii1I1[9] + 9 * i11i1Iii1I1[10] - 73 * i11i1Iii1I1[11] - 107 * i11i1Iii1I1[12] + 6 * i11i1Iii1I1[13] + 250 * i11i1Iii1I1[14] - 6 * i11i1Iii1I1[15] + 65 * i11i1Iii1I1[16] + 39 * i11i1Iii1I1[17] + 10 * i11i1Iii1I1[18] + 69 * i11i1Iii1I1[19] + 777 * i11i1Iii1I1[20] + 201 * i11i1Iii1I1[21] - 2 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] == 159029,
         520 * i11i1Iii1I1[0] - 222 * i11i1Iii1I1[1] + 333 * i11i1Iii1I1[2] + 4 * i11i1Iii1I1[3] - 56655 * i11i1Iii1I1[4] + 6666 * i11i1Iii1I1[5] + 666 * i11i1Iii1I1[6] + 66 * i11i1Iii1I1[7] - 60 * i11i1Iii1I1[8] - 220 * i11i1Iii1I1[9] + 99 * i11i1Iii1I1[10] + 73 * i11i1Iii1I1[11] + 1007 * i11i1Iii1I1[12] + 7777 * i11i1Iii1I1[13] + 2500 * i11i1Iii1I1[14] + 6666 * i11i1Iii1I1[15] + 605 * i11i1Iii1I1[16] + 390 * i11i1Iii1I1[17] + 100 * i11i1Iii1I1[18] + 609 * i11i1Iii1I1[19] + 99999 * i11i1Iii1I1[20] + 210 * i11i1Iii1I1[21] + 232 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] - 24 * i11i1Iii1I1[24] == 2762025,
         1323 * i11i1Iii1I1[0] - 22 * i11i1Iii1I1[1] + 333 * i11i1Iii1I1[2] + 4 * i11i1Iii1I1[3] - 55 * i11i1Iii1I1[4] + 666 * i11i1Iii1I1[5] + 666 * i11i1Iii1I1[6] + 66 * i11i1Iii1I1[7] - 660 * i11i1Iii1I1[8] - 220 * i11i1Iii1I1[9] + 99 * i11i1Iii1I1[10] + 3 * i11i1Iii1I1[11] + 100 * i11i1Iii1I1[12] + 777 * i11i1Iii1I1[13] + 2500 * i11i1Iii1I1[14] + 6666 * i11i1Iii1I1[15] + 605 * i11i1Iii1I1[16] + 390 * i11i1Iii1I1[17] + 100 * i11i1Iii1I1[18] + 609 * i11i1Iii1I1[19] + 9999 * i11i1Iii1I1[20] + 210 * i11i1Iii1I1[21] + 232 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] - 24 * i11i1Iii1I1[24] + 25 * i11i1Iii1I1[25] == 1551621,
         777 * i11i1Iii1I1[0] - 22 * i11i1Iii1I1[1] + 6969 * i11i1Iii1I1[2] + 4 * i11i1Iii1I1[3] - 55 * i11i1Iii1I1[4] + 666 * i11i1Iii1I1[5] - 6 * i11i1Iii1I1[6] + 96 * i11i1Iii1I1[7] - 60 * i11i1Iii1I1[8] - 220 * i11i1Iii1I1[9] + 99 * i11i1Iii1I1[10] + 3 * i11i1Iii1I1[11] + 100 * i11i1Iii1I1[12] + 777 * i11i1Iii1I1[13] + 250 * i11i1Iii1I1[14] + 666 * i11i1Iii1I1[15] + 65 * i11i1Iii1I1[16] + 90 * i11i1Iii1I1[17] + 100 * i11i1Iii1I1[18] + 609 * i11i1Iii1I1[19] + 999 * i11i1Iii1I1[20] + 21 * i11i1Iii1I1[21] + 232 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] - 24 * i11i1Iii1I1[24] + 25 * i11i1Iii1I1[25] - 26 * i11i1Iii1I1[26] == 948348,
         97 * i11i1Iii1I1[0] - 22 * i11i1Iii1I1[1] + 6969 * i11i1Iii1I1[2] + 4 * i11i1Iii1I1[3] - 56 * i11i1Iii1I1[4] + 96 * i11i1Iii1I1[5] - 6 * i11i1Iii1I1[6] + 96 * i11i1Iii1I1[7] - 60 * i11i1Iii1I1[8] - 20 * i11i1Iii1I1[9] + 99 * i11i1Iii1I1[10] + 3 * i11i1Iii1I1[11] + 10 * i11i1Iii1I1[12] + 707 * i11i1Iii1I1[13] + 250 * i11i1Iii1I1[14] + 666 * i11i1Iii1I1[15] + -9 * i11i1Iii1I1[16] + 90 * i11i1Iii1I1[17] + -2 * i11i1Iii1I1[18] + 609 * i11i1Iii1I1[19] + 0 * i11i1Iii1I1[20] + 21 * i11i1Iii1I1[21] + 2 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] - 24 * i11i1Iii1I1[24] + 25 * i11i1Iii1I1[25] - 26 * i11i1Iii1I1[26] + 27 * i11i1Iii1I1[27] == 777044,
         177 * i11i1Iii1I1[0] - 22 * i11i1Iii1I1[1] + 699 * i11i1Iii1I1[2] + 64 * i11i1Iii1I1[3] - 56 * i11i1Iii1I1[4] - 96 * i11i1Iii1I1[5] - 66 * i11i1Iii1I1[6] + 96 * i11i1Iii1I1[7] - 60 * i11i1Iii1I1[8] - 20 * i11i1Iii1I1[9] + 99 * i11i1Iii1I1[10] + 3 * i11i1Iii1I1[11] + 10 * i11i1Iii1I1[12] + 707 * i11i1Iii1I1[13] + 250 * i11i1Iii1I1[14] + 666 * i11i1Iii1I1[15] + -9 * i11i1Iii1I1[16] + 0 * i11i1Iii1I1[17] + -2 * i11i1Iii1I1[18] + 69 * i11i1Iii1I1[19] + 0 * i11i1Iii1I1[20] + 21 * i11i1Iii1I1[21] + 222 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] - 224 * i11i1Iii1I1[24] + 25 * i11i1Iii1I1[25] - 26 * i11i1Iii1I1[26] + 27 * i11i1Iii1I1[27] - 28 * i11i1Iii1I1[28] == 185016,
         77 * i11i1Iii1I1[0] - 2 * i11i1Iii1I1[1] + 6 * i11i1Iii1I1[2] + 6 * i11i1Iii1I1[3] - 96 * i11i1Iii1I1[4] - 9 * i11i1Iii1I1[5] - 6 * i11i1Iii1I1[6] + 96 * i11i1Iii1I1[7] - 0 * i11i1Iii1I1[8] - 20 * i11i1Iii1I1[9] + 99 * i11i1Iii1I1[10] + 3 * i11i1Iii1I1[11] + 10 * i11i1Iii1I1[12] + 707 * i11i1Iii1I1[13] + 250 * i11i1Iii1I1[14] + 666 * i11i1Iii1I1[15] + -9 * i11i1Iii1I1[16] + 0 * i11i1Iii1I1[17] + -2 * i11i1Iii1I1[18] + 9 * i11i1Iii1I1[19] + 0 * i11i1Iii1I1[20] + 21 * i11i1Iii1I1[21] + 222 * i11i1Iii1I1[22] + 23 * i11i1Iii1I1[23] - 224 * i11i1Iii1I1[24] + 26 * i11i1Iii1I1[25] - -58 * i11i1Iii1I1[26] + 27 * i11i1Iii1I1[27] - 2 * i11i1Iii1I1[28] + 29 * i11i1Iii1I1[29] == 130106]
        if all(ii1iIi1i11i):
            print('Congratulation!!!')
        else:
            print('wrong_wrong!!!')
# okay decompiling output.pyc
```

这里是python逆向，经过找到源码之后发现是方程组

![](./images/07.webp)

这里发现是比较flag出现的次数，比如前面一片11111，说明HZNUCTF{这几个字符只出现了一次，后面的就是每个字符对应的出现的次数

```c
from z3 import *

# 创建求解器和变量
solver = Solver()
variables = [Int(f'x_{i}') for i in range(30)]

# 修正所有方程约束（注意括号闭合）
solver.add(7 * variables[0] == 504)
solver.add(9 * variables[0] - 5 * variables[1] == 403)
solver.add((2 * variables[0] - 5 * variables[1]) + 10 * variables[2] == 799)
solver.add(3 * variables[0] + 8 * variables[1] + 15 * variables[2] + 20 * variables[3] == 2938)
solver.add((5 * variables[0] + 15 * variables[1] + 20 * variables[2] - 19 * variables[3]) + variables[4] == 2042)
solver.add((7 * variables[0] + variables[1] + 9 * variables[2] - 11 * variables[3]) + 2 * variables[4] + 5 * variables[5] == 1225)
solver.add(11 * variables[0] + 22 * variables[1] + 33 * variables[2] + 44 * variables[3] + 55 * variables[4] + 66 * variables[5] - 77 * variables[6] == 7975)
solver.add(((21 * variables[0] + 23 * variables[1] + 3 * variables[2] + 24 * variables[3] - 55 * variables[4]) + 6 * variables[5] - 7 * variables[6] + 15 * variables[7] == 229))
solver.add((2 * variables[0] + 26 * variables[1] + 13 * variables[2] + 0 * variables[3] - 65 * variables[4]) + 15 * variables[5] + 29 * variables[6] + variables[7] + 20 * variables[8] == 2107)
solver.add((10 * variables[0] + 7 * variables[1] - 9 * variables[2] + 6 * variables[3] + 7 * variables[4] + variables[5] + 22 * variables[6] + 21 * variables[7] - 22 * variables[8] + 30 * variables[9] == 4037))
solver.add((15 * variables[0] + 59 * variables[1] + 56 * variables[2] + 66 * variables[3] + 7 * variables[4] + variables[5] - 122 * variables[6] + 21 * variables[7] + 32 * variables[8] + 3 * variables[9] - 10 * variables[10] == 4950))
solver.add((13 * variables[0] + 66 * variables[1] + 29 * variables[2] + 39 * variables[3] - 33 * variables[4] + 13 * variables[5] - 2 * variables[6] + 42 * variables[7] + 62 * variables[8] + variables[9] - 10 * variables[10] + 11 * variables[11] == 12544))
solver.add((23 * variables[0] + 6 * variables[1] + 29 * variables[2] + 3 * variables[3] - 3 * variables[4] + 63 * variables[5] - 25 * variables[6] + 2 * variables[7] + 32 * variables[8] + variables[9] - 10 * variables[10] + 11 * variables[11] - 12 * variables[12] == 6585))
solver.add((223 * variables[0] + 6 * variables[1] - 29 * variables[2] - 53 * variables[3] - 3 * variables[4] + 3 * variables[5] - 65 * variables[6] + 36 * variables[8] + variables[9] - 15 * variables[10] + 16 * variables[11] - 18 * variables[12] + 13 * variables[13] == 6893))
solver.add((29 * variables[0] + 13 * variables[1] - 9 * variables[2] - 93 * variables[3] + 33 * variables[4] + 6 * variables[5] + 65 * variables[6] + variables[7] - 36 * variables[8] - 16 * variables[10] + 96 * variables[11] - 68 * variables[12] + 33 * variables[13] - 14 * variables[14] == 1883))
solver.add((69 * variables[0] + 77 * variables[1] - 93 * variables[2] - 12 * variables[3] + variables[6] + 16 * variables[7] + 36 * variables[8] + 6 * variables[9] + 19 * variables[10] + 66 * variables[11] - 8 * variables[12] + 38 * variables[13] - 16 * variables[14] + 15 * variables[15] == 8257))
solver.add((23 * variables[0] + 2 * variables[1] - 3 * variables[2] - 11 * variables[3] + 12 * variables[4] + 24 * variables[5] + variables[6] + 6 * variables[7] + 14 * variables[8] + variables[10] + 68 * variables[11] - 18 * variables[12] + 68 * variables[13] - 26 * variables[14] + 15 * variables[15] - 16 * variables[16] == 5847))
solver.add((24 * variables[0] - variables[2] - 15 * variables[3] + 13 * variables[4] + 4 * variables[5] + 16 * variables[6] + 67 * variables[7] + 146 * variables[8] - 50 * variables[9] + 16 * variables[10] + 6 * variables[11] - variables[12] + 69 * variables[13] - 27 * variables[14] + 45 * variables[15] - 6 * variables[16] + 17 * variables[17] == 18257))
solver.add((25 * variables[0] + 26 * variables[1] - 89 * variables[2] + 16 * variables[3] + 19 * variables[4] + 44 * variables[5] + 36 * variables[6] + 66 * variables[7] - 150 * variables[8] - 250 * variables[9] + 166 * variables[10] + 126 * variables[11] - 11 * variables[12] + 690 * variables[13] - 207 * variables[14] + 46 * variables[15] + 6 * variables[16] + 7 * variables[17] - 18 * variables[18] == 12591))
solver.add((5 * variables[0] + 26 * variables[1] + 8 * variables[2] + 160 * variables[3] + 9 * variables[4] - 4 * variables[5] + 36 * variables[6] + 6 * variables[7] - 15 * variables[8] - 20 * variables[9] + 66 * variables[10] + 16 * variables[11] - variables[12] + 690 * variables[13] - 20 * variables[14] + 46 * variables[15] + 6 * variables[16] + 7 * variables[17] - 18 * variables[18] + 19 * variables[19] == 52041))
solver.add((29 * variables[0] - 26 * variables[1] + 60 * variables[3] + 90 * variables[4] - 4 * variables[5] + 6 * variables[6] + 6 * variables[7] - 16 * variables[8] - 21 * variables[9] + 69 * variables[10] + 6 * variables[11] - 12 * variables[12] + 69 * variables[13] - 20 * variables[14] - 46 * variables[15] + 65 * variables[16] - variables[18] + 39 * variables[19] - 20 * variables[20] == 20253))
solver.add((45 * variables[0] - 56 * variables[1] + 10 * variables[2] + 650 * variables[3] - 900 * variables[4] + 44 * variables[5] + 66 * variables[6] - 6 * variables[7] - 6 * variables[8] - 21 * variables[9] + 9 * variables[10] - 6 * variables[11] - 12 * variables[12] + 69 * variables[13] - 2 * variables[14] - 406 * variables[15] + 651 * variables[16] + 2 * variables[17] - 10 * variables[18] + 69 * variables[19] + 21 * variables[21] == 18768))
solver.add((555 * variables[0] - 6666 * variables[1] + 70 * variables[2] + 510 * variables[3] - 90 * variables[4] + 499 * variables[5] + 66 * variables[6] - 66 * variables[7] - 610 * variables[8] - 221 * variables[9] + 9 * variables[10] - 23 * variables[11] - 102 * variables[12] + 6 * variables[13] + 2050 * variables[14] - 406 * variables[15] + 665 * variables[16] + 333 * variables[17] + 100 * variables[18] + 609 * variables[19] + 777 * variables[20] + 201 * variables[21] - 22 * variables[22] == 111844))
solver.add((variables[0] - 22 * variables[1] + 333 * variables[2] + 4444 * variables[3] - 5555 * variables[4] + 6666 * variables[5] - 666 * variables[6] + 676 * variables[7] - 660 * variables[8] - 22 * variables[9] + 9 * variables[10] - 73 * variables[11] - 107 * variables[12] + 6 * variables[13] + 250 * variables[14] - 6 * variables[15] + 65 * variables[16] + 39 * variables[17] + 10 * variables[18] + 69 * variables[19] + 777 * variables[20] + 201 * variables[21] - 2 * variables[22] + 23 * variables[23] == 159029))
solver.add(520 * variables[0] - 222 * variables[1] + 333 * variables[2] + 4 * variables[3] - 56655 * variables[4] + 6666 * variables[5] + 666 * variables[6] + 66 * variables[7] - 60 * variables[8] - 220 * variables[9] + 99 * variables[10] + 73 * variables[11] + 1007 * variables[12] + 7777 * variables[13] + 2500 * variables[14] + 6666 * variables[15] + 605 * variables[16] + 390 * variables[17] + 100 * variables[18] + 609 * variables[19] + 99999 * variables[20] + 210 * variables[21] + 232 * variables[22] + 23 * variables[23] - 24 * variables[24] == 2762025)
solver.add(1323 * variables[0] - 22 * variables[1] + 333 * variables[2] + 4 * variables[3] - 55 * variables[4] + 666 * variables[5] + 666 * variables[6] + 66 * variables[7] - 660 * variables[8] - 220 * variables[9] + 99 * variables[10] + 3 * variables[11] + 100 * variables[12] + 777 * variables[13] + 2500 * variables[14] + 6666 * variables[15] + 605 * variables[16] + 390 * variables[17] + 100 * variables[18] + 609 * variables[19] + 9999 * variables[20] + 210 * variables[21] + 232 * variables[22] + 23 * variables[23] - 24 * variables[24] + 25 * variables[25] == 1551621)
solver.add(777 * variables[0] - 22 * variables[1] + 6969 * variables[2] + 4 * variables[3] - 55 * variables[4] + 666 * variables[5] - 6 * variables[6] + 96 * variables[7] - 60 * variables[8] - 220 * variables[9] + 99 * variables[10] + 3 * variables[11] + 100 * variables[12] + 777 * variables[13] + 250 * variables[14] + 666 * variables[15] + 65 * variables[16] + 90 * variables[17] + 100 * variables[18] + 609 * variables[19] + 999 * variables[20] + 21 * variables[21] + 232 * variables[22] + 23 * variables[23] - 24 * variables[24] + 25 * variables[25] - 26 * variables[26] == 948348)
solver.add(97 * variables[0] - 22 * variables[1] + 6969 * variables[2] + 4 * variables[3] - 56 * variables[4] + 96 * variables[5] - 6 * variables[6] + 96 * variables[7] - 60 * variables[8] - 20 * variables[9] + 99 * variables[10] + 3 * variables[11] + 10 * variables[12] + 707 * variables[13] + 250 * variables[14] + 666 * variables[15] - 9 * variables[16] + 90 * variables[17] - 2 * variables[18] + 609 * variables[19] + 21 * variables[21] + 2 * variables[22] + 23 * variables[23] - 24 * variables[24] + 25 * variables[25] - 26 * variables[26] + 27 * variables[27] == 777044)
solver.add(177 * variables[0] - 22 * variables[1] + 699 * variables[2] + 64 * variables[3] - 56 * variables[4] - 96 * variables[5] - 66 * variables[6] + 96 * variables[7] - 60 * variables[8] - 20 * variables[9] + 99 * variables[10] + 3 * variables[11] + 10 * variables[12] + 707 * variables[13] + 250 * variables[14] + 666 * variables[15] - 9 * variables[16] - 2 * variables[18] + 69 * variables[19] + 21 * variables[21] + 222 * variables[22] + 23 * variables[23] - 224 * variables[24] + 25 * variables[25] - 26 * variables[26] + 27 * variables[27] - 28 * variables[28] == 185016)
solver.add(77 * variables[0] - 2 * variables[1] + 6 * variables[2] + 6 * variables[3] - 96 * variables[4] - 9 * variables[5] - 6 * variables[6] + 96 * variables[7] - 20 * variables[9] + 99 * variables[10] + 3 * variables[11] + 10 * variables[12] + 707 * variables[13] + 250 * variables[14] + 666 * variables[15] - 9 * variables[16] - 2 * variables[18] + 9 * variables[19] + 21 * variables[21] + 222 * variables[22] + 23 * variables[23] - 224 * variables[24] + 26 * variables[25] + 58 * variables[26] + 27 * variables[27] - 2 * variables[28] + 29 * variables[29] == 130106)

# 求解并获取结果
if solver.check() == sat:
    model = solver.model()
    solution = [model.eval(var).as_long() for var in variables]
    iiIII = ''.join(chr(c) for c in solution)
    flag = 'HZNUCTF{' + iiIII.split('{')[1].split('}')[0] + '}'
    print(f"Flag: {flag}")
else:
    print("No solution found")
    #aaaaaadd77777fffffff----666
    #6257645365477364777645752361
    #HZNUCTF{ad7fa-76a7-ff6a-fffa-7f7d6a}
    a->6
    d->2
    7->5
    f->7
    -->4
    6->3
```

发现爆破出来的就只有这些H1Z1N1U1C1T1F1{1a6d275f7-463}1

这里发现其实就是一个次数一个

讲解一下Counter函数把

```python
from collections import Counter

nums = [1, 1, 1, 6, 6, 6, 7, 8]
count = Counter(nums)  # 统计词频
for k, v in count.items():
    print(k, v)
print(count)
"""
输出：
1 3
6 3
7 1
8 1
Counter({1: 3, 6: 3, 7: 1, 8: 1})
"""
```

![](./images/08.webp)

拼接的就是字符和次数，所以直接根据z3求解出来的值去对应就行

### 费克特尔（密码）

```python
from Crypto.Util.number import inverse, long_to_bytes

# 给定参数
n = 810544624661213367964996895060815354972889892659483948276203088055391907479553
e = 65537
c = 670610235999012099846283721569059674725712804950807955010725968103642359765806

# n 的素因子
factors = [
    113,
    18251,
    2001511,
    214168842768662180574654641,
    916848439436544911290378588839845528581
]

# 计算 phi(n) = ∏(pi - 1)
phi = 1
for p in factors:
    phi *= (p - 1)

# 求私钥 d
d = inverse(e, phi)

# 解密
m = pow(c, d, n)
print(long_to_bytes(m))
```

### 密码

```python
from Crypto.Util.number import long_to_bytes
import hashlib
from sympy import symbols, Eq, solve

# 已知参数
n = 100885785256342169056765112203447042910886647238787490462506364977429519290706204521984596783537199842140535823208433284571495132415960381175163434675775328905396713032321690195499705998621049971024487732085874710868565606249892231863632731481840542506411757024315315311788336796336407286355303887021285839839
e = 3
c1 = 41973910895747673899187679417443865074160589754180118442365040608786257167532976519645413349472355652086604920132172274308809002827286937134629295632868623764934042989648498006706284984313078230848738989331579140105876643369041029438708179499450424414752031366276378743595588425043730563346092854896545408366
c2 = 41973912583926901518444642835111314526720967879172223986535984124576403651553273447618087600591347032422378272332279802860926604693828116337548053006928860031338938935746179912330961194768693506712533420818446672613053888256943921222915644107389736912059397747390472331492265060448066180414639931364582445814

# 计算哈希值
def hash_val(x):
    return int(hashlib.md5(str(x).encode()).hexdigest(), 16)

h1 = hash_val(307)
h2 = hash_val(7)
delta = h1 - h2

# 定义符号变量
x = symbols('x', integer=True)

# 构建方程
eq = Eq((x - delta)**3 - x**3, c2 - c1)

# 求解方程
solutions = solve(eq, x)

# 尝试每个解
for sol in solutions:
    m_candidate = sol - h1
    try:
        flag = long_to_bytes(m_candidate)
        print(f"Possible flag: {flag}")
    except:
        continue
```

### confront

说实话，复现的时候我真的血压上来了，这个D810插件还不如不用，下面的是我的赛中的草稿、

key:JustDoIt!

明文地址：00007FFFFFFFDC70

init_sbox(__int64 a, __int64 key)

这个a是“GLIBC_PRIVATE”？还是9

![](./images/09.webp)

这里的v169的地址是一个函数_IO_funlockfile

![](./images/10.webp)

![](./images/11.webp)

aJustdoitPlzInp ; “JustDoIt!Plz input the flag:\n”？？？？？

inited = init_sbox(v95, a3);

inited_1 = inited;

v5 = *v100;

```
n257 = 257;

*v100 = (v5 + 1) % 257;
```

v109 = *v101 + (unsigned __int8)v95[*v100];、

0000000000621064

init_sbox

*(_BYTE *)(*v197 + *s_3) = v206; //普通制造S盒

v197:00007FFFFFFFD610//每轮循环s_3和v206依次加1

v207 = *(unsigned __int8 *)(v2 + v3 % 9);

v208 = *v203;

*((_BYTE *)s + v210) = v208 ^ v207;//随机值异或了k【i%9】

s地址00007FFFFFFFD4B0

v4 = *(unsigned __int8 *)(v216 + v217) + v215 + *((char *)s + *s_3);

```
n257 = 257;

*s_4 = v4 % 257;

*v202 = *(_BYTE *)(*v197 + *s_3);

*(_BYTE *)(*v197 + *s_3) = *(_BYTE *)(*v197 + *s_4);

*(_BYTE *)(*v197 + *s_4) = *v202;
```

这部分应该没有魔改，唯一改的就是这个%257

*v100 = 0

v5 = *v100;

```
n257 = 257;

*v100 = (v5 + 1) % 257;
```

v100:00007FFFFFFFD8F0

**v101:k]:00007FFFFFFFDBF0**

---

---

**v101 = &v7[-16];**

**v103 = (unsigned __int64 *)&v7[-16];
****v109 = *v101 + (unsigned __int8)v95[*v100];**

**v101的值不确定：0x55,0x7E,0x9D**

---

**有几次运算我发现tm。v101和v109的值tm竟然一样，目前还不知道这个v101的值到底来自哪**

---

**明文地址:00007FFFFFFFDC7E**

0x51,0x2, ,0x2,0x2,0x88,0x13,0x91,0xCF,0x40,0x31,0xAD,0xFF,0xDD,0x60,0xAC,0x54,0xB5,0x99,0x14,0x9C,,x9C,0x7C,x9C,0x7C,0x7C,0x91,0x92,0x92,0x92,0x5C,0x66,0x100,0xA1 ,0xAA,0x3D,0xBE,0xDD,0x38,0x28,0xBE

---

---

**10D =0x73+ 0x9A ->5E**

---

** 0x103 = 0x0C + 0xF7->8A**

---

---

---

![](./images/12.webp)

0xdf+0x5D=sum

![](./images/13.webp)

#### 复现

首先卡死在了rc4加密后面的部分

![](./images/14.webp)

这个魔改找到了

![](./images/15.webp)

这里的魔改没有找到，好吧，我们如果是IDA7.7打开的话，会出现大量的swtich case，但是我用的是9.0，自动去除了 一些平坦化，下面我详细介绍一下

![](./images/16.webp)

首先就是一个初始化函数和输入，然后就是一个rc4

![](./images/17.webp)

发现初始化函数就是一个设置随机种子，只不过是用的时间，所以和后面需要爆破

![](./images/18.webp)

这里其实是rc4的密钥设置

![](./images/19.webp)

这里有一个初始化s盒

![](./images/20.webp)

注意，随机数的产生是在循环之外，所以我们爆破只需要爆破随机数值就行，不需要爆破时间

![](./images/21.webp)

经典的rc4，

![](./images/22.webp)

这里需要好好注意一下，其实这里再用一次插件会更加明显，其实就是异或随机数值，也可以调试看出

之后回到外面

![](./images/23.webp)

![](./images/24.webp)

好了，分析完毕，我先上一个脚本

```c
#include<stdio.h>

/*
RC4初始化函数
*/

void rc4_init(unsigned char* s, unsigned char* key, unsigned long Len_k,long long int r)
{
	int i = 0, j = 0;
	char k[257] = { 0 };
	unsigned char tmp = 0;
	for (i = 0; i < 257; i++) {
		s[i] = i;
		k[i] = (key[i % 9]^r);
	}
	for (i = 0; i < 257; i++) {
		j = (j + s[i] + k[i]) % 257;
		tmp = s[i];
		s[i] = s[j];
		s[j] = tmp;
	}
}

/*
RC4加解密函数
unsigned char* Data     加解密的数据
unsigned long Len_D     加解密数据的长度
unsigned char* key      密钥
unsigned long Len_k     密钥长度
*/
void rc4_crypt(unsigned char* Data, unsigned long Len_D, unsigned char* key, unsigned long Len_k,long long int r) //加解密
{
	unsigned char s[257];
	rc4_init(s, key, Len_k,r);
	int i = 0, j = 0, t = 0;
	unsigned long k = 0;
	unsigned char tmp;
	for (k = 0; k < Len_D; k++) {
		i = (i + 1) % 257;
		j = (j + s[i]) % 257;
				/*tmp = s[i];
		s[i] = s[j];
		s[j] = tmp;
		t = (s[i] + s[j]) % 256;*/
		//					Data[k] = s[Data[j]];
		s[i] = s[j];
		Data[k] ^= s[(2 * s[i]) % 257];

	}
}
void main()
{
	//字符串密钥
	unsigned char key[] = "JustDoIt!";
	unsigned long key_len = sizeof(key) - 1;
	//数组密钥
	//unsigned char key[] = {};
	//unsigned long key_len = sizeof(key);

	//加解密数据

	//加解密
	for (long long int r = 0; r < 256; r++) {
		unsigned char data[] = { 0x83,0x1e,0x9c,0x48,0x7a,0xfa,0xe8,0x88,0x36,0xd5,0x0a,0x08,
		0xf6,0xa7,0x70,0x0f,0xfd,0x67,0xdd,0xd4,0x3c,0xa7,0xed,0x8d,
		0x51,0x10,0xce,0x6a,0x9e,0x56,0x57,0x83,0x56,0xe7,0x67,0x9a,
		0x67,0x22,0x24,0x6e,0xcd,0x2f };
		rc4_crypt(data, sizeof(data), key, key_len, r);

		if (data[0] == 'H') {
			for (int i = 0; i < sizeof(data); i++)
			{
				printf("%c", data[i]);
			}
			printf("\n");
		}

	}
	return;
}
```

![](./images/25.webp)

下面我们用伟大的d810插件去去除一下

![](./images/26.webp)

会发现这里tm就一个j的生成，后面就再也没有然后了，去看汇编追踪也不行，所以其实根本不用d810插件吧这里，唉遗憾了

### randomsystem

首先发现大量的花指令

![](./images/27.webp)

其次这里叫我们输入一个数，但是我发现这个数我变化之后得到v23没有变，而且我没有找到关于这个输入的痕迹（因为没有反编译出来），之后我就直接修改字节跳转什么的，反正这个v23可以从判断中看出

之后发现就是一个矩阵的运算，下面是加密

```c
#include <stdio.h>
#include <string.h>
int main() {
	char input[] = "";
	int v5 = 0;
	char a1[264];
	char KeYkEy__[] = "KeYkEy!!";
	unsigned int v15[32] = {
	0x0000001B, 0x0000001A, 0x00000019, 0x00000017, 0x0000001C, 0x00000001, 0x00000006, 0x0000000A,
	0x00000014, 0x00000007, 0x0000000F, 0x0000000E, 0x0000001F, 0x00000012, 0x00000013, 0x00000015,
	0x00000009, 0x0000001E, 0x00000016, 0x00000018, 0x00000008, 0x00000002, 0x0000001D, 0x00000003,
	0x0000000C, 0x0000000B, 0x00000011, 0x00000010, 0x00000000, 0x0000000D, 0x00000005, 0x00000004
	};
	unsigned int xbox[77] = {
	0x00000001, 0x00000001, 0x00000000, 0x00000001, 0x00000000, 0x00000000, 0x00000001, 0x00000000,
	0x00000000, 0x00000001, 0x00000001, 0x00000000, 0x00000000, 0x00000001, 0x00000000, 0x00000001,
	0x00000000, 0x00000000, 0x00000001, 0x00000001, 0x00000000, 0x00000001, 0x00000001, 0x00000000,
	0x00000000, 0x00000000, 0x00000000, 0x00000001, 0x00000000, 0x00000001, 0x00000000, 0x00000001,
	0x00000000, 0x00000001, 0x00000000, 0x00000000, 0x00000001, 0x00000000, 0x00000001, 0x00000000,
	0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000001, 0x00000000, 0x00000001,
	0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000001, 0x00000001,
	0x00000000, 0x00000001, 0x00000001, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000001,
	0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
	0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000
	};
	int v4 = strlen(input);
	for (int i = 0; i < v4 >> 1; ++i)
	{
		if (v15[i] >= 0 && v15[i] < v4)
		{
			char v2 = input[i];
			input[i] = input[v4 - v15[i] - 1];
			input[v4 - v15[i] - 1] = v2;
		}
	}
	for (int i = 0; i < 8; i++) {
		for (int j = 0; j < 8; j++) {
			a1[8 * i + j] = input[v5++];
		}
	}
	*KeYkEy__ = "ReVeReSe";
	int k; // [esp+D0h] [ebp-20h]
	int  v17[66];
	v17[0] = 376;
	v17[1] = 356;
	v17[2] = 169;
	v17[3] = 501;
	v17[4] = 277;
	v17[5] = 329;
	v17[6] = 139;
	v17[7] = 342;
	v17[8] = 380;
	v17[9] = 365;
	v17[10] = 162;
	v17[11] = 258;
	v17[12] = 381;
	v17[13] = 339;
	v17[14] = 347;
	v17[15] = 307;
	v17[16] = 263;
	v17[17] = 359;
	v17[18] = 162;
	v17[19] = 484;
	v17[20] = 310;
	v17[21] = 333;
	v17[22] = 346;
	v17[23] = 339;
	v17[24] = 150;
	v17[25] = 194;
	v17[26] = 175;
	v17[27] = 344;
	v17[28] = 158;
	v17[29] = 250;
	v17[30] = 128;
	v17[31] = 175;
	v17[32] = 158;
	v17[33] = 173;
	v17[34] = 152;
	v17[35] = 379;
	v17[36] = 158;
	v17[37] = 292;
	v17[38] = 130;
	v17[39] = 365;
	v17[40] = 197;
	v17[41] = 20;
	v17[42] = 197;
	v17[43] = 161;
	v17[44] = 198;
	v17[45] = 10;
	v17[46] = 207;
	v17[47] = 244;
	v17[48] = 202;
	v17[49] = 14;
	v17[50] = 204;
	v17[51] = 176;
	v17[52] = 193;
	v17[53] = 255;
	v17[54] = 35;
	v17[55] = 7;
	v17[56] = 158;
	v17[57] = 181;
	v17[58] = 145;
	v17[59] = 353;
	v17[60] = 153;
	v17[61] = 357;
	v17[62] = 246;
	v17[63] = 151;
	int v18[16];
	int *inin = (int*)input;
	for (int i = 0; i < 8; ++i)
	{
		for (int j = 0; j < 8; ++j)
		{
			v18[8 * i + j] = 0;
			for (k = 0; k < 8; ++k)
				v18[8 * i + j] += inin[8 * k + j] * xbox[8 * i + k];
		}
	}
	int v11 = 0;
	for (k = 0; k < 8; ++k)
	{
		for (int m = 0; m < 8; ++m)
		{
			*((_DWORD*)&v18[2 * k] + m) ^= KeYkEy__[v11 % j_strlen(KeYkEy__)];
			++v11;
		}
	}
	int
	int v3 = 0;
	int v6 = 0;
	for (int i = 0; i < 8; ++i)
	{
		for (int j = 0; j < 8; ++j)
		{
			v3 = v17[v6++];
			if (v18[8 * i + j] != v3)
			{
				printf("wrong_wrong!!!\n");
				return;
			}
		}
	}

	return 0;
}
```

```python
from z3 import *

# --- 已知数据 --- #

# v15 数组（用于交换，32 个数，假设输入长度为 64）
v15 = [27, 26, 25, 23, 28, 1, 6, 10,
       20, 7, 15, 14, 31, 18, 19, 21,
       9, 30, 22, 24, 8, 2, 29, 3,
       12, 11, 17, 16, 0, 13, 5, 4]

# xbox 数组（取前 64 个构成 8x8 矩阵，按行排列）
xbox_vals = [
    1, 1, 0, 1, 0, 0, 1, 0,
    0, 1, 1, 0, 0, 1, 0, 1,
    0, 0, 1, 1, 0, 1, 1, 0,
    0, 0, 0, 1, 0, 1, 0, 1,
    0, 1, 0, 0, 1, 0, 1, 0,
    0, 0, 0, 0, 0, 1, 0, 1,
    0, 0, 0, 0, 0, 0, 1, 1,
    0, 1, 1, 0, 0, 0, 0, 1
]
# 构造 8x8矩阵 T
T = []
for i in range(8):
    row = []
    for j in range(8):
        row.append(xbox_vals[i*8+j])
    T.append(row)

# v17 数组（64 个整数，对应经过矩阵运算和异或后的值）
v17 = [
    376, 356, 169, 501, 277, 329, 139, 342,
    380, 365, 162, 258, 381, 339, 347, 307,
    263, 359, 162, 484, 310, 333, 346, 339,
    150, 194, 175, 344, 158, 250, 128, 175,
    158, 173, 152, 379, 158, 292, 130, 365,
    197, 20, 197, 161, 198, 10, 207, 244,
    202, 14, 204, 176, 193, 255, 35, 7,
    158, 181, 145, 353, 153, 357, 246, 151
]

# 使用 key "ReVeReSe"
key_bytes = [ord(c) for c in "ReVeReSe"]
key_len = len(key_bytes)

# --- 定义符号变量 --- #
# 原始输入 64 字节
orig = [BitVec(f'orig_{i}', 8) for i in range(64)]

# 为了尽量得到可读字符，约束范围（可根据实际情况调整）
solver = Solver()
for b in orig:
    solver.add(b >= 0x20, b <= 0x7e)

# --- 模拟 v15 交换过程 --- #
# 依次执行 for(i=0; i < 64>>1; i++)
# 初始 scrambled = orig 的拷贝
scrambled = list(orig)
input_len = 64

for i in range(input_len >> 1):  # i = 0..31
    # 如果 v15[i] < 64，则交换位置 i 与 (64 - v15[i] - 1)
    pos2 = input_len - v15[i] - 1
    # 注意：模拟顺序交换：用一个临时变量
    # 生成新的 scrambled 数组（覆盖前面的结果）
    new_scrambled = list(scrambled)
    new_scrambled[i]   = scrambled[pos2]
    new_scrambled[pos2] = scrambled[i]
    scrambled = new_scrambled

# --- 将 scrambled 按照 C 代码构造矩阵 --- #
# C 代码中：
#   int* inin = (int*)input;
#   for (int i = 0; i < 8; ++i) {
#       for (int j = 0; j < 8; ++j) {
#           v18[8*i+j] = 0;
#           for (k = 0; k < 8; ++k)
#               v18[8*i+j] += inin[8*k+j] * xbox[8*i+k];
#       }
#   }
# 解释：将 scrambled 按“列块”划分。我们构造 8x8矩阵 M，
# 定义：M[k][j] = scrambled[8*k+j]   （0<=k,j<8)
M = [[scrambled[8*k+j] for j in range(8)] for k in range(8)]

# --- 计算矩阵运算结果 --- #
# 构造一个 8x8 数组 result，其中：
# result[i][j] = (sum_{k=0}^{7} M[k][j] * T[i][k]) XOR key[((i*8+j) mod key_len)]
result = [[None for j in range(8)] for i in range(8)]
for i in range(8):
    for j in range(8):
        s = 0
        # 注意：M[k][j] 为 BitVec，但 T[i][k] 为常数 0/1，所以乘法和加法转换为 Z3 表达式
        for k in range(8):
            # 若 T[i][k] 为 1，则加上 M[k][j]，否则加 0
            if T[i][k] == 1:
                s = s + ZeroExt(24, M[k][j])  # 扩展到 32 位整数
            else:
                s = s + 0
        # 异或操作：注意 s 为 Z3 的 BitVec（32位），我们与 key_bytes[ (i*8+j) mod key_len ] 异或
        key_val = key_bytes[(i*8+j) % key_len]
        # 异或前需要保证 s 在 32 位范围内
        s_xor = s ^ key_val
        result[i][j] = s_xor
        # 添加约束：结果须等于 v17 对应位置
        solver.add(result[i][j] == v17[i*8 + j])

# --- 求解 --- #
if solver.check() == sat:
    model = solver.model()
    # 求出原始输入（即 flag 的初始值），然后反置乱（即逆置乱操作）。
    # 这里我们输出两份：①原始输入（orig），②经过交换得到的 scrambled
    orig_chars = [model[orig[i]].as_long() for i in range(64)]
    scrambled_chars = [model[scrambled[i]].as_long() for i in range(64)]
    flag_orig = "".join(chr(c) for c in orig_chars)
    flag_scrambled = "".join(chr(c) for c in scrambled_chars)
    print("[+] 求解成功！")
    print("原始输入 (flag):")
    print(flag_orig)
    print("置乱后输入 (参与矩阵运算的):")
    print(flag_scrambled)
else:
    print("[-] 无解或超时，请检查约束是否正确。")
```

解密如上
