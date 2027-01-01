---
title: litctf-re
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/05/27/litctf-re
published_at: '2025-05-26'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: lit的时候忙其他的去了只能含泪复现 rc4的附件不知道丢哪了 整体的难度还行 FeatureExtraction 将我们的输入处理为32位 发现到key 进入加密函数观察加密流程 搞到密文 理解加密流程 解密就简单了 123456789101112131415161718key
license: 版权归原作者所有
content_hash: sha256:dfa7c0b8dd9fc71af3f5e61689d57be1dae24631fe20f8b33321dccc5d2cc010
---

> **原文标题**：litctf-re
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/05/27/litctf-re>
> **发布日期**：2025-05-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-05-272025-05-27

lit的时候忙其他的去了只能含泪复现 rc4的附件不知道丢哪了 整体的难度还行

# FeatureExtraction

![image-20250526210702101](./images/01.webp)

![image-20250526212451811](./images/02.webp)

![image-20250526212508200](./images/03.png)

将我们的输入处理为32位

![image-20250526212624114](./images/04.webp)

发现到key

![image-20250526212938936](./images/05.png)

进入加密函数观察加密流程

![image-20250526213204783](./images/06.png)

![image-20250526213210871](./images/07.webp)

![image-20250526213550474](./images/08.webp)

搞到密文

![image-20250526225616806](./images/09.webp)

理解加密流程 解密就简单了

![image-20250526224430727](./images/10.webp)

```
key = [0x4C, 0x69, 0x74, 0x43, 0x54, 0x46, 0x32, 0x30, 0x32, 0x35]
enc = [0x1690, 0x3E58, 0x6FF1, 0x86F0, 0x9D66, 0xAB30, 0xCA71, 0xCF29, 0xE335, 0xE492,
        0xF1FD, 0xDE80, 0xD0C8, 0xC235, 0xB9B5, 0xB1CF, 0x9E9F, 0x9E86, 0x96B4, 0xA550,
        0xA0D3, 0xA135, 0x99CA, 0xACC0, 0xBE78, 0xC196, 0xBC00, 0xB5C3, 0xB7F0, 0xB465,
        0xB673, 0xB71F, 0xBBE2, 0xCB4F, 0xD2AD, 0xDE20, 0xEC94, 0xFC30, 0x104B8, 0xF6EE,
        0xEDC9, 0xE385, 0xD78B, 0xDE19, 0xC94C, 0xAD14, 0x7E88, 0x6BB9, 0x4CC6, 0x3806,
        0x2DC9, 0x2398, 0x19E1]

data = [0] * 44
for i in range(44):
    total = 0
    for m in range(1, min(9, i) + 1):  # 计算已知项的累加和
        if i - m >= 0:
            total += data[i - m] * key[m]
    data[i] = (enc[i] - total) // key[0]

flag = ''.join(chr(c) for c in data)
print(flag)
```

# easy_tea

一些较为基础的花指令

![image-20250526195708224](./images/11.webp)

全给抹了

![image-20250526195721059](./images/12.png)

查看加密

![image-20250526195735063](./images/13.webp)

抹除的大差不差

![image-20250526195924599](./images/14.webp)

tea 脚本如下

```
#include <stdio.h>
#include <stdint.h>

void decrypt(uint32_t* v, uint32_t* key) {
    uint32_t v0 = v[0], v1 = v[1];
    uint32_t delta = 0x114514;  // 修正为黄金分割数[4](@ref)
    uint32_t sum = delta * 32;     // 初始sum应为delta*轮数(32)[6](@ref)

    for (int i = 0; i < 32; i++) {
        // 严格反向加密操作[2](@ref)
        v1 -= ((v0 << 4) + key[2]) ^ (v0 + sum) ^ ((v0 >> 5) + key[3]);
        v0 -= ((v1 << 4) + key[0]) ^ (v1 + sum) ^ ((v1 >> 5) + key[1]);
        sum -= delta;
    }
    v[0] = v0;
    v[1] = v1;
}

int main() {
    uint32_t key[4] = {
        0x11223344, 0x55667788,
        0x99AABBCC, 0xDDEEFF11
    };

    // 加密数据（每个块64位）
    uint32_t enc[10] = {
        0x977457FE, 0xDA3E1880, 0xB8169108, 0x1E95285C,
        0x1FE7E6F2, 0x2BC5FC57, 0xB28F0FA8, 0x8E0E0644,
        0x68454425, 0xC57740D9
    };

    // 解密所有块（每2个uint32组成一个64位块）
    for (int i = 0; i < 10; i += 2) {  // 修正循环范围
        decrypt(&enc[i], key);
    }

    // 转换为字节序列输出
    uint8_t *flag = (uint8_t *)enc;
    for (int i = 0; i < 40; i++) {
        printf("%c", flag[i]);  // 直接输出ASCII字符
    }
    return 0;
}
```

