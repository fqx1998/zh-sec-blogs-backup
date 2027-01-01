---
title: 【比赛】2025-isctf
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/6f872514
published_at: '2025-12-01'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 完结
summary: reverse 病毒分析-题目1 注1：本题通过模仿某近期活跃的APT（Advanced Presistent Threat，高级持续性威胁）组织的攻击手法，使题目更符合真实环境，题目设计为不会对系统进行破坏，即使真机运行也不影响，清除方法将在官方wp中给出
  注2：为使题目正常运行，请将文件解压到C:\Windows\...
license: 版权归原作者所有
content_hash: sha256:a8ef292aafcdfa6e1800723db6f70f9e258de22189679bbac468d9246aec1287
---

> **原文标题**：【比赛】2025-isctf
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/6f872514>
> **发布日期**：2025-12-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# reverse

## 病毒分析-题目1

- 注1：本题通过模仿某近期活跃的APT（Advanced Presistent Threat，高级持续性威胁）组织的攻击手法，使题目更符合真实环境，题目设计为不会对系统进行破坏，即使真机运行也不影响，清除方法将在官方wp中给出 注2：为使题目正常运行，请将文件解压到C:\Windows\System32中 注3：本系列除最后一题外其他题目均为问答，不需要包裹ISCTF{}
- 题目模仿的APT组织中文代号为

> 微信搜APT分析报告，然后一个一个看过去的，看看哪个是通过lnk挂dll的

