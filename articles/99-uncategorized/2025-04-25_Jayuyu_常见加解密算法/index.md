---
title: 常见加解密算法
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/993d
published_at: '2025-04-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 'RC4加密/解密rc4是流加密，最终跟输入相关的加密部分就是异或 #include<stdio.h>/*RC4初始化函数*/void rc4_init(unsigned char* s, unsigned char* key,
  unsigned long Len_k){ int i = 0, j = 0; unsign...'
license: 版权归原作者所有
content_hash: sha256:cc3511fe67299ae6138d9475a5b0fa6dafbc81e0547a809f000c43b27cdec86d
---

> **原文标题**：常见加解密算法
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/993d>
> **发布日期**：2025-04-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## RC4

### 加密/解密

rc4是流加密，最终跟输入相关的加密部分就是异或

```c
#include<stdio.h>

/*
RC4初始化函数
*/
void rc4_init(unsigned char* s, unsigned char* key, unsigned long Len_k)
{
	int i = 0, j = 0;
	unsigned char k[256] = { 0 };
	unsigned char tmp = 0;
	for (i = 0; i < 256; i++) {
		s[i] = i;
		k[i] = key[i % Len_k];
	}
	for (i = 0; i < 256; i++) {
		j = (j + s[i] + k[i]) % 256;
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
void rc4_crypt(unsigned char* Data, unsigned long Len_D, unsigned char* key, unsigned long Len_k) //加解密
{
	unsigned char s[256];
	rc4_init(s, key, Len_k);
	int i = 0, j = 0, t = 0;
	unsigned long k = 0;
	unsigned char tmp;
	for (k = 0; k < Len_D; k++) {
		i = (i + 1) % 256;
		j = (j + s[i]) % 256;
		tmp = s[i];
		s[i] = s[j];
		s[j] = tmp;
		t = (s[i] + s[j]) % 256;
		Data[k] = Data[k] ^ s[t];
	}
}
void main()
{
	//字符串密钥
	unsigned char key[] = "zstuctf";
	unsigned long key_len = sizeof(key) - 1;
	//数组密钥
	//unsigned char key[] = {};
	//unsigned long key_len = sizeof(key);

	//加解密数据
	unsigned char data[] = { 0x7E, 0x6D, 0x55, 0xC0, 0x0C, 0xF0, 0xB4, 0xC7, 0xDC, 0x45,
		0xCE, 0x15, 0xD1, 0xB5, 0x1E, 0x11, 0x14, 0xDF, 0x6E, 0x95,
		0x77, 0x9A, 0x12, 0x99 };
	//加解密
	rc4_crypt(data, sizeof(data), key, key_len);

	for (int i = 0; i < sizeof(data); i++)
	{
		printf("%c", data[i]);
	}
	printf("\n");
	return;
}
//zstuctf{xXx_team_Is_GooD
```

## chacha20

### 加密/解密

同样本质流加密

```c
#ifndef __CHACHA20_H
#define __CHACHA20_H

#ifdef __cplusplus
extern "C" {
    #endif

    #include <stdint.h>

    void ChaCha20XOR(uint8_t key[32], uint32_t counter, uint8_t nonce[12], uint8_t* input, uint8_t* output, int inputlen);

    #ifdef __cplusplus
}
#endif

#endif
```

```c
#include <stdint.h>
#include <string.h>
#include "chacha20.h"
#include <stdio.h>
static inline void u32t8le(uint32_t v, uint8_t p[4]) {
    p[0] = v & 0xff;
    p[1] = (v >> 8) & 0xff;
    p[2] = (v >> 16) & 0xff;
    p[3] = (v >> 24) & 0xff;
}

static inline uint32_t u8t32le(uint8_t p[4]) {
    uint32_t value = p[3];

    value = (value << 8) | p[2];
    value = (value << 8) | p[1];
    value = (value << 8) | p[0];

    return value;
}

static inline uint32_t rotl32(uint32_t x, int n) {

    return x << n | (x >> (-n & 31));
}

static void chacha20_quarterround(uint32_t* x, int a, int b, int c, int d) {
    x[a] += x[b]; x[d] = rotl32(x[d] ^ x[a], 16);
    x[c] += x[d]; x[b] = rotl32(x[b] ^ x[c], 12);
    x[a] += x[b]; x[d] = rotl32(x[d] ^ x[a], 8);
    x[c] += x[d]; x[b] = rotl32(x[b] ^ x[c], 7);
}

static void chacha20_serialize(uint32_t in[16], uint8_t output[64]) {
    int i;
    for (i = 0; i < 16; i++) {
        u32t8le(in[i], output + (i << 2));
    }
}

static void chacha20_block(uint32_t in[16], uint8_t out[64], int num_rounds) {
    int i;
    uint32_t x[16];

    memcpy(x, in, sizeof(uint32_t) * 16);

    for (i = num_rounds; i > 0; i -= 2) {
        chacha20_quarterround(x, 0, 4, 8, 12);
        chacha20_quarterround(x, 1, 5, 9, 13);
        chacha20_quarterround(x, 2, 6, 10, 14);
        chacha20_quarterround(x, 3, 7, 11, 15);
        chacha20_quarterround(x, 0, 5, 10, 15);
        chacha20_quarterround(x, 1, 6, 11, 12);
        chacha20_quarterround(x, 2, 7, 8, 13);
        chacha20_quarterround(x, 3, 4, 9, 14);
    }

    for (i = 0; i < 16; i++) {
        x[i] += in[i];
    }

    chacha20_serialize(x, out);
}

static void chacha20_init_state(uint32_t s[16], uint8_t key[32], uint32_t counter, uint8_t nonce[12]) {
    int i;

    s[0] = 0x61707865;
    s[1] = 0x3320646e;
    s[2] = 0x79622d32;
    s[3] = 0x6b206574;

    for (i = 0; i < 8; i++) {
        s[4 + i] = u8t32le(key + i * 4);
    }

    s[12] = counter;

    for (i = 0; i < 3; i++) {
        s[13 + i] = u8t32le(nonce + i * 4);
    }
}

void ChaCha20XOR(uint8_t key[32], uint32_t counter, uint8_t nonce[12], uint8_t* in, uint8_t* out, int inlen) {
    int i, j;

    uint32_t s[16];
    uint8_t block[64];

    chacha20_init_state(s, key, counter, nonce);

    for (i = 0; i < inlen; i += 64) {
        chacha20_block(s, block, 20);
        s[12]++;

        for (j = i; j < i + 64; j++) {
            if (j >= inlen) {
                break;
            }
            out[j] = in[j] ^ block[j - i];
        }
    }
}
int main(int argc, char** argv) {
    int i;

    uint8_t key[] = "TaffyYongchu_Haha_Pff1t_Wahaha!!";

    uint8_t nonce[] = {
        0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x4a, 0x00, 0x00, 0x00, 0x00
        };

    uint8_t input[100];
    scanf("%s", input);
    uint8_t encrypt[100];
    uint8_t decrypt[100];

    ChaCha20XOR(key, 1, nonce, input, encrypt, strlen(input));
    // ChaCha20XOR(key, 1, nonce, encrypt, decrypt, strlen(input));
    //printf("%s\n", encrypt);

    uint8_t flag[] = { 0x8d,0x1d,0x55,0xf3,0xd0,0xb2,0x90,0x5,0x86,0x2f,0x10,0xf9,0x3c,0x37,0xe0,0x26,0x1b,0xde,0x3,0xc8,0x71,0xcb,0xe4,0xe5 };
    int v6 = 1;
    for (int i = 0; i < strlen(input); i++) {
        if (flag[i] != encrypt[i]) {
            v6 = 0;
        }
    }
    if (v6 ==1) {
        printf("You Are Right!\n");
    }
    else {
        printf("Wrong");
    }
    return 0;
}
```

## blowfish

### 加密/解密

```c
#pragma once

/*

使用BlowFish进行加解密
*/

//定义全局旧的pbox sbox 都是根据小数来的。

#define N               16

static const unsigned long ORIG_P[16 + 2] = {
    0x243F6A88L, 0x85A308D3L, 0x13198A2EL, 0x03707344L,
    0xA4093822L, 0x299F31D0L, 0x082EFA98L, 0xEC4E6C89L,
    0x452821E6L, 0x38D01377L, 0xBE5466CFL, 0x34E90C6CL,
    0xC0AC29B7L, 0xC97C50DDL, 0x3F84D5B5L, 0xB5470917L,
    0x9216D5D9L, 0x8979FB1BL
};

static const unsigned long ORIG_S[4][256] = {
    {   0xD1310BA6L, 0x98DFB5ACL, 0x2FFD72DBL, 0xD01ADFB7L,
     0xB8E1AFEDL, 0x6A267E96L, 0xBA7C9045L, 0xF12C7F99L,
     0x24A19947L, 0xB3916CF7L, 0x0801F2E2L, 0x858EFC16L,
     0x636920D8L, 0x71574E69L, 0xA458FEA3L, 0xF4933D7EL,
     0x0D95748FL, 0x728EB658L, 0x718BCD58L, 0x82154AEEL,
     0x7B54A41DL, 0xC25A59B5L, 0x9C30D539L, 0x2AF26013L,
     0xC5D1B023L, 0x286085F0L, 0xCA417918L, 0xB8DB38EFL,
     0x8E79DCB0L, 0x603A180EL, 0x6C9E0E8BL, 0xB01E8A3EL,
     0xD71577C1L, 0xBD314B27L, 0x78AF2FDAL, 0x55605C60L,
     0xE65525F3L, 0xAA55AB94L, 0x57489862L, 0x63E81440L,
     0x55CA396AL, 0x2AAB10B6L, 0xB4CC5C34L, 0x1141E8CEL,
     0xA15486AFL, 0x7C72E993L, 0xB3EE1411L, 0x636FBC2AL,
     0x2BA9C55DL, 0x741831F6L, 0xCE5C3E16L, 0x9B87931EL,
     0xAFD6BA33L, 0x6C24CF5CL, 0x7A325381L, 0x28958677L,
     0x3B8F4898L, 0x6B4BB9AFL, 0xC4BFE81BL, 0x66282193L,
     0x61D809CCL, 0xFB21A991L, 0x487CAC60L, 0x5DEC8032L,
     0xEF845D5DL, 0xE98575B1L, 0xDC262302L, 0xEB651B88L,
     0x23893E81L, 0xD396ACC5L, 0x0F6D6FF3L, 0x83F44239L,
     0x2E0B4482L, 0xA4842004L, 0x69C8F04AL, 0x9E1F9B5EL,
     0x21C66842L, 0xF6E96C9AL, 0x670C9C61L, 0xABD388F0L,
     0x6A51A0D2L, 0xD8542F68L, 0x960FA728L, 0xAB5133A3L,
     0x6EEF0B6CL, 0x137A3BE4L, 0xBA3BF050L, 0x7EFB2A98L,
     0xA1F1651DL, 0x39AF0176L, 0x66CA593EL, 0x82430E88L,
     0x8CEE8619L, 0x456F9FB4L, 0x7D84A5C3L, 0x3B8B5EBEL,
     0xE06F75D8L, 0x85C12073L, 0x401A449FL, 0x56C16AA6L,
     0x4ED3AA62L, 0x363F7706L, 0x1BFEDF72L, 0x429B023DL,
     0x37D0D724L, 0xD00A1248L, 0xDB0FEAD3L, 0x49F1C09BL,
     0x075372C9L, 0x80991B7BL, 0x25D479D8L, 0xF6E8DEF7L,
     0xE3FE501AL, 0xB6794C3BL, 0x976CE0BDL, 0x04C006BAL,
     0xC1A94FB6L, 0x409F60C4L, 0x5E5C9EC2L, 0x196A2463L,
     0x68FB6FAFL, 0x3E6C53B5L, 0x1339B2EBL, 0x3B52EC6FL,
     0x6DFC511FL, 0x9B30952CL, 0xCC814544L, 0xAF5EBD09L,
     0xBEE3D004L, 0xDE334AFDL, 0x660F2807L, 0x192E4BB3L,
     0xC0CBA857L, 0x45C8740FL, 0xD20B5F39L, 0xB9D3FBDBL,
     0x5579C0BDL, 0x1A60320AL, 0xD6A100C6L, 0x402C7279L,
     0x679F25FEL, 0xFB1FA3CCL, 0x8EA5E9F8L, 0xDB3222F8L,
     0x3C7516DFL, 0xFD616B15L, 0x2F501EC8L, 0xAD0552ABL,
     0x323DB5FAL, 0xFD238760L, 0x53317B48L, 0x3E00DF82L,
     0x9E5C57BBL, 0xCA6F8CA0L, 0x1A87562EL, 0xDF1769DBL,
     0xD542A8F6L, 0x287EFFC3L, 0xAC6732C6L, 0x8C4F5573L,
     0x695B27B0L, 0xBBCA58C8L, 0xE1FFA35DL, 0xB8F011A0L,
     0x10FA3D98L, 0xFD2183B8L, 0x4AFCB56CL, 0x2DD1D35BL,
     0x9A53E479L, 0xB6F84565L, 0xD28E49BCL, 0x4BFB9790L,
     0xE1DDF2DAL, 0xA4CB7E33L, 0x62FB1341L, 0xCEE4C6E8L,
        0xEF20CADAL, 0x36774C01L, 0xD07E9EFEL, 0x2BF11FB4L,
        0x95DBDA4DL, 0xAE909198L, 0xEAAD8E71L, 0x6B93D5A0L,
        0xD08ED1D0L, 0xAFC725E0L, 0x8E3C5B2FL, 0x8E7594B7L,
        0x8FF6E2FBL, 0xF2122B64L, 0x8888B812L, 0x900DF01CL,
        0x4FAD5EA0L, 0x688FC31CL, 0xD1CFF191L, 0xB3A8C1ADL,
        0x2F2F2218L, 0xBE0E1777L, 0xEA752DFEL, 0x8B021FA1L,
        0xE5A0CC0FL, 0xB56F74E8L, 0x18ACF3D6L, 0xCE89E299L,
        0xB4A84FE0L, 0xFD13E0B7L, 0x7CC43B81L, 0xD2ADA8D9L,
        0x165FA266L, 0x80957705L, 0x93CC7314L, 0x211A1477L,
        0xE6AD2065L, 0x77B5FA86L, 0xC75442F5L, 0xFB9D35CFL,
        0xEBCDAF0CL, 0x7B3E89A0L, 0xD6411BD3L, 0xAE1E7E49L,
        0x00250E2DL, 0x2071B35EL, 0x226800BBL, 0x57B8E0AFL,
        0x2464369BL, 0xF009B91EL, 0x5563911DL, 0x59DFA6AAL,
        0x78C14389L, 0xD95A537FL, 0x207D5BA2L, 0x02E5B9C5L,
        0x83260376L, 0x6295CFA9L, 0x11C81968L, 0x4E734A41L,
        0xB3472DCAL, 0x7B14A94AL, 0x1B510052L, 0x9A532915L,
        0xD60F573FL, 0xBC9BC6E4L, 0x2B60A476L, 0x81E67400L,
        0x08BA6FB5L, 0x571BE91FL, 0xF296EC6BL, 0x2A0DD915L,
        0xB6636521L, 0xE7B9F9B6L, 0xFF34052EL, 0xC5855664L,
        0x53B02D5DL, 0xA99F8FA1L, 0x08BA4799L, 0x6E85076AL   },
    {   0x4B7A70E9L, 0xB5B32944L, 0xDB75092EL, 0xC4192623L,
        0xAD6EA6B0L, 0x49A7DF7DL, 0x9CEE60B8L, 0x8FEDB266L,
        0xECAA8C71L, 0x699A17FFL, 0x5664526CL, 0xC2B19EE1L,
        0x193602A5L, 0x75094C29L, 0xA0591340L, 0xE4183A3EL,
        0x3F54989AL, 0x5B429D65L, 0x6B8FE4D6L, 0x99F73FD6L,
        0xA1D29C07L, 0xEFE830F5L, 0x4D2D38E6L, 0xF0255DC1L,
        0x4CDD2086L, 0x8470EB26L, 0x6382E9C6L, 0x021ECC5EL,
        0x09686B3FL, 0x3EBAEFC9L, 0x3C971814L, 0x6B6A70A1L,
        0x687F3584L, 0x52A0E286L, 0xB79C5305L, 0xAA500737L,
        0x3E07841CL, 0x7FDEAE5CL, 0x8E7D44ECL, 0x5716F2B8L,
        0xB03ADA37L, 0xF0500C0DL, 0xF01C1F04L, 0x0200B3FFL,
        0xAE0CF51AL, 0x3CB574B2L, 0x25837A58L, 0xDC0921BDL,
        0xD19113F9L, 0x7CA92FF6L, 0x94324773L, 0x22F54701L,
        0x3AE5E581L, 0x37C2DADCL, 0xC8B57634L, 0x9AF3DDA7L,
        0xA9446146L, 0x0FD0030EL, 0xECC8C73EL, 0xA4751E41L,
        0xE238CD99L, 0x3BEA0E2FL, 0x3280BBA1L, 0x183EB331L,
        0x4E548B38L, 0x4F6DB908L, 0x6F420D03L, 0xF60A04BFL,
        0x2CB81290L, 0x24977C79L, 0x5679B072L, 0xBCAF89AFL,
        0xDE9A771FL, 0xD9930810L, 0xB38BAE12L, 0xDCCF3F2EL,
        0x5512721FL, 0x2E6B7124L, 0x501ADDE6L, 0x9F84CD87L,
        0x7A584718L, 0x7408DA17L, 0xBC9F9ABCL, 0xE94B7D8CL,
        0xEC7AEC3AL, 0xDB851DFAL, 0x63094366L, 0xC464C3D2L,
        0xEF1C1847L, 0x3215D908L, 0xDD433B37L, 0x24C2BA16L,
        0x12A14D43L, 0x2A65C451L, 0x50940002L, 0x133AE4DDL,
        0x71DFF89EL, 0x10314E55L, 0x81AC77D6L, 0x5F11199BL,
        0x043556F1L, 0xD7A3C76BL, 0x3C11183BL, 0x5924A509L,
        0xF28FE6EDL, 0x97F1FBFAL, 0x9EBABF2CL, 0x1E153C6EL,
        0x86E34570L, 0xEAE96FB1L, 0x860E5E0AL, 0x5A3E2AB3L,
        0x771FE71CL, 0x4E3D06FAL, 0x2965DCB9L, 0x99E71D0FL,
        0x803E89D6L, 0x5266C825L, 0x2E4CC978L, 0x9C10B36AL,
        0xC6150EBAL, 0x94E2EA78L, 0xA5FC3C53L, 0x1E0A2DF4L,
        0xF2F74EA7L, 0x361D2B3DL, 0x1939260FL, 0x19C27960L,
        0x5223A708L, 0xF71312B6L, 0xEBADFE6EL, 0xEAC31F66L,
        0xE3BC4595L, 0xA67BC883L, 0xB17F37D1L, 0x018CFF28L,
        0xC332DDEFL, 0xBE6C5AA5L, 0x65582185L, 0x68AB9802L,
        0xEECEA50FL, 0xDB2F953BL, 0x2AEF7DADL, 0x5B6E2F84L,
        0x1521B628L, 0x29076170L, 0xECDD4775L, 0x619F1510L,
        0x13CCA830L, 0xEB61BD96L, 0x0334FE1EL, 0xAA0363CFL,
        0xB5735C90L, 0x4C70A239L, 0xD59E9E0BL, 0xCBAADE14L,
        0xEECC86BCL, 0x60622CA7L, 0x9CAB5CABL, 0xB2F3846EL,
        0x648B1EAFL, 0x19BDF0CAL, 0xA02369B9L, 0x655ABB50L,
        0x40685A32L, 0x3C2AB4B3L, 0x319EE9D5L, 0xC021B8F7L,
        0x9B540B19L, 0x875FA099L, 0x95F7997EL, 0x623D7DA8L,
        0xF837889AL, 0x97E32D77L, 0x11ED935FL, 0x16681281L,
        0x0E358829L, 0xC7E61FD6L, 0x96DEDFA1L, 0x7858BA99L,
        0x57F584A5L, 0x1B227263L, 0x9B83C3FFL, 0x1AC24696L,
        0xCDB30AEBL, 0x532E3054L, 0x8FD948E4L, 0x6DBC3128L,
        0x58EBF2EFL, 0x34C6FFEAL, 0xFE28ED61L, 0xEE7C3C73L,
        0x5D4A14D9L, 0xE864B7E3L, 0x42105D14L, 0x203E13E0L,
        0x45EEE2B6L, 0xA3AAABEAL, 0xDB6C4F15L, 0xFACB4FD0L,
        0xC742F442L, 0xEF6ABBB5L, 0x654F3B1DL, 0x41CD2105L,
        0xD81E799EL, 0x86854DC7L, 0xE44B476AL, 0x3D816250L,
        0xCF62A1F2L, 0x5B8D2646L, 0xFC8883A0L, 0xC1C7B6A3L,
        0x7F1524C3L, 0x69CB7492L, 0x47848A0BL, 0x5692B285L,
        0x095BBF00L, 0xAD19489DL, 0x1462B174L, 0x23820E00L,
        0x58428D2AL, 0x0C55F5EAL, 0x1DADF43EL, 0x233F7061L,
        0x3372F092L, 0x8D937E41L, 0xD65FECF1L, 0x6C223BDBL,
        0x7CDE3759L, 0xCBEE7460L, 0x4085F2A7L, 0xCE77326EL,
        0xA6078084L, 0x19F8509EL, 0xE8EFD855L, 0x61D99735L,
        0xA969A7AAL, 0xC50C06C2L, 0x5A04ABFCL, 0x800BCADCL,
        0x9E447A2EL, 0xC3453484L, 0xFDD56705L, 0x0E1E9EC9L,
        0xDB73DBD3L, 0x105588CDL, 0x675FDA79L, 0xE3674340L,
        0xC5C43465L, 0x713E38D8L, 0x3D28F89EL, 0xF16DFF20L,
        0x153E21E7L, 0x8FB03D4AL, 0xE6E39F2BL, 0xDB83ADF7L   },
    {   0xE93D5A68L, 0x948140F7L, 0xF64C261CL, 0x94692934L,
        0x411520F7L, 0x7602D4F7L, 0xBCF46B2EL, 0xD4A20068L,
        0xD4082471L, 0x3320F46AL, 0x43B7D4B7L, 0x500061AFL,
        0x1E39F62EL, 0x97244546L, 0x14214F74L, 0xBF8B8840L,
        0x4D95FC1DL, 0x96B591AFL, 0x70F4DDD3L, 0x66A02F45L,
        0xBFBC09ECL, 0x03BD9785L, 0x7FAC6DD0L, 0x31CB8504L,
        0x96EB27B3L, 0x55FD3941L, 0xDA2547E6L, 0xABCA0A9AL,
        0x28507825L, 0x530429F4L, 0x0A2C86DAL, 0xE9B66DFBL,
        0x68DC1462L, 0xD7486900L, 0x680EC0A4L, 0x27A18DEEL,
        0x4F3FFEA2L, 0xE887AD8CL, 0xB58CE006L, 0x7AF4D6B6L,
        0xAACE1E7CL, 0xD3375FECL, 0xCE78A399L, 0x406B2A42L,
        0x20FE9E35L, 0xD9F385B9L, 0xEE39D7ABL, 0x3B124E8BL,
        0x1DC9FAF7L, 0x4B6D1856L, 0x26A36631L, 0xEAE397B2L,
        0x3A6EFA74L, 0xDD5B4332L, 0x6841E7F7L, 0xCA7820FBL,
        0xFB0AF54EL, 0xD8FEB397L, 0x454056ACL, 0xBA489527L,
        0x55533A3AL, 0x20838D87L, 0xFE6BA9B7L, 0xD096954BL,
        0x55A867BCL, 0xA1159A58L, 0xCCA92963L, 0x99E1DB33L,
        0xA62A4A56L, 0x3F3125F9L, 0x5EF47E1CL, 0x9029317CL,
        0xFDF8E802L, 0x04272F70L, 0x80BB155CL, 0x05282CE3L,
        0x95C11548L, 0xE4C66D22L, 0x48C1133FL, 0xC70F86DCL,
        0x07F9C9EEL, 0x41041F0FL, 0x404779A4L, 0x5D886E17L,
        0x325F51EBL, 0xD59BC0D1L, 0xF2BCC18FL, 0x41113564L,
        0x257B7834L, 0x602A9C60L, 0xDFF8E8A3L, 0x1F636C1BL,
        0x0E12B4C2L, 0x02E1329EL, 0xAF664FD1L, 0xCAD18115L,
        0x6B2395E0L, 0x333E92E1L, 0x3B240B62L, 0xEEBEB922L,
        0x85B2A20EL, 0xE6BA0D99L, 0xDE720C8CL, 0x2DA2F728L,
        0xD0127845L, 0x95B794FDL, 0x647D0862L, 0xE7CCF5F0L,
        0x5449A36FL, 0x877D48FAL, 0xC39DFD27L, 0xF33E8D1EL,
        0x0A476341L, 0x992EFF74L, 0x3A6F6EABL, 0xF4F8FD37L,
        0xA812DC60L, 0xA1EBDDF8L, 0x991BE14CL, 0xDB6E6B0DL,
        0xC67B5510L, 0x6D672C37L, 0x2765D43BL, 0xDCD0E804L,
        0xF1290DC7L, 0xCC00FFA3L, 0xB5390F92L, 0x690FED0BL,
        0x667B9FFBL, 0xCEDB7D9CL, 0xA091CF0BL, 0xD9155EA3L,
        0xBB132F88L, 0x515BAD24L, 0x7B9479BFL, 0x763BD6EBL,
        0x37392EB3L, 0xCC115979L, 0x8026E297L, 0xF42E312DL,
        0x6842ADA7L, 0xC66A2B3BL, 0x12754CCCL, 0x782EF11CL,
        0x6A124237L, 0xB79251E7L, 0x06A1BBE6L, 0x4BFB6350L,
        0x1A6B1018L, 0x11CAEDFAL, 0x3D25BDD8L, 0xE2E1C3C9L,
        0x44421659L, 0x0A121386L, 0xD90CEC6EL, 0xD5ABEA2AL,
        0x64AF674EL, 0xDA86A85FL, 0xBEBFE988L, 0x64E4C3FEL,
        0x9DBC8057L, 0xF0F7C086L, 0x60787BF8L, 0x6003604DL,
        0xD1FD8346L, 0xF6381FB0L, 0x7745AE04L, 0xD736FCCCL,
        0x83426B33L, 0xF01EAB71L, 0xB0804187L, 0x3C005E5FL,
        0x77A057BEL, 0xBDE8AE24L, 0x55464299L, 0xBF582E61L,
        0x4E58F48FL, 0xF2DDFDA2L, 0xF474EF38L, 0x8789BDC2L,
        0x5366F9C3L, 0xC8B38E74L, 0xB475F255L, 0x46FCD9B9L,
        0x7AEB2661L, 0x8B1DDF84L, 0x846A0E79L, 0x915F95E2L,
        0x466E598EL, 0x20B45770L, 0x8CD55591L, 0xC902DE4CL,
        0xB90BACE1L, 0xBB8205D0L, 0x11A86248L, 0x7574A99EL,
        0xB77F19B6L, 0xE0A9DC09L, 0x662D09A1L, 0xC4324633L,
        0xE85A1F02L, 0x09F0BE8CL, 0x4A99A025L, 0x1D6EFE10L,
        0x1AB93D1DL, 0x0BA5A4DFL, 0xA186F20FL, 0x2868F169L,
        0xDCB7DA83L, 0x573906FEL, 0xA1E2CE9BL, 0x4FCD7F52L,
        0x50115E01L, 0xA70683FAL, 0xA002B5C4L, 0x0DE6D027L,
        0x9AF88C27L, 0x773F8641L, 0xC3604C06L, 0x61A806B5L,
        0xF0177A28L, 0xC0F586E0L, 0x006058AAL, 0x30DC7D62L,
        0x11E69ED7L, 0x2338EA63L, 0x53C2DD94L, 0xC2C21634L,
        0xBBCBEE56L, 0x90BCB6DEL, 0xEBFC7DA1L, 0xCE591D76L,
        0x6F05E409L, 0x4B7C0188L, 0x39720A3DL, 0x7C927C24L,
        0x86E3725FL, 0x724D9DB9L, 0x1AC15BB4L, 0xD39EB8FCL,
        0xED545578L, 0x08FCA5B5L, 0xD83D7CD3L, 0x4DAD0FC4L,
        0x1E50EF5EL, 0xB161E6F8L, 0xA28514D9L, 0x6C51133CL,
        0x6FD5C7E7L, 0x56E14EC4L, 0x362ABFCEL, 0xDDC6C837L,
        0xD79A3234L, 0x92638212L, 0x670EFA8EL, 0x406000E0L  },
    {   0x3A39CE37L, 0xD3FAF5CFL, 0xABC27737L, 0x5AC52D1BL,
        0x5CB0679EL, 0x4FA33742L, 0xD3822740L, 0x99BC9BBEL,
        0xD5118E9DL, 0xBF0F7315L, 0xD62D1C7EL, 0xC700C47BL,
        0xB78C1B6BL, 0x21A19045L, 0xB26EB1BEL, 0x6A366EB4L,
        0x5748AB2FL, 0xBC946E79L, 0xC6A376D2L, 0x6549C2C8L,
        0x530FF8EEL, 0x468DDE7DL, 0xD5730A1DL, 0x4CD04DC6L,
        0x2939BBDBL, 0xA9BA4650L, 0xAC9526E8L, 0xBE5EE304L,
        0xA1FAD5F0L, 0x6A2D519AL, 0x63EF8CE2L, 0x9A86EE22L,
        0xC089C2B8L, 0x43242EF6L, 0xA51E03AAL, 0x9CF2D0A4L,
        0x83C061BAL, 0x9BE96A4DL, 0x8FE51550L, 0xBA645BD6L,
        0x2826A2F9L, 0xA73A3AE1L, 0x4BA99586L, 0xEF5562E9L,
        0xC72FEFD3L, 0xF752F7DAL, 0x3F046F69L, 0x77FA0A59L,
        0x80E4A915L, 0x87B08601L, 0x9B09E6ADL, 0x3B3EE593L,
        0xE990FD5AL, 0x9E34D797L, 0x2CF0B7D9L, 0x022B8B51L,
        0x96D5AC3AL, 0x017DA67DL, 0xD1CF3ED6L, 0x7C7D2D28L,
        0x1F9F25CFL, 0xADF2B89BL, 0x5AD6B472L, 0x5A88F54CL,
        0xE029AC71L, 0xE019A5E6L, 0x47B0ACFDL, 0xED93FA9BL,
        0xE8D3C48DL, 0x283B57CCL, 0xF8D56629L, 0x79132E28L,
        0x785F0191L, 0xED756055L, 0xF7960E44L, 0xE3D35E8CL,
        0x15056DD4L, 0x88F46DBAL, 0x03A16125L, 0x0564F0BDL,
        0xC3EB9E15L, 0x3C9057A2L, 0x97271AECL, 0xA93A072AL,
        0x1B3F6D9BL, 0x1E6321F5L, 0xF59C66FBL, 0x26DCF319L,
        0x7533D928L, 0xB155FDF5L, 0x03563482L, 0x8ABA3CBBL,
        0x28517711L, 0xC20AD9F8L, 0xABCC5167L, 0xCCAD925FL,
        0x4DE81751L, 0x3830DC8EL, 0x379D5862L, 0x9320F991L,
        0xEA7A90C2L, 0xFB3E7BCEL, 0x5121CE64L, 0x774FBE32L,
        0xA8B6E37EL, 0xC3293D46L, 0x48DE5369L, 0x6413E680L,
        0xA2AE0810L, 0xDD6DB224L, 0x69852DFDL, 0x09072166L,
        0xB39A460AL, 0x6445C0DDL, 0x586CDECFL, 0x1C20C8AEL,
        0x5BBEF7DDL, 0x1B588D40L, 0xCCD2017FL, 0x6BB4E3BBL,
        0xDDA26A7EL, 0x3A59FF45L, 0x3E350A44L, 0xBCB4CDD5L,
        0x72EACEA8L, 0xFA6484BBL, 0x8D6612AEL, 0xBF3C6F47L,
        0xD29BE463L, 0x542F5D9EL, 0xAEC2771BL, 0xF64E6370L,
        0x740E0D8DL, 0xE75B1357L, 0xF8721671L, 0xAF537D5DL,
        0x4040CB08L, 0x4EB4E2CCL, 0x34D2466AL, 0x0115AF84L,
        0xE1B00428L, 0x95983A1DL, 0x06B89FB4L, 0xCE6EA048L,
        0x6F3F3B82L, 0x3520AB82L, 0x011A1D4BL, 0x277227F8L,
        0x611560B1L, 0xE7933FDCL, 0xBB3A792BL, 0x344525BDL,
        0xA08839E1L, 0x51CE794BL, 0x2F32C9B7L, 0xA01FBAC9L,
        0xE01CC87EL, 0xBCC7D1F6L, 0xCF0111C3L, 0xA1E8AAC7L,
        0x1A908749L, 0xD44FBD9AL, 0xD0DADECBL, 0xD50ADA38L,
        0x0339C32AL, 0xC6913667L, 0x8DF9317CL, 0xE0B12B4FL,
        0xF79E59B7L, 0x43F5BB3AL, 0xF2D519FFL, 0x27D9459CL,
        0xBF97222CL, 0x15E6FC2AL, 0x0F91FC71L, 0x9B941525L,
        0xFAE59361L, 0xCEB69CEBL, 0xC2A86459L, 0x12BAA8D1L,
        0xB6C1075EL, 0xE3056A0CL, 0x10D25065L, 0xCB03A442L,
        0xE0EC6E0EL, 0x1698DB3BL, 0x4C98A0BEL, 0x3278E964L,
        0x9F1F9532L, 0xE0D392DFL, 0xD3A0342BL, 0x8971F21EL,
        0x1B0A7441L, 0x4BA3348CL, 0xC5BE7120L, 0xC37632D8L,
        0xDF359F8DL, 0x9B992F2EL, 0xE60B6F47L, 0x0FE3F11DL,
        0xE54CDA54L, 0x1EDAD891L, 0xCE6279CFL, 0xCD3E7E6FL,
        0x1618B166L, 0xFD2C1D05L, 0x848FD2C5L, 0xF6FB2299L,
        0xF523F357L, 0xA6327623L, 0x93A83531L, 0x56CCCD02L,
        0xACF08162L, 0x5A75EBB5L, 0x6E163697L, 0x88D273CCL,
        0xDE966292L, 0x81B949D0L, 0x4C50901BL, 0x71C65614L,
        0xE6C6C7BDL, 0x327A140AL, 0x45E1D006L, 0xC3F27B9AL,
        0xC9AA53FDL, 0x62A80F00L, 0xBB25BFE2L, 0x35BDD2F6L,
        0x71126905L, 0xB2040222L, 0xB6CBCF7CL, 0xCD769C2BL,
        0x53113EC0L, 0x1640E3D3L, 0x38ABBD60L, 0x2547ADF0L,
        0xBA38209CL, 0xF746CE76L, 0x77AFA1C5L, 0x20756060L,
        0x85CBFE4EL, 0x8AE88DD8L, 0x7AAAF9B0L, 0x4CF9AA7EL,
        0x1948C25CL, 0x02FB8A8CL, 0x01C36AE4L, 0xD6EBE1F9L,
        0x90D4F869L, 0xA65CDEA0L, 0x3F09252DL, 0xC208E69FL,
        0xB74E6132L, 0xCE77E25BL, 0x578FDFE3L, 0x3AC372E6L  }
};

#define N 16
//定义初始化需要用到的加密结构
typedef struct _BLOWFISH_CTX
{
    //定义初始化的pbox 以及 sbox 在程序中进行初始化
    unsigned int pbox[N + 2];  //总共18
    unsigned int sbox[4][256];
}BLOWFISH_CTX, * PBLOWFISH_CTX;

/*
初始化函数 此函数功能如下
1.接受key 与 keylen参数（当然keylen）可以自己计算
2.初始化sbox 将全局的sbox的内容复制到CTX中的sbox中
3.初始化pbox pbox的初始化方法如下
    1.迭代18论。然后每一轮都设置CTX的pbox
    2.CTX.pbox需要使用全局pbox ^ data
    3.data是一个四字节整数。其中存储的就是key的四个字节。
      key = "12345678abc"
      每一轮中 data = "1234"
               data = "5678"
               data = "abc1" //注意这里当超出keylen的时候。 data获取的key要从0开始
               。。。。
*/
bool BlowFishInit(BLOWFISH_CTX* blowCtx, unsigned char* key, unsigned int keylen);

/*
F函数
F函数是将一个32位数分别进行拆分。 拆分为四组。 每一组都作为sbox的索引值
然后进行下列运算

(（s1[a] + s2[b]) ^ s3[c]) + s4[d]
在编程中sbox是数组是从零开始。 所以s1 对应s[0]  s2对应s[1]
在编程中总结下公式：

temap = s[0][a] + s[1][b]
teamp = temp ^ s[2][c]'
temp =  temp + s[3][d]
简单的记住就是 ((a+b) ^ c)+d;
当然每个都对应下标为 0 1 2 3  s[0][a] s[1][b] s[2][c] s[3][d]
最后返回结果值 return temp
*/
static unsigned long F(BLOWFISH_CTX* ctx, unsigned long x);
//signed int F(PBLOWFISH_CTX blowCtx,unsigned int Data);
/*
加密函数：
首次用在初始化中是对一个64位0进行加密。
一次加密八个字节
核心思想为 加密左边与右边数据
左边数据直接 ^ PBOX
右边数据 = 右边数据 ^ f(左边数据）
然后进行交换。
以上是16轮的交换
剩下一轮则是

左边 = 左边^PBOX[N+1]
右边 = 右边^pbox[N]
最后设置相关数值

*/
void BlowFish_Encry(PBLOWFISH_CTX blowCtx, unsigned int* left, unsigned int* right);

/*
跟加密一样。只不过结果相反步骤如下：
首先遍历从最后一轮开始逐次递减

最后一轮数据 右边= 右边^PBOX[1] 左边数据 = 左边数据 ^pbox[0]
*/
void BlowFish_Decrypt(PBLOWFISH_CTX blowCtx, unsigned int* left, unsigned int* right);
```

```c
#include "blow.h"
#include <string>
using namespace std;
bool BlowFishInit(BLOWFISH_CTX* blowCtx, unsigned char* key, unsigned int keylen)
{
    //设置传入的CTX中的SBOX值
    for (int Row = 0; Row < 4; Row++)
    {
        for (int Col = 0; Col < 256; Col++)
        {
            blowCtx->sbox[Row][Col] = ORIG_S[Row][Col];
        }
    }

    /*
    设置pbox
    1.循环18轮
    2.每轮都设置ctx.pbox值与data ^
    3.data = *(DWORD*)key[0] key[1].....
    */
    int KeyIndex = 0;
    for (int index = 0; index < N + 2; index++)
    {
        unsigned int data = 0;
        //填充data 将key的字符设置到data当中
        for (int k = 0; k < 4; k++)
        {
            //通过移位设置每个字符
            data = (data << 8) | key[KeyIndex];
            KeyIndex++;
            //如果超出了key长度 那么key要从开始
            if (KeyIndex >= keylen)
                KeyIndex = 0;
        }
        //否则不满足
        blowCtx->pbox[index] = ORIG_P[index] ^ data;
    }

    //对一个64位0 进行加密。加密结果的输出设置到pbox[i]与pbox[i+1]中
    unsigned int Data1 = 0;
    unsigned int Data2 = 0;
    for (int i = 0; i < N + 2; i += 2)
    {
        BlowFish_Encry(blowCtx, &Data1, &Data2);
        blowCtx->pbox[i] = Data1;
        blowCtx->pbox[i + 1] = Data2;
    }
    //初始化Sbox
    for (int i = 0; i < 4; i++)
    {
        for (int j = 0; j < 256; j += 2)
        {
            BlowFish_Encry(blowCtx, &Data1, &Data2);
            blowCtx->sbox[i][j] = Data1;
            blowCtx->sbox[i][j + 1] = Data2;
        }
    }
    return true;
}

//unsigned int F(PBLOWFISH_CTX blowCtx, unsigned int Data)
//{
//
//    unsigned int a, b, c, d;
//    /*
//    利用位运算 取出下标值
//    */
//
//   a = (Data  >> 24) & 0xFF;
//   b = (Data >> 16) & 0xFF;
//   c = (Data >> 8) & 0xFf;
//   d = Data & 0xFF;
//
//
//    int TempValue = blowCtx->sbox[0][a] + blowCtx->sbox[1][b];
//    TempValue = TempValue ^ blowCtx->sbox[2][c];
//    TempValue = TempValue + blowCtx->sbox[3][d];
//    //公式 ((a+b)^c)+d
//    return TempValue;
//}
static unsigned long F(BLOWFISH_CTX* ctx, unsigned long x) {
    unsigned short a, b, c, d;
    unsigned long  y;

    /* d = (unsigned short)(x & 0xFF);
     x >>= 8;
     c = (unsigned short)(x & 0xFF);
     x >>= 8;
     b = (unsigned short)(x & 0xFF);
     x >>= 8;
     a = (unsigned short)(x & 0xFF);

     //都可以使用
     */
    a = (x >> 24) & 0xFF;
    b = (x >> 16) & 0xFF;
    c = (x >> 8) & 0xFf;
    d = x & 0xFF;

    y = ctx->sbox[0][a] + ctx->sbox[1][b];
    y = y ^ ctx->sbox[2][c];
    y = y + ctx->sbox[3][d];

    return y;
}

void BlowFish_Encry(PBLOWFISH_CTX blowCtx, unsigned int* left, unsigned int* right)
{
    unsigned long  Xl;
    unsigned long  Xr;
    unsigned long  temp;
    short       i;

    //加密部分首先将其分为left跟right两组。 每一组分别32位
    Xl = *left;
    Xr = *right;

    for (i = 0; i < N; ++i) {
        Xl = Xl ^ blowCtx->pbox[i];
        Xr = F(blowCtx, Xl) ^ Xr;

        temp = Xl;
        Xl = Xr;						//交换左右的值。 l = R r= l 继续下一轮循环。总共16轮
        Xr = temp;
    }

    temp = Xl;
    Xl = Xr;                          //16轮完毕之后交换变量
    Xr = temp;

    Xr = Xr ^ blowCtx->pbox[N];              //最后进行一次疑或
    Xl = Xl ^ blowCtx->pbox[N + 1];

    *left = Xl;
    *right = Xr;

}

void BlowFish_Decrypt(PBLOWFISH_CTX blowCtx, unsigned int* left, unsigned int* right)
{
    unsigned int Xl = *left;
    unsigned int Xr = *right;

    //倒着循环
    for (int i = N + 1; i > 1; --i)
    {
        Xl = Xl ^ blowCtx->pbox[i];
        Xr = Xr ^ F(blowCtx, Xl);

        //继续左右交换
        unsigned int temp = Xl;
        Xl = Xr;
        Xr = temp;
    }

    //最后一轮继续交换
    unsigned int temp = Xl;
    Xl = Xr;
    Xr = temp;

    //返还原
    Xr = Xr ^ blowCtx->pbox[1];
    Xl = Xl ^ blowCtx->pbox[0];

    //设置变量返回
    *left = Xl;
    *right = Xr;
}

int main()
{
    const char* key = "IBinary";

    unsigned char plain[8] = { 0x01,0x23,0x45,0x67,0x89,0xAB,0xCD,0xEF };
    unsigned int b[2] = { 0 };
    for (int k = 0; k < 2; k++) {
        b[k] = (unsigned char)plain[k * 4]<<24 |
            ((unsigned char)plain[k * 4 + 1] << 16) |
            ((unsigned char)plain[k * 4 + 2] << 8) |
            ((unsigned char)plain[k * 4 + 3]);
    }
    unsigned int L = b[0];
    unsigned int R = b[1];
    printf("plaintext : L=%08X R=%08X\n", L, R);

    // 第 1 步：密钥扩展，把 "IBinary" 揉进 pbox 和 sbox
    BLOWFISH_CTX ctx;
    BlowFishInit(&ctx, (unsigned char*)key, strlen(key));

    // 第 2 步：加密，密文直接写回 L、R
    BlowFish_Encry(&ctx, &L, &R);
    printf("ciphertext: L=%08X R=%08X\n", L, R);

    // 第 3 步：解密，验证能还原回 1 和 2
    BlowFish_Decrypt(&ctx, &L, &R);
    printf("decrypt   : L=%08X R=%08X\n", L, R);
}
```

CBC模式

```c
int main()
{
    const char* key = "IBinary";

    unsigned char plain[16] = { 0x01,0x23,0x45,0x67,0x89,0xAB,0xCD,0xEF,0x01,0x23,0x45,0x67,0x89,0xAB,0xCD,0xEF };
    unsigned int b[4] = { 0 };
    for (int k = 0; k < sizeof(plain)/sizeof(int); k++) {
        b[k] = (unsigned char)plain[k * 4]<<24 |
            ((unsigned char)plain[k * 4 + 1] << 16) |
            ((unsigned char)plain[k * 4 + 2] << 8) |
            ((unsigned char)plain[k * 4 + 3]);
    }

    unsigned char iv[8] = { 0x01,0x23,0x45,0x67,0x89,0xAB,0xCD,0xEF };
   // printf("plaintext : L=%08X R=%08X\n", L, R);

    // 第 1 步：密钥扩展，把 "IBinary" 揉进 pbox 和 sbox
    BLOWFISH_CTX ctx;
    BlowFishInit(&ctx, (unsigned char*)key, strlen(key));
    unsigned int iviv[2] = { 0 };
    for (int k = 0; k < sizeof(iviv) / sizeof(int); k++) {
        iviv[k] = (unsigned char)iv[k * 4] << 24 |
            ((unsigned char)iv[k * 4 + 1] << 16) |
            ((unsigned char)iv[k * 4 + 2] << 8) |
            ((unsigned char)iv[k * 4 + 3]);
    }
    // 第 2 步：加密，密文直接写回 L、R
    unsigned int temp[2] = { 0 };
    for (int i = 0; i < 4; i += 2) {
        temp[0] = b[i];
        temp[1] = b[i + 1];
        temp[0] ^= iviv[0];
        temp[1] ^= iviv[1];
        BlowFish_Encry(&ctx, &temp[0], &temp[1]);
        iviv[0] = temp[0];
        iviv[1] = temp[1];
        b[i] = temp[0];
        b[i + 1] = temp[1];
    }

    printf("ciphertext: L=%08X R=%08X\n", b[0], b[1]);
    printf("ciphertext: L=%08X R=%08X\n", b[2], b[3]);
    unsigned int temp_de[2] = { 0 };
    unsigned int iviv_de[2] = { 0 };
    for (int k = 0; k < sizeof(iv) / sizeof(int); k++) {
        iviv_de[k] = (unsigned char)iv[k * 4] << 24 |
            ((unsigned char)iv[k * 4 + 1] << 16) |
            ((unsigned char)iv[k * 4 + 2] << 8) |
            ((unsigned char)iv[k * 4 + 3]);
    }
    // 第 3 步：解密，验证能还原回 1 和 2
    for (int i = 0; i < 4; i += 2) {
        unsigned int cipherL = b[i];        // 先保存当前密文块W
        unsigned int cipherR = b[i + 1];
        temp_de[0] = b[i];
        temp_de[1] = b[i + 1];
        BlowFish_Decrypt(&ctx, &temp_de[0], &temp_de[1]);

        temp_de[0] ^= iviv_de[0];           // 异或"上一块密文"（第一块是 IV）
        temp_de[1] ^= iviv_de[1];
        iviv_de[0] = cipherL;               // 链上放密文
        iviv_de[1] = cipherR;
        b[i] = temp_de[0];
        b[i + 1] = temp_de[1];
    }
    printf("decrypt   : L=%08X R=%08X\n", b[0], b[1]);
    printf("decrypt   : L=%08X R=%08X\n", b[2], b[3]);
}
```

## base64

```c
#include<stdio.h>
#include<string.h>
#include<stdlib.h>

unsigned char* base64_encode(const char* str0)
{
	unsigned char* str = (unsigned char*)str0;	//转为unsigned char无符号,移位操作时可以防止错误
	unsigned char base64_map[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";//数组形式,方便修改
	long len;				//base64处理后的字符串长度
	long str_len;			//源字符串长度
	long flag;				//用于标识模3后的余数
	unsigned char* res;		//返回的字符串
	str_len = strlen((const char*)str);
	switch (str_len % 3)	//判断模3的余数
	{
	case 0:flag = 0; len = str_len / 3 * 4; break;
	case 1:flag = 1; len = (str_len / 3 + 1) * 4; break;
	case 2:flag = 2; len = (str_len / 3 + 1) * 4; break;
	}
	res = (unsigned char*)malloc(sizeof(unsigned char) * len + 1);
	for (int i = 0, j = 0; j < str_len - flag; j += 3, i += 4)//先处理整除部分
	{
		//注意&运算和位移运算的优先级,是先位移后与或非
		res[i] = base64_map[str[j] >> 2];
		res[i + 1] = base64_map[(str[j] & 0x3) << 4 | str[j + 1] >> 4];
		res[i + 2] = base64_map[(str[j + 1] & 0xf) << 2 | (str[j + 2] >> 6)];
		res[i + 3] = base64_map[str[j + 2] & 0x3f];
	}
	//不满足被三整除时,要矫正
	switch (flag)
	{
	case 0:break;	//满足时直接退出
	case 1:res[len - 4] = base64_map[str[str_len - 1] >> 2];	//只剩一个字符时,右移两位得到高六位
		res[len - 3] = base64_map[(str[str_len - 1] & 0x3) << 4];//获得低二位再右移四位,自动补0
		res[len - 2] = res[len - 1] = '='; break;				//最后两个补=
	case 2:
		res[len - 4] = base64_map[str[str_len - 2] >> 2];				//剩两个字符时,右移两位得高六位
		res[len - 3] = base64_map[(str[str_len - 2] & 0x3) << 4 | str[str_len - 1] >> 4];	//第一个字符低二位和第二个字符高四位
		res[len - 2] = base64_map[(str[str_len - 1] & 0xf) << 2];	//第二个字符低四位,左移两位自动补0
		res[len - 1] = '=';											//最后一个补=
		break;
	}
	res[len] = '\0';	//补上字符串结束标识
	return res;
}
unsigned char findPos(const unsigned char* base64_map, unsigned char c)//查找下标所在位置
{
	for (int i = 0; i < strlen((const char*)base64_map); i++)
	{
		if (base64_map[i] == c)
			return i;
	}
}
unsigned char* base64_decode(const char* code0)
{
	unsigned char* code = (unsigned char*)code0;
	unsigned char base64_map[] = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";
	long len, str_len, flag = 0;
	unsigned char* res;
	len = strlen((const char*)code);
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
		str_len = len / 4 * 3;
	res = (unsigned char*)malloc(sizeof(unsigned char) * str_len + 1);
	for (int i = 0, j = 0; j < str_len - flag; j += 3, i += 4)
	{
		unsigned char a[4];
		a[0] = findPos(base64_map, code[i]);		//code[]每一个字符对应base64表中的位置,用位置值反推原始数据值
		a[1] = findPos(base64_map, code[i + 1]);
		a[2] = findPos(base64_map, code[i + 2]);
		a[3] = findPos(base64_map, code[i + 3]);
		res[j] = a[0] << 2 | a[1] >> 4;		//取出第一个字符对应base64表的十进制数的前6位与第二个字符对应base64表的十进制数的后2位进行组合
		res[j + 1] = a[1] << 4 | a[2] >> 2;	//取出第二个字符对应base64表的十进制数的后4位与第三个字符对应bas464表的十进制数的后4位进行组合
		res[j + 2] = a[2] << 6 | a[3];	   //取出第三个字符对应base64表的十进制数的后2位与第4个字符进行组合
	}

	switch (flag)
	{
		char a[1024];
	case 0:break;
	case 1:
	{
		a[0] = findPos(base64_map, code[len - 4]);
		a[1] = findPos(base64_map, code[len - 3]);
		res[str_len - 1] = a[0] << 2 | a[1] >> 4;
		break;
	}
	case 2: {
		a[0] = findPos(base64_map, code[len - 4]);
		a[1] = findPos(base64_map, code[len - 3]);
		a[2] = findPos(base64_map, code[len - 2]);
		res[str_len - 2] = a[0] << 2 | a[1] >> 4;
		res[str_len - 1] = a[1] << 4 | a[2] >> 2;
		break;
	}
	}
	res[str_len] = '\0';
	return res;
}

int main()
{
	//测试数据 hello
	//aGVsbG8=
	//aGVsbG82
	//aGVsbG==
	char str[100];
	int flag;
	printf("请选择功能:\n");
	printf("1.base64加密\n");
	printf("2.base64解密\n");
	scanf("%d", &flag);
	printf("请输入字符串:\n");
	scanf("%s", str);
	if (flag == 1)
		printf("加密后的字符串是:%s", base64_encode(str));
	else
		printf("解密后的字符串是:%s", base64_decode(str));
	return 0;
}
```

## DES

### 加密/解密

```c
#include <cstdio>
#include <cstring>

//  IP 初始置换表
const int IP_Init_Table[64] =
{
    58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6, 64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17,  9, 1, 59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39, 31, 23, 15, 7
};

//  E 扩展表
const int E_Table[48] =
{
    32,  1,  2,  3,  4,  5,  4,  5,  6,  7,  8,  9,
     8,  9, 10, 11, 12, 13, 12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21, 20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29, 28, 29, 30, 31, 32,  1
};

//  P 盒
const int P_Table[32] =
{
    16, 7, 20, 21, 29, 12, 28, 17,  1, 15, 23, 26,  5, 18, 31, 10,
     2, 8, 24, 14, 32, 27,  3,  9, 19, 13, 30,  6, 22, 11,  4, 25
};

//  IP 逆置换表
const int IPR_Table[64] =
{
    40, 8, 48, 16, 56, 24, 64, 32, 39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30, 37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28, 35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26, 33, 1, 41,  9, 49, 17, 57, 25
};

//  密钥第一次置换表
const int PC1_Table[56] =
{
    57, 49, 41, 33, 25, 17,  9,  1, 58, 50, 42, 34, 26, 18,
    10,  2, 59, 51, 43, 35, 27, 19, 11,  3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,  7, 62, 54, 46, 38, 30, 22,
    14,  6, 61, 53, 45, 37, 29, 21, 13,  5, 28, 20, 12,  4
};

//  密钥第二次置换表
const int PC2_Table[48] =
{
    14, 17, 11, 24,  1,  5,  3, 28, 15,  6, 21, 10,
    23, 19, 12,  4, 26,  8, 16,  7, 27, 20, 13,  2,
    41, 52, 31, 37, 47, 55, 30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32
};

//  S 盒
const int S_Box[8][4][16] =
{
    //  s1
    14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7,
    0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8,
    4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0,
    15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13,
    //  s2
    15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10,
    3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5,
    0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15,
    13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9,
    //  s3
    10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8,
    13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1,
    13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7,
    1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12,
    //  s4
    7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15,
    13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9,
    10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4,
    3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14,
    //  s5
    2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9,
    14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6,
    4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14,
    11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3,
    //  s6
    12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11,
    10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8,
    9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6,
    4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13,
    //  s7
    4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1,
    13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6,
    1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2,
    6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12,
    //  s8
    13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7,
    1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2,
    7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8,
    2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11
};

/*
 *  类型转换函数 I
 *  将 char 型转化为二进制形式
 *  8 * sizeof(char) = 8(位) 8 个字符 64 位
 */
void CharToBit(const char input[], int output[], int bits)
{
    for (int j = 0; j < 8; j++)
    {
        for (int i = 0; i < 8; i++)
        {
            output[7 * (j + 1) - i + j] = (input[j] >> i) & 1;
        }
    }
}

/*
 *  类型转换函数 II
 *  将二进制形式转化为 char 型
 */
void BitToChar(const int intput[], char output[], int bits)
{
    for (int j = 0; j < 8; j++)
    {
        for (int i = 0; i < 8; i++)
        {
            output[j] = output[j] * 2 + intput[i + 8 * j];
        }
    }
}

/*
 *  异或函数
 *  将数组 INA 和 INB 进行异或操作，并且保存在 INA 中
 */
void Xor(int* INA, int* INB, int len)
{
    for (int i = 0; i < len; i++)
    {
        *(INA + i) = *(INA + i) ^ *(INB + i);
    }
}

/*
 *  IP 初始置换函数
 *  IP 根据 IP 初始置换表进行初始置换
 */
void IP_Init_Rep(const int input[64], int output[64], const int table[64])
{
    for (int i = 0; i < 64; i++)
    {
        output[i] = input[table[i] - 1];
    }
}

/*
 *  E 扩展置换函数
 *  根据 E 扩展表进行扩展
 */
void E_Extend(const int input[32], int output[48], const int table[48])
{
    for (int i = 0; i < 48; i++)
    {
        output[i] = input[table[i] - 1];
    }
}

/*
 *  P 置换函数
 *  根据 P 盒进行置换
 */
void P_Rep(const int input[32], int output[32], const int table[32])
{
    for (int i = 0; i < 32; i++)
    {
        output[i] = input[table[i] - 1];
    }
}

/*
 *  IP 逆置换函数
 *  IP 根据 IP 逆置换表进行置换
 */
void IP_Inv_Rep(const int input[64], int output[64], const int table[64])
{
    for (int i = 0; i < 64; i++)
    {
        output[i] = input[table[i] - 1];
    }
}

/*
 *  密匙第一次置换函数
 *  根据密匙第一次置换表进行置换
 */
void PC_1(const int input[64], int output[56], const int table[56])
{
    for (int i = 0; i < 56; i++)
    {
        output[i] = input[table[i] - 1];
    }
}

/*
 *  密匙第二次置换函数
 *  根据密匙第二次置换表进行置换
 */
void PC_2(const int input[56], int output[48], const int table[48])
{
    for (int i = 0; i < 48; i++)
    {
        output[i] = input[table[i] - 1];
    }
}

/*
 *  S 盒压缩函数
 *  根据 8 个 S 盒进行压缩
 */
void S_Comp(const int input[48], int output[32], const int table[8][4][16])
{
    int INT[8];
    for (int i = 0, j = 0; i < 48; i = i + 6)
    {
        INT[j] = table[j][(input[i] << 1)
            + (input[i + 5])][(input[i + 1] << 3)
            + (input[i + 2] << 2)
            + (input[i + 3] << 1)
            + (input[i + 4])];
        j++;
    }
    for (int j = 0; j < 8; j++)
    {
        for (int i = 0; i < 4; i++)
        {
            output[3 * (j + 1) - i + j] = (INT[j] >> i) & 1;
        }
    }
}

/*
 *  轮迭代函数
 *  DES 核心迭代部分
 */
void F_func(const int input[32], int output[32], int subKey[48])
{
    int len = 48;
    int temp0[48] = { 0 };
    int temp1[32] = { 0 };
    E_Extend(input, temp0, E_Table);
    Xor(temp0, subKey, len);
    S_Comp(temp0, temp1, S_Box);
    P_Rep(temp1, output, P_Table);
}

/*
 *  密匙循环左移函数
 *  密匙在不同轮数都要进行不同的左移操作
 */
void RotateL(const int input[28], int output[28], int leftCount)
{
    int len = 28;
    for (int i = 0; i < len; i++)
    {
        output[i] = input[(i + leftCount) % len];
    }
}

/*
 *  子密匙生成函数
 *  生成 subKey，在第 1、2、9、16 轮循环左移 1 位，其他轮循环左移 2 位
 */
void subKey_fun(const int input[64], int subKey[16][48])
{
    int loop0 = 1, loop1 = 2;
    int c[28], d[28];
    int pc_1[56] = { 0 };
    int pc_2[16][56] = { 0 };
    int rotatel_c[16][28] = { 0 };
    int rotatel_d[16][28] = { 0 };

    PC_1(input, pc_1, PC1_Table);
    for (int i = 0; i < 28; i++)
    {
        c[i] = pc_1[i];
        d[i] = pc_1[i + 28];
    }

    int leftCount = 0;
    for (int i = 1; i < 17; i++)
    {
        if (i == 1 || i == 2 || i == 9 || i == 16)
        {
            leftCount += loop0;
            RotateL(c, rotatel_c[i - 1], leftCount);
            RotateL(d, rotatel_d[i - 1], leftCount);
        }
        else
        {
            leftCount += loop1;
            RotateL(c, rotatel_c[i - 1], leftCount);
            RotateL(d, rotatel_d[i - 1], leftCount);
        }
    }

    for (int i = 0; i < 16; i++)
    {
        for (int j = 0; j < 28; j++)
        {
            pc_2[i][j] = rotatel_c[i][j];
            pc_2[i][j + 28] = rotatel_d[i][j];
        }
    }

    for (int i = 0; i < 16; i++)
    {
        PC_2(pc_2[i], subKey[i], PC2_Table);
    }
}

/*
 *  DES 加密函数
 *  传入明文 input 和密匙 inKey，获取 64 位二进制密文 output
 */
void DES_Efun(const char input[8], char inKey[8], int output[64])
{
    int ip[64] = { 0 };
    int output_1[64] = { 0 };
    int subKeys[16][48];
    int chartobit[64] = { 0 };
    int key[64];
    int l[17][32], r[17][32];

    CharToBit(input, chartobit, 8);
    IP_Init_Rep(chartobit, ip, IP_Init_Table);
    CharToBit(inKey, key, 8);
    subKey_fun(key, subKeys);

    for (int i = 0; i < 32; i++)
    {
        l[0][i] = ip[i];
        r[0][i] = ip[32 + i];
    }
    for (int j = 1; j < 16; j++)    //  15 轮迭代
    {
        for (int k = 0; k < 32; k++)
        {
            l[j][k] = r[j - 1][k];
        }
        F_func(r[j - 1], r[j], subKeys[j - 1]);
        Xor(r[j], l[j - 1], 32);
    }

    int t = 0;
    for (t = 0; t < 32; t++)        //  第 16 轮迭代
    {
        r[16][t] = r[15][t];
    }
    F_func(r[15], l[16], subKeys[15]);
    Xor(l[16], l[15], 32);

    for (t = 0; t < 32; t++)
    {
        output_1[t] = l[16][t];
        output_1[32 + t] = r[16][t];
    }
    IP_Inv_Rep(output_1, output, IPR_Table);
}

/*
 *  DES 解密函数
 *  传入 64 位二进制密文 input 和密匙 inKey 获取明文 output
 */
void DES_Dfun(const int input[64], char inKey[8], char output[8])
{
    int ip[64] = { 0 };
    int output_1[64] = { 0 };
    int output_2[64] = { 0 };
    int subKeys[16][48];
    int key[64];
    int l[17][32], r[17][32];

    IP_Init_Rep(input, ip, IP_Init_Table);
    CharToBit(inKey, key, 8);
    subKey_fun(key, subKeys);
    for (int i = 0; i < 32; i++)
    {
        l[0][i] = ip[i];
        r[0][i] = ip[32 + i];
    }
    for (int j = 1; j < 16; j++)    //  15 轮迭代
    {
        for (int k = 0; k < 32; k++)
        {
            l[j][k] = r[j - 1][k];
        }
        F_func(r[j - 1], r[j], subKeys[16 - j]);
        Xor(r[j], l[j - 1], 32);
    }

    int t = 0;
    for (t = 0; t < 32; t++)        //  第 16 轮迭代
    {
        r[16][t] = r[15][t];
    }
    F_func(r[15], l[16], subKeys[0]);
    Xor(l[16], l[15], 32);

    for (t = 0; t < 32; t++)
    {
        output_1[t] = l[16][t];
        output_1[32 + t] = r[16][t];
    }
    IP_Inv_Rep(output_1, output_2, IPR_Table);
    BitToChar(output_2, output, 8);
}
void print_binary_as_hex(int* binary, int length) {
    printf("密文(十六进制):\n");
    for (int i = 0; i < length; i += 8) {
        unsigned char byte = 0;
        for (int j = 0; j < 8; j++) {
            byte = (byte << 1) | binary[i + j];
        }
        printf("%02X ", byte);
        if ((i / 8 + 1) % 8 == 0) printf("\n");
    }
}
int output[64] = { 0 };
char A[9] = "11111111";
char B[9] = { 0x13, 0x34, 0x57, 0x79, 0x9B, 0xBC, 0xDF, 0xF1 };

int main()
{

    DES_Efun(A, B, output);

    putchar(10);
    printf("密文:\n");

    print_binary_as_hex(output, 128);

    putchar(10);
    printf("对密文进行解密\n");

    DES_Dfun(output, B, A);

    printf("明文:\n");
    for (int i = 0; i < 8; i++)
    {
        printf("%c", A[i]);
    }
    putchar(10);

    return 0;
}
```

### 3des

```c
#include <string.h>
#include <stdio.h>

#define EN0 0   /* MODE == encrypt */
#define DE1 1   /* MODE == decrypt */

typedef struct
{
    unsigned long ek[32];
    unsigned long dk[32];
} des_ctx;

static unsigned long SP1[64] = {
    0x01010400L, 0x00000000L, 0x00010000L, 0x01010404L,
    0x01010004L, 0x00010404L, 0x00000004L, 0x00010000L,
    0x00000400L, 0x01010400L, 0x01010404L, 0x00000400L,
    0x01000404L, 0x01010004L, 0x01000000L, 0x00000004L,
    0x00000404L, 0x01000400L, 0x01000400L, 0x00010400L,
    0x00010400L, 0x01010000L, 0x01010000L, 0x01000404L,
    0x00010004L, 0x01000004L, 0x01000004L, 0x00010004L,
    0x00000000L, 0x00000404L, 0x00010404L, 0x01000000L,
    0x00010000L, 0x01010404L, 0x00000004L, 0x01010000L,
    0x01010400L, 0x01000000L, 0x01000000L, 0x00000400L,
    0x01010004L, 0x00010000L, 0x00010400L, 0x01000004L,
    0x00000400L, 0x00000004L, 0x01000404L, 0x00010404L,
    0x01010404L, 0x00010004L, 0x01010000L, 0x01000404L,
    0x01000004L, 0x00000404L, 0x00010404L, 0x01010400L,
    0x00000404L, 0x01000400L, 0x01000400L, 0x00000000L,
    0x00010004L, 0x00010400L, 0x00000000L, 0x01010004L };

static unsigned long SP2[64] = {
    0x80108020L, 0x80008000L, 0x00008000L, 0x00108020L,
    0x00100000L, 0x00000020L, 0x80100020L, 0x80008020L,
    0x80000020L, 0x80108020L, 0x80108000L, 0x80000000L,
    0x80008000L, 0x00100000L, 0x00000020L, 0x80100020L,
    0x00108000L, 0x00100020L, 0x80008020L, 0x00000000L,
    0x80000000L, 0x00008000L, 0x00108020L, 0x80100000L,
    0x00100020L, 0x80000020L, 0x00000000L, 0x00108000L,
    0x00008020L, 0x80108000L, 0x80100000L, 0x00008020L,
    0x00000000L, 0x00108020L, 0x80100020L, 0x00100000L,
    0x80008020L, 0x80100000L, 0x80108000L, 0x00008000L,
    0x80100000L, 0x80008000L, 0x00000020L, 0x80108020L,
    0x00108020L, 0x00000020L, 0x00008000L, 0x80000000L,
    0x00008020L, 0x80108000L, 0x00100000L, 0x80000020L,
    0x00100020L, 0x80008020L, 0x80000020L, 0x00100020L,
    0x00108000L, 0x00000000L, 0x80008000L, 0x00008020L,
    0x80000000L, 0x80100020L, 0x80108020L, 0x00108000L };

static unsigned long SP3[64] = {
    0x00000208L, 0x08020200L, 0x00000000L, 0x08020008L,
    0x08000200L, 0x00000000L, 0x00020208L, 0x08000200L,
    0x00020008L, 0x08000008L, 0x08000008L, 0x00020000L,
    0x08020208L, 0x00020008L, 0x08020000L, 0x00000208L,
    0x08000000L, 0x00000008L, 0x08020200L, 0x00000200L,
    0x00020200L, 0x08020000L, 0x08020008L, 0x00020208L,
    0x08000208L, 0x00020200L, 0x00020000L, 0x08000208L,
    0x00000008L, 0x08020208L, 0x00000200L, 0x08000000L,
    0x08020200L, 0x08000000L, 0x00020008L, 0x00000208L,
    0x00020000L, 0x08020200L, 0x08000200L, 0x00000000L,
    0x00000200L, 0x00020008L, 0x08020208L, 0x08000200L,
    0x08000008L, 0x00000200L, 0x00000000L, 0x08020008L,
    0x08000208L, 0x00020000L, 0x08000000L, 0x08020208L,
    0x00000008L, 0x00020208L, 0x00020200L, 0x08000008L,
    0x08020000L, 0x08000208L, 0x00000208L, 0x08020000L,
    0x00020208L, 0x00000008L, 0x08020008L, 0x00020200L };

static unsigned long SP4[64] = {
    0x00802001L, 0x00002081L, 0x00002081L, 0x00000080L,
    0x00802080L, 0x00800081L, 0x00800001L, 0x00002001L,
    0x00000000L, 0x00802000L, 0x00802000L, 0x00802081L,
    0x00000081L, 0x00000000L, 0x00800080L, 0x00800001L,
    0x00000001L, 0x00002000L, 0x00800000L, 0x00802001L,
    0x00000080L, 0x00800000L, 0x00002001L, 0x00002080L,
    0x00800081L, 0x00000001L, 0x00002080L, 0x00800080L,
    0x00002000L, 0x00802080L, 0x00802081L, 0x00000081L,
    0x00800080L, 0x00800001L, 0x00802000L, 0x00802081L,
    0x00000081L, 0x00000000L, 0x00000000L, 0x00802000L,
    0x00002080L, 0x00800080L, 0x00800081L, 0x00000001L,
    0x00802001L, 0x00002081L, 0x00002081L, 0x00000080L,
    0x00802081L, 0x00000081L, 0x00000001L, 0x00002000L,
    0x00800001L, 0x00002001L, 0x00802080L, 0x00800081L,
    0x00002001L, 0x00002080L, 0x00800000L, 0x00802001L,
    0x00000080L, 0x00800000L, 0x00002000L, 0x00802080L };

static unsigned long SP5[64] = {
    0x00000100L, 0x02080100L, 0x02080000L, 0x42000100L,
    0x00080000L, 0x00000100L, 0x40000000L, 0x02080000L,
    0x40080100L, 0x00080000L, 0x02000100L, 0x40080100L,
    0x42000100L, 0x42080000L, 0x00080100L, 0x40000000L,
    0x02000000L, 0x40080000L, 0x40080000L, 0x00000000L,
    0x40000100L, 0x42080100L, 0x42080100L, 0x02000100L,
    0x42080000L, 0x40000100L, 0x00000000L, 0x42000000L,
    0x02080100L, 0x02000000L, 0x42000000L, 0x00080100L,
    0x00080000L, 0x42000100L, 0x00000100L, 0x02000000L,
    0x40000000L, 0x02080000L, 0x42000100L, 0x40080100L,
    0x02000100L, 0x40000000L, 0x42080000L, 0x02080100L,
    0x40080100L, 0x00000100L, 0x02000000L, 0x42080000L,
    0x42080100L, 0x00080100L, 0x42000000L, 0x42080100L,
    0x02080000L, 0x00000000L, 0x40080000L, 0x42000000L,
    0x00080100L, 0x02000100L, 0x40000100L, 0x00080000L,
    0x00000000L, 0x40080000L, 0x02080100L, 0x40000100L };

static unsigned long SP6[64] = {
    0x20000010L, 0x20400000L, 0x00004000L, 0x20404010L,
    0x20400000L, 0x00000010L, 0x20404010L, 0x00400000L,
    0x20004000L, 0x00404010L, 0x00400000L, 0x20000010L,
    0x00400010L, 0x20004000L, 0x20000000L, 0x00004010L,
    0x00000000L, 0x00400010L, 0x20004010L, 0x00004000L,
    0x00404000L, 0x20004010L, 0x00000010L, 0x20400010L,
    0x20400010L, 0x00000000L, 0x00404010L, 0x20404000L,
    0x00004010L, 0x00404000L, 0x20404000L, 0x20000000L,
    0x20004000L, 0x00000010L, 0x20400010L, 0x00404000L,
    0x20404010L, 0x00400000L, 0x00004010L, 0x20000010L,
    0x00400000L, 0x20004000L, 0x20000000L, 0x00004010L,
    0x20000010L, 0x20404010L, 0x00404000L, 0x20400000L,
    0x00404010L, 0x20404000L, 0x00000000L, 0x20400010L,
    0x00000010L, 0x00004000L, 0x20400000L, 0x00404010L,
    0x00004000L, 0x00400010L, 0x20004010L, 0x00000000L,
    0x20404000L, 0x20000000L, 0x00400010L, 0x20004010L };

static unsigned long SP7[64] = {
    0x00200000L, 0x04200002L, 0x04000802L, 0x00000000L,
    0x00000800L, 0x04000802L, 0x00200802L, 0x04200800L,
    0x04200802L, 0x00200000L, 0x00000000L, 0x04000002L,
    0x00000002L, 0x04000000L, 0x04200002L, 0x00000802L,
    0x04000800L, 0x00200802L, 0x00200002L, 0x04000800L,
    0x04000002L, 0x04200000L, 0x04200800L, 0x00200002L,
    0x04200000L, 0x00000800L, 0x00000802L, 0x04200802L,
    0x00200800L, 0x00000002L, 0x04000000L, 0x00200800L,
    0x04000000L, 0x00200800L, 0x00200000L, 0x04000802L,
    0x04000802L, 0x04200002L, 0x04200002L, 0x00000002L,
    0x00200002L, 0x04000000L, 0x04000800L, 0x00200000L,
    0x04200800L, 0x00000802L, 0x00200802L, 0x04200800L,
    0x00000802L, 0x04000002L, 0x04200802L, 0x04200000L,
    0x00200800L, 0x00000000L, 0x00000002L, 0x04200802L,
    0x00000000L, 0x00200802L, 0x04200000L, 0x00000800L,
    0x04000002L, 0x04000800L, 0x00000800L, 0x00200002L };

static unsigned long SP8[64] = {
    0x10001040L, 0x00001000L, 0x00040000L, 0x10041040L,
    0x10000000L, 0x10001040L, 0x00000040L, 0x10000000L,
    0x00040040L, 0x10040000L, 0x10041040L, 0x00041000L,
    0x10041000L, 0x00041040L, 0x00001000L, 0x00000040L,
    0x10040000L, 0x10000040L, 0x10001000L, 0x00001040L,
    0x00041000L, 0x00040040L, 0x10040040L, 0x10041000L,
    0x00001040L, 0x00000000L, 0x00000000L, 0x10040040L,
    0x10000040L, 0x10001000L, 0x00041040L, 0x00040000L,
    0x00041040L, 0x00040000L, 0x10041000L, 0x00001000L,
    0x00000040L, 0x10040040L, 0x00001000L, 0x00041040L,
    0x10001000L, 0x00000040L, 0x10000040L, 0x10040000L,
    0x10040040L, 0x10000000L, 0x00040000L, 0x10001040L,
    0x00000000L, 0x10041040L, 0x00040040L, 0x10000040L,
    0x10040000L, 0x10001000L, 0x10001040L, 0x00000000L,
    0x10041040L, 0x00041000L, 0x00041000L, 0x00001040L,
    0x00001040L, 0x00040040L, 0x10000000L, 0x10041000L };

#define   CRCSEED 0x7529

static void scrunch(unsigned char*, unsigned long*);
static void unscrun(unsigned long*, unsigned char*);
static void desfunc(unsigned long*, unsigned long*);
static void cookey(unsigned long*);
void usekey(register unsigned long* from);

static unsigned long KnL[32] = { 0L };
//static unsigned long KnR[32] = { 0L };
//static unsigned long Kn3[32] = { 0L };
//static unsigned char Df_Key[24] = {
//  0x01,0x23,0x45,0x67,0x89,0xab,0xcd,0xef,
//  0xfe,0xdc,0xba,0x98,0x76,0x54,0x32,0x10,
//  0x89,0xab,0xcd,0xef,0x01,0x23,0x45,0x67 };

static unsigned short bytebit[8] = {
    0200, 0100, 040, 020, 010, 04, 02, 01 };

static unsigned long bigbyte[24] = {
    0x800000L,  0x400000L,  0x200000L,  0x100000L,
    0x80000L,   0x40000L,   0x20000L,   0x10000L,
    0x8000L,    0x4000L,    0x2000L,    0x1000L,
    0x800L,     0x400L,     0x200L,     0x100L,
    0x80L,      0x40L,      0x20L,      0x10L,
    0x8L,       0x4L,       0x2L,       0x1L };

/* Use the key schedule specified in the Standard (ANSI X3.92-1981). */

static unsigned char pc1[56] = {
    56, 48, 40, 32, 24, 16,  8,  0, 57, 49, 41, 33, 25, 17,
     9,  1, 58, 50, 42, 34, 26, 18, 10,  2, 59, 51, 43, 35,
    62, 54, 46, 38, 30, 22, 14,  6, 61, 53, 45, 37, 29, 21,
    13,  5, 60, 52, 44, 36, 28, 20, 12,  4, 27, 19, 11,  3 };

static unsigned char totrot[16] = {                                                 //魔改的地方
   1,2,4,6,8,10,12,14,15,17,19,21,23,25,27,28 };

static unsigned char pc2[48] = {
    13, 16, 10, 23,  0,  4,  2, 27, 14,  5, 20,  9,
    22, 18, 11,  3, 25,  7, 15,  6, 26, 19, 12,  1,
    40, 51, 30, 36, 46, 54, 29, 39, 50, 44, 32, 47,
    43, 48, 38, 55, 33, 52, 45, 41, 49, 35, 28, 31 };

void deskey(unsigned char* key, short edf)   /* Thanks to James Gillogly & Phil Karn! */
{
    register int i, j, l, m, n;
    unsigned char pc1m[56], pcr[56];
    unsigned long kn[32];

    for (j = 0; j < 56; j++)
    {
        l = pc1[j];
        m = l & 07;
        pc1m[j] = (key[l >> 3] & bytebit[m]) ? 1 : 0;
    }
    for (i = 0; i < 16; i++)
    {
        if (edf == DE1) m = (15 - i) << 1;
        else m = i << 1;
        n = m + 1;
        kn[m] = kn[n] = 0L;
        for (j = 0; j < 28; j++)
        {
            l = j + totrot[i];
            if (l < 28) pcr[j] = pc1m[l];
            else pcr[j] = pc1m[l - 28];
        }
        for (j = 28; j < 56; j++)
        {
            l = j + totrot[i];
            if (l < 56) pcr[j] = pc1m[l];
            else pcr[j] = pc1m[l - 28];
        }
        for (j = 0; j < 24; j++)
        {
            if (pcr[pc2[j]]) kn[m] |= bigbyte[j];
            if (pcr[pc2[j + 24]]) kn[n] |= bigbyte[j];
        }
    }
    cookey(kn);
    return;
}

static void cookey(register unsigned long* raw1)
{
    register unsigned long* cook, * raw0;
    unsigned long dough[32];
    register int i;

    cook = dough;
    for (i = 0; i < 16; i++, raw1++)
    {
        raw0 = raw1++;
        *cook = (*raw0 & 0x00fc0000L) << 6;
        *cook |= (*raw0 & 0x00000fc0L) << 10;
        *cook |= (*raw1 & 0x00fc0000L) >> 10;
        *cook++ |= (*raw1 & 0x00000fc0L) >> 6;
        *cook = (*raw0 & 0x0003f000L) << 12;
        *cook |= (*raw0 & 0x0000003fL) << 16;
        *cook |= (*raw1 & 0x0003f000L) >> 4;
        *cook++ |= (*raw1 & 0x0000003fL);
    }
    usekey(dough);
    return;
}

void cpkey(register unsigned long* into)
{
    register unsigned long* from, * endp;

    from = KnL, endp = &KnL[32];
    while (from < endp) *into++ = *from++;
    return;
}

void usekey(register unsigned long* from)
{
    register unsigned long* to, * endp;

    to = KnL, endp = &KnL[32];
    while (to < endp) *to++ = *from++;
    return;
}

void des(unsigned char* inblock, unsigned char* outblock)
{
    unsigned long work[2];

    scrunch(inblock, work);
    desfunc(work, KnL);
    unscrun(work, outblock);
    return;
}

static void scrunch(register unsigned char* outof, register unsigned long* into)
{
    *into = (*outof++ & 0xffL) << 24;
    *into |= (*outof++ & 0xffL) << 16;
    *into |= (*outof++ & 0xffL) << 8;
    *into++ |= (*outof++ & 0xffL);
    *into = (*outof++ & 0xffL) << 24;
    *into |= (*outof++ & 0xffL) << 16;
    *into |= (*outof++ & 0xffL) << 8;
    *into |= (*outof & 0xffL);
    return;
}

static void unscrun(register unsigned long* outof, register unsigned char* into)
{
    *into++ = (unsigned char)((*outof >> 24) & 0xffL);
    *into++ = (unsigned char)((*outof >> 16) & 0xffL);
    *into++ = (unsigned char)((*outof >> 8) & 0xffL);
    *into++ = (unsigned char)(*outof++ & 0xffL);
    *into++ = (unsigned char)((*outof >> 24) & 0xffL);
    *into++ = (unsigned char)((*outof >> 16) & 0xffL);
    *into++ = (unsigned char)((*outof >> 8) & 0xffL);
    *into = (unsigned char)(*outof & 0xffL);
    return;
}

static void desfunc(register unsigned long* block, register unsigned long* keys)
{
    register unsigned long fval, work, right, leftt;
    register int round;

    leftt = block[0];
    right = block[1];
    work = ((leftt >> 4) ^ right) & 0x0f0f0f0fL;
    right ^= work;
    leftt ^= (work << 4);
    work = ((leftt >> 16) ^ right) & 0x0000ffffL;
    right ^= work;
    leftt ^= (work << 16);
    work = ((right >> 2) ^ leftt) & 0x33333333L;
    leftt ^= work;
    right ^= (work << 2);
    work = ((right >> 8) ^ leftt) & 0x00ff00ffL;
    leftt ^= work;
    right ^= (work << 8);
    right = ((right << 1) | ((right >> 31) & 1L)) & 0xffffffffL;
    work = (leftt ^ right) & 0xaaaaaaaaL;
    leftt ^= work;
    right ^= work;
    leftt = ((leftt << 1) | ((leftt >> 31) & 1L)) & 0xffffffffL;

    for (round = 0; round < 8; round++)
    {
        work = (right << 28) | (right >> 4);
        work ^= *keys++;
        fval = SP7[work & 0x3fL];
        fval |= SP5[(work >> 8) & 0x3fL];
        fval |= SP3[(work >> 16) & 0x3fL];
        fval |= SP1[(work >> 24) & 0x3fL];
        work = right ^ *keys++;
        fval |= SP8[work & 0x3fL];
        fval |= SP6[(work >> 8) & 0x3fL];
        fval |= SP4[(work >> 16) & 0x3fL];
        fval |= SP2[(work >> 24) & 0x3fL];
        leftt ^= fval;
        work = (leftt << 28) | (leftt >> 4);
        work ^= *keys++;
        fval = SP7[work & 0x3fL];
        fval |= SP5[(work >> 8) & 0x3fL];
        fval |= SP3[(work >> 16) & 0x3fL];
        fval |= SP1[(work >> 24) & 0x3fL];
        work = leftt ^ *keys++;
        fval |= SP8[work & 0x3fL];
        fval |= SP6[(work >> 8) & 0x3fL];
        fval |= SP4[(work >> 16) & 0x3fL];
        fval |= SP2[(work >> 24) & 0x3fL];
        right ^= fval;
    }

    right = (right << 31) | (right >> 1);
    work = (leftt ^ right) & 0xaaaaaaaaL;
    leftt ^= work;
    right ^= work;
    leftt = (leftt << 31) | (leftt >> 1);
    work = ((leftt >> 8) ^ right) & 0x00ff00ffL;
    right ^= work;
    leftt ^= (work << 8);
    work = ((leftt >> 2) ^ right) & 0x33333333L;
    right ^= work;
    leftt ^= (work << 2);
    work = ((right >> 16) ^ leftt) & 0x0000ffffL;
    leftt ^= work;
    right ^= (work << 16);
    work = ((right >> 4) ^ leftt) & 0x0f0f0f0fL;
    leftt ^= work;
    right ^= (work << 4);
    *block++ = right;
    *block = leftt;
    return;
}

/* Validation sets:
 *
 * Single-length key, single-length plaintext -
 * Key    : 0123 4567 89ab cdef
 * Plain  : 0123 4567 89ab cde7
 * Cipher : c957 4425 6a5e d31d
 *****************************************************************/

void des_key(des_ctx* dc, unsigned char* key)
{
    deskey(key, EN0);
    cpkey(dc->ek);
    deskey(key, DE1);
    cpkey(dc->dk);
}

/*Encrypt several blocks in ECB mode. Caller is responsible for short blocks. */
void des_enc(des_ctx* dc, unsigned char* data, int blocks)
{
    unsigned long work[2];
    int i;
    unsigned char* cp;
    cp = data;
    for (i = 0; i < blocks; i++)
    {
        scrunch(cp, work);
        desfunc(work, dc->ek);
        unscrun(work, cp);
        cp += 8;
    }
}

void des_dec(des_ctx* dc, unsigned char* data, int blocks)
{
    unsigned long work[2];
    int i;
    unsigned char* cp;
    cp = data;

    for (i = 0; i < blocks; i++)
    {
        scrunch(cp, work);
        desfunc(work, dc->dk);
        unscrun(work, cp);
        cp += 8;
    }
}

int des_encrypt(const unsigned char* Key, const unsigned char KeyLen, const unsigned char* PlainContent, unsigned char* CipherContent, const int BlockCount)
{
    des_ctx dc;
    unsigned char  keyEn[8];
    unsigned char  keyDe[8];

    if ((BlockCount == 0) || (Key == NULL) || (CipherContent == NULL) || (PlainContent == NULL))
    {
        return -1;
    }

    if ((KeyLen != 8) && (KeyLen != 16))
    {
        return -1;
    }

    memcpy(CipherContent, PlainContent, BlockCount * 8);

    switch (KeyLen)
    {
    case 8:    // DES
        memcpy(keyEn, Key, 8);               //keyEn
        des_key(&dc, keyEn);
        des_enc(&dc, CipherContent, BlockCount);
        break;
    case 16:    // 3DES
        memcpy(keyEn, Key, 8);               //keyEn
        memcpy(keyDe, Key + 8, 8);      //keyDe
        des_key(&dc, keyEn);
        des_enc(&dc, CipherContent, BlockCount);

        des_key(&dc, keyDe);
        des_dec(&dc, CipherContent, BlockCount);

        des_key(&dc, keyEn);
        des_enc(&dc, CipherContent, BlockCount);
        break;

    default:
        return -1;
    }
    return 0;
}

int des_decrypt(const unsigned char* Key, const unsigned char KeyLen, const unsigned char* CipherContent, unsigned char* PlainContent, const int BlockCount)
{
    des_ctx dc;
    unsigned char keyEn[8];
    unsigned char keyDe[8];

    if ((BlockCount == 0) || (Key == NULL) || (CipherContent == NULL) || (PlainContent == NULL))
    {
        return -1;
    }

    if ((KeyLen != 8) && (KeyLen != 16))
    {
        return -1;
    }

    memcpy(PlainContent, CipherContent, BlockCount * 8);

    switch (KeyLen)
    {
    case 8:    // DES
        memcpy(keyEn, Key, 8);               //keyEn
        des_key(&dc, keyEn);
        des_dec(&dc, PlainContent, BlockCount);
        break;
    case 16:
        memcpy(keyEn, Key, 8);               //keyEn
        memcpy(keyDe, Key + 8, 8);        //keyDe
        des_key(&dc, keyEn);
        des_dec(&dc, PlainContent, BlockCount);

        des_key(&dc, keyDe);
        des_enc(&dc, PlainContent, BlockCount);

        des_key(&dc, keyEn);
        des_dec(&dc, PlainContent, BlockCount);
        break;
    default:
        return -1;
    }
    return 0;
}

int main()
{
    unsigned char i;
    unsigned char plain[64];
    unsigned char cipher[64];
    unsigned char key[16] = "123456789012345";
    for (int i = 0; i < 16; i++)
        printf("%x", key[i]);
    unsigned char data[65];

    char string[] = "333936147332632923d96353321d3345636826d26314621d3349330463126348";
    for (int i = 0; i < 64; i++) {
        data[i] = string[i];
    }
    memcpy((void*)plain, data, 64);
    des_encrypt(key, 8, plain, cipher, 8);

    if (des_decrypt(key, 8, cipher, plain, 8) == 0x0) {
        printf("sc_des plain data: \n");
        for (i = 0; i < 64; i++) {
            printf("%c", plain[i]);
        }
        printf(("\n"));
    }
    else {
        printf("sc_des failed \n");
    }

    return 0;
}
```

## AES

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* ============================================================
 * AES-128/192/256 完整实现（在原教学版基础上补全）
 * 补全内容：
 *   1. 修复 GFMul 缺少 n=4/8 分支（原来返回未初始化值）
 *   2. 支持 16/24/32 字节密钥（AES-128/192/256），原版只支持 16
 *   3. PKCS#7 填充，明文长度不再必须是 16 的倍数
 *   4. 补上 CBC 模式
 *   5. 密钥长度改为显式传入，不再用 strlen（可含 0x00 的二进制密钥）
 *   6. 删除死代码 ReS()（逆S盒表 S2 已直接给出，无需再生成）
 * ============================================================ */

static const int S[16][16] = { 0x63, 0x7c, 0x77, 0x7b, 0xf2, 0x6b, 0x6f, 0xc5, 0x30, 0x01, 0x67, 0x2b, 0xfe, 0xd7, 0xab, 0x76,
    0xca, 0x82, 0xc9, 0x7d, 0xfa, 0x59, 0x47, 0xf0, 0xad, 0xd4, 0xa2, 0xaf, 0x9c, 0xa4, 0x72, 0xc0,
    0xb7, 0xfd, 0x93, 0x26, 0x36, 0x3f, 0xf7, 0xcc, 0x34, 0xa5, 0xe5, 0xf1, 0x71, 0xd8, 0x31, 0x15,
    0x04, 0xc7, 0x23, 0xc3, 0x18, 0x96, 0x05, 0x9a, 0x07, 0x12, 0x80, 0xe2, 0xeb, 0x27, 0xb2, 0x75,
    0x09, 0x83, 0x2c, 0x1a, 0x1b, 0x6e, 0x5a, 0xa0, 0x52, 0x3b, 0xd6, 0xb3, 0x29, 0xe3, 0x2f, 0x84,
    0x53, 0xd1, 0x00, 0xed, 0x20, 0xfc, 0xb1, 0x5b, 0x6a, 0xcb, 0xbe, 0x39, 0x4a, 0x4c, 0x58, 0xcf,
    0xd0, 0xef, 0xaa, 0xfb, 0x43, 0x4d, 0x33, 0x85, 0x45, 0xf9, 0x02, 0x7f, 0x50, 0x3c, 0x9f, 0xa8,
    0x51, 0xa3, 0x40, 0x8f, 0x92, 0x9d, 0x38, 0xf5, 0xbc, 0xb6, 0xda, 0x21, 0x10, 0xff, 0xf3, 0xd2,
    0xcd, 0x0c, 0x13, 0xec, 0x5f, 0x97, 0x44, 0x17, 0xc4, 0xa7, 0x7e, 0x3d, 0x64, 0x5d, 0x19, 0x73,
    0x60, 0x81, 0x4f, 0xdc, 0x22, 0x2a, 0x90, 0x88, 0x46, 0xee, 0xb8, 0x14, 0xde, 0x5e, 0x0b, 0xdb,
    0xe0, 0x32, 0x3a, 0x0a, 0x49, 0x06, 0x24, 0x5c, 0xc2, 0xd3, 0xac, 0x62, 0x91, 0x95, 0xe4, 0x79,
    0xe7, 0xc8, 0x37, 0x6d, 0x8d, 0xd5, 0x4e, 0xa9, 0x6c, 0x56, 0xf4, 0xea, 0x65, 0x7a, 0xae, 0x08,
    0xba, 0x78, 0x25, 0x2e, 0x1c, 0xa6, 0xb4, 0xc6, 0xe8, 0xdd, 0x74, 0x1f, 0x4b, 0xbd, 0x8b, 0x8a,
    0x70, 0x3e, 0xb5, 0x66, 0x48, 0x03, 0xf6, 0x0e, 0x61, 0x35, 0x57, 0xb9, 0x86, 0xc1, 0x1d, 0x9e,
    0xe1, 0xf8, 0x98, 0x11, 0x69, 0xd9, 0x8e, 0x94, 0x9b, 0x1e, 0x87, 0xe9, 0xce, 0x55, 0x28, 0xdf,
    0x8c, 0xa1, 0x89, 0x0d, 0xbf, 0xe6, 0x42, 0x68, 0x41, 0x99, 0x2d, 0x0f, 0xb0, 0x54, 0xbb, 0x16 };

static const int S2[16][16] = { 0x52, 0x09, 0x6a, 0xd5, 0x30, 0x36, 0xa5, 0x38, 0xbf, 0x40, 0xa3, 0x9e, 0x81, 0xf3, 0xd7, 0xfb,
    0x7c, 0xe3, 0x39, 0x82, 0x9b, 0x2f, 0xff, 0x87, 0x34, 0x8e, 0x43, 0x44, 0xc4, 0xde, 0xe9, 0xcb,
    0x54, 0x7b, 0x94, 0x32, 0xa6, 0xc2, 0x23, 0x3d, 0xee, 0x4c, 0x95, 0x0b, 0x42, 0xfa, 0xc3, 0x4e,
    0x08, 0x2e, 0xa1, 0x66, 0x28, 0xd9, 0x24, 0xb2, 0x76, 0x5b, 0xa2, 0x49, 0x6d, 0x8b, 0xd1, 0x25,
    0x72, 0xf8, 0xf6, 0x64, 0x86, 0x68, 0x98, 0x16, 0xd4, 0xa4, 0x5c, 0xcc, 0x5d, 0x65, 0xb6, 0x92,
    0x6c, 0x70, 0x48, 0x50, 0xfd, 0xed, 0xb9, 0xda, 0x5e, 0x15, 0x46, 0x57, 0xa7, 0x8d, 0x9d, 0x84,
    0x90, 0xd8, 0xab, 0x00, 0x8c, 0xbc, 0xd3, 0x0a, 0xf7, 0xe4, 0x58, 0x05, 0xb8, 0xb3, 0x45, 0x06,
    0xd0, 0x2c, 0x1e, 0x8f, 0xca, 0x3f, 0x0f, 0x02, 0xc1, 0xaf, 0xbd, 0x03, 0x01, 0x13, 0x8a, 0x6b,
    0x3a, 0x91, 0x11, 0x41, 0x4f, 0x67, 0xdc, 0xea, 0x97, 0xf2, 0xcf, 0xce, 0xf0, 0xb4, 0xe6, 0x73,
    0x96, 0xac, 0x74, 0x22, 0xe7, 0xad, 0x35, 0x85, 0xe2, 0xf9, 0x37, 0xe8, 0x1c, 0x75, 0xdf, 0x6e,
    0x47, 0xf1, 0x1a, 0x71, 0x1d, 0x29, 0xc5, 0x89, 0x6f, 0xb7, 0x62, 0x0e, 0xaa, 0x18, 0xbe, 0x1b,
    0xfc, 0x56, 0x3e, 0x4b, 0xc6, 0xd2, 0x79, 0x20, 0x9a, 0xdb, 0xc0, 0xfe, 0x78, 0xcd, 0x5a, 0xf4,
    0x1f, 0xdd, 0xa8, 0x33, 0x88, 0x07, 0xc7, 0x31, 0xb1, 0x12, 0x10, 0x59, 0x27, 0x80, 0xec, 0x5f,
    0x60, 0x51, 0x7f, 0xa9, 0x19, 0xb5, 0x4a, 0x0d, 0x2d, 0xe5, 0x7a, 0x9f, 0x93, 0xc9, 0x9c, 0xef,
    0xa0, 0xe0, 0x3b, 0x4d, 0xae, 0x2a, 0xf5, 0xb0, 0xc8, 0xeb, 0xbb, 0x3c, 0x83, 0x53, 0x99, 0x61,
    0x17, 0x2b, 0x04, 0x7e, 0xba, 0x77, 0xd6, 0x26, 0xe1, 0x69, 0x14, 0x63, 0x55, 0x21, 0x0c, 0x7d };

static int getLeft4Bit(int num) {
    int left = num & 0x000000f0;
    return left >> 4;
}

static int getRight4Bit(int num) {
    return num & 0x0000000f;
}

static int getNumFromSBox(int index) {
    int row = getLeft4Bit(index);
    int col = getRight4Bit(index);
    return S[row][col];
}

static int getNumFromS1Box(int index) {
    int row = getLeft4Bit(index);
    int col = getRight4Bit(index);
    return S2[row][col];
}

static int getIntFromChar(char c) {
    int result = (int)c;
    return result & 0x000000ff;
}

/* 16 字节按列填入 4x4 状态矩阵（AES 标准列优先） */
static void convertToIntArray(char* str, int pa[4][4]) {
    int k = 0, i = 0, j = 0;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++) {
            pa[j][i] = getIntFromChar(str[k]);
            k++;
        }
}