![image-20250526204311850](./images/15.webp)

# pickle

![image-20250526210736580](./images/16.webp)

拷打ai获取脚本

```
import dill
import types
import dis

def extract_code_objects(obj, path="root"):
    """递归提取 code 对象或函数对象"""
    results = []

    if isinstance(obj, types.FunctionType):
        results.append((path, obj.__code__))
    elif isinstance(obj, types.CodeType):
        results.append((path, obj))
    elif isinstance(obj, (list, tuple, set)):
        for i, item in enumerate(obj):
            results.extend(extract_code_objects(item, f"{path}[{i}]"))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            results.extend(extract_code_objects(v, f"{path}[{repr(k)}]"))
    elif hasattr(obj, "__dict__"):
        for k, v in vars(obj).items():
            results.extend(extract_code_objects(v, f"{path}.{k}"))

    return results

# 加载 pickle 文件
with open("challenge.pickle", "rb") as f:
    data = dill.load(f)

# 提取所有 code 对象
code_objs = extract_code_objects(data)

# 显示机器码（字节码）和反汇编
for path, code in code_objs:
    print(f"\n[+] 在路径: {path}")
    print(f"  函数名: {code.co_name}")
    print(f"  字节码 (co_code): {code.co_code.hex()}")
    print("  反汇编:")
    dis.dis(code)
```

获取到字节码

