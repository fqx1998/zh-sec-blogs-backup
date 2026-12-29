---
title: CTF 中对压缩包的处理
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/ZipCracking
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: CTF中ZIP压缩包常见攻防技术：伪加密修复、CRC32碰撞爆破小文件、已知明文攻击（完整文件或部分字节）、掩码攻击和字典爆破方法。
license: 版权归原作者所有
content_hash: sha256:f1e7d1d7dd0b9ab58097ee0723f8088ab66f6717fc7e80f4c39a20c4781876dd
---

> **原文标题**：CTF 中对压缩包的处理
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/ZipCracking>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 伪加密修复

### 工具

010 Editor

### 修复步骤

把`50 4B 03 04 14 00`和`50 4B 01 02 1F 00`后面的这两个字节改为`00 00`

- 修复前：

![ZipCracking-1](./images/01.webp)

- 修复后：

![ZipCracking-2](./images/02.webp)

# CRC32碰撞

### 工具

[theonlypwner/crc32](./assets/https://github.com/theonlypwner/crc32)

### 攻击条件

被加密的文本文档很小（通常4kb）

## 爆破多个压缩包中的4字节文件

### 攻击步骤

这里调用了[theonlypwner/crc32](./assets/https://github.com/theonlypwner/crc32)，要把下面的脚本放到同一个目录中

python

```python
1import zipfile
2import string
3from crc32 import CRC32Reverse
4
5def crack_zip(file_path, file_name, charset):
6    charset_bytes = set(charset.encode('latin-1'))
7
8    with zipfile.ZipFile(file_path, 'r') as zip_file:
9        info = zip_file.getinfo(file_name)
10        target_crc = info.CRC
11
12        crc32_reverse = CRC32Reverse(0xEDB88320)
13
14        for patch in crc32_reverse.find_reverse(target_crc, 0):
15            if all(b in charset_bytes for b in patch):
16                candidate = patch.decode('latin-1')
17                return candidate
18    return "未找到匹配的CRC组合"
19
20def main():
21    file_path = "E:/Desktop"
22    file_name = "data.txt"
23    charset = string.ascii_letters + string.digits + '+/='
24
25    result = []
26
27    # 这里要修改文件名和循环次数
28    for i in range(0, 68):
29        result.append(crack_zip(f"{file_path}/out{i}.zip", file_name, charset))
30
31    print(''.join(result))
32
33if __name__ == "__main__":
34    main()
```

## 爆破单个文件

### 攻击步骤

先获取到该文件的CRC码

然后将CRC码带入到下面的命令中运行

bash

```bash
1python crc32.py reverse [CRC]
```

运行得到以下输出（此处以`python crc32.py reverse 0x75F90D3A`为例）：

bash

```bash
14 bytes: z5Bz {0x7a, 0x35, 0x42, 0x7a}
2verification checksum: 0x75f90d3a (OK)
36 bytes: 2BHS9N (OK)
46 bytes: 4zPLa0 (OK)
56 bytes: 7gJsJx (OK)
66 bytes: 9hUCvv (OK)
76 bytes: Gzefs4 (OK)
86 bytes: MqgWNY (OK)
96 bytes: QoY76E (OK)
106 bytes: RORDuU (OK)
116 bytes: VKOEt6 (OK)
126 bytes: XDPuH8 (OK)
136 bytes: bmE3S_ (OK)
146 bytes: guV_H1 (OK)
156 bytes: j6113k (OK)
166 bytes: jgSP_w (OK)
176 bytes: zV8BCl (OK)
```

# 明文攻击

### 工具

ARCHPR

[kimci86/bkcrack](./assets/https://github.com/kimci86/bkcrack/releases)

## 已知完整的明文文件

### 攻击条件

有一个加密的压缩包以及一个压缩包内存在的文件(可以通过CRC码判断，相同就是同一个文件)

![ZipCracking-3](./images/03.webp)

### 攻击步骤

#### 1. 构造压缩包并处理加密压缩包

先将该已知的文件`logo.png`使用相同的方式压缩

![ZipCracking-4](./images/04.webp)

然后被攻击包内仅保留一个已知的文件，其他文件都删除

#### 2. 明文攻击获取解压密码

在ARCHPR打开处理过的加密压缩包`flag.zip`，攻击类型选择明文，明文文件选择刚刚构造好的压缩包`logo.zip`

![ZipCracking-5](./images/05.webp)

如果试了几次都是未找到，那很有可能是压缩软件出了问题

![ZipCracking-6](./images/06.webp)

换一个软件压缩`logo.png`，然后重复上述操作

![ZipCracking-7](./images/07.webp)

这一次就顺利恢复了，这个加密压缩包的密码就是`q1w2e3r4`

![ZipCracking-8](./images/08.webp)

## 已知少部分明文字节

### 攻击条件

1. **已知12个字节及偏移**
   - 需获取加密文件中**12字节的明文数据及偏移，其中至少8字节需要连续**（如文件头、固定格式标识符）。
2. **加密算法为 ZipCrypto**
   - 仅支持传统 ZIP 加密（ZipCrypto），不支持 AES 加密。
   - 需确认加密方式为 **ZipCrypto Deflate** 或 **ZipCrypto Store**。

### 攻击步骤（以PNG为例）

#### 1. 构造构造文件头

python

```python
1python -c "import binascii; open('png_header', 'wb').write(binascii.unhexlify('89504E470D0A1A0A0000000D49484452'))"
```

#### 2. 提取密文数据

使用 `bkcrack` 从加密 ZIP 中提取目标文件的密文数据：

bash

```bash
1bkcrack -C encrypted.zip -c target_file.png -p png_header -o 0
```

- `-C`：指定加密的 ZIP 文件。
- `-c`：指定 ZIP 中被加密的目标文件（如 `target_file.png`）。

运行得到以下输出：

bash

```bash
1bkcrack 1.7.1 - 2024-12-21
2[14:19:35] Z reduction using 9 bytes of known plaintext
3100.0 % (9 / 9)
4[14:19:35] Attack on 704864 Z values at index 6
5Keys: 97d30dcc 173b15a8 6e0e7455
634.5 % (242933 / 704864)
7Found a solution. Stopping.
8You may resume the attack with the option: --continue-attack 242933
9[14:21:15] Keys
1097d30dcc 173b15a8 6e0e7455
```

得到三个密钥：`97d30dcc` `173b15a8` `6e0e7455`

#### 3. 使用密钥解密文件

通过恢复的密钥解密目标文件：

bash

```bash
1bkcrack -C encrypted.zip -c target_file.png -k 97d30dcc 173b15a8 6e0e7455 -d decrypted_data
```

- `-k`：输入恢复的密钥（顺序为 `key0 key1 key2`）。
- `-d`：指定解密后的输出文件名（如 `decrypted_data`）。

运行得到以下输出：

bash

```bash
1bkcrack 1.7.1 - 2024-12-21
2[14:22:30] Writing deciphered data decrypted_data
3Wrote deciphered data (not compressed).
```

此时你的根目录下将会出现一个经过解密得到的文件`decrypted_data`。

#### 4. 处理解密后的数据

根据加密时的压缩方式，可能需要进一步处理解密后的数据：

- **场景1：文件以 Store 模式加密（未压缩）**
  解密后的数据即原始文件，直接重命名即可。
- **场景2：文件以 Deflate 模式加密（需解压）**

​ 解密后的数据需要进一步解压，使用`tools`文件夹提供Python解压脚本：

bash

```bash
1python tools/inflate.py < decrypted_data > output.png
```

# 掩码攻击

### 工具

ARCHPR

### 攻击条件

已知压缩包密码的长度，还知道密码的其中一部分

### 攻击步骤

攻击类型选择掩码，左边选择好范围，在右边输入掩码

![ZipCracking-9](./images/09.webp)

比如说已知压缩包的密码是以`1391040`开头的手机号，那么掩码就可以填`1391040????`，这里的`?`可以理解为一个占位符

# 字典爆破

### 工具

弱口令：

[shadowabi/S-BlastingDictionary: 自己搜集的爆破字典，包括常用用户名、密码弱口令、SQL万能密码等](./assets/https://github.com/shadowabi/S-BlastingDictionary)

[zxcvbn001/password_brute_dictionary: 口令爆破字典，有键盘组合字典、拼音字典、字母与数字混合这三种类型](./assets/https://github.com/zxcvbn001/password_brute_dictionary)

[insightglacier/Dictionary-Of-Pentesting: Dictionary collection project such as Pentesing, Fuzzing, Bruteforce and BugBounty. 渗透测试、SRC漏洞挖掘、爆破、Fuzzing等字典收集项目。](./assets/https://github.com/insightglacier/Dictionary-Of-Pentesting)

[rootphantomer/Blasting_dictionary: 爆破字典](./assets/https://github.com/rootphantomer/Blasting_dictionary/tree/master)

社工：

[pydictor/README_CN.md at master · LandGrey/pydictor](./assets/https://github.com/LandGrey/pydictor/blob/master/README_CN.md)