/* 4x4 状态矩阵按列还原成 16 字节 */
static void convertArrayToStr(int array[4][4], char* str) {
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            *str++ = (char)array[j][i];
}

static int getWordFromStr(char* str)
{
    int one = getIntFromChar(str[0]);
    one = one << 24;
    int two = getIntFromChar(str[1]);
    two = two << 16;
    int three = getIntFromChar(str[2]);
    three = three << 8;
    int four = getIntFromChar(str[3]);
    return one | two | three | four;
}

static void splitIntToArray(int num, int array[4]) {
    int one = num >> 24;
    array[0] = one & 0x000000ff;
    int two = num >> 16;
    array[1] = two & 0x000000ff;
    int three = num >> 8;
    array[2] = three & 0x000000ff;
    array[3] = num & 0x000000ff;
}

static void leftLoop4int(int array[4], int step) {
    int temp[4];
    int i;
    for (i = 0; i < 4; i++)
        temp[i] = array[i];

    int index = step % 4;
    for (i = 0; i < 4; i++) {
        array[i] = temp[index];
        index++;
        index = index % 4;
    }
}

static void rightLoop4int(int array[4], int step) {
    int temp[4];
    int i;
    for (i = 0; i < 4; i++)
        temp[i] = array[i];

    int index = step % 4;
    index = 3 - index;
    for (i = 3; i >= 0; i--) {
        array[i] = temp[index];
        index--;
        index = index == -1 ? 3 : index;
    }
}

