---
title: 软件系统安全赛华南区域赛-pth_attack
author: fffffilm
blog_name: fffffilm's learning
blog_url: http://fffffilm.top/
source_url: http://fffffilm.top/2026/04/20/pth-attack
published_at: '2026-04-20'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- smb
- ntlm
- rdp
- winrm
summary: enjoy learning
license: 版权归原作者所有
content_hash: sha256:96ac029f507acd6cb1e58a1a61b9f7292518f2e365daddc4bde07d63567d966b
---

> **原文标题**：软件系统安全赛华南区域赛-pth_attack
> **作者 / 博客**：fffffilm（[fffffilm's learning](http://fffffilm.top/)）
> **原文链接**：<http://fffffilm.top/2026/04/20/pth-attack>
> **发布日期**：2026-04-20 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

smb流量

## ntlm哈希

找到一个认证成功的smb

![image-20260420174244346](./images/01.webp)

提取一下对应哈希，然后用hashcat爆破得到密码

```
ADMINISTRATOR::10.10.10.201:1bc5fc0895e43776:dbd99d0c694af38fde25d4e7332e3828:0101000000000000506f2734bc72dc0100000000000000000000000002000a0044004500310041005900010004005000430004001200640065003100610079002e0063006f006d0003001800500043002e00640065003100610079002e0063006f006d0005001200640065003100610079002e0063006f006d0007000800560aaa24bc72dc010000000000000000:pass@word1
```

## winrm

将密码导入之后没得到什么东西，然后发现有winrm流量，[尝试使用这个项目解密winrm](https://github.com/h4sh5/decrypt-winrm)，但是只有前面的能够解密成功，后面才知道应该是由于mimikatz的命令回显太长，导致tcp分片，所以脚本没处理好直接结束运行了。让ai改一下之后成功解析。

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK

from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

import argparse
import base64
import hashlib
import hmac
import os
import pyshark
import binascii
import sys
import struct
import xml.dom.minidom
from Crypto.Hash import MD4

from cryptography.hazmat.primitives.ciphers import (
    algorithms,
    Cipher,
)

from cryptography.hazmat.backends import (
    default_backend,
)

try:
    import argcomplete
except ImportError:
    argcomplete = None

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

class SecurityContext:

    def __init__(self, port, nt_hash):
        self.port = port
        self.tokens = []
        self.nt_hash = nt_hash
        self.complete = False

        self.key_exch = False
        self.session_key = None
        self.sign_key_initiate = None
        self.sign_key_accept = None
        self.seal_handle_initiate = None
        self.seal_handle_accept = None

        self.__initiate_seq_no = 0
        self.__accept_seq_no = 0

    @property
    def _initiate_seq_no(self):
        val = self.__initiate_seq_no
        self.__initiate_seq_no += 1
        return val

    @property
    def _accept_seq_no(self):
        val = self.__accept_seq_no
        self.__accept_seq_no += 1
        return val

    def add_token(self, token):
        self.tokens.append(token)

        if token.startswith(b"NTLMSSP\x00\x03"):
            nt_challenge = self._get_auth_field(20, token)
            b_domain = self._get_auth_field(28, token) or b""
            b_username = self._get_auth_field(36, token) or b""
            encrypted_random_session_key = self._get_auth_field(52, token)
            flags = struct.unpack("<I", token[60:64])[0]

            encoding = 'utf-16-le' if flags & 0x00000001 else 'windows-1252'
            domain = b_domain.decode(encoding)
            username = b_username.decode(encoding)

            nt_proof_str = nt_challenge[:16]
            response_key_nt = hmac_md5(self.nt_hash, (username.upper() + domain).encode('utf-16-le'))
            key_exchange_key = hmac_md5(response_key_nt, nt_proof_str)
            self.key_exch = bool(flags & 0x40000000)

            if self.key_exch and (flags & (0x00000020 | 0x00000010)):
                self.session_key = rc4k(key_exchange_key, encrypted_random_session_key)
            else:
                self.session_key = key_exchange_key

            self.sign_key_initiate = signkey(self.session_key, 'initiate')
            self.sign_key_accept = signkey(self.session_key, 'accept')
            self.seal_handle_initiate = rc4init(sealkey(self.session_key, 'initiate'))
            self.seal_handle_accept = rc4init(sealkey(self.session_key, 'accept'))
            self.complete = True

    def unwrap_initiate(self, data):
        return self._unwrap(self.seal_handle_initiate, self.sign_key_initiate, self._initiate_seq_no, data)

    def unwrap_accept(self, data):
        return self._unwrap(self.seal_handle_accept, self.sign_key_accept, self._accept_seq_no, data)

    def _unwrap(self, handle, sign_key, seq_no, data):
        header = data[4:20]
        enc_data = data[20:]
        dec_data = handle.update(enc_data)

        b_seq_num = struct.pack("<I", seq_no)

        checksum = hmac_md5(sign_key, b_seq_num + dec_data)[:8]
        if self.key_exch:
            checksum = handle.update(checksum)
        actual_header = b"\x01\x00\x00\x00" + checksum + b_seq_num

        if header != actual_header:
            print("Signature verification failed", file=sys.stderr)

        return dec_data

    def _get_auth_field(self, offset, token):
        field_len = struct.unpack("<H", token[offset:offset + 2])[0]
        if field_len:
            field_offset = struct.unpack("<I", token[offset + 4:offset + 8])[0]
            return token[field_offset:field_offset + field_len]

def hmac_md5(key, data):
    return hmac.new(key, data, digestmod=hashlib.md5).digest()

def md4(m):
    h = MD4.new()
    h.update(m)
    return h.digest()

def md5(m):
    return hashlib.md5(m).digest()

def ntowfv1(password):
    return md4(password.encode('utf-16-le'))

def rc4init(k):
    arc4 = algorithms.ARC4(k)
    return Cipher(arc4, mode=None, backend=default_backend()).encryptor()

def rc4k(k, d):
    return rc4init(k).update(d)

def sealkey(session_key, usage):
    direction = b"client-to-server" if usage == 'initiate' else b"server-to-client"
    return md5(session_key + b"session key to %s sealing key magic constant\x00" % direction)

def signkey(session_key, usage):
    direction = b"client-to-server" if usage == 'initiate' else b"server-to-client"
    return md5(session_key + b"session key to %s signing key magic constant\x00" % direction)

def unpack_message(data):
    parts = data.split(b'--Encrypted Boundary\r\n')
    parts = list(filter(None, parts))

    messages = []
    for i in range(0, len(parts), 2):
        if i + 1 >= len(parts):
            break

        header = parts[i].strip()
        payload = parts[i + 1]

        if b"Length=" not in header:
            continue

        length = int(header.split(b"Length=")[1].split(b"\r\n")[0])

        if payload.endswith(b"--Encrypted Boundary--\r\n"):
            payload = payload[:len(payload) - 24]

        wrapped_data = payload.replace(b"Content-Type: application/octet-stream\r\n", b"")
        wrapped_data = wrapped_data.lstrip(b"\r\n")

        messages.append((length, wrapped_data))

    return messages

def pretty_xml(xml_str):
    dom = xml.dom.minidom.parseString(xml_str)
    return dom.toprettyxml()

def get_file_data_bytes(http_layer):
    if not hasattr(http_layer, 'file_data'):
        return None

    file_data = http_layer.file_data

    if hasattr(file_data, 'binary_value'):
        return file_data.binary_value

    raw = str(file_data).replace(':', '').replace(' ', '').replace('\n', '').replace('\r', '')
    if not raw:
        return None

    try:
        return binascii.unhexlify(raw)
    except Exception:
        return None

def try_parse_multipart_from_raw(raw_data):
    if not raw_data:
        return None

    messages = unpack_message(raw_data)
    return messages if messages else None

def body_digest(data):
    return hashlib.md5(data).hexdigest()

def merge_http_body(old, new):
    if not old:
        return new
    if not new:
        return old

    # 完全重复
    if new == old:
        return old

    # 新数据其实已经是完整累计结果
    if new.startswith(old):
        return new

    # 新数据被旧数据完整包含
    if old.endswith(new):
        return old

    # 找最大重叠：old 后缀 == new 前缀
    max_overlap = min(len(old), len(new))
    for i in range(max_overlap, 0, -1):
        if old[-i:] == new[:i]:
            return old + new[i:]

    # 找另一种情况：new 后缀 == old 前缀
    for i in range(max_overlap, 0, -1):
        if new[-i:] == old[:i]:
            return new + old[i:]

    # 实在找不到重叠，再拼
    return old + new

def main():
    args = parse_args()

    if args.password:
        nt_hash = ntowfv1(args.password)
    else:
        nt_hash = base64.b16decode(args.hash.upper())

    captures = pyshark.FileCapture(
        os.path.expanduser(os.path.expandvars(args.path)),
        display_filter='http and tcp.port == %d' % args.port
    )

    contexts = []

    # 分片缓存：按 (unique_port, direction) 分开
    pending_http_body = {}
    MAX_PENDING = 1024 * 1024  # 1MB

    # 去重：同一方向同一 body 只处理一次，避免 seq_no 被重复消耗
    seen_bodies = set()

    for cap in captures:
        try:
            source_port = int(cap.tcp.srcport)
            unique_port = source_port if source_port != args.port else int(cap.tcp.dstport)

            # False = client -> server, True = server -> client
            direction_key = (unique_port, source_port == args.port)

            auth_token = None
            if hasattr(cap.http, 'authorization'):
                b64_token = str(cap.http.authorization).split(' ')[1]
                auth_token = base64.b64decode(b64_token)

            elif hasattr(cap.http, 'www_authenticate'):
                parts = str(cap.http.www_authenticate).split(' ')
                if len(parts) > 1:
                    b64_token = parts[1]
                    try:
                        auth_token = base64.b64decode(b64_token)
                    except Exception:
                        continue
                else:
                    continue

            context = None
            if auth_token:
                if not auth_token.startswith(b"NTLMSSP\x00"):
                    continue

                if auth_token.startswith(b"NTLMSSP\x00\x01"):
                    context = SecurityContext(unique_port, nt_hash)
                    contexts.append(context)

                else:
                    matched = [c for c in contexts if c.port == unique_port]
                    if not matched:
                        raise ValueError("Missing exisitng NTLM security context")
                    context = matched[-1]

                context.add_token(auth_token)

            if hasattr(cap.http, 'file_data'):
                if not context:
                    context = next((c for c in contexts if c.port == unique_port), None)

                if not context:
                    print("No security context found for port %s, skipping frame %s" % (unique_port, cap.number), file=sys.stderr)
                    continue

                if not context.complete:
                    raise ValueError("Cannot decode message without completed context")

                messages = None

                # 情况1：原来正常能解的，优先走原逻辑
                if hasattr(cap, 'mime_multipart'):
                    try:
                        if direction_key in pending_http_body:
                            del pending_http_body[direction_key]

                        msgdata = binascii.unhexlify(cap.mime_multipart.data)
                        digest_key = (direction_key, body_digest(msgdata))
                        if digest_key in seen_bodies:
                            continue
                        seen_bodies.add(digest_key)

                        length = int(cap.mime_multipart.data_len)
                        messages = [(length, msgdata)]
                    except Exception:
                        messages = None

                # 情况2：没有 mime_multipart，才走分片拼接
                if messages is None:
                    raw_data = get_file_data_bytes(cap.http)
                    if not raw_data:
                        continue

                    if direction_key in pending_http_body:
                        pending_http_body[direction_key] = merge_http_body(pending_http_body[direction_key], raw_data)
                    else:
                        pending_http_body[direction_key] = raw_data

                    if len(pending_http_body[direction_key]) > MAX_PENDING:
                        del pending_http_body[direction_key]
                        continue

                    parsed = try_parse_multipart_from_raw(pending_http_body[direction_key])
                    if not parsed:
                        continue

                    digest_key = (direction_key, body_digest(pending_http_body[direction_key]))
                    if digest_key in seen_bodies:
                        del pending_http_body[direction_key]
                        continue
                    seen_bodies.add(digest_key)

                    messages = parsed
                    del pending_http_body[direction_key]

                unwrap_func = context.unwrap_accept if source_port == args.port else context.unwrap_initiate

                dec_msgs = []
                for length, enc_data in messages:
                    msg = unwrap_func(enc_data)

                    try:
                        text = msg.decode('utf-8')
                        try:
                            dec_msgs.append(pretty_xml(text))
                        except Exception:
                            dec_msgs.append(text)
                    except Exception:
                        dec_msgs.append("[binary] " + msg[:256].hex())

                dec_msgs = "\n".join(dec_msgs)
                print("No: %s | Time: %s | Source: %s | Destination: %s\n%s\n"
                      % (cap.number, cap.sniff_time.isoformat(), cap.ip.src_host, cap.ip.dst_host, dec_msgs))

        except Exception as e:
            raise Exception("Failed to process frame: %s" % cap.number) from e

def parse_args():
    parser = argparse.ArgumentParser(description='Parse network captures from WireShark and decrypts the WinRM '
                                                 'messages that were exchanged.')

    parser.add_argument('path',
                        type=str,
                        help='The path to the .pcapng file to decrypt.')

    parser.add_argument('--port',
                        dest='port',
                        default=5985,
                        type=int,
                        help='The port to scan for the WinRM HTTP packets (default: 5985).')

    secret = parser.add_mutually_exclusive_group()

    secret.add_argument('-p', '--password',
                        dest='password',
                        help='The password for the account that was used in the authentication.')

    secret.add_argument('-n', '--hash',
                        dest='hash',
                        help='The NT hash for the account that was used in the authentication.')

    if argcomplete:
        argcomplete.autocomplete(parser)

    return parser.parse_args()

if __name__ == '__main__':
    main()
```

然后再让ai写一个解析xml中命令与回显的base64值的脚本，成功得到了administrator的ntlm

![image-20260420164414698](./images/02.webp)

## sessionkey

现在参考这篇文章计算sessionkey[SMB 解密 - TryHackMe ：： MWLab — Ladislav 恶意软件实验室](https://malwarelab.eu/posts/tryhackme-smb-decryption/)

```python
from Crypto.Cipher import ARC4
from Crypto.Hash import MD4, MD5, HMAC

password = ''
passwordHash = MD4.new(password.encode('utf-16-le')).hexdigest()
##如果直接有ntlm哈希的话，那直接用就好
passwordHash='3d83254b53697355ef7498b535e7ab29'
username = 'administrator'
domain = ''
ntProofStr = '4103e8d84572fa74f220ecc20be704c1'
serverChallenge = '9d92b46171a87637'
sessionKey = '7433d4ac87cdff2d38b2e8a5840b919d'

responseKey = HMAC.new(bytes.fromhex(passwordHash), (username.upper()+domain.upper()).encode('utf-16-le'), MD5).digest()
keyExchangeKey = HMAC.new(responseKey, bytes.fromhex(ntProofStr), MD5).digest()
decryptedSessionKey = ARC4.new(keyExchangeKey).decrypt(bytes.fromhex(sessionKey))
print('Decrypted SMB Session Key is: {}'.format(decryptedSessionKey.hex()))
```

得到Decrypted SMB Session Key is: 3252507a61756f507132585748475953

然后找一下sessionid是0x0000480000000055，并且由于大小端序问题，需要将sessionid反转一下。最后导入数据如下

![image-20260420165124201](./images/03.webp)

可以看到现在smb流量解密成功了。

![image-20260420164200683](./images/04.webp)

然后翻一下解密出来的smb流量发现执行了这些命令

![image-20260420170028494](./images/05.webp)

全部提取出来

```bash
tshark -o 'uat:smb2_seskey_list:5500000000480000,3252507a61756f507132585748475953,"",""' -r 1.pcapng -Y "svcctl.svcctl_CreateServiceW.binary_path" -T fields -e svcctl.svcctl_CreateServiceW.binary_path
```

![image-20260421172507344](http://fffffilm.top/image-20260421172507344.png)

得到

```cmd
%COMSPEC% /Q /c echo cd  ^> \\127.0.0.1\C$\__output 2^>^&1 > %TEMP%\execute.bat & %COMSPEC% /Q /c %TEMP%\execute.bat & del %TEMP%\execute.bat
%COMSPEC% /Q /c echo net user admin kPxQ1GT9zA9E /add ^> \\127.0.0.1\C$\__output 2^>^&1 > %TEMP%\execute.bat & %COMSPEC% /Q /c %TEMP%\execute.bat & del %TEMP%\execute.bat
%COMSPEC% /Q /c echo net user admin ^> \\127.0.0.1\C$\__output 2^>^&1 > %TEMP%\execute.bat & %COMSPEC% /Q /c %TEMP%\execute.bat & del %TEMP%\execute.bat
%COMSPEC% /Q /c echo net localgroup "administrators" admin /add ^> \\127.0.0.1\C$\__output 2^>^&1 > %TEMP%\execute.bat & %COMSPEC% /Q /c %TEMP%\execute.bat & del %TEMP%\execute.bat
%COMSPEC% /Q /c echo net localgroup "Remote Desktop Users" admin /add ^> \\127.0.0.1\C$\__output 2^>^&1 > %TEMP%\execute.bat & %COMSPEC% /Q /c %TEMP%\execute.bat & del %TEMP%\execute.bat
%COMSPEC% /Q /c echo net group "Domain Admins" admin /add /domain ^> \\127.0.0.1\C$\__output 2^>^&1 > %TEMP%\execute.bat & %COMSPEC% /Q /c %TEMP%\execute.bat & del %TEMP%\execute.bat
```

发现这里添加了一个admin用户，也就是流量最后面的smb认证用户，所以再导入一下这个密码

![image-20260420173400749](./images/06.webp)

## rdp

现在看smb对象可以看到admin用户上传的两个证书

![image-20260420171144227](./images/07.webp)

然后从证书里面提取私钥，密码依旧是mimikatz。

```cmd
openssl pkcs12 -legacy -in 123.pfx -nocerts -out server_key.pem -nodes
```

![image-20260420172334948](./images/08.webp)

把私钥导入到wireshark里面，成功解密rdp的流量

![image-20260420173503234](./images/09.webp)

然后提取敲击码的值

```cmd
tshark -r 2-rdp.pcapng -Y "rdp.fastpath.eventheader == 0x00" -T fields -e rdp.fastpath.scancode.keycode > data.txt
```

```python
scan_code_dict = {
    0x01: "Esc", 0x02: "1", 0x03: "2", 0x04: "3", 0x05: "4", 0x06: "5", 0x07: "6",
    0x08: "7", 0x09: "8", 0x0A: "9", 0x0B: "0", 0x0C: "-", 0x0D: "=", 0x0E: "Backspace",
    0x0F: "Tab", 0x10: "Q", 0x11: "W", 0x12: "E", 0x13: "R", 0x14: "T", 0x15: "Y",
    0x16: "U", 0x17: "I", 0x18: "O", 0x19: "P", 0x1A: "[", 0x1B: "]", 0x1C: "Enter",
    0x1D: "Ctrl", 0x1E: "A", 0x1F: "S", 0x20: "D", 0x21: "F", 0x22: "G", 0x23: "H",
    0x24: "J", 0x25: "K", 0x26: "L", 0x27: ";", 0x28: "'", 0x29: "`", 0x2A: "Shift",
    0x2B: "\\", 0x2C: "Z", 0x2D: "X", 0x2E: "C", 0x2F: "V", 0x30: "B", 0x31: "N",
    0x32: "M", 0x33: ",", 0x34: ".", 0x35: "/", 0x36: "Shift", 0x37: "Num *",
    0x38: "Alt", 0x39: " ", 0x3A: "Caps Lock", 0x3B: "F1", 0x3C: "F2", 0x3D: "F3",
    0x3E: "F4", 0x3F: "F5", 0x40: "F6", 0x41: "F7", 0x42: "F8", 0x43: "F9", 0x44: "F10",
    0x45: "Num Lock", 0x46: "Scroll Lock", 0x47: "Home", 0x48: "Up", 0x49: "Page Up",
    0x4B: "Left", 0x4D: "Right", 0x4F: "End", 0x50: "Down", 0x51: "Page Down",
    0x52: "Insert", 0x53: "Delete"
}

shift_symbol_map = {
    "1": "!", "2": "@", "3": "#", "4": "$", "5": "%",
    "6": "^", "7": "&", "8": "*", "9": "(", "0": ")",
    "-": "_", "=": "+", "[": "{", "]": "}", "\\": "|",
    ";": ":", "'": "\"", ",": "<", ".": ">", "/": "?",
    "`": "~"
}

scan_codes = [
    0x23,0x12,0x13,0x12,0x39,0x17,0x1f,0x39,0x21,0x26,0x1e,
    0x22,0x1c,0x20,0x1e,0x13,0x14,0x2a,0x1a,0x06,0x30,0x04,
    0x1e,0x07,0x05,0x02,0x21,0x0c,0x0a,0x05,0x06,0x05,0x0c,
    0x05,0x06,0x02,0x09,0x0c,0x1e,0x09,0x06,0x20,0x0c,0x07,
    0x21,0x08,0x20,0x05,0x20,0x07,0x12,0x1e,0x12,0x21,0x30,
    0x2a,0x2a,0x1b,0x1c,0x20,0x18,0x31,0x12
]

def convert_scan_codes(scan_codes):
    result = []
    caps_lock_on = False
    shift_once = False

    for code in scan_codes:
        key = scan_code_dict.get(code, '?')

        if key == "Shift":
            shift_once = True
            continue

        if key == "Caps Lock":
            caps_lock_on = not caps_lock_on
            continue

        if key == "Enter":
            result.append("\n")
            shift_once = False
            continue

        if key == "Tab":
            result.append("\t")
            shift_once = False
            continue

        if key == "Backspace":
            if result:
                result.pop()
            shift_once = False
            continue

        if len(key) == 1:
            if key.isalpha():
                if shift_once ^ caps_lock_on:
                    result.append(key.upper())
                else:
                    result.append(key.lower())
            else:
                if shift_once:
                    result.append(shift_symbol_map.get(key, key))
                else:
                    result.append(key)

            shift_once = False
            continue

        shift_once = False

    return ''.join(result)

converted_text = convert_scan_codes(scan_codes)
print(converted_text)
```

![image-20260420174502719](./images/10.webp)