- [https://ti.qianxin.com/blog/articles/new -trend-in-msi-file-abuse-new-oceanlotus-group-first-to-use-mst-files-to-deliver-special-trojan-cn/](https://ti.qianxin.com/blog/articles/new%20-trend-in-msi-file-abuse-new-oceanlotus-group-first-to-use-mst-files-to-deliver-special-trojan-cn/)

![alt text](./images/01.webp)

- 目标：C:\Windows\System32\msiexec.exe /i Tje1w TRANSFORMS=fR6Wl /qn
- ai

> 右侧的属性窗口显示了一个PDF文件的属性，文件名为“ISCTF基础规则说明文档.pdf”。该文件的目标路径显示为一个命令行指令，具体内容为：
> C:\Windows\System32\msiexec.exe /i TjE1w TRANSFORMS=fr6WI /qn
> 这个命令行指令看起来像是在通过Windows Installer（msiexec.exe）来安装或配置某个软件包。参数解释如下：
> /i：表示安装。
> TjE1w：可能是一个安装包的名称或标识符。
> TRANSFORMS=fr6WI：指定一个转换文件（通常用于修改安装包的行为）。
> /qn：表示静默安装，即在安装过程中不显示任何用户界面。
> 这个命令行指令可能用于自动化安装或配置软件，通常在系统管理员或自动化脚本中使用。

## 病毒分析-题目2

- 第一阶段载荷中的入口文件全名为

> 已知打开 ISCTF基础规则说明文档.pdf.lnk 后就会触发静默安装流程，释放合法的 Zoom 软件和恶意载荷。攻击者为避免引起用户怀疑，在安装结束后会自动打开被释放到 用户文档（Documents） 目录下的 ISCTF基础规则说明文档.pdf 文件。
> <https://www.cnblogs.com/rainyumemo/articles/19340501>

![alt text](./images/02.webp)

## 病毒分析-题目3

- 第一阶段中使用了一个带有数字签名的文件（非系统文件），其中签名者名称为（完整复制）

![alt text](./images/03.webp)

## 病毒分析-题目4

- 第一阶段中恶意载荷释放的文件名分别为（三个文件名使用[文件名1,文件名2,文件名3]通过md5后直接提交）

例如：[123.dat,xxx.zip,asd.pdf]，md5之后为83926010f7c37c141ffd145ee7903a68

## ELF

![alt text](./images/04.webp)

- [点击跳转脚本](/posts/17e1182d/#pyc%E8%AF%86%E5%88%ABpython%E7%89%88%E6%9C%AC)：脚本分析pyc为python3.12
- uncompyle6，decompyle3，pycdc都不行我服气了
- 上终极大法在线网站！！！耶成功了，在此鸣谢四时好学姐嘻嘻

```python
# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: main.py
# Bytecode version: 3.10.0rc2 (3439)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

import base64
import hashlib
import random
flag = '8d13c398b72151b1dad78762553dbbd59dba9b0b2330b03b401ea4f2a6d4731d479220fe900b520f6b4753667fe1cdf9eff8d3b833a0013c4083fa1ad27d056486702bda245f3c1aa0fbf84b237d8f2dec9a80791fe66625adfe3669419a104cbb67293eaada20f79cebf69d84d326025dd35dec09a2c97ad838efa5beba9e72'
YourInput = input('Please input your flag:')
enc = ''
if len(YourInput) != 24:
    print('Length Wrong!!!')
    exit(0)

def Rep(hash_data):
    random.seed(161)
    result = list(hash_data)
    for i in range(len(result) - 1, 0, -1):
        swap_index = random.randint(0, i)
        result[i], result[swap_index] = (result[swap_index], result[i])
    return ''.join(result)
for i in range(len(YourInput) // 3):
    c2b = base64.b64encode(YourInput[i * 3:(i + 1) * 3].encode('utf-8'))
    hash = hashlib.md5(c2b).hexdigest()
    enc += Rep(hash)
if enc == flag:
    print('Your are win!!!')
else:
    print('Your are lose!!!')
```

- ai

```python
import base64
import hashlib
import random
import string
# 逆置换和预计算MD5映射解决
# 定义Rep函数用于生成逆映射
def Rep(hash_data):
    random.seed(161)
    result = list(hash_data)
    for i in range(len(result) - 1, 0, -1):
        swap_index = random.randint(0, i)
        result[i], result[swap_index] = (result[swap_index], result[i])
    return ''.join(result)

# 生成逆映射
s_orig = "0123456789abcdefghijklmnopqrstuv"  # 32个唯一字符
s_scrambled = Rep(s_orig)

inv_map = [0] * 32
for i, char in enumerate(s_scrambled):
    inv_map[i] = s_orig.index(char)

# 定义逆置换函数
def InvRep(scrambled_str):
    orig_list = [''] * 32
    for i, char in enumerate(scrambled_str):
        orig_index = inv_map[i]
        orig_list[orig_index] = char
    return ''.join(orig_list)

# 预计算MD5映射字典
charset = string.printable  # 使用可打印字符
md5_map = {}
count = 0
total = len(charset) ** 3
print("Precomputing MD5 map...")
for c1 in charset:
    for c2 in charset:
        for c3 in charset:
            s = c1 + c2 + c3
            base64_data = base64.b64encode(s.encode('utf-8'))
            md5_hash = hashlib.md5(base64_data).hexdigest()
            md5_map[md5_hash] = s
            count += 1
            if count % 100000 == 0:
                print(f"Progress: {count}/{total}")
print("Precomputation done.")

# 给定的加密字符串
enc_flag = '8d13c398b72151b1dad78762553dbbd59dba9b0b2330b03b401ea4f2a6d4731d479220fe900b520f6b4753667fe1cdf9eff8d3b833a0013c4083fa1ad27d056486702bda245f3c1aa0fbf84b237d8f2dec9a80791fe66625adfe3669419a104cbb67293eaada20f79cebf69d84d326025dd35dec09a2c97ad838efa5beba9e72'

# 分成8段
segments = [enc_flag[i:i+32] for i in range(0, len(enc_flag), 32)]

result_chars = []
for i, segment in enumerate(segments):
    original_md5 = InvRep(segment)
    if original_md5 in md5_map:
        s = md5_map[original_md5]
        result_chars.append(s)
        print(f"Segment {i} found: {s}")
    else:
        print(f"Segment {i} not found!")
        result_chars.append("???")

flag = ''.join(result_chars)
print("The flag is:", flag)
```

## MysteriousStream

- 小曲冒着生命风险，读入了一个神秘的 payload.dat文件，为了不枉费小曲的艰辛……，你能逆向出被加密的秘密吗？

![alt text](./images/05.webp)

- 何神分析：

1. 程序结构 ： challenge 是一个 ELF 64位程序。
2. 加密算法 ：
   - 程序包含两个核心函数： rc4_variant 和 xor_cycle 。
   - rc4_variant 是 RC4 算法的一个变种。其 KSA（密钥调度算法）被修改为： j = (j + S[i] + key[i % key_len] + (i & 0xaa)) % 256 (**标准 RC4 没有 + (i & 0xaa) 这一项**)。
   - xor_cycle 是标准的循环异或加密。
3. 密钥提取 ：
   - 通过分析二进制代码，发现栈上构建了两个字符串：
     - P4ssXOR
     - Secr3tK3 后追加了 y! ，组成 Secr3tK3y! 。
   - 经过尝试， Secr3tK3y! 是 RC4 变种的密钥， P4ssXOR 是异或循环的密钥。
4. 解密逻辑 ：
   - payload.dat 的内容需要经过两层解密：
     1. 使用密钥 Secr3tK3y! 进行 rc4_variant 解密。
     2. 使用密钥 P4ssXOR 进行 xor_cycle 解密。
   - (由于都是异或运算，顺序互换结果相同)。

- 怎么感觉我学rc4学了个寂寞

![alt text](./images/06.webp)

![alt text](./images/07.webp)

- 脚本来自：<https://blog.csdn.net/qq_55359816/article/details/155677340>

```python
# 输入数据
data = [0xF1, 0xC6, 0x52, 0xAC, 0xAB, 0x33, 0xEE, 0x68, 0x73, 0xCE, 0xA5, 0x3F, 0x0E, 0x0E, 0xB7, 0xFD, 0xC7, 0x31, 0xBE, 0x9A, 0xA7, 0xE8, 0xD4, 0x1F, 0xE0, 0x4B, 0x31, 0x54, 0xFF, 0x7C, 0xCC, 0xD2, 0x16, 0x0B, 0x40, 0x34, 0xE6, 0xB8, 0x15, 0xBF]

# 密钥定义
rc4_key = "Secr3tK3y!"
xor_key = "P4ssXOR"

# RC4变种解密函数
def rc4_variant_decrypt(data, key):
    S = list(range(256))
    key_len = len(key)
    j = 0
    # KSA (魔改部分)
    for i in range(256):
        temp = S[i]
        j = ( (i & 0xAA) + j + S[i] + key[i % key_len] ) % 256
        # 就是加了(i & 0xAA)
        S[i] = S[j]
        S[j] = temp
    # PRGA
    i = 0
    j = 0
    keystream = []
    for _ in range(len(data)):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        k = S[(S[i] + S[j]) % 256]
        keystream.append(k)
    # 异或解密
    return [data[idx] ^ keystream[idx] for idx in range(len(data))]

# 执行解密
rc4_decrypted = rc4_variant_decrypt(data, [ord(c) for c in rc4_key])
xor_decrypted = []
for i in range(len(rc4_decrypted)):
    xor_key_byte = ord(xor_key[i % len(xor_key)])
    xor_decrypted.append(rc4_decrypted[i] ^ xor_key_byte)

# 转换为字符串（遇到空字节终止，符合C的printf %s行为）
result_bytes = bytes(xor_decrypted)
null_index = result_bytes.find(b'\0')
if null_index != -1:
    result_bytes = result_bytes[:null_index]  # 截取到第一个空字节
result_str = result_bytes.decode('utf-8', errors='ignore')  # 忽略解码错误
print("解密结果:", result_str)
```

## ezpy

- 这是什么库？没见过呢

![alt text](./images/08.webp)

![alt text](./images/09.webp)

![alt text](./images/10.webp)

```python
# Decompiled with PyLingual (https://pylingual.io)
# Internal filename: ezpy.py
# Bytecode version: 3.13.0rc3 (3571)
# Source timestamp: 1970-01-01 00:00:00 UTC (0)

try:
    from mypy import check

def main():
    user_input = input('Please input your flag: ').strip()
    if check(user_input):
        print('Correct!')
    return None
if __name__ == '__main__':
    main()
except ImportError:
    print('Error: Cannot import mypy module')
    exit(1)
```

![alt text](./images/11.webp)

![alt text](./images/12.webp)

- x+tab

![alt text](./images/13.webp)

![alt text](./images/14.webp)

- shift+E失败就重置下快捷键

![alt text](./images/15.webp)

# misc

## 美丽的风景照

![alt text](./images/16.webp)

![alt text](./images/17.webp)

- 彩虹顺序
- 古代的图片顺序反下
- base58
  jqW2Dg2C7HLo86yRWh3CaEKZXw8T98Mz
  2WqjC2gD7HLo86yRWhKEaC3ZXw8T98Mz

![alt text](./images/18.webp)

## Guess!

- 简单

## 木林森

![alt text](./images/19.webp)

- 所以是RC4加密

![alt text](./images/20.webp)

20000824

![alt text](./images/21.webp)

![alt text](./images/22.webp)

…Mamba…

- 得到密码：2000Mamba0824

![alt text](./images/23.webp)

- 密文

![alt text](./images/24.webp)

- input选择hex
- 学习一下RC4：[笔记](/posts/73235239/#rc4)

## Abnormal log

![alt text](./images/25.webp)

- 参考：<https://blog.csdn.net/smnicdoumeiyou/article/details/155707160>
- 脚本直接参考学长的了就

```python
input_ = r'E:\chrome\access\access.log'
output = r'E:\chrome\access\a'

import re
import os
import sys

log_path = r"E:\chrome\access\access.log"
output_path = r"E:\chrome\access\b.7z"

def parse_log():
    segments = {}
    current_segment = None

    try:
        with open(log_path, 'r') as f:
            for line in f:
                # Check for segment number
                seg_match = re.search(r"Attacker uploading segment\s+(\d+)", line)
                if seg_match:
                    current_segment = int(seg_match.group(1))
                    continue

                # Check for data
                data_match = re.search(r"File data segment:\s*([0-9a-fA-F]+)", line)
                if data_match and current_segment is not None:
                    hex_data = data_match.group(1)
                    segments[current_segment] = hex_data
                    current_segment = None
    except Exception as e:
        print(f"Error reading log: {e}")
        return

    sorted_ids = sorted(segments.keys())
    print(f"Found {len(sorted_ids)} segments.")
    sys.stdout.flush()

    full_hex = ""
    for seg_id in sorted_ids:
        full_hex += segments[seg_id]

    try:
        binary_data = bytes.fromhex(full_hex)
        with open(output_path, 'wb') as f:
            f.write(binary_data)
        print(f"Successfully wrote {len(binary_data)} bytes to {output_path}")

        # Check file header
        header = binary_data[:16]
        log_msg = f"File header: {header.hex()}\n"
        print(log_msg)
        with open(r"E:\chrome\access\log_output.txt", "w") as log_file:
            log_file.write(log_msg)
            if header.startswith(b'\x89PNG\r\n\x1a\n'):
                log_file.write("Detected PNG file.\n")
            elif header.startswith(b'\xff\xd8\xff'):
                log_file.write("Detected JPG file.\n")
            elif header.startswith(b'PK\x03\x04'):
                log_file.write("Detected ZIP file.\n")
            else:
                log_file.write("Unknown file type.\n")

    except Exception as e:
        print(f"Error converting hex to bytes: {e}")

    sys.stdout.flush()

if __name__ == "__main__":
    parse_log()
```

![alt text](./images/26.webp)

## 小蓝鲨的千层FLAG

```python
#!/usr/bin/env python3
"""
一键剥洋葱：把“尾部带 The password is XXX”的多轮加密压缩包自动解压到最后一层。
Windows / Linux / macOS 通用，已规避 Windows 下 unzip -P 不兼容问题。
依赖：
    pip install rarfile py7zr
    系统需安装 7z 和 unrar（rar/7z 格式用），zip 用 Python 内置 zipfile。
用法：
    python unzip_nested.py 外层.zip
"""
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

try:
    import rarfile
    import py7zr
except ImportError as e:
    sys.exit(e)

PASSWORD_RE = re.compile(rb"The password is (.+?)\s*$", re.MULTILINE)
WORK_DIR = Path("work_dir")

# ---------- 工具 ----------
def extract_password(file_path: Path) -> str | None:
    """从文件尾部 512 字节里提取密码"""
    with file_path.open("rb") as f:
        f.seek(-512, 2)
        tail = f.read()
    m = PASSWORD_RE.search(tail)
    return m.group(1).decode() if m else None

# 在脚本头部再加一行，确保能找到 7z
import shutil

def unpack(archive: Path, dest: Path, pwd: str) -> Path | None:
    suffix = archive.suffix.lower()
    try:
        # 统一用 7z，能解 zip/7z/rar 主流格式
        sevenz = r"E:\app-down\7-Zip\7z.exe"
        if not sevenz:
            sys.exit("找不到 7z 命令，请先安装 7-Zip 并把安装目录加入 PATH")

        # 7z 命令行：x = 解压，-p 后面跟密码，-y = 全是 yes，-o 指定输出目录
        cmd = [sevenz, "x", "-p" + pwd, "-y", "-o" + str(dest), str(archive)]
        subprocess.run(cmd, check=True, capture_output=True)
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] 7z 解压失败: {e.stderr.decode(errors='ignore')}")
        return None
    except Exception as e:
        print(f"[ERROR] 解压失败: {e}")
        return None

    # 如果压缩包里只有单个子目录，就返回它
    items = [x for x in dest.iterdir() if not x.name.startswith(".")]
    return items[0] if len(items) == 1 and items[0].is_dir() else dest

# ---------- 主逻辑 ----------
def main(archive_path: Path):
    current = archive_path.resolve()
    depth = 1
    WORK_DIR.mkdir(exist_ok=True)

    while True:
        print(f"\n===== 第 {depth} 层: {current.name} =====")
        pwd = extract_password(current)
        if not pwd:
            print("未找到密码提示，已到最后一层（或格式异常）。")
            break
        print(f"提取到密码: {pwd}")

        round_dir = WORK_DIR / f"round_{depth}"
        if round_dir.exists():
            shutil.rmtree(round_dir)
        round_dir.mkdir()

        extracted = unpack(current, round_dir, pwd)
        if not extracted:
            print("解压失败，终止。")
            break

        # 找下一轮压缩包
        candidates = sorted(extracted.rglob("*.zip")) + \
                     sorted(extracted.rglob("*.7z")) + \
                     sorted(extracted.rglob("*.rar"))
        if not candidates:
            print("本轮解压后未找到新的压缩包，任务完成。")
            print(f"所有结果保存在: {WORK_DIR.resolve()}")
            break

        current = candidates[0]
        depth += 1

# ---------- 入口 ----------

if __name__ == "__main__":
    main(Path(r"E:\chrome\attachment\flagggg999\flagggg998\flagggg997.zip"))   # 写死路径
```

```bash
root@A1gorithm:/home/a1gorithms/Desktop/workingplace# 7z l -slt flagggg3.zip

7-Zip [64] 16.02 : Copyright (c) 1999-2016 Igor Pavlov : 2016-05-21
p7zip Version 16.02 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,64 bits,2 CPUs Intel(R) Core(TM) i9-14900HX (B0671),ASM,AES-NI)

Scanning the drive for archives:
1 file, 561 bytes (1 KiB)

Listing archive: flagggg3.zip

--
Path = flagggg3.zip
Type = zip
Physical Size = 561
Comment = The password is... wait, I forgot! But you must know what's inside, right? ·­Òë£ºÃÜÂëÊÇ... µÈµÈ£¬ÎÒÍüÁË£¡µ«ÊÇÄã¿Ï¶¨ÖªµÀÀïÃæÓÐÊ²Ã´£¬¶Ô°É£¿

----------
Path = flagggg2.zip
Folder = -
Size = 254
Packed Size = 266
Modified = 2025-12-02 23:28:23
Created = 2025-12-02 23:28:23
Accessed = 2025-12-02 23:28:23
Attributes = A
Encrypted = +
Comment =
CRC = C9F988C3
Method = ZipCrypto Store
Host OS = FAT
Version = 20
Volume Index = 0
```

- <https://blog.csdn.net/a5200059/article/details/138557717>

![alt text](./images/27.webp)

![alt text](./images/28.webp)

- 题目给的参考文章：[点击跳转对应笔记](/posts/73235239/#zip%E5%B7%B2%E7%9F%A5%E6%98%8E%E6%96%87%E6%94%BB%E5%87%BB%E6%B7%B1%E5%85%A5%E5%88%A9%E7%94%A8)

```bash
echo -n "flagggg2.zip" > plain1.txt
time bkcrack -C flagggg3.zip -c flagggg2.zip -p plain1.txt -o 46  -x 0 504B0304 >1.log&
tail -f 1.log
```

- 失败
- ok我服了还是脑子不灵光

> 我们确定flagggg1.zip在压缩包flagggg2.zip中，并且偏移量为30,压缩包的头为504B0304
> 这时候就可以通过8+4的方式提取部分已知明文来进行攻击
> <https://www.cnblogs.com/fen9/p/19327443>

```bash
echo -n "flagggg1.zip" > plain1.txt
time bkcrack -C flagggg3.zip -c flagggg2.zip -p plain1.txt -o 30  -x 0 504B0304 > 1.log
tail -f 1.log
```

- 注意time在window里是用不了的因为有内置功能占用此名
- 好烦widnow的bkcrack失败了装个linux的试试

```bash
bkcrack -C flagggg3.zip -c flagggg2.zip  -k ae0c4b27 66c21cba b9a7958f -d flagggg2.zip
```

![alt text](./images/29.webp)

- 真泪目了谢谢你感谢有你

## 阿利维亚的传说

![alt text](./images/30.webp)

![alt text](./images/31.webp)

- 谕言2:
  W=Hoeih
  H=ouTgo
  l=pMhhi
  L=eaetc
  E=YkrCe
- 文件尾zip爆破
  谕言3:
  T=FMfr
  R=iytY
  U=nGFo
  E=diou

![alt text](./images/32.webp)

- 我不理解我一万个不理解我当时也试过了呀服气了下回用wps别用word了
  谕言1:
  V=Dortt
  A=otuTa
  N=NTsin
- 我不理解栅栏这么解密等于号前面的是干啥的。。。
- ISCTF{DoNotTrustTitan_HopeYouMakeTherightChoice_FindMyGiftForYou}

## 星髓宝盒

![alt text](./images/33.webp)

- ？？？文字盲水印是什么学习一下

![alt text](./images/34.webp)

- 无密码版本：<https://www.guofei.site/pictures_for_blog/app/text_watermark/v1.html>

![alt text](./images/35.webp)

- 零宽：<https://tool.bfw.wiki/tool/1695021695027599.html>

![alt text](./images/36.webp)

- 压缩包密码解压：ISCTF{1e7553787953e74113be4edfe8ca0e59}

## 湖心亭看雪

```python
a = b'*********' #这个东西你以后要用到
b = b'blueshark'
c = bytes([x ^ y for x, y in zip(a, b)])
print(c.hex())
#c = 53591611155a51405e
```

- [https://luoxblack.top/2025/12/09/ISCTF2025/#湖心亭看雪](https://luoxblack.top/2025/12/09/ISCTF2025/#%E6%B9%96%E5%BF%83%E4%BA%AD%E7%9C%8B%E9%9B%AA)

```python
b = b'blueshark'
c_hex = '53591611155a51405e'
c = bytes.fromhex(c_hex)

a = bytes([x ^ y for x, y in zip(c, b)])
print(a)
# b'15ctf2025'
```

![alt text](./images/37.webp)

## 小蓝鲨的神秘文件

- 搜索文件名

![alt text](./images/38.webp)

```python
import os
user_word_file = r"E:\chrome\小蓝鲨的神秘文件\ChsPinyinUDL.dat"
output_file = "user_words.txt"
with open(user_word_file, "rb") as fp, open(output_file, "w", encoding="utf-8") as userword:
   data = fp.read()
   cnt = int.from_bytes(data[12:16], byteorder='little', signed=False)
   user_word_base = 0x2400
   for i in range(cnt):
       cur_idx = user_word_base + i * 60
       word_len = int.from_bytes(data[cur_idx + 10:cur_idx + 11], byteorder='little', signed=False)
       word = data[cur_idx + 12:cur_idx + 12 + word_len * 2].decode("utf-16")
       userword.write(word + "\n")
print(f"词库已导出到 {output_file}")
```

```txt
帮我优化这段代码
不要乱动我的代码
不要动我原来的代码
出题人说弗莱格在官网
出题人说弗莱格在那里
官网的新闻里
弗莱格
还有一些项目合作的机会
福州蓝鲨信息技术有限公司
机会是留给有准备的人
看看官网的新闻吧
你把简历投了再说
你去看看新闻动态呢
你去找辅导员问问
你去蓝鲨官网看看呗
你这个脚本跑不了啊
他们招实习的
这次比赛你参加了吗
真的可以去试试
在我原来的基础上修改
```

![alt text](./images/39.webp)

## 小蓝鲨的二维码

- 何神推荐文章学习一下：[笔记](/posts/73235239/#%E4%BA%8C%E7%BB%B4%E7%A0%81%E4%B9%8Bqr%E7%A0%81%E7%94%9F%E6%88%90%E5%8E%9F%E7%90%86%E4%B8%8E%E6%8D%9F%E5%9D%8F%E4%BF%AE%E5%A4%8D)
- 扫二维码出来：`ISCTF{ffffffff-aaaa-kkkk-eeee-eeeeeeeeeeee}`

![alt text](./images/40.webp)

- 这搜索引擎就欺负我吧就是搜不到哼
- 借鉴（搬运）大佬敲打ai成果

```python
import numpy as np
from PIL import Image

# ====== 配置区：只需修改这两个路径 ======
INPUT_IMAGE_PATH = r"E:\chrome\小蓝鲨的二维码\enc.png"  # 替换为你的输入图像路径
OUTPUT_IMAGE_PATH = "restored.png"  # 替换为你想保存的输出路径

# ======================================

def generate_zigzag_indices(n):
    """生成 n x n 矩阵的全局 Zigzag 扫描坐标顺序"""
    indices = []
    for s in range(2 * n - 1):
        if s % 2 == 0:
            start_i = min(s, n - 1)
            end_i = max(0, s - n + 1)
            for i in range(start_i, end_i - 1, -1):
                j = s - i
                if 0 <= j < n:
                    indices.append((i, j))
        else:
            start_i = max(0, s - n + 1)
            end_i = min(s, n - 1)
            for i in range(start_i, end_i + 1):
                j = s - i
                if 0 <= j < n:
                    indices.append((i, j))
    return indices

def zigzag_1d_to_2d(zigzag_array, n):
    """将长度为 n*n 的一维 Zigzag 序列还原为 n x n 图像"""
    if len(zigzag_array) != n * n:
        raise ValueError(f"输入长度应为 {n * n}，实际为 {len(zigzag_array)}")

    img = np.zeros((n, n), dtype=zigzag_array.dtype)
    indices = generate_zigzag_indices(n)

    for idx, (i, j) in enumerate(indices):
        img[i, j] = zigzag_array[idx]
    return img

def main():
    # 读取输入图像（强制转为灰度）
    img_in = Image.open(INPUT_IMAGE_PATH).convert('L')
    w, h = img_in.size
    if w != h:
        raise ValueError(f"图像必须是正方形，当前尺寸: {w}x{h}")
    n = w  # 支持任意正方形尺寸，包括 296x296

    # 将图像按行展开为一维数组（视为 Zigzag 打平后的序列）
    pixels_1d = np.array(img_in).flatten()

    # 还原 Zigzag 排列
    restored = zigzag_1d_to_2d(pixels_1d, n)

    # 保存结果
    img_out = Image.fromarray(restored.astype(np.uint8), mode='L')
    img_out.save(OUTPUT_IMAGE_PATH)
    print(f"✅ 还原完成！已保存到: {OUTPUT_IMAGE_PATH}")

if __name__ == "__main__":
    main()
```

![alt text](./images/41.webp)

- ISCTF{fbf1a6d6-95e4-4a1c-95fd-7d2f03a16b20}

## 怎么这也能掉链子

- 老师布置了个修复fat32文件系统磁盘的作业，给了磁盘恢复工具的同时又给了**静谧之眼**，优秀的小蓝鲨能发现被破坏的地方以及藏在里面的信息吗？
- ufs scan for lost file

![alt text](./images/42.webp)

![alt text](./images/43.webp)

- welcomeisctf
- 参考：<https://www.n1tro.site/ctf/43.html>

![alt text](./images/44.webp)

- EWNVT{R@X32_nanx5d5pix}

![alt text](./images/45.webp)

- isctf{f@t32_file5y5tem}
- 错了

![alt text](./images/46.webp)

- 服气了。。。

## 爱玩游戏的小蓝鲨

- 小蓝鲨说它将永远追随刻律德菈
- rgb转图片

![alt text](./images/47.webp)

- 翁法罗斯文字

![alt text](./images/48.webp)

- 很鬼畜的方法丢word里面拉伸一下嘿嘿就镜像翻转了

![alt text](./images/49.webp)

- 我懒得翻译了搬运下大佬结果：[点击跳转大佬文章](https://www.cnblogs.com/fen9/p/19327443)

![alt text](./images/50.webp)

- QKEMK{al4t_k4nT_au_Mm3_U0Kv_yzV_94e3_kg_yp3_O0teI}
- 学习一下维吉尼亚

![6f872514-51.png](./images/51.webp)

![6f872514-52.png](./images/52.webp)

- 所以

> 发现QKEMK大写，盲猜这是ISCTF，但是第二个字符和第五个字符又是一样的，猜测是维吉尼亚密码，而且正好密码也是ISCTF就可以把QKEMK转换成ISCTF，最后得到flag
> <https://www.cnblogs.com/fen9/p/19327443>

![alt text](./images/53.webp)

## 冲刺！偷摸零！

- 小蓝鲨的实训作业…但似乎漏洞百出？（**Flag有两段**）
- 复制副本改后缀zip解压得到ctf.db

![alt text](./images/54.webp)

- PART1:ISCTF{SQL_Inject_

![alt text](./images/55.webp)

> Jar包解压掉，然后找到GameOverView类，点开即送。

```python
a = [5, 20, 7, 1, 103, 111, 10, 28, 10, 22, 52, 59, 10, 0, 38, 48, 10, 22, 16, 10, 29, 48, 39, 48, 116, 40]
b = ''
for i in a:
    b += chr(int(i)^ 85)
print(b)
# PART2:_I_Can_Use_CE_Here!}
```

- **复现平台附件有问题，这里不是原来的**
- 出题人wp：[https://nacpromix.top/2025/12/11/单片机和偷摸零/](https://nacpromix.top/2025/12/11/%E5%8D%95%E7%89%87%E6%9C%BA%E5%92%8C%E5%81%B7%E6%91%B8%E9%9B%B6/)
  - 可以用 cheat 的 memory view查内存里PART2关键字。

## Miscrypto

![alt text](./images/56.webp)

n=7644027341241571414254539033581025821232019860861753472899980529695625198016019462879314488666454640621660011189097660092595699889727595925351737140047609

![alt text](./images/57.webp)

p= 87430128338242598134172260625226774095596700493624565125749444668870272998101
q = 87430128338242598134172260625226774095596700493624565125749444668870272994709

![alt text](./images/58.webp)

CDABGHEFKLIJOPMNSTQRWXUVabYZefcdijghmnklqropuvstyzwx23016745+/89

![alt text](./images/59.webp)

fXGWkWSnLSQSAKbSeTXlUVQTGRi7KVS7jCOKTKHSXXSjHjmTABnXGLH6L1jnYLKQamTGSUCSDaOKiqeLHyD7IFO2IQGGSGbzKBUQMTe=
CDABGHEFKLIJOPMNSTQRWXUVabYZefcdijghmnklqropuvstyzwx23016745+/89

![alt text](./images/60.webp)

- 当时思路没错，但没to hex就是c
  c = 7551149944252504900886507115675974911138392174398403084481505554211619110839551091782778656892126244444160100583088287091700792873342921044046712035923917

```python
from Crypto.Util.number import *
import gmpy2

c = 7551149944252504900886507115675974911138392174398403084481505554211619110839551091782778656892126244444160100583088287091700792873342921044046712035923917
n = 7644027341241571414254539033581025821232019860861753472899980529695625198016019462879314488666454640621660011189097660092595699889727595925351737140047609
e = 65537

def factor(n):
    a = gmpy2.iroot(n, 2)[0]
    while 1:
        B2 = pow(a, 2) - n
        if gmpy2.is_square(B2):
            b = gmpy2.iroot(B2, 2)[0]
            p = a + b
            q = a - b
            return p, q
        a += 1

p,q=factor(n)
f = (p - 1) * (q - 1)
d = gmpy2.invert(e, f)
m = pow(c, d, n)

print(long_to_bytes(m))
# b'ISCTF{M15c_10v3_Cryp70}'
```

## Image_is_all_you_need

- 你需要懂点AI和密码学
- ai解

  ![alt text](./images/61.webp)

## 消失的flag

- "咦？我flag呢，我不是输出了么？
- 用户名：qyy
- 无密码
- 学习：[https://luoxblack.top/2025/12/09/ISCTF2025/#消失的flag](https://luoxblack.top/2025/12/09/ISCTF2025/#%E6%B6%88%E5%A4%B1%E7%9A%84flag)
- 重定向：`ssh -p 30268 qyy@challenge.imxbt.cn > 1.txt`
- 但复现平台靶机连不上。。ping不通

## ez_disk

![alt text](./images/62.webp)

![alt text](./images/63.webp)

![alt text](./images/64.webp)

![alt text](./images/65.webp)

this_p@ssw0rd_tha7_9ou_caN_n0t _brut3_Forc3_hhhhhhhhhhhhhhaHaa_no0b
ISCTF{320303e2-5c6a-489a-bcd3-e96a69a3eefc}

- 这题好有意思

## 小蓝鲨的周年庆礼物

- <https://www.aristore.top/posts/ISCTF2025/>

![alt text](./images/66.webp)

> 这个无后缀文件的十六进制数据十分混乱，不具备任何合理的文件头和文件结构，但同时这个文件的大小又十分规整。对此，常参与电子取证比赛的师傅会比较容易猜到这是一个 VC 容器。

- 图片做为密匙文件

![alt text](./images/67.webp)

- 。。？！不管了反正考点会了

## 太极生两仪

![alt text](./images/68.webp)

- 作者wp 404了。。

## The truth of the pixel

- I know you understand the pixel is very powerful, or let’s have a showdown?
- 爆破压缩包密码123456
- puzzlesolver使用题：cloackedpixel -> rockyou.txt 字典得到 key