/* 还原为按位或：字节数组各元素不超过 0xff，| 与 ^ 等价，但 | 语义更清晰 */
static int mergeArrayToInt(int array[4]) {
    int one = array[0] << 24;
    int two = array[1] << 16;
    int three = array[2] << 8;
    int four = array[3];
    return one | two | three | four;
}

static const unsigned int Rcon[10] = { 0x01000000u, 0x02000000u,
    0x04000000u, 0x08000000u,
    0x10000000u, 0x20000000u,
    0x40000000u, 0x80000000u,
    0x1b000000u, 0x36000000u };

/* 密钥扩展：AES-128 最多用到 Rcon[9]，192/256 只会用到更少，长度够 */
static int T(int num, int round) {
    int numArray[4];
    splitIntToArray(num, numArray);
    leftLoop4int(numArray, 1);//字循环 RotWord

    for (int i = 0; i < 4; i++)
        numArray[i] = getNumFromSBox(numArray[i]);//字节代换 SubWord

    int result = mergeArrayToInt(numArray);
    return (int)(result ^ Rcon[round]);
}

/* AES-256 专用：只做 SubWord，不循环移位、不加 Rcon */
static int subWord(int num) {
    int numArray[4];
    splitIntToArray(num, numArray);
    for (int i = 0; i < 4; i++)
        numArray[i] = getNumFromSBox(numArray[i]);
    return mergeArrayToInt(numArray);
}

