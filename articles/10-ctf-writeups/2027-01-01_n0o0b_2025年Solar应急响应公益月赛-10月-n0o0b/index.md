---
title: 2025年Solar应急响应公益月赛-10月 n0o0b
author: n0o0b
blog_name: n0o0b's blog - 程序可以逆向，人生可以吗
blog_url: https://www.n0o0b.com/
source_url: https://www.n0o0b.com/archives/solar-10
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- writeup
summary: 'ruoyi 全部解包正则提取链接 #!/usr/bin/env python3 # -*- coding: utf-8 -*- """ JAR包解压与HTTP链接搜索脚本 用于解压指定文件夹中的所有jar包，并搜索包含HTTP/HTTPS链接的'
license: 版权归原作者所有
content_hash: sha256:51af5aeea9320626c1d25df81d839fb615e751989af3d138601877d96ddece12
---

> **原文标题**：2025年Solar应急响应公益月赛-10月 n0o0b
> **作者 / 博客**：n0o0b（[n0o0b's blog - 程序可以逆向，人生可以吗](https://www.n0o0b.com/)）
> **原文链接**：<https://www.n0o0b.com/archives/solar-10>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# ruoyi

全部解包正则提取链接

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
JAR包解压与HTTP链接搜索脚本
用于解压指定文件夹中的所有jar包，并搜索包含HTTP/HTTPS链接的文件
"""

import os
import re
import zipfile
import sys
from pathlib import Path

def find_http_links(text):
    """
    查找文本中的HTTP/HTTPS链接
    """
    # 匹配HTTP和HTTPS链接的正则表达式
    pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
    return re.findall(pattern, text)

def search_file_for_http(file_path):
    """
    在文件中搜索HTTP链接
    返回找到的链接列表
    """
    links = []
    try:
        # 尝试用不同编码读取文件
        encodings = ['utf-8', 'latin-1', 'gbk', 'gb2312']
        content = None

        for encoding in encodings:
            try:
                with open(file_path, 'r', encoding=encoding) as f:
                    content = f.read()
                break
            except (UnicodeDecodeError, Exception):
                continue

        if content:
            links = find_http_links(content)
    except Exception as e:
        # 如果是二进制文件，尝试按二进制读取并转为字符串搜索
        try:
            with open(file_path, 'rb') as f:
                binary_content = f.read()
                # 尝试解码为字符串
                text = binary_content.decode('utf-8', errors='ignore')
                links = find_http_links(text)
        except Exception:
            pass

    return links

def extract_jar(jar_path, extract_to):
    """
    解压JAR文件到指定目录
    """
    try:
        with zipfile.ZipFile(jar_path, 'r') as jar:
            jar.extractall(extract_to)
        return True
    except Exception as e:
        print(f"❌ 解压失败 {jar_path}: {e}")
        return False

def scan_directory_for_jars(directory):
    """
    扫描目录中的所有JAR文件
    """
    jar_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.lower().endswith('.jar'):
                jar_files.append(os.path.join(root, file))
    return jar_files

def main(source_dir, output_dir=None):
    """
    主函数
    """
    source_path = Path(source_dir)

    if not source_path.exists():
        print(f"❌ 目录不存在: {source_dir}")
        return

    # 如果未指定输出目录，使用默认目录
    if output_dir is None:
        output_dir = source_path / "jar_extracted"
    else:
        output_dir = Path(output_dir)

    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"📂 源目录: {source_path}")
    print(f"📂 解压目录: {output_dir}")
    print("=" * 60)

    # 查找所有JAR文件
    jar_files = scan_directory_for_jars(source_dir)
    print(f"✅ 找到 {len(jar_files)} 个JAR文件\n")

    if not jar_files:
        print("⚠️  未找到JAR文件")
        return

    # 用于存储所有找到的HTTP链接
    all_results = []

    # 处理每个JAR文件
    for idx, jar_path in enumerate(jar_files, 1):
        jar_name = os.path.basename(jar_path)
        print(f"[{idx}/{len(jar_files)}] 处理: {jar_name}")

        # 为每个JAR创建单独的解压目录
        extract_path = output_dir / jar_name.replace('.jar', '')
        extract_path.mkdir(parents=True, exist_ok=True)

        # 解压JAR文件
        if extract_jar(jar_path, extract_path):
            print(f"  ✓ 解压完成")

            # 搜索解压后的文件
            http_found = False
            for root, dirs, files in os.walk(extract_path):
                for file in files:
                    file_path = os.path.join(root, file)
                    links = search_file_for_http(file_path)

                    if links:
                        http_found = True
                        relative_path = os.path.relpath(file_path, extract_path)
                        all_results.append({
                            'jar': jar_name,
                            'file': relative_path,
                            'links': links
                        })
                        print(f"  🔗 {relative_path}")
                        for link in set(links):  # 使用set去重
                            print(f"      → {link}")

            if not http_found:
                print(f"  ℹ️  未找到HTTP链接")

        print()

    # 输出汇总报告
    print("=" * 60)
    print("📊 搜索完成汇总")
    print("=" * 60)
    print(f"总JAR文件数: {len(jar_files)}")
    print(f"包含HTTP链接的文件数: {len(all_results)}")

    if all_results:
        print("\n详细结果:")
        for result in all_results:
            print(f"\n📦 {result['jar']}")
            print(f"   📄 {result['file']}")
            for link in set(result['links']):
                print(f"      → {link}")

    # 保存结果到文件
    report_file = output_dir / "http_links_report.txt"
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("HTTP链接搜索报告\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"总JAR文件数: {len(jar_files)}\n")
        f.write(f"包含HTTP链接的文件数: {len(all_results)}\n\n")

        for result in all_results:
            f.write(f"\nJAR: {result['jar']}\n")
            f.write(f"文件: {result['file']}\n")
            f.write("链接:\n")
            for link in set(result['links']):
                f.write(f"  - {link}\n")

    print(f"\n📝 报告已保存至: {report_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("使用方法:")
        print(f"  python {sys.argv[0]} <jar文件所在目录> [解压输出目录]")
        print("\n示例:")
        print(f"  python {sys.argv[0]} ./jars")
        print(f"  python {sys.argv[0]} ./jars ./output")
        sys.exit(1)

    source = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else None

    main(source, output)
```

发现solar字样

![image-20251025155745315](https://oss.n0o0b.com/img/202510251557407.png)

RepeatSubmitInterceptor.class

preRedirect函数劫持请求，重定向到https://www.solarsecurity.cn/

![image-20251025155822834](https://oss.n0o0b.com/img/202510251558914.png)

# Brainiac

有一处异常

![image-20251025130046445](https://oss.n0o0b.com/img/202510251300505.png)

动调到异常触发处理

![image-20251025125903360](https://oss.n0o0b.com/img/202510251259409.png)

RIP移至ModuleHandleA + 2，创建函数如下

![image-20251025125849179](https://oss.n0o0b.com/img/202510251258243.png)

```
__int64 __fastcall sub_7FF71EC70002(__int64 a1)
{
  unsigned int v2; // r9d
  unsigned __int64 v3; // rax
  unsigned int v4; // r11d
  int v5; // r10d
  __int64 v6; // r8
  int *v7; // r8
  int v8; // edx
  __int64 v9; // rax
  __int64 v11; // [rsp+20h] [rbp+8h] BYREF
  __int64 v12; // [rsp+28h] [rbp+10h] BYREF

  v2 = *(_DWORD *)(a1 + 16);
  if ( (v2 & 7) != 0 )
    v2 = (v2 & 0xFFFFFFF8) + 8;
  v3 = __rdtsc();
  v4 = 0;
  v5 = v3 ^ HIDWORD(v3) ^ 0x76543210;
  *(_DWORD *)(v2 + *(_QWORD *)(a1 + 8)) = v5;
  *(_DWORD *)(*(_QWORD *)(a1 + 8) + v2 + 4i64) = *(_DWORD *)(a1 + 16) ^ v5 ^ 0x89ABCDEF;
  *(_DWORD *)(*(_QWORD *)(a1 + 8) + v2 + 8i64) = 1330403418;
  for ( *(_DWORD *)(*(_QWORD *)(a1 + 8) + v2 + 12i64) = 1380272963; v4 < v2; v7[1] = v5 ^ v8 )
  {
    v6 = v4;
    v4 += 8;
    v7 = (int *)(*(_QWORD *)(a1 + 8) + v6);
    v8 = *v7;
    *v7 = v7[1] ^ (1919810 - 86066498 * v5);
    v5 = 1919810 - 86066498 * (1919810 - 86066498 * v5);
  }
  v9 = *(_QWORD *)a1 + 4217i64;
  v11 = 8i64;
  v12 = v9;
  (*(void (__fastcall **)(__int64, __int64 *, __int64 *, __int64, __int64))(a1 + 24))(-1i64, &v12, &v11, 4i64, a1 + 20);
  *(_QWORD *)(*(_QWORD *)a1 + 4217i64) = 0i64;
  (*(void (__fastcall **)(__int64, __int64 *, __int64 *, _QWORD, __int64))(a1 + 24))(
    -1i64,
    &v12,
    &v11,
    *(unsigned int *)(a1 + 20),
    a1 + 20);
  return 0i64;
}
```

不想看算法了，交给ai

[dec1.py](http://dec1.py)

```
#!/usr/bin/env python3
import struct

# 密文数据
ciphertext = bytes.fromhex("""
EF 1C FD 7A 7C 33 44 12 EB A0 21 A5 C0 68 74 03
02 DA B0 DA B3 25 56 99 73 BE 39 05 A2 97 29 F2
D8 63 35 4E F7 A1 11 E6 E5 6F A9 DA F9 4E B7 B3
A7 C2 42 EC A4 62 DA 92 77 E4 37 C2 AF 29 9C 4B
5A 58 4C 4F 43 4B 45 52
""".replace('\n', ''))

print(f"密文长度: {len(ciphertext)} 字节\n")

# 分离数据和元数据
encrypted_data = bytearray(ciphertext[:56])
metadata = ciphertext[56:]

# 从元数据提取信息
v5_stored = struct.unpack('<I', metadata[0:4])[0]
size_xor = struct.unpack('<I', metadata[4:8])[0]
original_size = size_xor ^ v5_stored ^ 0x89ABCDEF

print(f"种子 v5: 0x{v5_stored:08X}")
print(f"原始大小: {original_size} 字节\n")

# 重新理解加密循环:
# for循环每次处理8字节，v7指向当前8字节块
# v8 = *v7 (保存原始的第一个DWORD)
# *v7 = v7[1] ^ (1919810 - 86066498 * v5)  -- 第一个DWORD = 第二个DWORD ^ key
# v7[1] = v5 ^ v8  -- 第二个DWORD = v5 ^ 原始第一个DWORD
# v5 = 1919810 - 86066498 * (1919810 - 86066498 * v5)

# 解密就是反过来：
# 已知: enc[0] = orig[1] ^ key, enc[1] = v5 ^ orig[0]
# 求: orig[0] = enc[1] ^ v5, orig[1] = enc[0] ^ key

def decrypt_correct(data, seed):
    """正确的解密逻辑"""
    result = bytearray(data)
    v5 = seed

    for i in range(0, len(data), 8):
        if i + 7 < len(data):
            # 读取加密的两个DWORD
            enc0 = struct.unpack('<I', result[i:i + 4])[0]
            enc1 = struct.unpack('<I', result[i + 4:i + 8])[0]

            # 计算当前密钥
            key = (1919810 - 86066498 * v5) & 0xFFFFFFFF

            # 解密
            orig0 = enc1 ^ v5
            orig1 = enc0 ^ key

            # 写回
            struct.pack_into('<I', result, i, orig0)
            struct.pack_into('<I', result, i + 4, orig1)

            # 更新种子（注意：更新两次）
            v5 = (1919810 - 86066498 * v5) & 0xFFFFFFFF
            v5 = (1919810 - 86066498 * v5) & 0xFFFFFFFF

    return bytes(result[:original_size])

print("=" * 60)
print("正确的解密:")
decrypted = decrypt_correct(encrypted_data, v5_stored)
print(f"Hex: {' '.join(f'{b:02X}' for b in decrypted)}")
print(f"ASCII: {decrypted.decode('ascii', errors='replace')}")

if b'flag{' in decrypted or b'FLAG{' in decrypted:
    print(f"\n✓ 找到FLAG!")
else:
    print("\n尝试其他变体...")

    # 变体1: 单次更新v5
    def decrypt_v1(data, seed):
        result = bytearray(data)
        v5 = seed
        for i in range(0, len(data), 8):
            if i + 7 < len(data):
                enc0 = struct.unpack('<I', result[i:i + 4])[0]
                enc1 = struct.unpack('<I', result[i + 4:i + 8])[0]
                key = (1919810 - 86066498 * v5) & 0xFFFFFFFF
                orig0 = enc1 ^ v5
                orig1 = enc0 ^ key
                struct.pack_into('<I', result, i, orig0)
                struct.pack_into('<I', result, i + 4, orig1)
                # 只更新一次
                v5 = (1919810 - 86066498 * v5) & 0xFFFFFFFF
        return bytes(result[:original_size])

    # 变体2: v5先更新再使用
    def decrypt_v2(data, seed):
        result = bytearray(data)
        v5 = seed
        for i in range(0, len(data), 8):
            if i + 7 < len(data):
                # 先更新v5
                v5 = (1919810 - 86066498 * v5) & 0xFFFFFFFF
                v5 = (1919810 - 86066498 * v5) & 0xFFFFFFFF

                enc0 = struct.unpack('<I', result[i:i + 4])[0]
                enc1 = struct.unpack('<I', result[i + 4:i + 8])[0]
                key = (1919810 - 86066498 * v5) & 0xFFFFFFFF
                orig0 = enc1 ^ v5
                orig1 = enc0 ^ key
                struct.pack_into('<I', result, i, orig0)
                struct.pack_into('<I', result, i + 4, orig1)
        return bytes(result[:original_size])

    # 变体3: 使用key的计算方式
    def decrypt_v3(data, seed):
        result = bytearray(data)
        v5 = seed
        for i in range(0, len(data), 8):
            if i + 7 < len(data):
                enc0 = struct.unpack('<I', result[i:i + 4])[0]
                enc1 = struct.unpack('<I', result[i + 4:i + 8])[0]

                # 根据代码: v7[1] = v5 ^ v8, 其中v8是*v7的原值
                # 所以: orig0 = enc1 ^ v5 是对的
                # 然后: *v7 = v7[1] ^ key, 所以 orig1 = enc0 ^ key
                # 但key是用下一个v5计算的！

                next_v5 = (1919810 - 86066498 * v5) & 0xFFFFFFFF
                key = (1919810 - 86066498 * next_v5) & 0xFFFFFFFF

                orig0 = enc1 ^ v5
                orig1 = enc0 ^ key

                struct.pack_into('<I', result, i, orig0)
                struct.pack_into('<I', result, i + 4, orig1)

                v5 = (1919810 - 86066498 * next_v5) & 0xFFFFFFFF
        return bytes(result[:original_size])

    for idx, dec_func in enumerate([decrypt_v1, decrypt_v2, decrypt_v3], 1):
        print(f"\n变体{idx}:")
        dec = dec_func(encrypted_data, v5_stored)
        print(f"ASCII: {dec.decode('ascii', errors='replace')}")
        if b'flag{' in dec or b'FLAG{' in dec:
            print(f"✓ 找到FLAG!")
```

只有一半

![image-20251025130829401](https://oss.n0o0b.com/img/202510251308445.png)

[dec2.py](http://dec2.py)

```
#!/usr/bin/env python3
import struct

# 密文数据
ciphertext = bytes.fromhex("""
EF 1C FD 7A 7C 33 44 12 EB A0 21 A5 C0 68 74 03
02 DA B0 DA B3 25 56 99 73 BE 39 05 A2 97 29 F2
D8 63 35 4E F7 A1 11 E6 E5 6F A9 DA F9 4E B7 B3
A7 C2 42 EC A4 62 DA 92 77 E4 37 C2 AF 29 9C 4B
5A 58 4C 4F 43 4B 45 52
""".replace('\n', ''))

print(f"密文长度: {len(ciphertext)} 字节")
print(f"密文: {' '.join(f'{b:02X}' for b in ciphertext)}")
print()

# 分析解密算法：
# 1. v2 = 数据大小，8字节对齐
# 2. v5 = (rdtsc() ^ HIDWORD(rdtsc())) ^ 0x76543210  -- 这是随机种子
# 3. 在偏移 v2 处添加4个DWORD：
#    - [v2+0]  = v5 (种子)
#    - [v2+4]  = 原始大小 ^ v5 ^ 0x89ABCDEF
#    - [v2+8]  = 1330403418 (0x4F434B5A = "ZXLO" little-endian)
#    - [v2+12] = 1380272963 (0x52454B43 = "CKER" little-endian)
# 4. 解密循环：每8字节一组
#    - tmp = data[i]
#    - data[i] = data[i+4] ^ (1919810 - 86066498 * v5)
#    - data[i+4] = v5 ^ tmp
#    - v5 = 1919810 - 86066498 * (1919810 - 86066498 * v5)

# 密文是72字节，前64字节是加密数据，后8字节是签名 "ZXLOCKER"
encrypted_data = bytearray(ciphertext[:64])
signature = ciphertext[64:]

print(f"签名: {signature} = '{signature.decode('ascii')}'")
print()

# 从密文结构推断：
# 72字节 = 64字节数据 + 8字节签名
# 但根据代码，应该有16字节的元数据在后面
# 让我们重新理解：密文本身包含了这些元数据

# 实际上，文件写入的是 v2 + 16 字节
# 如果原始数据是N字节，8字节对齐后是v2，写入v2+16
# 72 = v2 + 16，所以 v2 = 56

v2 = 56  # 对齐后的数据大小
original_size_encrypted = encrypted_data[v2:v2 + 4]  # 应该在56-59位置
print(f"查看偏移56-72的数据:")
for i in range(56, 72):
    if i < len(encrypted_data):
        print(f"  [{i}] = 0x{encrypted_data[i]:02X}")

# 但我们的密文只有64字节... 让我重新理解
# 密文72字节包括：加密数据 + 元数据(16字节)
# 所以加密数据实际是 72-16 = 56字节

encrypted_data = bytearray(ciphertext[:56])
metadata = ciphertext[56:]

print(f"\n重新分析:")
print(f"加密数据: {len(encrypted_data)} 字节")
print(f"元数据: {' '.join(f'{b:02X}' for b in metadata)}")

# 从元数据提取信息
v5_stored = struct.unpack('<I', metadata[0:4])[0]
size_xor = struct.unpack('<I', metadata[4:8])[0]
sig1 = struct.unpack('<I', metadata[8:12])[0]
sig2 = struct.unpack('<I', metadata[12:16])[0]

print(f"\n元数据解析:")
print(f"  v5 (种子): 0x{v5_stored:08X}")
print(f"  原始大小^v5^0x89ABCDEF: 0x{size_xor:08X}")
print(f"  签名1: 0x{sig1:08X} = {struct.pack('<I', sig1)}")
print(f"  签名2: 0x{sig2:08X} = {struct.pack('<I', sig2)}")

# 计算原始大小
original_size = size_xor ^ v5_stored ^ 0x89ABCDEF
print(f"  原始数据大小: {original_size} 字节")

# 现在解密
def decrypt(data, seed):
    """解密数据"""
    result = bytearray(data)
    v5 = seed

    for i in range(0, len(data), 8):
        if i + 4 < len(data):
            # 读取当前的两个DWORD
            dword1 = struct.unpack('<I', result[i:i + 4])[0]
            dword2 = struct.unpack('<I', result[i + 4:i + 8])[0]

            # 逆向解密：
            # 加密时: new_dword1 = old_dword2 ^ key, new_dword2 = v5 ^ old_dword1
            # 解密时: old_dword1 = new_dword2 ^ v5, old_dword2 = new_dword1 ^ key

            key = (1919810 - 86066498 * v5) & 0xFFFFFFFF
            old_dword1 = dword2 ^ v5
            old_dword2 = dword1 ^ key

            struct.pack_into('<I', result, i, old_dword1)
            struct.pack_into('<I', result, i + 4, old_dword2)

            # 更新v5
            v5 = (1919810 - 86066498 * (1919810 - 86066498 * v5)) & 0xFFFFFFFF

    return bytes(result[:original_size])

# 解密
decrypted = decrypt(encrypted_data, v5_stored)

print(f"\n解密结果:")
print(f"Hex: {' '.join(f'{b:02X}' for b in decrypted)}")
print(f"ASCII: {decrypted.decode('ascii', errors='replace')}")

# 查找flag
if b'flag{' in decrypted or b'FLAG{' in decrypted:
    print(f"\n✓ 找到FLAG: {decrypted.decode('ascii', errors='replace')}")
```

另一半

![image-20251025130924680](https://oss.n0o0b.com/img/202510251309734.png)

拼好flag:flag{M4lf0Rmed_Pe_W1th_B4d_ReL0Ca71oNs@solarsec_202510}

![image-20251025125812873](https://oss.n0o0b.com/img/202510251258205.png)

# 工厂应急

## Q1

> 谁把泵关了？
> 提交格式：flag{0xtransaction_id_0xfunction_code_0xcoil_address}

查看开泵流量

```txt
modbus.func_code == 5
```

![image-20251025160106273](https://oss.n0o0b.com/img/202510251601354.png)

格式flag{0xtransaction_id_0xfunction_code_0xcoil_address}

flag{0x1a2b_0x05_0x000d}

## Q2

> 被写入的 NodeId

写入请求

![image-20251025161555375](https://oss.n0o0b.com/img/202510251615428.png)

flag{ns=2;s=Pump/SpeedSetpoint}

## Q3

> 工程站域名解析结果
> 找出工程站域名 engws.plant.local 的 A 记录解析结果（目标 IP）。
>
> flag{x.x.x.x}

DNS流量能看到解析为10.0.0.8

![image-20251025162137293](https://oss.n0o0b.com/img/202510251621416.png)

host为engws.plant.local的http请求目的ip为10.0.0.8也能看出来

![image-20251025162309300](https://oss.n0o0b.com/img/202510251623407.png)

## Q4

> 确定 HMI（源：10.0.0.x）到工程站（目的：10.0.0.x）上首个成功发起的时间点。
> 提交格式：flag{YYYY-MM-DDTHH:MM:SSZ}（UTC，精确到秒）

flag{2025-03-12T14:22:09Z}

握手成功时间

![image-20251025174201010](https://oss.n0o0b.com/img/202510251742127.png)

## Q5

> 在横向后不久，HMI 对工程站发起了 HTTP 请求。提交请求的 Host 与 URI，用下划线连接。

flag{engws.plant.local_/rpc}

![image-20251025162542406](https://oss.n0o0b.com/img/202510251625549.png)
