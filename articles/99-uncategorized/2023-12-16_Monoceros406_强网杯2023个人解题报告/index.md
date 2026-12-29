---
title: 强网杯2023个人解题报告
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/16/%E5%BC%BA%E7%BD%91%E6%9D%AF2023%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A
published_at: '2023-12-16'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 解题报告
summary: 强网杯2023个人解题报告BabyreTls回调式反调机制，找到检测函数，并更改跳转条件绕过。得基础TEA解密： 12345678910111213141516171819#include <cstdio>using namespace
  std;const unsigned int key[4]={0x62,0x6F,...
license: 版权归原作者所有
content_hash: sha256:3ec98b07a114a3a613b729fd8e79785ae6e495c5d0e4264db29cd26fa219557d
---

> **原文标题**：强网杯2023个人解题报告
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/16/%E5%BC%BA%E7%BD%91%E6%9D%AF2023%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A>
> **发布日期**：2023-12-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Babyre

Tls回调式反调机制，找到检测函数，并更改跳转条件绕过。得基础TEA解密：

```c++
#include <cstdio>
using namespace std;
const unsigned int key[4]={0x62,0x6F,0x6D,0x62},delta=0x77BF7F99;
unsigned int enc[8]={0x9523F2E0, 0x8ED8C293, 0x8668C393, 0xDDF250BC, 0x510E4499, 0x8C60BD44, 0x34DCABF2, 0xC10FD260};
void TEA_decrypt(unsigned int enc1,unsigned int enc2){
    unsigned int v0=enc1,v1=enc2,sum=0x90508D47-0x77BF7F99*33*4;
    for(int i=0;i<33*4;i++){
        sum+=delta,
        v1-=(((v0<<5)^(v0>>4))+v0)^(sum+key[(sum>>11)&3]),
        v0-=(((v1<<5)^(v1>>4))+v1)^(sum+key[sum&3])^sum;
    };
    printf("%8x%8x",v0,v1);
    return;
};
int main(void){
    for(int i=0;i<8;i+=2)
        TEA_decrypt(enc[i],enc[i+1]);
    return 0;
};
```