static int w[60];      /* 最多 60 个字（AES-256） */
static int Nk = 4;     /* 密钥字数：4/6/8 */
static int Nr = 10;    /* 轮数：10/12/14 */

static void extendKey(char* key, int keylen)
{
    int i, j = 0;
    Nk = keylen / 4;
    Nr = Nk + 6;
    int total = 4 * (Nr + 1);

    for (i = 0; i < Nk; i++)
        w[i] = getWordFromStr(key + i * 4);

    for (i = Nk; i < total; i++)
    {
        if (i % Nk == 0)
        {
            w[i] = w[i - Nk] ^ T(w[i - 1], j);
            j++;
        }
        else if (Nk == 8 && i % Nk == 4)   /* AES-256 额外的 SubWord */
        {
            w[i] = w[i - Nk] ^ subWord(w[i - 1]);
        }
        else
            w[i] = w[i - Nk] ^ w[i - 1];
    }
}

static void addRoundKey(int array[4][4], int round) {
    int warray[4];
    int i, j;
    for (i = 0; i < 4; i++) {
        splitIntToArray(w[round * 4 + i], warray);
        for (j = 0; j < 4; j++) {
            array[j][i] = array[j][i] ^ warray[j];
        }
    }
}

static void subBytes(int array[4][4]) {
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            array[i][j] = getNumFromSBox(array[i][j]);
}