```
[+] 在路径: root
  函数名: check
  字节码 (co_code): 970074010000000000000000000064015c010000ab0100000000000000003c0100000000000000000000000000000000000000005c000000ab0000000000000000007d0067007d017405000000000000000000007407000000000000000000007c005c010000ab0100000000000000005c010000ab01000000000000000044005d2200007c007c021900000000000000000064027a0a00007d037c013c0400000000000000000000000000000000000000007c035c010000ab01000000000000000001008c2367006403a2017d0467006404a2017d05640584007d0602007c067c047c055c020000ab0200000000000000007d077c017c076b02000000007211740b0000000000000000000064065c010000ab010000000000000000010064005300740b0000000000000000000064075c010000ab010000000000000000010064005300
  反汇编:
  5           0 RESUME                   0

  6           2 LOAD_GLOBAL              1 (NULL + input)
             12 CACHE
             14 LOAD_CONST               1 ('input your flag > ')
             16 UNPACK_SEQUENCE          1
             20 CALL                     1
             28 CACHE
             30 STORE_SUBSCR
             34 CACHE
             36 CACHE
             38 CACHE
             40 CACHE
             42 CACHE
             44 CACHE
             46 CACHE
             48 CACHE
             50 CACHE
             52 UNPACK_SEQUENCE          0
             56 CALL                     0
             64 CACHE
             66 STORE_FAST               0 (user_input)

  8          68 BUILD_LIST               0
             70 STORE_FAST               1 (decrypted)

  9          72 LOAD_GLOBAL              5 (NULL + range)
             82 CACHE
             84 LOAD_GLOBAL              7 (NULL + len)
             94 CACHE
             96 LOAD_FAST                0 (user_input)
             98 UNPACK_SEQUENCE          1
            102 CALL                     1
            110 CACHE
            112 UNPACK_SEQUENCE          1
            116 CALL                     1
            124 CACHE
            126 GET_ITER
        >>  128 FOR_ITER                34 (to 200)

 10         132 LOAD_FAST                0 (user_input)
            134 LOAD_FAST                2 (i)
            136 BINARY_SUBSCR
            140 CACHE
            142 CACHE
            144 CACHE
            146 LOAD_CONST               2 (6)
            148 BINARY_OP               10 (-)
            152 STORE_FAST               3 (b)

 11         154 LOAD_FAST                1 (decrypted)
            156 STORE_SUBSCR
            160 CACHE
            162 CACHE
            164 CACHE
            166 CACHE
            168 CACHE
            170 CACHE
            172 CACHE
            174 CACHE
            176 CACHE
            178 LOAD_FAST                3 (b)
            180 UNPACK_SEQUENCE          1
            184 CALL                     1
            192 CACHE
            194 POP_TOP
            196 JUMP_BACKWARD           35 (to 128)

 13         198 BUILD_LIST               0
        >>  200 LOAD_CONST               3 ((85, 84, 174, 227, 132, 190, 207, 142, 77, 24, 235, 236, 231, 213, 138, 153, 60, 29, 241, 241, 237, 208, 144, 222, 115, 16, 242, 239, 231, 165, 157, 224, 56, 104, 242, 128, 250, 211, 150, 225, 63, 29, 242, 169))
            202 LIST_EXTEND              1
            204 STORE_FAST               4 (fflag)

 14         206 BUILD_LIST               0
            208 LOAD_CONST               4 ((19, 55, 192, 222, 202, 254, 186, 190))
            210 LIST_EXTEND              1
            212 STORE_FAST               5 (key_ints)

 16         214 LOAD_CONST               5 (<code object encrypt at 0x00000165C203A8B0, file "d:\code\PYTHON\IPParser1.py", line 16>)
            216 MAKE_FUNCTION            0
            218 STORE_FAST               6 (encrypt)

 23         220 PUSH_NULL
            222 LOAD_FAST                6 (encrypt)
            224 LOAD_FAST                4 (fflag)
            226 LOAD_FAST                5 (key_ints)
            228 UNPACK_SEQUENCE          2
            232 CALL                     2
            240 CACHE
            242 STORE_FAST               7 (encrypted_flag)

 25         244 LOAD_FAST                1 (decrypted)
            246 LOAD_FAST                7 (encrypted_flag)
            248 COMPARE_OP               2 (<)
            252 CACHE
            254 POP_JUMP_IF_FALSE       17 (to 290)

 26         256 LOAD_GLOBAL             11 (NULL + print)
            266 CACHE
            268 LOAD_CONST               6 ('Good job! You made it!')
            270 UNPACK_SEQUENCE          1
            274 CALL                     1
            282 CACHE
            284 POP_TOP
            286 LOAD_CONST               0 (None)
            288 RETURN_VALUE

 28     >>  290 LOAD_GLOBAL             11 (NULL + print)
            300 CACHE
            302 LOAD_CONST               7 ("Nah, don't give up!")
            304 UNPACK_SEQUENCE          1
            308 CALL                     1
            316 CACHE
            318 POP_TOP
            320 LOAD_CONST               0 (None)
            322 RETURN_VALUE

Disassembly of <code object encrypt at 0x00000165C203A8B0, file "d:\code\PYTHON\IPParser1.py", line 16>:
 16           0 RESUME                   0

 17           2 BUILD_LIST               0
              4 STORE_FAST               2 (result)

 18           6 LOAD_GLOBAL              1 (NULL + range)
             16 CACHE
             18 LOAD_GLOBAL              3 (NULL + len)
             28 CACHE
             30 LOAD_FAST                0 (flag_bytes)
             32 UNPACK_SEQUENCE          1
             36 CALL                     1
             44 CACHE
             46 UNPACK_SEQUENCE          1
             50 CALL                     1
             58 CACHE
             60 GET_ITER
        >>   62 FOR_ITER                56 (to 178)

 19          66 LOAD_FAST                0 (flag_bytes)
             68 LOAD_FAST                3 (i)
             70 BINARY_SUBSCR
             74 CACHE
             76 CACHE
             78 CACHE
             80 LOAD_FAST                1 (key)
             82 LOAD_FAST                3 (i)
             84 LOAD_GLOBAL              3 (NULL + len)
             94 CACHE
             96 LOAD_FAST                1 (key)
             98 UNPACK_SEQUENCE          1
            102 CALL                     1
            110 CACHE
            112 BINARY_OP                6 (%)
            116 BINARY_SUBSCR
            120 CACHE
            122 CACHE
            124 CACHE
            126 BINARY_OP               12 (^)
            130 STORE_FAST               4 (b)

 20         132 LOAD_FAST                2 (result)
            134 STORE_SUBSCR
            138 CACHE
            140 CACHE
            142 CACHE
            144 CACHE
            146 CACHE
            148 CACHE
            150 CACHE
            152 CACHE
            154 CACHE
            156 LOAD_FAST                4 (b)
            158 UNPACK_SEQUENCE          1
            162 CALL                     1
            170 CACHE
            172 POP_TOP
            174 JUMP_BACKWARD           57 (to 62)

 21         176 LOAD_FAST                2 (result)
        >>  178 RETURN_VALUE
```

继续拷打

![image-20250526211743280](./images/17.webp)

```
LitCTF{6d518316-5075-40ff-873a-d1e8d632e208}
```

# Robbie Wanna Revenge

![](./images/18.webp)

dll加壳 改了标志位即可完成

![image-20250527180210000](./images/19.webp)

![image-20250527180215894](./images/20.webp)

![image-20250527180227413](./images/21.png)

正常进行分析

![image-20250527180523369](./images/22.webp)

我们可以看到有playerwon的东西

![image-20250527180709344](./images/23.webp)

![image-20250527180735773](./images/24.webp)

![image-20250526235421502](./images/25.webp)