static void deSubBytes(int array[4][4]) {
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            array[i][j] = getNumFromS1Box(array[i][j]);
}

static void shiftRows(int array[4][4]) {
    int rowTwo[4], rowThree[4], rowFour[4];
    int i;

    for (i = 0; i < 4; i++) {
        rowTwo[i] = array[1][i];
        rowThree[i] = array[2][i];
        rowFour[i] = array[3][i];
    }
    leftLoop4int(rowTwo, 1);
    leftLoop4int(rowThree, 2);
    leftLoop4int(rowFour, 3);

    for (i = 0; i < 4; i++) {
        array[1][i] = rowTwo[i];
        array[2][i] = rowThree[i];
        array[3][i] = rowFour[i];
    }
}

static void deShiftRows(int array[4][4]) {
    int rowTwo[4], rowThree[4], rowFour[4];
    int i;
    for (i = 0; i < 4; i++) {
        rowTwo[i] = array[1][i];
        rowThree[i] = array[2][i];
        rowFour[i] = array[3][i];
    }

    rightLoop4int(rowTwo, 1);
    rightLoop4int(rowThree, 2);
    rightLoop4int(rowFour, 3);

    for (i = 0; i < 4; i++) {
        array[1][i] = rowTwo[i];
        array[2][i] = rowThree[i];
        array[3][i] = rowFour[i];
    }
}

static const int colM[4][4] = { 2, 3, 1, 1,
    1, 2, 3, 1,
    1, 1, 2, 3,
    3, 1, 1, 2 };

static const int deColM[4][4] = { 0xe, 0xb, 0xd, 0x9,
    0x9, 0xe, 0xb, 0xd,
    0xd, 0x9, 0xe, 0xb,
    0xb, 0xd, 0x9, 0xe };

static int GFMul2(int s) {
    int result = s << 1;
    int a7 = result & 0x00000100;

    if (a7 != 0) {
        result = result & 0x000000ff;
        result = result ^ 0x1b;
    }

    return result;
}

static int GFMul3(int s) {
    return GFMul2(s) ^ s;
}

static int GFMul4(int s) {
    return GFMul2(GFMul2(s));
}

static int GFMul8(int s) {
    return GFMul2(GFMul4(s));
}

static int GFMul9(int s) {
    return GFMul8(s) ^ s;
}

static int GFMul11(int s) {
    return GFMul9(s) ^ GFMul2(s);
}

static int GFMul12(int s) {
    return GFMul8(s) ^ GFMul4(s);
}

static int GFMul13(int s) {
    return GFMul12(s) ^ s;
}

static int GFMul14(int s) {
    return GFMul12(s) ^ GFMul2(s);
}

/* 修复：补上 n==4 和 n==8 分支，并加默认值，避免返回未初始化的 result */
static int GFMul(int n, int s) {
    int result = 0;

    if (n == 1)
        result = s;
    else if (n == 2)
        result = GFMul2(s);
    else if (n == 3)
        result = GFMul3(s);
    else if (n == 4)
        result = GFMul4(s);
    else if (n == 8)
        result = GFMul8(s);
    else if (n == 0x9)
        result = GFMul9(s);
    else if (n == 0xb)
        result = GFMul11(s);
    else if (n == 0xd)
        result = GFMul13(s);
    else if (n == 0xe)
        result = GFMul14(s);

    return result;
}

static void mixColumns(int array[4][4]) {
    int tempArray[4][4];
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            tempArray[i][j] = array[i][j];

    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++) {
            array[i][j] = GFMul(colM[i][0], tempArray[0][j]) ^ GFMul(colM[i][1], tempArray[1][j])
                ^ GFMul(colM[i][2], tempArray[2][j]) ^ GFMul(colM[i][3], tempArray[3][j]);
        }
}

static void deMixColumns(int array[4][4]) {
    int tempArray[4][4];
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            tempArray[i][j] = array[i][j];

    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++) {
            array[i][j] = GFMul(deColM[i][0], tempArray[0][j]) ^ GFMul(deColM[i][1], tempArray[1][j])
                ^ GFMul(deColM[i][2], tempArray[2][j]) ^ GFMul(deColM[i][3], tempArray[3][j]);
        }
}

static void addRoundTowArray(int aArray[4][4], int bArray[4][4]) {
    int i, j;
    for (i = 0; i < 4; i++)
        for (j = 0; j < 4; j++)
            aArray[i][j] = aArray[i][j] ^ bArray[i][j];
}

static void getArrayFrom4W(int i, int array[4][4]) {
    int index = i * 4;
    int colOne[4], colTwo[4], colThree[4], colFour[4];
    splitIntToArray(w[index], colOne);
    splitIntToArray(w[index + 1], colTwo);
    splitIntToArray(w[index + 2], colThree);
    splitIntToArray(w[index + 3], colFour);

    for (i = 0; i < 4; i++) {
        array[i][0] = colOne[i];
        array[i][1] = colTwo[i];
        array[i][2] = colThree[i];
        array[i][3] = colFour[i];
    }
}

/* ================= 单块加解密（16 字节，须先 extendKey） ================= */

static void aesCipherBlock(char block[16]) {
    int pArray[4][4];
    int i;

    convertToIntArray(block, pArray);
    addRoundKey(pArray, 0);

    for (i = 1; i < Nr; i++) {
        subBytes(pArray);
        shiftRows(pArray);
        mixColumns(pArray);
        addRoundKey(pArray, i);
    }

    subBytes(pArray);
    shiftRows(pArray);
    addRoundKey(pArray, Nr);

    convertArrayToStr(pArray, block);
}

static void aesInvCipherBlock(char block[16]) {
    int cArray[4][4];
    int wArray[4][4];
    int i;

    convertToIntArray(block, cArray);
    addRoundKey(cArray, Nr);

    for (i = Nr - 1; i >= 1; i--) {
        deSubBytes(cArray);
        deShiftRows(cArray);
        deMixColumns(cArray);
        getArrayFrom4W(i, wArray);
        deMixColumns(wArray);
        addRoundTowArray(cArray, wArray);
    }

    deSubBytes(cArray);
    deShiftRows(cArray);
    addRoundKey(cArray, 0);

    convertArrayToStr(cArray, block);
}

/* ================= PKCS#7 填充 ================= */

static int padData(const char* in, int len, char* out) {
    memcpy(out, in, len);
    int padLen = 16 - (len % 16);
    memset(out + len, padLen, padLen);
    return len + padLen;
}

/* 返回明文长度；填充非法返回 -2 */
static int unpadData(char* data, int len) {
    int padLen = (unsigned char)data[len - 1];
    if (padLen < 1 || padLen > 16) return -2;
    for (int k = len - padLen; k < len; k++)
        if ((unsigned char)data[k] != padLen) return -2;
    return len - padLen;
}

/* ================= 对外接口 ================= */

/* 检查密钥长度，合法返回 0 */
static int checkKeyLen(int len) {
    if (len == 16 || len == 24 || len == 32)
        return 0;
    return -1;
}

/*
 * ECB 加密（内部自动 PKCS#7 填充）
 * out 缓冲区须 >= ((len/16)+1)*16 字节，返回密文长度，出错返回负值
 */
int aesEncryptECB(const char* in, int len, char* key, int keylen, char* out) {
    if (checkKeyLen(keylen) != 0 || in == NULL || out == NULL || len < 0) return -1;
    extendKey(key, keylen);
    int clen = padData(in, len, out);
    for (int k = 0; k < clen; k += 16)
        aesCipherBlock(out + k);
    return clen;
}

/* ECB 解密，返回明文长度；填充非法返回 -2 */
int aesDecryptECB(const char* in, int len, char* key, int keylen, char* out) {
    if (checkKeyLen(keylen) != 0 || len <= 0 || len % 16 != 0) return -1;
    extendKey(key, keylen);
    memcpy(out, in, len);
    for (int k = 0; k < len; k += 16)
        aesInvCipherBlock(out + k);
    return unpadData(out, len);
}

/*
 * CBC 加密（内部自动 PKCS#7 填充），iv 为 16 字节
 * out 缓冲区须 >= ((len/16)+1)*16 字节，返回密文长度
 */
int aesEncryptCBC(const char* in, int len, char* key, int keylen, char iv[16], char* out) {
    if (checkKeyLen(keylen) != 0 || in == NULL || out == NULL || len < 0) return -1;
    extendKey(key, keylen);
    int clen = padData(in, len, out);   /* 只做填充，加密由 CBC 完成 */
    char prev[16];
    memcpy(prev, iv, 16);
    for (int k = 0; k < clen; k += 16) {
        for (int j = 0; j < 16; j++) out[k + j] ^= prev[j];   /* 先异或上一块密文 */
        aesCipherBlock(out + k);                               /* 再加密 */
        memcpy(prev, out + k, 16);
    }
    return clen;
}

/* CBC 解密，返回明文长度；填充非法返回 -2。真实使用时 iv 应随机生成并随密文传输 */
int aesDecryptCBC(const char* in, int len, char* key, int keylen, char iv[16], char* out) {
    if (checkKeyLen(keylen) != 0 || len <= 0 || len % 16 != 0) return -1;
    extendKey(key, keylen);
    memcpy(out, in, len);
    char prev[16], cur[16];
    memcpy(prev, iv, 16);
    for (int k = 0; k < len; k += 16) {
        memcpy(cur, out + k, 16);          /* 保存本块密文，链上下一步要用 */
        aesInvCipherBlock(out + k);        /* 先解密 */
        for (int j = 0; j < 16; j++) out[k + j] ^= prev[j];   /* 再异或上一块密文 */
        memcpy(prev, cur, 16);
    }
    return unpadData(out, len);
}

/* ================= 测试 ================= */

static void printHex(const char* tag, const char* data, int len) {
    printf("%s", tag);
    for (int i = 0; i < len; i++)
        printf("%02X ", (unsigned char)data[i]);
    printf("\n");
}

static void hexToBytes(const char* hex, char* out) {
    for (unsigned i = 0; i < strlen(hex) / 2; i++) {
        unsigned b;
        sscanf(hex + 2 * i, "%2x", &b);
        out[i] = (char)b;
    }
}

/* FIPS-197 附录 C 官方测试向量：明文 00112233445566778899AABBCCDDEEFF */
static int checkVector(const char* name, int keylen, const char* expectHex) {
    char key[32], pt[16], block[16], expect[16];
    for (int i = 0; i < keylen; i++) key[i] = (char)i;
    for (int i = 0; i < 16; i++) pt[i] = (char)(i * 0x11);
    hexToBytes(expectHex, expect);

    extendKey(key, keylen);
    memcpy(block, pt, 16);
    aesCipherBlock(block);

    int ok = (memcmp(block, expect, 16) == 0);
    printf("%s (key=%d):\n  cipher: ", name, keylen);
    for (int i = 0; i < 16; i++) printf("%02X ", (unsigned char)block[i]);
    printf("\n  expect: ");
    for (int i = 0; i < 16; i++) printf("%02X ", (unsigned char)expect[i]);
    printf("\n  %s\n", ok ? "PASS" : "FAIL");

    aesInvCipherBlock(block);
    ok = ok && (memcmp(block, pt, 16) == 0);
    if (!ok) printf("  decrypt FAIL!\n");
    return ok;
}

/* ================= 精简接口：AES128 + CBC，一个函数搞定 =================
 * key : 16 字节密钥
 * iv  : 16 字节初始向量
 * 内部自动 PKCS#7 填充
 * 返回：加密 -> 密文长度；解密 -> 明文实际长度；出错返回负值
 */
int AES128_CBC_Encrypt(unsigned char* in, int inlen, unsigned char* key, unsigned char* out, unsigned char* iv)
{
    return aesEncryptCBC((char*)in, inlen, (char*)key, 16, (char*)iv, (char*)out);
}

int AES128_CBC_Decrypt(unsigned char* in, int inlen, unsigned char* key, unsigned char* out, unsigned char* iv)
{
    return aesDecryptCBC((char*)in, inlen, (char*)key, 16, (char*)iv, (char*)out);
}

/* ECB 版本（无 iv）。很多"标准工具"给出的其实是 ECB 结果 */
int AES128_ECB_Encrypt(unsigned char* in, int inlen, unsigned char* key, unsigned char* out)
{
    return aesEncryptECB((char*)in, inlen, (char*)key, 16, (char*)out);
}

int AES128_ECB_Decrypt(unsigned char* in, int inlen, unsigned char* key, unsigned char* out)
{
    return aesDecryptECB((char*)in, inlen, (char*)key, 16, (char*)out);
}

#ifndef NO_MAIN
int main() {
    unsigned char key[16];
    memcpy(key, "1234567890abcdef", 16);   /* 换成加密时真正用的密钥 */
    unsigned char iv[16] = { 0 };

    /* 演示：先加密一段明文，再用同样的 key/iv 解回来，证明接口可用 */
    unsigned char msg[] = "flag{AES128_CBC_is_OK}";
    unsigned char cipher[96] = { 0 };
    unsigned char plain[96] = { 0 };
    int clen = AES128_ECB_Encrypt(msg, strlen((char*)msg), key, cipher);
    for (int i = 0; i < 32; i++)   /* 打印 outlen 个，不是写死 32 */
    {
        printf("0x%x,", cipher[i]);
    }
    int outlen = AES128_CBC_Decrypt(cipher, clen, key, plain, iv);
    plain[outlen] = 0;
    printf("round trip: %s\n\n", plain);

    /* 你的格式：解密现成的 32 字节密文
     * 注意：key/iv 必须和当初加密这串数据时用的完全一样，否则解出来是乱码 */
    unsigned char flag[] = { 0x3D, 0x01, 0x1C, 0x19, 0x0B, 0xA0, 0x90, 0x81, 0x5F, 0x67, 0x27, 0x31, 0xA8, 0x9A, 0xA4, 0x74,
        0x97, 0x36, 0x21, 0x67, 0xAB, 0x2E, 0xB4, 0xA0, 0x94, 0x18, 0xD3, 0x7D, 0x93, 0xE6, 0x46, 0xE7 };
    unsigned char okflag[96] = { 0 };
    int len_flag = sizeof(flag);

    outlen = AES128_CBC_Decrypt(flag, len_flag, key, okflag, iv);
    if (outlen < 0) {
        printf("decrypt failed: %d\n", outlen);
    }
    else {
        printf("flag: ");
        for (int i = 0; i < outlen; i++)   /* 打印 outlen 个，不是写死 32 */
        {
            printf("%c", okflag[i]);
        }
        printf("\n");
    }
    return 0;
}
#endif
```

## 凯撒加密

```python
#include <stdio.h>
#include <string.h>

// 加密函数，plaintext 为明文，key 为加密密钥
void encrypt(char plaintext[], int key) {
    int len = strlen(plaintext);
    for (int i = 0; i < len; i++) {
        if (plaintext[i] >= 'a' && plaintext[i] <= 'z') {
            // 处理小写字母
            plaintext[i] = (plaintext[i] - 'a' + key) % 26 + 'a';
        }
        else if (plaintext[i] >= 'A' && plaintext[i] <= 'Z') {
            // 处理大写字母
            plaintext[i] = (plaintext[i] - 'A' + key) % 26 + 'A';
        }
    }
}

// 解密函数，ciphertext 为密文，key 为加密密钥
void decrypt(char ciphertext[], int key) {
    int len = strlen(ciphertext);
    for (int i = 0; i < len; i++) {
        if (ciphertext[i] >= 'a' && ciphertext[i] <= 'z') {
            // 处理小写字母
            ciphertext[i] = (char)((ciphertext[i] - 'a' - key + 26) % 26 + 'a');
        }
        else if (ciphertext[i] >= 'A' && ciphertext[i] <= 'Z') {
            // 处理大写字母
            ciphertext[i] = (char)((ciphertext[i] - 'A' - key + 26) % 26  + 'A');
        }
    }
}

int main() {
    char plaintext[100] = "12dad12", ciphertext[100];
    int key = 1;

    // 加密
    strcpy(ciphertext, plaintext);
    encrypt(ciphertext, key);
    printf("Ciphertext: %s\n", ciphertext);

    decrypt(ciphertext, key);
    printf("Decrypted plaintext: %s\n", ciphertext);

    return 0;
}
```

## RSA解密

```python
from sympy import mod_inverse

e = 65537
p = 9648423029010515676590551740010426534945737639235739800643989352039852507298491399561035009163427050370107570733633350911691280297777160200625281665378483
q =11874843837980297032092405848653656852760910154543380907650040190704283358909208578251063047732443992230647903887510065547947313543299303261986053486569407
n = p*q
#密文
C = 83208298995174604174773590298203639360540024871256126892889661345742403314929861939100492666605647316646576486526217457006376842280869728581726746401583705899941768214138742259689334840735633553053887641847651173776251820293087212885670180367406807406765923638973161375817392737747832762751690104423869019034

#d = 56632047571190660567520341028861194862411428416862507034762587229995138605649836960220619903456392752115943299335385163216233744624623848874235303309636393446736347238627793022725260986466957974753004129210680401432377444984195145009801967391196615524488853620232925992387563270746297909112117451398527453977

phi_n = (p - 1) * (q - 1)
# 计算 d (e 在模 phi(n) 下的逆元)
d = mod_inverse(e, phi_n)
#求明文
M = pow(C,d,n)    #快速求幂取模运算
print(M)
```

## Tea

```c
#include <stdio.h>
#include <stdint.h>

//加密函数
void encrypt(uint32_t* v, uint32_t* k) {
    uint32_t v0 = v[0], v1 = v[1], sum = 0, i;
    uint32_t delta = 0x9e3779b9;
    uint32_t k0 = k[0], k1 = k[1], k2 = k[2], k3 = k[3];
    for (i = 0; i < 32; i++) {
        sum += delta;
        v0 += ((v1 << 4) + k0) ^ (v1 + sum) ^ ((v1 >> 5) + k1);
        v1 += ((v0 << 4) + k2) ^ (v0 + sum) ^ ((v0 >> 5) + k3);
    }
    v[0] = v0; v[1] = v1;
}

//解密函数
void decrypt(uint32_t* v, uint32_t* k) {
    uint32_t v0 = v[0], v1 = v[1], sum = 0xC6EF3720, i;
    uint32_t delta = 0x9e3779b9;
    uint32_t k0 = k[0], k1 = k[1], k2 = k[2], k3 = k[3];
    for (i = 0; i < 32; i++) {
        v1 -= ((v0 << 4) + k2) ^ (v0 + sum) ^ ((v0 >> 5) + k3);
        v0 -= ((v1 << 4) + k0) ^ (v1 + sum) ^ ((v1 >> 5) + k1);
        sum -= delta;
    }
    v[0] = v0; v[1] = v1;
}

int main()
{
    // v为要加解密的数据，两个32位无符号整数
    uint32_t v[6] = { 1,2,5,6,7,8 };
    // k为加解密密钥，4个32位无符号整数，密钥长度为128位
    uint32_t k[4] = { 1,2,3,4 };
    int n = sizeof(v) / sizeof(uint32_t);
    printf("加密前原始数据：0x%x 0x%x\n", v[0], v[1]);
    uint32_t temp[2] = { 0 };
    for (int i = 0; i < n; i += 2) {
        temp[0] = v[i];
        temp[1] = v[i + 1];
        encrypt(temp, k);
        v[i] = temp[0];
        v[i + 1] = temp[1];
    }
    printf("加密后的数据：0x%x 0x%x\n", v[0], v[1]);
    printf("加密后的数据：0x%x 0x%x\n", v[2], v[3]);
    for (int i = 0; i < n; i += 2) {
        temp[0] = v[i];
        temp[1] = v[i + 1];
        decrypt(temp, k);
        v[i] = temp[0];
        v[i + 1] = temp[1];
    }
    printf("解密后的数据：0x%x 0x%x\n", v[0], v[1]);
    printf("解密后的数据：0x%x 0x%x\n", v[2], v[3]);
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < sizeof(uint32_t) / sizeof(uint8_t); j++)
        {
            printf("%c", (v[i] >> (j * 8)) & 0xFF);
        }
    }
    printf("\n");
    return 0;
}
```

## xtea

```c
#include <stdio.h>
#include <stdint.h>

//加密函数
void encrypt(unsigned int num_rounds, uint32_t v[2], uint32_t const key[4]) {
	unsigned int i;
	uint32_t v0 = v[0], v1 = v[1], sum = 0, delta = 0x9E3779B9;
	for (i = 0; i < num_rounds; i++) {
		v0 += (((v1 << 4) ^ (v1 >> 5)) + v1) ^ (sum + key[sum & 3]);
		sum += delta;
		v1 += (((v0 << 4) ^ (v0 >> 5)) + v0) ^ (sum + key[(sum >> 11) & 3]);
	}
	v[0] = v0; v[1] = v1;
}

//解密函数
void decrypt(unsigned int num_rounds, uint32_t v[2], uint32_t const key[4]) {
	unsigned int i;
	uint32_t v0 = v[0], v1 = v[1], delta = 0x9E3779B9, sum = delta * num_rounds;
	for (i = 0; i < num_rounds; i++) {
		v1 -= (((v0 << 4) ^ (v0 >> 5)) + v0) ^ (sum + key[(sum >> 11) & 3]);
		sum -= delta;
		v0 -= (((v1 << 4) ^ (v1 >> 5)) + v1) ^ (sum + key[sum & 3]);
	}
	v[0] = v0; v[1] = v1;
}

int main()
{
	// v为要加解密的数据，两个32位无符号整数
	uint32_t v[6] = { 1,2,5,6,7,8 };
	// k为加解密密钥，4个32位无符号整数，密钥长度为128位
	uint32_t k[4] = { 1,2,3,4 };
	int n = sizeof(v) / sizeof(uint32_t);
	// num_rounds，建议取值为32
	unsigned int r = 32;
	printf("加密前原始数据：0x%x 0x%x\n", v[0], v[1]);
	uint32_t temp[2] = { 0 };
	for (int i = 0; i < n; i += 2) {
		temp[0] = v[i];
		temp[1] = v[i + 1];
		encrypt(r, temp,k);
		v[i] = temp[0];
		v[i + 1] = temp[1];
	}
	printf("加密后的数据：0x%x 0x%x\n", v[0], v[1]);
	printf("加密后的数据：0x%x 0x%x\n", v[2], v[3]);
	for (int i = 0; i < n; i += 2) {
		temp[0] = v[i];
		temp[1] = v[i + 1];
		decrypt(r, temp, k);
		v[i] = temp[0];
		v[i + 1] = temp[1];
	}
	printf("解密后的数据：0x%x 0x%x\n", v[0], v[1]);
	printf("解密后的数据：0x%x 0x%x\n", v[2], v[3]);
	for (int i = 0; i < n; i++)
	{
		for (int j = 0; j < sizeof(uint32_t) / sizeof(uint8_t); j++)
		{
			printf("%c", (v[i] >> (j * 8)) & 0xFF);
		}
	}
	printf("\n");
	return 0;
}
```

## xxtea

```c
#include <stdio.h>
#include <stdint.h>
#define DELTA 0x9e3779b9
#define MX (((z>>5^y<<2) + (y>>3^z<<4)) ^ ((sum^y) + (key[(p&3)^e] ^ z)))

void btea(uint32_t *v, int n, uint32_t const key[4])
{
	uint32_t y, z, sum;
	unsigned p, rounds, e;
	//加密
	if (n > 1)
	{
		rounds = 6 + 52 / n;
		sum = 0;
		z = v[n - 1];
		do
		{
			sum += DELTA;
			e = (sum >> 2) & 3;
			for (p = 0; p<n - 1; p++)
			{
				y = v[p + 1];
				z = v[p] += MX;
			}
			y = v[0];
			z = v[n - 1] += MX;
		} while (--rounds);
	}
	//解密
	else if (n < -1)
	{
		n = -n;
		rounds = 6 + 52 / n;
		sum = rounds*DELTA;
		y = v[0];
		do
		{
			e = (sum >> 2) & 3;
			for (p = n - 1; p>0; p--)
			{
				z = v[p - 1];
				y = v[p] -= MX;
			}
			z = v[n - 1];
			y = v[0] -= MX;
			sum -= DELTA;
		} while (--rounds);
	}
}

int main()
{
	/*
	原数据为：				传进去的参数为：
	0xbc 0xa5 0xce 0x40		->0x40cea5bc
	0xf4 0xb2 0xb2 0xe7		->0xe7b2b2f4
	0xa9 0x12 0x9d 0x12		->0x129d12a9
	0xae 0x10 0xc8 0x5b		->0x5bc810ae
	0x3d 0xd7 0x06 0x1d		->0x1d06d73d
	0xdc 0x70 0xf8 0xdc		->0xdcf870dc
	*/
	uint32_t v[6] = {
		(unsigned int)0x40cea5bc, (unsigned int)0xe7b2b2f4,
		(unsigned int)0x129d12a9,(unsigned int)0x5bc810ae,
		(unsigned int)0x1d06d73d,(unsigned int)0xdcf870dc };

	/*
	密钥为字符串"flag"
	十六进制表示为 0x66 0x6c 0x61 0x67
	于是传进去的参数要转换成 0x67616c66
	由于密钥长度为128位，其余需填充0
	*/
	uint32_t const k[4] = {
		(unsigned int)0x67616c66, (unsigned int)0x0,
		(unsigned int)0X0, (unsigned int)0x0 };

	//n的绝对值表示v的长度，取正表示加密，取负表示解密
	int n = sizeof(v) / sizeof(uint32_t);

	printf("加密前原始数据：0x%x 0x%x\n", v[0], v[1]);
	btea(v, n, k);
	printf("加密后的数据：0x%x 0x%x\n", v[0], v[1]);
	btea(v, -n, k);
	printf("解密后的数据：0x%x 0x%x\n", v[0], v[1]);
	for (int i = 0; i < n; i++)
	{
		for (int j = 0; j < sizeof(uint32_t) / sizeof(uint8_t); j++)
		{
			printf("%c", (v[i] >> (j * 8)) & 0xFF);
		}
	}
	printf("\n");
	return 0;
}
```
