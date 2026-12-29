---
title: XYCTF2025
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/8a73
published_at: '2025-04-08'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'Dragon# CRC64-ECMA 表生成 + 算法POLY = 0x42F0E1EBA9EA3693def generate_crc64_table(): table = [] for byte in range(256):
  crc = byte << 56 for _ in range(8): if crc &'
license: 版权归原作者所有
content_hash: sha256:43dcc62cd9b6068a283716c968f4184c03cbcca44133a479c910eed8d223ad2d
---

> **原文标题**：XYCTF2025
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/8a73>
> **发布日期**：2025-04-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Dragon

```python
# CRC64-ECMA 表生成 + 算法
POLY = 0x42F0E1EBA9EA3693

def generate_crc64_table():
    table = []
    for byte in range(256):
        crc = byte << 56
        for _ in range(8):
            if crc & (1 << 63):
                crc = (crc << 1) ^ POLY
            else:
                crc <<= 1
            crc &= 0xFFFFFFFFFFFFFFFF
        table.append(crc)
    return table

CRC64_TABLE = generate_crc64_table()

def crc64_ecma(data: bytes, init_crc=0xFFFFFFFFFFFFFFFF):
    crc = init_crc
    for b in data:
        index = ((crc >> 56) ^ b) & 0xFF
        crc = CRC64_TABLE[index] ^ (crc << 8)
        crc &= 0xFFFFFFFFFFFFFFFF
    return crc ^ 0xFFFFFFFFFFFFFFFF

# ===== 主逻辑 =====
enc_values = [
    0xDC63E34E419F7B47, 0x031EF8D4E7B2BFC6,
    0x12D62FBC625FD89E, 0x83E8B6E1CC5755E8,
    0xFC7BB1EB2AB665CC, 0x9382CA1B2A62D96B,
    0xB1FFF8A07673C387, 0x0DA81627388E05E1,
    0x9EF1E61AE8D0AAB7, 0x92783FD2E7F26145,
    0x63C97CA1F56FE60B, 0x9BD3A8B043B73AAB
]

flag = b""
for target in enc_values:
    found = False
    for a in range(0x20, 0x7F):
        for b in range(0x20, 0x7F):
            chunk = bytes([a, b])
            crc = crc64_ecma(chunk)
            if crc == target:
                flag += chunk
                print(f"[+] Found segment: {chunk.decode()}")
                found = True
                break
        if found:
            break

print("\nFinal Flag:", flag.decode())
```

## WARMUP

```python
import re
import os

def decode_vbs_file(file_path):
    # 读取VBS文件内容
    if not os.path.exists(file_path):
        return "错误：文件不存在"

    if not file_path.lower().endswith('.vbs'):
        return "错误：文件不是VBScript文件"

    with open(file_path, 'r', encoding='utf-8') as f:
        vbs_content = f.read()

    # 提取所有chr()函数调用
    chr_calls = re.findall(r'chr\(\s*([^)]+)\s*\)', vbs_content)

    decoded_chars = []
    for call in chr_calls:
        try:
            # 处理数学表达式
            if '/' in call:
                parts = call.split('/')
                value = eval(parts[0].strip()) / eval(parts[1].strip())
            elif '+' in call or '-' in call:
                value = eval(call)
            else:
                value = float(call)

            # 转换为字符
            decoded_chars.append(chr(int(round(value))))
        except:
            decoded_chars.append('[ERROR]')

    # 构建解码后的字符串
    decoded_string = ''.join(decoded_chars)

    # 提取其他脚本内容（非chr部分）
    other_script = re.sub(r'wscript\.echo\(.*?\)', '', vbs_content, flags=re.DOTALL)
    other_script = re.sub(r'&', '', other_script).strip()

    return {
        'original_script': vbs_content,
        'decoded_output': decoded_string,
        'other_script_content': other_script
    }

# 使用示例 - 替换为您的实际文件路径
file_path = r"D:\下载\ctf题目\XYCTF\VBS\VBS\chal.vbs"
result = decode_vbs_file(file_path)

print("=== 原始脚本 ===")
print(result['original_script'])

print("\n=== 解码后的输出 ===")
print(result['decoded_output'])

print("\n=== 其他脚本内容 ===")
print(result['other_script_content'])
```

## pyd逆向

第一次接触pyd逆向

![](./images/01.webp)

这个是pyd的初始化的一个函数，但是我点进去看发现没有什么有用的东西

![](./images/02.webp)

搜索字符串倒是看到很多变量，交叉应用一下试试

```c
__int64 init()
{
  __int64 *v0; // rdi
  __m128i *v1; // rbx
  __m128i v2; // xmm2
  unsigned __int64 v3; // rcx
  __int64 v4; // rax
  __int64 v5; // rdx
  unsigned __int64 v6; // r8
  __int64 v8; // [rsp+40h] [rbp-C0h]
  _QWORD v9[2]; // [rsp+50h] [rbp-B0h] BYREF
  __m128i si128; // [rsp+60h] [rbp-A0h]
  __int16 n256; // [rsp+70h] [rbp-90h]
  char v12; // [rsp+72h] [rbp-8Eh]
  char *v13; // [rsp+78h] [rbp-88h]
  const char *SEED; // [rsp+80h] [rbp-80h]
  __int64 n5; // [rsp+88h] [rbp-78h]
  __int64 v16; // [rsp+90h] [rbp-70h]
  __int16 n256_1; // [rsp+98h] [rbp-68h]
  char v18; // [rsp+9Ah] [rbp-66h]
  char *v19; // [rsp+A0h] [rbp-60h]
  const char *TARGET_HEX; // [rsp+A8h] [rbp-58h]
  __m128i v21; // [rsp+B0h] [rbp-50h]
  __int16 n256_2; // [rsp+C0h] [rbp-40h]
  char v23; // [rsp+C2h] [rbp-3Eh]
  char *v24; // [rsp+C8h] [rbp-38h]
  const char *UnicodeEncodeError; // [rsp+D0h] [rbp-30h]
  __int64 n19; // [rsp+D8h] [rbp-28h]
  __int64 v27; // [rsp+E0h] [rbp-20h]
  __int16 n256_3; // [rsp+E8h] [rbp-18h]
  char v29; // [rsp+EAh] [rbp-16h]
  char *v30; // [rsp+F0h] [rbp-10h]
  const char *_; // [rsp+F8h] [rbp-8h]
  __m128i v32; // [rsp+100h] [rbp+0h]
  __int16 n256_4; // [rsp+110h] [rbp+10h]
  char v34; // [rsp+112h] [rbp+12h]
  char *v35; // [rsp+118h] [rbp+18h]
  const char *?; // [rsp+120h] [rbp+20h]
  __int64 n2; // [rsp+128h] [rbp+28h]
  __int64 v38; // [rsp+130h] [rbp+30h]
  __int16 n256_5; // [rsp+138h] [rbp+38h]
  char v40; // [rsp+13Ah] [rbp+3Ah]
  char *v41; // [rsp+140h] [rbp+40h]
  const char *asyncio.coroutines; // [rsp+148h] [rbp+48h]
  __m128i v43; // [rsp+150h] [rbp+50h]
  __int16 n256_6; // [rsp+160h] [rbp+60h]
  char v45; // [rsp+162h] [rbp+62h]
  char *v46; // [rsp+168h] [rbp+68h]
  const char *b; // [rsp+170h] [rbp+70h]
  __int64 n2_1; // [rsp+178h] [rbp+78h]
  __int64 v49; // [rsp+180h] [rbp+80h]
  __int16 n256_7; // [rsp+188h] [rbp+88h]
  char v51; // [rsp+18Ah] [rbp+8Ah]
  char *v52; // [rsp+190h] [rbp+90h]
  const char *check_flag; // [rsp+198h] [rbp+98h]
  __m128i v54; // [rsp+1A0h] [rbp+A0h]
  __int16 n256_8; // [rsp+1B0h] [rbp+B0h]
  char v56; // [rsp+1B2h] [rbp+B2h]
  char *v57; // [rsp+1B8h] [rbp+B8h]
  const char *cline_in_traceback; // [rsp+1C0h] [rbp+C0h]
  __int64 n19_1; // [rsp+1C8h] [rbp+C8h]
  __int64 v60; // [rsp+1D0h] [rbp+D0h]
  __int16 n256_9; // [rsp+1D8h] [rbp+D8h]
  char v62; // [rsp+1DAh] [rbp+DAh]
  char *v63; // [rsp+1E0h] [rbp+E0h]
  const char *data_bytes; // [rsp+1E8h] [rbp+E8h]
  __m128i v65; // [rsp+1F0h] [rbp+F0h]
  __int16 n256_10; // [rsp+200h] [rbp+100h]
  char v67; // [rsp+202h] [rbp+102h]
  char *v68; // [rsp+208h] [rbp+108h]
  const char *encode; // [rsp+210h] [rbp+110h]
  __int64 n7; // [rsp+218h] [rbp+118h]
  __int64 v71; // [rsp+220h] [rbp+120h]
  __int16 n256_11; // [rsp+228h] [rbp+128h]
  char v73; // [rsp+22Ah] [rbp+12Ah]
  char *v74; // [rsp+230h] [rbp+130h]
  const char *encoding_error; // [rsp+238h] [rbp+138h]
  __m128i v76; // [rsp+240h] [rbp+140h]
  __int16 n256_12; // [rsp+250h] [rbp+150h]
  char v78; // [rsp+252h] [rbp+152h]
  char *v79; // [rsp+258h] [rbp+158h]
  const char *encrypted; // [rsp+260h] [rbp+160h]
  __int64 n10; // [rsp+268h] [rbp+168h]
  __int64 v82; // [rsp+270h] [rbp+170h]
  __int16 n256_13; // [rsp+278h] [rbp+178h]
  char v84; // [rsp+27Ah] [rbp+17Ah]
  char *v85; // [rsp+280h] [rbp+180h]
  void *v86; // [rsp+288h] [rbp+188h]
  __m128i v87; // [rsp+290h] [rbp+190h]
  __int16 n256_14; // [rsp+2A0h] [rbp+1A0h]
  char v89; // [rsp+2A2h] [rbp+1A2h]
  char *v90; // [rsp+2A8h] [rbp+1A8h]
  const char *__import__; // [rsp+2B0h] [rbp+1B0h]
  __int64 n11; // [rsp+2B8h] [rbp+1B8h]
  __int64 v93; // [rsp+2C0h] [rbp+1C0h]
  __int16 n256_15; // [rsp+2C8h] [rbp+1C8h]
  char v95; // [rsp+2CAh] [rbp+1CAh]
  char *v96; // [rsp+2D0h] [rbp+1D0h]
  const char *_initializing; // [rsp+2D8h] [rbp+1D8h]
  __m128i v98; // [rsp+2E0h] [rbp+1E0h]
  __int16 n256_16; // [rsp+2F0h] [rbp+1F0h]
  char v100; // [rsp+2F2h] [rbp+1F2h]
  char *v101; // [rsp+2F8h] [rbp+1F8h]
  const char *input_str; // [rsp+300h] [rbp+200h]
  __int64 n10_1; // [rsp+308h] [rbp+208h]
  __int64 v104; // [rsp+310h] [rbp+210h]
  __int16 n256_17; // [rsp+318h] [rbp+218h]
  char v106; // [rsp+31Ah] [rbp+21Ah]
  char *v107; // [rsp+320h] [rbp+220h]
  const char *_is_coroutine; // [rsp+328h] [rbp+228h]
  __m128i v109; // [rsp+330h] [rbp+230h]
  __int16 n256_18; // [rsp+340h] [rbp+240h]
  char v111; // [rsp+342h] [rbp+242h]
  char *v112; // [rsp+348h] [rbp+248h]
  const char *__main__; // [rsp+350h] [rbp+250h]
  __int64 n9; // [rsp+358h] [rbp+258h]
  __int64 v115; // [rsp+360h] [rbp+260h]
  __int16 n256_19; // [rsp+368h] [rbp+268h]
  char v117; // [rsp+36Ah] [rbp+26Ah]
  char *v118; // [rsp+370h] [rbp+270h]
  const char *moon; // [rsp+378h] [rbp+278h]
  __m128i v120; // [rsp+380h] [rbp+280h]
  __int16 n256_20; // [rsp+390h] [rbp+290h]
  char v122; // [rsp+392h] [rbp+292h]
  char *v123; // [rsp+398h] [rbp+298h]
  const char *moon.py; // [rsp+3A0h] [rbp+2A0h]
  __int64 n8; // [rsp+3A8h] [rbp+2A8h]
  __int64 v126; // [rsp+3B0h] [rbp+2B0h]
  __int16 n256_21; // [rsp+3B8h] [rbp+2B8h]
  char v128; // [rsp+3BAh] [rbp+2BAh]
  char *v129; // [rsp+3C0h] [rbp+2C0h]
  const char *__name__; // [rsp+3C8h] [rbp+2C8h]
  __m128i v131; // [rsp+3D0h] [rbp+2D0h]
  __int16 n256_22; // [rsp+3E0h] [rbp+2E0h]
  char v133; // [rsp+3E2h] [rbp+2E2h]
  char *v134; // [rsp+3E8h] [rbp+2E8h]
  const char *randint; // [rsp+3F0h] [rbp+2F0h]
  __int64 n8_1; // [rsp+3F8h] [rbp+2F8h]
  __int64 v137; // [rsp+400h] [rbp+300h]
  __int16 n256_23; // [rsp+408h] [rbp+308h]
  char v139; // [rsp+40Ah] [rbp+30Ah]
  char *v140; // [rsp+410h] [rbp+310h]
  const char *random; // [rsp+418h] [rbp+318h]
  __m128i v142; // [rsp+420h] [rbp+320h]
  __int16 n256_24; // [rsp+430h] [rbp+330h]
  char v144; // [rsp+432h] [rbp+332h]
  char *v145; // [rsp+438h] [rbp+338h]
  const char *seed; // [rsp+440h] [rbp+340h]
  __int64 n5_1; // [rsp+448h] [rbp+348h]
  __int64 v148; // [rsp+450h] [rbp+350h]
  __int16 n256_25; // [rsp+458h] [rbp+358h]
  char v150; // [rsp+45Ah] [rbp+35Ah]
  char *v151; // [rsp+460h] [rbp+360h]
  const char *seed_value; // [rsp+468h] [rbp+368h]
  __m128i v153; // [rsp+470h] [rbp+370h]
  __int16 n256_26; // [rsp+480h] [rbp+380h]
  char v155; // [rsp+482h] [rbp+382h]
  char *v156; // [rsp+488h] [rbp+388h]
  const char *__spec__; // [rsp+490h] [rbp+390h]
  __int64 n9_1; // [rsp+498h] [rbp+398h]
  __int64 v159; // [rsp+4A0h] [rbp+3A0h]
  __int16 n256_27; // [rsp+4A8h] [rbp+3A8h]
  char v161; // [rsp+4AAh] [rbp+3AAh]
  char *v162; // [rsp+4B0h] [rbp+3B0h]
  const char *__test__; // [rsp+4B8h] [rbp+3B8h]
  __m128i v164; // [rsp+4C0h] [rbp+3C0h]
  __int16 n256_28; // [rsp+4D0h] [rbp+3D0h]
  char v166; // [rsp+4D2h] [rbp+3D2h]
  char *v167; // [rsp+4D8h] [rbp+3D8h]
  const char *unknown_error; // [rsp+4E0h] [rbp+3E0h]
  __int64 n14; // [rsp+4E8h] [rbp+3E8h]
  __int64 v170; // [rsp+4F0h] [rbp+3F0h]
  __int16 n256_29; // [rsp+4F8h] [rbp+3F8h]
  char v172; // [rsp+4FAh] [rbp+3FAh]
  char *v173; // [rsp+500h] [rbp+400h]
  const char *utf_8; // [rsp+508h] [rbp+408h]
  __m128i v175; // [rsp+510h] [rbp+410h]
  __int16 n256_30; // [rsp+520h] [rbp+420h]
  char v177; // [rsp+522h] [rbp+422h]
  char *v178; // [rsp+528h] [rbp+428h]
  const char *xor_crypt; // [rsp+530h] [rbp+430h]
  __int64 n10_2; // [rsp+538h] [rbp+438h]
  __int64 v181; // [rsp+540h] [rbp+440h]
  __int16 n256_31; // [rsp+548h] [rbp+448h]
  char v183; // [rsp+54Ah] [rbp+44Ah]
  __int128 v184; // [rsp+550h] [rbp+450h]
  __int128 v185; // [rsp+560h] [rbp+460h]
  __int16 v186; // [rsp+570h] [rbp+470h]
  char v187; // [rsp+572h] [rbp+472h]

  v9[1] = "426b87abd0ceaa3c58761bbb0172606dd8ab064491a2a76af9a93e1ae56fa84206a2f7";
  si128 = _mm_load_si128((const __m128i *)&xmmword_180009050);
  v0 = (__int64 *)((char *)data + 0x38);
  v13 = (char *)data + 64;
  SEED = "SEED";
  v19 = (char *)data + 72;
  TARGET_HEX = "TARGET_HEX";
  v24 = (char *)data + 80;
  UnicodeEncodeError = "UnicodeEncodeError";
  v30 = (char *)data + 88;
  _ = "*";
  v35 = (char *)data + 96;
  ? = "?";
  v41 = (char *)data + 104;
  asyncio.coroutines = "asyncio.coroutines";
  v46 = (char *)data + 112;
  b = "b";
  v52 = (char *)data + 120;
  check_flag = "check_flag";
  v57 = (char *)data + 128;
  v32 = _mm_load_si128((const __m128i *)&xmmword_180008FB0);
  cline_in_traceback = "cline_in_traceback";
  v9[0] = (char *)data + 0x38;
  n256 = 256;
  v12 = 0;
  n5 = 5LL;
  v16 = 0LL;
  n256_1 = 256;
  v18 = 1;
  v21 = _mm_load_si128((const __m128i *)&xmmword_180009010);
  n256_2 = 256;
  v23 = 1;
  n19 = 19LL;
  v27 = 0LL;
  n256_3 = 256;
  v29 = 1;
  n256_4 = 256;
  v34 = 1;
  n2 = 2LL;
  v38 = 0LL;
  n256_5 = 256;
  v40 = 1;
  v43 = _mm_load_si128((const __m128i *)&xmmword_180009040);
  n256_6 = 256;
  v45 = 1;
  n2_1 = 2LL;
  v49 = 0LL;
  n256_7 = 256;
  v51 = 1;
  v54 = v21;
  n256_8 = 256;
  v56 = 1;
  n19_1 = 19LL;
  v60 = 0LL;
  n256_9 = 256;
  v62 = 1;
  v63 = (char *)data + 136;
  data_bytes = "data_bytes";
  v68 = (char *)data + 144;
  encode = "encode";
  v74 = (char *)data + 152;
  encoding_error = "encoding_error";
  v79 = (char *)data + 160;
  encrypted = "encrypted";
  v85 = (char *)data + 168;
  v86 = &unk_180008DC0;
  v90 = (char *)data + 176;
  __import__ = "__import__";
  v96 = (char *)data + 184;
  _initializing = "_initializing";
  v101 = (char *)data + 192;
  input_str = "input_str";
  v107 = (char *)data + 200;
  _is_coroutine = "_is_coroutine";
  v112 = (char *)data + 208;
  v76 = _mm_load_si128((const __m128i *)&xmmword_180009030);
  __main__ = "__main__";
  v87 = _mm_load_si128((const __m128i *)&xmmword_180008FC0);
  v118 = (char *)data + 216;
  v65 = v21;
  n256_10 = 256;
  v67 = 1;
  n7 = 7LL;
  v71 = 0LL;
  n256_11 = 256;
  v73 = 1;
  n256_12 = 256;
  v78 = 1;
  n10 = 10LL;
  v82 = 0LL;
  n256_13 = 256;
  v84 = 1;
  n256_14 = 256;
  v89 = 1;
  n11 = 11LL;
  v93 = 0LL;
  n256_15 = 256;
  v95 = 1;
  v98 = _mm_load_si128((const __m128i *)&xmmword_180009020);
  n256_16 = 256;
  v100 = 1;
  n10_1 = 10LL;
  v104 = 0LL;
  n256_17 = 256;
  v106 = 1;
  v109 = v98;
  n256_18 = 256;
  v111 = 1;
  n9 = 9LL;
  v115 = 0LL;
  n256_19 = 256;
  v117 = 1;
  moon = "moon";
  v123 = (char *)data + 224;
  moon.py = "moon.py";
  v129 = (char *)data + 232;
  __name__ = "__name__";
  v134 = (char *)data + 240;
  randint = "randint";
  v140 = (char *)data + 248;
  random = "random";
  v145 = (char *)data + 256;
  seed = "seed";
  v151 = (char *)data + 264;
  seed_value = "seed_value";
  v156 = (char *)data + 272;
  __spec__ = "__spec__";
  v162 = (char *)data + 280;
  __test__ = "__test__";
  v167 = (char *)data + 288;
  unknown_error = "unknown_error";
  v120 = _mm_load_si128((const __m128i *)&xmmword_180008FD0);
  v173 = (char *)data + 296;
  v142 = _mm_load_si128((const __m128i *)&xmmword_180008FF0);
  utf_8 = "utf-8";
  n256_20 = 256;
  v122 = 1;
  n8 = 8LL;
  v126 = 0LL;
  n256_21 = 256;
  v128 = 0;
  v131 = _mm_load_si128((const __m128i *)&xmmword_180009000);
  n256_22 = 256;
  v133 = 1;
  n8_1 = 8LL;
  v137 = 0LL;
  n256_23 = 256;
  v139 = 1;
  n256_24 = 256;
  v144 = 1;
  n5_1 = 5LL;
  v148 = 0LL;
  n256_25 = 256;
  v150 = 1;
  v153 = v21;
  n256_26 = 256;
  v155 = 1;
  n9_1 = 9LL;
  v159 = 0LL;
  n256_27 = 256;
  v161 = 1;
  v164 = v131;
  n256_28 = 256;
  v166 = 1;
  n14 = 14LL;
  v170 = 0LL;
  n256_29 = 256;
  v172 = 1;
  v175 = _mm_load_si128((const __m128i *)&xmmword_180008FE0);
  n256_30 = 256;
  v178 = (char *)data + 304;
  xor_crypt = "xor_crypt";
  v177 = 0;
  n10_2 = 10LL;
  v1 = (__m128i *)v9;
  v181 = 0LL;
  n256_31 = 256;
  v183 = 1;
  v184 = 0LL;
  v185 = 0LL;
  v186 = 0;
  v187 = 0;
  if ( data != (_UNKNOWN *)0xFFFFFFFFFFFFFFC8LL )
  {
    do
    {
      v2 = v1[1];
      v8 = v1[2].m128i_i64[0];
      v3 = _mm_srli_si128(*v1, 8).m128i_u64[0];
      if ( (_WORD)v8 )
      {
        if ( BYTE2(v8) )
        {
          v4 = PyUnicode_InternFromString(v3);
        }
        else
        {
          v5 = v2.m128i_i64[0] - 1;
          v6 = _mm_srli_si128(v2, 8).m128i_u64[0];
          if ( v6 )
            v4 = PyUnicode_Decode(v3, v5, v6, 0LL);
          else
            v4 = PyUnicode_FromStringAndSize(v3, v5);
        }
      }
      else
      {
        v4 = PyBytes_FromStringAndSize(v3, v2.m128i_i64[0] - 1);
      }
      *v0 = v4;
      if ( v4 )
        PyObject_Hash(v4);
      v0 = (__int64 *)v1[2].m128i_i64[1];
      v1 = (__m128i *)((char *)v1 + 40);
    }
    while ( v0 );
  }
  return 0LL;
}
```

这里就是pyd模块的初始化函数，中间有创建和注册了函数对象，扩展模块的初始化流程，之后我们可以对这个init进行交叉引用

![](./images/03.webp)

这里应该就是对函数进行一个初始化绑定的地方，点进去看看

![](./images/04.webp)

这两个应该就是重要的函数了

![](./images/05.webp)

去看这个返回的函数，进去就是主要的逻辑，这里大概就是一个异或的逻辑，密文已经给了，密钥从初始化的字符串中也可以看出是伪随机数序列，可以对这个随机数序列打印出来，然后再解密，脚本如下

```python
# from random import random
#
# import moon, random
# print("I tried my best, to live an ordinary life.")
# print("But I hope you can look up and see the moonlight through reverse engineering on the streets full of sixpence.")
# print(moon.TARGET_HEX)      # 会输出上面的那串 hex
#
# user_input = input("Enter your flag: ").strip()
# random.seed(moon.SEED)
#
# # 然后生成一个跟密文长度相同的、每个元素在 0–255 之间的随机整数序列
# key_seq = [random.randint(0, 255) for _ in range(35)]
# print(key_seq)
# result, error = moon.check_flag(user_input)
#
#
# if error:
#     print("Error.")
# elif result:
#     print("I think you have found the right way.")
# else:
#     print("You seem to be lost.")
cipher_hex = "426b87abd0ceaa3c58761bbb0172606dd8ab064491a2a76af9a93e1ae56fa84206a2f7"
cipher_bytes = bytes.fromhex(cipher_hex)

key = [36, 7, 230, 204, 171, 172, 223, 72, 7, 15, 43, 206, 94, 30, 80, 93,
       179, 152, 98, 27, 228, 210, 248, 42, 141, 246, 74, 114, 214, 48, 197, 13, 73, 204, 138]

# 异或解密
plain_bytes = bytes([c ^ k for c, k in zip(cipher_bytes, key)])

print("解密结果：", plain_bytes.decode())
```

## EzObf

![](./images/06.webp)

反调试

![](./images/07.webp)

输入

lea rax, [rbp+8] —-rbp+8是输入

mov [rbp+48h], rax

lea rax, [rbp+188h]

mov rdi, rax

xor eax, eax

mov ecx, 10h

rep stosb

mov eax, 8

mov [rbp+1B4h], ax

movzx eax, word ptr [rbp+1B4h]

mov [rbp+3F4h], eax

mov eax, 34h ; ‘4’

cdq

mov ecx, [rbp+3F4h]

idiv ecx

add eax, 6

mov [rbp+144h], eax —eax=C

mov dword ptr [rbp+0A4h], 0

mov dword ptr [rbp+0C4h], 61C88646h – 61C88646h 是个常数

mov eax, [rbp+144h]

imul eax, [rbp+0C4h]

mov [rbp+164h], eax

xor edx, edx

mov eax, [rbp+164h] —–eax=095664B48还是一个常熟

div dword ptr [rbp+0C4h] —- [rbp+0C4h]–61C88646h是一个常数

add eax, 6 —eax=1

mov [rbp+124h], eax –eax=7

mov dword ptr [rbp+1D4h], 0

mov rax, 1401EB010h 1401EB010h -》kernel32_GetCurrentProcess

mov rax, [rax]

call rax kernel32_GetCurrentProcess

lea rdx, [rbp+1D4h] 之后rdx=0

mov rcx, rax –eax=FFFFFFFFFFFFFFFF

mov rax, 1401EB008h 1401EB008h ->CheckRemoteDebuggerPresent

mov rax, [rax]

cmp dword ptr [rbp+1D4h], 0

mov ecx, 0AABBh

mov rax, 140088B6Bh 140088B6Bh ->srand

call rax

mov qword ptr [rbp+1F8h], 0

cmp qword ptr [rbp+1F8h], 4

mov rax, 140088445h 140088445h ->rand

call rax

mov rcx, [rbp+1F8h] 之后rcx=0

mov [rbp+rcx*4+188h], eax 这个eax->2DAF

mov rax, [rbp+1F8h]

inc rax 之后rax=1

mov [rbp+1F8h], rax

cmp qword ptr [rbp+1F8h], 4

mov rax, 140088445h 140088445-》rand

call rax

mov rcx, [rbp+1F8h] rcx->1

mov [rbp+rcx*4+188h], eax rax->669D

mov rax, [rbp+1F8h]

inc rax

mov [rbp+1F8h], rax

cmp qword ptr [rbp+1F8h], 4

mov rax, 140088445h 140088445-》rand

call rax

mov rcx, [rbp+1F8h]

mov [rbp+rcx*4+188h], eax rax-》3954

mov rax, [rbp+1F8h]

inc rax

mov [rbp+1F8h], rax

cmp qword ptr [rbp+1F8h], 4

mov rax, 140088445h 140088445-》rand

call rax

mov rcx, [rbp+1F8h]

mov [rbp+rcx*4+188h], eax eax->3E5A

mov rax, [rbp+1F8h]

inc rax

mov [rbp+1F8h], rax

cmp qword ptr [rbp+1F8h], 4

mov eax, [rbp+124h] 之后eax=7

mov [rbp+3F4h], eax

mov eax, [rbp+124h]

dec eax

mov [rbp+124h], eax

cmp dword ptr [rbp+404h], 0

mov dword ptr [rbp+408h], 1

cmp dword ptr [rbp+408h], 0

mov eax, [rbp+0C4h] 之后eax=061C88646

mov ecx, [rbp+0A4h] 之后ecx=0

add ecx, eax

mov eax, ecx

mov [rbp+0A4h], eax

mov eax, [rbp+0A4h] 之后eax=061C88646

shr eax, 2

and eax, 3

mov [rbp+0E4h], eax

mov dword ptr [rbp+104h], 0

movzx eax, word ptr [rbp+1B4h] 之后eax=8

cmp [rbp+104h], eax

shl rdx, 20h

or rax, rdx

mov [rbp+218h], rax 之后eax=0F2315F30393C

mov eax, [rbp+104h] 之后eax=0

inc eax

movzx ecx, word ptr [rbp+1B4h] 之后ecx=8

xor edx, edx

div ecx

mov eax, edx

mov eax, eax

mov rcx, [rbp+48h] 之后rcx是输入

mov eax, [rcx+rax*4] 这里是取输入的int类型

mov [rbp+64h], eax

movzx eax, word ptr [rbp+1B4h] 之后eax=8

mov ecx, [rbp+104h] 之后ecx=0

lea eax, [rcx+rax-1] 之后eax=7

movzx ecx, word ptr [rbp+1B4h] 之后ecx=8

xor edx, edx

div ecx

mov eax, edx 之后eax=7

mov eax, eax

mov rcx, [rbp+48h]

mov eax, [rcx+rax*4]

shr eax, 5

mov ecx, [rbp+64h] 这里的ecx是输入的int类型

shl ecx, 2

xor eax, ecx

mov [rbp+404h], eax

mov ecx, [rbp+64h] 这里的ecx还是输入的int类型

shr ecx, 3

movzx edx, word ptr [rbp+1B4h] 之后edx=8

mov edi, [rbp+104h] 之后edi为零

lea edx, [rdi+rdx-1] 之后edx=7

mov [rbp+408h], edx

movzx edi, word ptr [rbp+1B4h] 之后edi为8

xor edx, edx

mov r8d, [rbp+408h] 之后r8d为7

mov eax, r8d

div edi

mov eax, edx

mov eax, eax

mov rdx, [rbp+48h]

mov eax, [rdx+rax*4]

shl eax, 4

xor ecx, eax

mov eax, ecx

mov ecx, [rbp+404h] 之后ecx=085858584h

add ecx, eax

mov eax, ecx

mov [rbp+40Ch], eax

mov ecx, [rbp+64h] 之后ecx为输入的int类型（也就是61616161）

mov edx, [rbp+0A4h] 之后edx=061C88646

xor edx, ecx

mov ecx, edx

mov edx, [rbp+0E4h]

mov edi, [rbp+104h]

xor edi, edx

mov edx, edi

and edx, 3

mov edx, edx

mov [rbp+410h], rdx

movzx edi, word ptr [rbp+1B4h] 之后edi为8

mov r8d, [rbp+104h]

lea edi, [r8+rdi-1]

movzx r8d, word ptr [rbp+1B4h] 之后r8d为8

xor edx, edx

mov eax, edi

div r8d

mov eax, edx

mov eax, eax

mov rdx, [rbp+48h]

mov eax, [rdx+rax*4]

mov rdx, [rbp+410h]

mov edx, [rbp+rdx*4+188h]

xor edx, eax

mov eax, edx

add ecx, eax

mov eax, ecx

mov ecx, [rbp+40Ch]

xor ecx, eax

mov eax, ecx

mov ecx, [rbp+104h]

mov rdx, [rbp+48h]

mov ecx, [rdx+rcx*4] ecx为输入的int类型（也就是61616161）

add ecx, eax

mov [rbp+418h], ecx

mov eax, [rbp+104h]

mov rcx, [rbp+48h]

mov edx, [rbp+418h]

mov [rcx+rax*4], edx

mov eax, [rbp+418h]

mov [rbp+84h], eax

rdtsc

shl rdx, 20h

or rax, rdx

sub rax, [rbp+218h] 这里等价于rax-3C

cmp rax, 83C0h

xor eax, eax

mov rdi, rax

lea rcx, [rbp-20h]

mov rdx, 1401A1140h

lea rdx, [rdx]

mov rax, rdi

mov rcx, [rbp+420h]

xor rcx, rbp

感觉魔改的地方就在delta一处，密钥是伪随机数生成的，明文长度是8，不过还是不行，密文有误

```c
#include <stdio.h>
#include <stdint.h>
#define DELTA 0x61C88646
#define MX (((z>>5^y<<2) + (y>>3^z<<4)) ^ ((sum^y) + (key[(p&3)^e] ^ z)))

void btea(uint32_t* v, int n, uint32_t const key[4])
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
			for (p = 0; p < n-1 ; p++)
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
		rounds =7;
		sum = rounds * DELTA;
		y = v[0];
		do
		{
			e = (sum >> 2) & 3;
			for (p = n-1 ; p > 0; p--)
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
	//uint32_t v[8];
	//unsigned char a[] = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA";
	////int类型转换
	//for (int k = 0; k < 8; k++) {
	//	v[k] = (unsigned char)a[k * 4] |
	//		((unsigned char)a[k * 4 + 1] << 8) |
	//		((unsigned char)a[k * 4 + 2] << 16) |
	//		((unsigned char)a[k * 4 + 3] << 24);
	//}
	//0A9934E2F         000000000014FC28
	unsigned int v[8] = {
		(unsigned int)0xA9934E2F, (unsigned int)0x030B90FA, (unsigned int)0x0DCBF1D3, (unsigned int)0x328B5BDE, (unsigned int)0x044FAB4E, (unsigned int)0x1DCF0051, (unsigned int)0x85EBBE55, (unsigned int)0x93AA773A
	};

	uint32_t const k[4] = {
		(unsigned int)0x2DAF, (unsigned int)0x669D,
	(unsigned int)0x3954, (unsigned int)0x3E5A };

	//n的绝对值表示v的长度，取正表示加密，取负表示解密
	int n = sizeof(v) / sizeof(uint32_t);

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

以上是我赛事中做出来的，这里参考liv师傅才知道脚本是多么的好试，这里可以细致给一下步骤

先给一下ra师傅的脚本，需要配合调试结合断点

```python
import idaapi
import idc
import idautils

class PopfqPushfqTracer(idaapi.DBG_Hooks):
    def __init__(self):
        super(PopfqPushfqTracer, self).__init__()
        self.active_pushfq_bps = set()

    def _find_next_pushfq(self, start_ea):
        ea = start_ea
        while ea != idc.BADADDR:
            if idc.print_insn_mnem(ea) == 'pushfq':
                return ea
            ea = idc.next_head(ea, idc.get_inf_attr(idc.INF_MAX_EA))
        return idc.BADADDR

    def dbg_bpt(self, tid, ea):
        mnem = idc.print_insn_mnem(ea)

        if mnem == 'popfq':
            # 获取下一条指令地址
            next_insn = idc.next_head(ea, idc.get_inf_attr(idc.INF_MAX_EA))
            print(f"{idc.GetDisasm(next_insn)}")

            # 查找后续的pushfq
            pushfq_ea = self._find_next_pushfq(next_insn)
            if pushfq_ea != idc.BADADDR:
                # 设置pushfq断点
                idc.add_bpt(pushfq_ea, 0, idc.BPT_SOFT)
                self.active_pushfq_bps.add(pushfq_ea)

        elif mnem == 'pushfq' and ea in self.active_pushfq_bps:
            # 清理断点
            idc.del_bpt(ea)
            self.active_pushfq_bps.remove(ea)

        return 0

# 初始化调试钩子
debugger = PopfqPushfqTracer()
debugger.hook()

# 为所有现有popfq指令设置断点
for func in idautils.Functions():
    for insn in idautils.FuncItems(func):
        if idc.print_insn_mnem(insn) == 'popfq':
            idc.add_bpt(insn, 0, idc.BPT_SOFT)
            print(f"在 {hex(insn)} 断点")
print("断点完毕")
```

![](./images/08.webp)

经过多轮观察，这里的popfq和pushfq之间的才是真正的有逻辑代码

然后我们可以利用特征写下脚本（这里的脚本由liv师傅的题解给出）

![](./images/09.webp)

执行后咱们先add patches to保存一波

![](./images/10.webp)

之后我们来到这里，这里的sub特征可以明显看出是整个函数的栈的初始阶段，不过明显看出不是main，因为main在后面，这里可以这样做，先delte fucntion这个JUMPOT_

![](./images/11.webp)

然后set function end在那个jmp那里，之后会变成main的，然后F5反编译

```c
// local variable allocation has failed, the output may be wrong!
int __fastcall main_0(int argc, const char **argv, const char **envp)
{
  __int64 v3; // rax
  __int64 v4; // rbx
  __int64 v5; // rbp
  __int64 v6; // rdi
  __int64 v7; // rsi
  __int64 v8; // r9
  unsigned __int64 callerseflags; // kr00_8
  __int64 i; // rcx
  _DWORD *v12; // rdi
  HANDLE CurrentProcess; // rax
  __int64 Esp_; // [rsp-20h] [rbp-4B0h] BYREF
  _DWORD v15[2]; // [rsp+0h] [rbp-490h] BYREF
  _BYTE buf[64]; // [rsp+8h] [rbp-488h] BYREF
  _BYTE *buf_1; // [rsp+48h] [rbp-448h]
  unsigned int v18; // [rsp+64h] [rbp-42Ch]
  int v19; // [rsp+84h] [rbp-40Ch]
  unsigned int v20; // [rsp+A4h] [rbp-3ECh]
  int n1640531526; // [rsp+C4h] [rbp-3CCh]
  int v22; // [rsp+E4h] [rbp-3ACh]
  unsigned int k; // [rsp+104h] [rbp-38Ch]
  int n7; // [rsp+124h] [rbp-36Ch]
  int n12; // [rsp+144h] [rbp-34Ch]
  int v26; // [rsp+164h] [rbp-32Ch]
  _DWORD buf_2[11]; // [rsp+188h] [rbp-308h] BYREF
  unsigned __int16 n8; // [rsp+1B4h] [rbp-2DCh]
  BOOL pbDebuggerPresent_; // [rsp+1D4h] [rbp-2BCh] BYREF
  unsigned __int64 j; // [rsp+1F8h] [rbp-298h]
  unsigned __int64 v31; // [rsp+218h] [rbp-278h]
  _DWORD v32[12]; // [rsp+238h] [rbp-258h]
  unsigned __int64 m; // [rsp+268h] [rbp-228h]
  int n8_1; // [rsp+3F4h] [rbp-9Ch]
  unsigned int v35; // [rsp+3F8h] [rbp-98h]
  int v36; // [rsp+3FCh] [rbp-94h]
  __int64 v37; // [rsp+400h] [rbp-90h]
  int v38; // [rsp+408h] [rbp-88h]
  unsigned __int64 v39; // [rsp+410h] [rbp-80h]
  __int64 v40; // [rsp+428h] [rbp-68h]
  __int64 v41; // [rsp+430h] [rbp-60h]
  __int64 v42; // [rsp+438h] [rbp-58h]
  _QWORD *v43; // [rsp+440h] [rbp-50h]
  _QWORD v44[2]; // [rsp+448h] [rbp-48h] BYREF
  __int64 v45; // [rsp+458h] [rbp-38h]
  __int64 v46; // [rsp+460h] [rbp-30h]
  const char **argv_1; // [rsp+468h] [rbp-28h]
  __int64 v48; // [rsp+470h] [rbp-20h]
  __int64 v49; // [rsp+478h] [rbp-18h]
  __int64 v50; // [rsp+480h] [rbp-10h]
  unsigned __int64 callerseflags_1; // [rsp+488h] [rbp-8h]

  callerseflags = __getcallerseflags();
  callerseflags_1 = callerseflags;
  v50 = v3;
  v49 = v4;
  v48 = *(_QWORD *)&argc;
  argv_1 = argv;
  v46 = v7;
  v45 = v6;
  v44[1] = envp;
  v44[0] = v8;
  v43 = v44;
  v42 = v5;
  v41 = v5;
  v40 = v6;
  v12 = v15;
  for ( i = 170LL; i; --i )
    *v12++ = -858993460;
  v39 = (unsigned __int64)v15 ^ 0x1401D9000LL;
  j___CheckForDebuggerJustMyCode(0x1401ED104LL);
  memset(buf, 0, 0x20uLL);
  sub_140087C02(0x1401A1190LL);
  if ( !IsDebuggerPresent() )
  {
    sub_1400868E3();
    buf_1 = buf;
    memset(buf_2, 0, 0x10uLL);
    n8 = 8;
    n8_1 = 8;
    n12 = 12;
    v20 = 0;
    n1640531526 = 1640531526;
    v26 = -1788458168;
    n7 = 7;
    pbDebuggerPresent_ = 0;
    CurrentProcess = GetCurrentProcess();
    CheckRemoteDebuggerPresent(CurrentProcess, &pbDebuggerPresent_);
    if ( !pbDebuggerPresent_ )
    {
      j_srand(0xAABBu);
      for ( j = 0LL; j < 4; ++j )
        buf_2[j] = j_rand();
      while ( 1 )
      {
        n8_1 = n7--;
        v35 = n8_1 != 0;
        if ( !v35 )
          break;
        v20 += n1640531526;
        v22 = (v20 >> 2) & 3;
        for ( k = 0; k < n8; ++k )
        {
          v31 = __rdtsc();
          v18 = *(_DWORD *)&buf_1[4 * ((k + 1) % n8)];
          n8_1 = (4 * v18) ^ (*(_DWORD *)&buf_1[4 * ((k + n8 - 1) % n8)] >> 5);
          v35 = k + n8 - 1;
          v36 = ((16 * *(_DWORD *)&buf_1[4 * (v35 % n8)]) ^ (v18 >> 3)) + n8_1;
          v37 = ((unsigned __int8)v22 ^ (unsigned __int8)k) & 3;
          v38 = (((*(_DWORD *)&buf_1[4 * (v35 % n8)] ^ buf_2[v37]) + (v18 ^ v20)) ^ v36) + *(_DWORD *)&buf_1[4 * k];
          *(_DWORD *)&buf_1[4 * k] = v38;
          v19 = v38;
          if ( __rdtsc() - v31 > 0x83C0 )
            goto LABEL_20;
        }
      }
      v32[0] = -1449963985;
      v32[1] = 51089658;
      v32[2] = 231469523;
      v32[3] = 847993822;
      for ( m = 0LL; m < 4; ++m )
      {
        if ( v32[m] != v15[m + 2] )
        {
          sub_140087C02(0x1401A11A8LL);
          j_system(Command);
          goto LABEL_20;
        }
      }
      sub_140087C02(0x1401A11C0LL);
      j_system(Command);
    }
  }
LABEL_20:
  j__RTC_CheckStackVars(&Esp_, (_RTC_framedesc *)&Fd_);
  j___security_check_cookie((unsigned __int64)v15 ^ v39);
  return sub_1401F8E9B();
}
```

明显看出就是xxtea，写出脚本

## Lake

单步动调到加密的地方

![](./images/12.webp)

算了，直接给脚本把

```c
#include <stdio.h>
void decrypt_func(unsigned char* data, int len)
{
    unsigned char temp[40];
    memcpy(temp, data, 40);

    for (int i = 0; i < 10; i++)
    {
        int base = 4 * i;
        unsigned char block[4];

        if (base < len)
        {
            block[0] = ((temp[base + 2] & 0x1F) << 5) | (temp[base + 3] >> 3);
            block[1] = (temp[base] >> 3) | ((temp[base + 3] & 0x07) << 5);
            block[2] = ((temp[base] & 0x07) << 5) | (temp[base + 1] >> 3);
            block[3] = ((temp[base + 1] & 0x07) << 5) | (temp[base + 2] >> 3);

            for (int j = 0; j < 4 && base + j < len; j++)
            {
                data[base + j] = block[j];
            }
        }
    }
}
int main() {
    unsigned short opcode[128] = {
        0x0002, 0x0002, 0x000C, 0x0001, 0x001A, 0x0055, 0x0001, 0x0023,
        0x000C, 0x0002, 0x000E, 0x0009, 0x0001, 0x001B, 0x0006, 0x0008,
        0x0006, 0x0005, 0x0008, 0x0001, 0x0005, 0x0002, 0x001B, 0x000E,
        0x0002, 0x0019, 0x0003, 0x0002, 0x001A, 0x0004, 0x0008, 0x0004,
        0x0008, 0x0001, 0x0003, 0x000C, 0x0002, 0x000C, 0x000A, 0x0001,
        0x0025, 0x0002, 0x0001, 0x0020, 0x0002, 0x0001, 0x0009, 0x000C,
        0x0008, 0x001A, 0x0005, 0x0002, 0x0004, 0x000D, 0x0008, 0x0008,
        0x000F, 0x0002, 0x000A, 0x000E, 0x0001, 0x0010, 0x0007, 0x0001,
        0x000C, 0x0007, 0x0008, 0x0022, 0x0008, 0x0008, 0x0015, 0x000A,
        0x0001, 0x0027, 0x007E, 0x0002, 0x0007, 0x0002, 0x0008, 0x000F,
        0x0003, 0x0008, 0x000A, 0x000A, 0x0001, 0x0022, 0x000B, 0x0002,
        0x0012, 0x0008, 0x0002, 0x0019, 0x0009, 0x0008, 0x000E, 0x0006,
        0x0008, 0x0000, 0x0005, 0x0001, 0x000A, 0x0008, 0x0008, 0x001B,
        0x0007, 0x0008, 0x000D, 0x0006, 0x0008, 0x000D, 0x0004, 0x0008,
        0x0017, 0x000C, 0x0008, 0x0022, 0x000E, 0x0002, 0x0012, 0x0034,
        0x0001, 0x0026, 0x0077, 0x0000, 0x0000, 0x0000, 0x0000, 0x0000
    };
    int n94 = 0;
    int handle = 0;
    int aaa1, bbb1 = 0;

    while (n94 < 123LL)
    {
        handle = opcode[(unsigned __int16)n94];
        aaa1 = opcode[n94 + 1];
        bbb1 = opcode[n94 + 2];
        n94 += 3;
        if (handle >= 1)
        {
            switch (handle)
            {
            case 1:
                printf("add   [%d]+=%d\n", aaa1, bbb1);
                break;
            case 2:
                printf("sub   [%d]-=%d\n", aaa1, bbb1);
                break;
            case 3:
                printf("mul   [%d]*=%d\n", aaa1, bbb1);
                break;
            case 4:
                printf("div   [%d]/=%d\n", aaa1, bbb1);
                break;
            case 5:
                printf("getdiv  [%d]%=%d\n", aaa1, bbb1);
                break;
            case 6:
                printf("and  [%d]&=%d\n", aaa1, bbb1);
                break;
            case 7:
                printf("or  [%d]|=%d\n", aaa1, bbb1);
                break;
            case 8:
                printf("xor  [%d]^=%d\n", aaa1, bbb1);
                break;
            }
        }
    }
    unsigned char what[40] = {
    0x4A, 0xAB, 0x9B, 0x1B, 0x61, 0xB1, 0xF3, 0x32, 0xD1, 0x8B, 0x73, 0xEB, 0xE9, 0x73, 0x6B, 0x22,
    0x81, 0x83, 0x23, 0x31, 0xCB, 0x1B, 0x22, 0xFB, 0x25, 0xC2, 0x81, 0x81, 0x73, 0x22, 0xFA, 0x03,
    0x9C, 0x4B, 0x5B, 0x49, 0x97, 0x87, 0xDB, 0x51
    };
    decrypt_func(what, 40);
    what[38] -= 119;
    what[18] += 52;
    what[34] ^= 14;
    what[23] ^= 12;
    what[13] ^= 4;
    what[13] ^= 6;
    what[27] ^= 7;
    what[10] -= 8;
    what[0] ^= 5;
    what[14] ^= 6;
    what[25] += 9;
    what[18] += 8;
    what[34] -= 11;
    what[10] ^= 10;
    what[15] ^= 3;
    what[7] += 2;
    what[39] -= 126;
    what[21] ^= 10;
    what[34] ^= 8;
    what[12] -= 7;
    what[16] -= 7;
    what[10] += 14;
    what[8] ^= 15;
    what[4] += 13;
    what[26] ^= 5;
    what[9] -= 12;
    what[32] -= 2;
    what[37] -= 2;
    what[12] += 10;
    what[3] -= 12;
    what[4] ^= 8;
    what[26] += 4;
    what[25] += 3;
    what[27] += 14;
    what[1] ^= 5;
    what[6] ^= 5;
    what[27] -= 6;
    what[14] += 9;
    what[35] -= 12;
    what[26] -= 85;
    what[2] += 12;

    // 打印结果
    printf("Decrypted flag:\n");
    for (int i = 0; i < 40; i++) {
        printf("%c", what[i]);
    }
    printf("\n");

    return 0;
}
```

比赛中真应该做的，艹

## CrackMe （看wp）

### 1. 多线程和异步效果

**多线程** 指的是在同一个程序中同时执行多个线程，每个线程可以独立完成自己的任务。使用多线程可以提高程序的响应性和利用多核 CPU 的能力，从而达到更高的效率。

**异步效果** 是指程序中的某些操作不会阻塞主线程，而是放到另一个线程中执行，主线程可以继续执行其他任务。这样做可以避免某个耗时操作导致整个程序卡顿，提升整体性能。

### 2. CONDITION_VARIABLE 条件变量

在多线程编程中，当多个线程需要等待某个条件满足时，使用**条件变量（CONDITION_VARIABLE）**非常常见。它的作用包括：

- **线程阻塞**：当一个线程等待某个事件或条件发生时，调用条件变量的等待函数（例如 `wait`），使线程进入阻塞状态。
- **线程通知**：一旦某个线程改变了状态或有新的数据到达，调用条件变量的通知函数（例如 `notify_one` 或 `notify_all`），唤醒等待的线程。
- **同步数据访问**：结合互斥锁（mutex）使用，确保在检查和修改共享数据时的原子性，从而避免竞争条件。

这样就实现了线程间“同步等待”的效果：消费者线程可以等待直到有数据到来，生产者线程在准备好数据后通知消费者线程继续执行。

### 3. 消息分发机制和 std::queue 消息队列

**消息分发机制** 是一种设计模式，用于在不同线程之间传递消息或任务。它通常包含以下两个角色：

- **生产者（Producer）**：生成任务或者消息，并将这些任务放入消息队列中。
- **消费者（Consumer）**：从消息队列中获取任务或消息，进行处理。

使用 C++ 标准库中的 `std::queue` 实现消息队列可以非常直观地存储和管理这些消息。队列具有 FIFO（先进先出）的特性，即先到达的消息先被处理。

---

### 4. 生产者-消费者模型

生产者-消费者模型就是在上述消息分发机制上形成的一种协作模式，其中：

- **生产者线程**：负责生成数据或任务，向消息队列中加入新的项。可能有多个生产者并行生成数据。
- **消费者线程**：负责从消息队列中取出数据或任务并处理。可能存在多个消费者同时工作。

这种模型通过解耦生产与消费，使它们可以并行运行，并且使用条件变量来协调数据的产生与消费。当队列为空时，消费者线程可以阻塞等待；当有新数据加入时，生产者线程会通知消费者线程继续执行。

例如：

- 一个网络服务器，生产者线程负责接收客户端请求，将请求消息加入队列；
- 消费者线程负责从队列中取出请求并进行处理，从而实现异步的高效网络服务。

### API调⽤混淆

相信⼤家可以注意到，所有的API调⽤都没有任何直接引⽤。 这⾥我是⽤的C++的⼀个好玩的关键字 constexpr 来完成的，把对于调⽤函数的名字进⾏哈希。 解析则通过

1. ⼿动指定调⽤的dll
2. 解析导出表
3. 导出函数名字哈希计算匹配
4. 检测函数头是否被断点或者hook
5. 转发参数，调⽤函数 相信⼤家在逆向来看更直观，因为函数我给他内联了。 然后后⾯调⽤什么的⽤的则是模板来实现。 调⽤起来也是⾮常的⽅便。 举个例⼦，⽐如这⾥注册窗⼝class

源码：<https://github.com/moshuiD/EncryptIAT>

首先，整个程序出现大量以下内容的代码

```c
// The function seems has been flattened
__int64 __fastcall sub_7FF60ED00F10(
        int n305419897,
        int n1020895403,
        _QWORD *a3,
        unsigned int *p_n17,
        unsigned int *a5,
        unsigned int *a6)
{
  char *v6; // rdi
  __int64 i; // rcx
  char v9; // [rsp+20h] [rbp-1D8h] BYREF
  CHAR buf[264]; // [rsp+30h] [rbp-1C8h] BYREF
  HMODULE hLibModule; // [rsp+138h] [rbp-C0h]
  char *v12; // [rsp+140h] [rbp-B8h]
  __int64 v13; // [rsp+148h] [rbp-B0h]
  char *v14; // [rsp+158h] [rbp-A0h]
  HMODULE hLibModule_1; // [rsp+160h] [rbp-98h]
  HMODULE hLibModule_2; // [rsp+168h] [rbp-90h]
  char *v17; // [rsp+170h] [rbp-88h]
  _DWORD *v18; // [rsp+178h] [rbp-80h]
  char *v19; // [rsp+180h] [rbp-78h]
  char *v20; // [rsp+188h] [rbp-70h]
  char *v21; // [rsp+190h] [rbp-68h]
  unsigned int j; // [rsp+198h] [rbp-60h]
  char *v23; // [rsp+1A0h] [rbp-58h]
  int n1020895403_1; // [rsp+1A8h] [rbp-50h]
  unsigned __int64 k; // [rsp+1B0h] [rbp-48h]
  int n305419897_1; // [rsp+1B8h] [rbp-40h]
  char *v27; // [rsp+1C0h] [rbp-38h]
  unsigned __int64 k_1; // [rsp+1C8h] [rbp-30h]
  char *v29; // [rsp+1D0h] [rbp-28h]

  v6 = &v9;
  for ( i = 114LL; i; --i )
  {
    *(_DWORD *)v6 = -858993460;
    v6 += 4;
  }
  _CheckForDebuggerJustMyCode(&unk_7FF60ED0B1FA);
  memset(buf, 0, 0x100uLL);
  n305419897_1 = n305419897;
  if ( n305419897 == 305419896 )
  {
    strcpy(buf, "user32.dll");
  }
  else if ( n305419897_1 == 305419897 )
  {
    strcpy(buf, "ntdll.dll");
  }
  else if ( n305419897_1 == 305419898 )
  {
    qmemcpy(buf, "KernelBase.dll", 0xEuLL);
  }
  hLibModule = LoadLibraryA(buf);
  hLibModule_1 = hLibModule;
  hLibModule_2 = hLibModule;
  v17 = (char *)hLibModule + *((int *)hLibModule + 15);
  v18 = (_DWORD *)((char *)hLibModule + *((unsigned int *)v17 + 34));
  v19 = (char *)hLibModule + (unsigned int)v18[7];
  v20 = (char *)hLibModule + (unsigned int)v18[8];
  v21 = (char *)hLibModule + (unsigned int)v18[9];
  for ( j = 0; j < v18[6]; ++j )
  {
    v23 = (char *)hLibModule_1 + *(unsigned int *)&v20[4 * j];
    n1020895403_1 = -1;
    for ( k = 0LL; ; ++k )
    {
      v27 = v23;
      k_1 = -1LL;
      do
        ++k_1;
      while ( v27[k_1] );
      if ( k >= k_1 )
        break;
      n1020895403_1 += v23[k] + 32 * n1020895403_1;
    }
    if ( n1020895403_1 == n1020895403 )
    {
      v14 = (char *)hLibModule_1 + *(unsigned int *)&v19[4 * *(unsigned __int16 *)&v21[2 * j]];
      goto LABEL_22;
    }
  }
  v14 = 0LL;
LABEL_22:
  v12 = v14;
  if ( *v14 == 204 || *v12 == 233 )
    exit(-559038737);
  v29 = v12;
  v13 = ((__int64 (__fastcall *)(_QWORD, _QWORD, _QWORD, _QWORD))v12)(*a3, *p_n17, *a5, *a6);
  FreeLibrary(hLibModule);
  return v13;
}
```

这种其实就是在调用API，只不过没有显示调用，这个源码在上面的链接里面，我们在清楚这是一个调用API之后就可以继续分析

![](./images/13.webp)

首先，在TLS回调函数中看到了这个TLS调用了一个函数

![](./images/14.webp)

这里看着确实很懵，因为有个死循环，而且这个在经过不显示调用API之后变得很复杂

![](./images/15.webp)

我们点击这个函数，进去发现有一个switch case，分别点击里面的加密，可以判断出，这就是我们加密的判断函数了，至于什么时候被调用，为什么被调用，后面再说，然后，我是怎么定位到这个的，因为前面我试了一下不用反调试的插件，发现我输入后的确定框被ban了。之后我安装了插件，现在第一行下断点并开始调试，然后去开启这个插件，之后在TLS里面找到类似逻辑并且下断点，就可以定位到关键了

![](./images/16.webp)

这里的判断就是flag{这个五个字符

疑惑：

1.这个异步机制是什么，什么时候被调用

![](./images/17.webp)

我在tls的关键函数的地方下了断点，发现，程序运行到上图的函数处需要我们的输入，之后就进入了tls里面的函数的判断逻辑，由此可知，这个函数里面是主要是输入，加密逻辑在tls里面，并且这个函数肯定有启动线程的函数

![](./images/18.webp)

第二段flag在这里，需要爆破

```c
unsigned int box1[] = {
      0x00000000, 0xC0BA6CAC, 0x5A05DF1B, 0x9ABFB3B7, 0xB40BBE36, 0x74B1D29A,
      0xEE0E612D, 0x2EB40D81, 0xB3667A2F, 0x73DC1683, 0xE963A534, 0x29D9C998, 0x076DC419, 0xC7D7A8B5,
      0x5D681B02, 0x9DD277AE, 0xBDBDF21D, 0x7D079EB1, 0xE7B82D06, 0x270241AA, 0x09B64C2B, 0xC90C2087,
      0x53B39330, 0x9309FF9C, 0x0EDB8832, 0xCE61E49E, 0x54DE5729, 0x94643B85, 0xBAD03604, 0x7A6A5AA8,
      0xE0D5E91F, 0x206F85B3, 0xA00AE279, 0x60B08ED5, 0xFA0F3D62, 0x3AB551CE, 0x14015C4F, 0xD4BB30E3,
      0x4E048354, 0x8EBEEFF8, 0x136C9856, 0xD3D6F4FA, 0x4969474D, 0x89D32BE1, 0xA7672660, 0x67DD4ACC,
      0xFD62F97B, 0x3DD895D7, 0x1DB71064, 0xDD0D7CC8, 0x47B2CF7F, 0x8708A3D3, 0xA9BCAE52, 0x6906C2FE,
      0xF3B97149, 0x33031DE5, 0xAED16A4B, 0x6E6B06E7, 0xF4D4B550, 0x346ED9FC, 0x1ADAD47D, 0xDA60B8D1,
      0x40DF0B66, 0x806567CA, 0x9B64C2B1, 0x5BDEAE1D, 0xC1611DAA, 0x01DB7106, 0x2F6F7C87, 0xEFD5102B,
      0x756AA39C, 0xB5D0CF30, 0x2802B89E, 0xE8B8D432, 0x72076785, 0xB2BD0B29, 0x9C0906A8, 0x5CB36A04,
      0xC60CD9B3, 0x06B6B51F, 0x26D930AC, 0xE6635C00, 0x7CDCEFB7, 0xBC66831B, 0x92D28E9A, 0x5268E236,
      0xC8D75181, 0x086D3D2D, 0x95BF4A83, 0x5505262F, 0xCFBA9598, 0x0F00F934, 0x21B4F4B5, 0xE10E9819,
      0x7BB12BAE, 0xBB0B4702, 0x3B6E20C8, 0xFBD44C64, 0x616BFFD3, 0xA1D1937F, 0x8F659EFE, 0x4FDFF252,
      0xD56041E5, 0x15DA2D49, 0x88085AE7, 0x48B2364B, 0xD20D85FC, 0x12B7E950, 0x3C03E4D1, 0xFCB9887D,
      0x66063BCA, 0xA6BC5766, 0x86D3D2D5, 0x4669BE79, 0xDCD60DCE, 0x1C6C6162, 0x32D86CE3, 0xF262004F,
      0x68DDB3F8, 0xA867DF54, 0x35B5A8FA, 0xF50FC456, 0x6FB077E1, 0xAF0A1B4D, 0x81BE16CC, 0x41047A60,
      0xDBBBC9D7, 0x1B01A57B, 0xEDB88321, 0x2D02EF8D, 0xB7BD5C3A, 0x77073096, 0x59B33D17, 0x990951BB,
      0x03B6E20C, 0xC30C8EA0, 0x5EDEF90E, 0x9E6495A2, 0x04DB2615, 0xC4614AB9, 0xEAD54738, 0x2A6F2B94,
      0xB0D09823, 0x706AF48F, 0x5005713C, 0x90BF1D90, 0x0A00AE27, 0xCABAC28B, 0xE40ECF0A, 0x24B4A3A6,
      0xBE0B1011, 0x7EB17CBD, 0xE3630B13, 0x23D967BF, 0xB966D408, 0x79DCB8A4, 0x5768B525, 0x97D2D989,
      0x0D6D6A3E, 0xCDD70692, 0x4DB26158, 0x8D080DF4, 0x17B7BE43, 0xD70DD2EF, 0xF9B9DF6E, 0x3903B3C2,
      0xA3BC0075, 0x63066CD9, 0xFED41B77, 0x3E6E77DB, 0xA4D1C46C, 0x646BA8C0, 0x4ADFA541, 0x8A65C9ED,
      0x10DA7A5A, 0xD06016F6, 0xF00F9345, 0x30B5FFE9, 0xAA0A4C5E, 0x6AB020F2, 0x44042D73, 0x84BE41DF,
      0x1E01F268, 0xDEBB9EC4, 0x4369E96A, 0x83D385C6, 0x196C3671, 0xD9D65ADD, 0xF762575C, 0x37D83BF0,
      0xAD678847, 0x6DDDE4EB, 0x76DC4190, 0xB6662D3C, 0x2CD99E8B, 0xEC63F227, 0xC2D7FFA6, 0x026D930A,
      0x98D220BD, 0x58684C11, 0xC5BA3BBF, 0x05005713, 0x9FBFE4A4, 0x5F058808, 0x71B18589, 0xB10BE925,
      0x2BB45A92, 0xEB0E363E, 0xCB61B38D, 0x0BDBDF21, 0x91646C96, 0x51DE003A, 0x7F6A0DBB, 0xBFD06117,
      0x256FD2A0, 0xE5D5BE0C, 0x7807C9A2, 0xB8BDA50E, 0x220216B9, 0xE2B87A15, 0xCC0C7794, 0x0CB61B38,
      0x9609A88F, 0x56B3C423, 0xD6D6A3E9, 0x166CCF45, 0x8CD37CF2, 0x4C69105E, 0x62DD1DDF, 0xA2677173,
      0x38D8C2C4, 0xF862AE68, 0x65B0D9C6, 0xA50AB56A, 0x3FB506DD, 0xFF0F6A71, 0xD1BB67F0, 0x11010B5C,
      0x8BBEB8EB, 0x4B04D447, 0x6B6B51F4, 0xABD13D58, 0x316E8EEF, 0xF1D4E243, 0xDF60EFC2, 0x1FDA836E,
      0x856530D9, 0x45DF5C75, 0xD80D2BDB, 0x18B74777, 0x8208F4C0, 0x42B2986C, 0x6C0695ED, 0xACBCF941,
      0x36034AF6, 0xF6B9265A, 0xCCCCCCCC, 0xCCCCCC00, 0x00000100, 0x00000000, 0xF6B9265A, 0xCCCCCCCC,
      0x00000008, 0x00000000};

  uint32_t enc1[]{
      0x46A95BAD,
      0x1CAC84B6,
      0xA67CB2B2,
      0x32188937,
      0x4872D39F,
      0xF2A2E59B,
      0x011B94D2,
  };

  // 爆破前7字节
  for (int i = 0; i < 7; i++)
  {
      for (int c = 28; c < 132; c++)
      {
          if ((~box1[(uint8_t)c ^ 0x79] ^ 0xB0E0E879) == enc1[i])
          {
              printf("%c", c);
              break;
          }
      }
  }
```

![](./images/19.webp)

![](./images/20.webp)

第三段判断

开始的时候利用前五个字节以及括号内前七个字节生成了两个四字节密钥，然后又赋值了另外两个固定的密钥值。

由于前五字节和括号内前七个字节是已知固定的，所以生成的密钥也是固定，可以直接提取计算完的密钥。

密钥：**0x42B2986C, 0x12345678, 0x0D6D6A3E, 0x89ABCDEF**

**直接给脚本**

---

```cpp
#include <iostream>
#include <bitset>
#include <cmath>
#include <windows.h>
#include <algorithm>
using namespace std;

typedef bitset<16> code;
typedef bitset<128> key;

bitset<16> sub_key[52];
bitset<16> inv_sub_key[52];

code XOR(code code_1, code code_2)
{
    return code_1 ^ code_2;
}

code Plus(code code_1, code code_2)
{
    int tmp = 0;
    for (int i = 0; i < 16; i++)
    {
        tmp += code_1[i] * pow(2, i) + code_2[i] * pow(2, i);
    }
    tmp %= 65536;
    return bitset<16>(tmp);
}

code invPlus(code code_in)
{
    int tmp = 0;
    for (int i = 0; i < 16; i++)
        tmp += code_in[i] * pow(2, i);
    tmp = 65536 - tmp;
    return bitset<16>(tmp);
}

code Times(code code_1, code code_2)
{
    long long tmp_1 = 0, tmp_2 = 0;
    for (int i = 0; i < 16; i++)
    {
        tmp_1 += code_1[i] * pow(2, i);
        tmp_2 += code_2[i] * pow(2, i);
    }
    if (tmp_1 == 0)
        tmp_1 = 65536;
    if (tmp_2 == 0)
        tmp_2 = 65536;
    long long tmp = (tmp_1 * tmp_2) % 65537;
    return bitset<16>(tmp == 65536 ? 0 : tmp);
}

void Exgcd(int a, int b, int &x, int &y)
{
    if (!b)
        x = 1, y = 0;
    else
        Exgcd(b, a % b, y, x), y -= a / b * x;
}

code invTimes(code code_in)
{
    int tmp = 0;
    for (int i = 0; i < 16; i++)
        tmp += code_in[i] * pow(2, i);
    int x, y;
    int p = 65537;
    Exgcd(tmp, p, x, y);
    x = (x % p + p) % p;
    return bitset<16>(x);
}

void subkeys_get(code keys_input[8])
{
    key keys;
    for (int i = 0; i < 8; i++)
        for (int j = 0; j < 16; j++)
            keys[j + 16 * i] = keys_input[7 - i][j];

    for (int i = 0; i < 8; i++)
        for (int j = 0; j < 16; j++)
            sub_key[i][15 - j] = keys[127 - (j + 16 * i)];

    for (int i = 0; i < 5; i++)
    {
        key tmp_keys = keys >> 103;
        keys = (keys << 25) | tmp_keys;
        for (int j = (8 + 8 * i); j < (8 * (i + 2)); j++)
            for (int k = 0; k < 16; k++)
                sub_key[j][15 - k] = keys[127 - (k + 16 * (j - 8 - 8 * i))];
    }

    key tmp_keys = keys >> 103;
    keys = (keys << 25) | tmp_keys;
    for (int i = 48; i < 52; i++)
        for (int j = 0; j < 16; j++)
            sub_key[i][15 - j] = keys[127 - (j + 16 * (i - 48))];
}

void inv_subkeys_get(code sub_key[52])
{
    for (int i = 6; i < 48; i += 6)
    {
        inv_sub_key[i] = invTimes(sub_key[48 - i]);
        inv_sub_key[i + 1] = invPlus(sub_key[50 - i]);
        inv_sub_key[i + 2] = invPlus(sub_key[49 - i]);
        inv_sub_key[i + 3] = invTimes(sub_key[51 - i]);
    }

    for (int i = 0; i < 48; i += 6)
    {
        inv_sub_key[i + 4] = sub_key[46 - i];
        inv_sub_key[i + 5] = sub_key[47 - i];
    }

    inv_sub_key[0] = invTimes(sub_key[48]);
    inv_sub_key[1] = invPlus(sub_key[49]);
    inv_sub_key[2] = invPlus(sub_key[50]);
    inv_sub_key[3] = invTimes(sub_key[51]);

    inv_sub_key[48] = invTimes(sub_key[0]);
    inv_sub_key[49] = invPlus(sub_key[1]);
    inv_sub_key[50] = invPlus(sub_key[2]);
    inv_sub_key[51] = invTimes(sub_key[3]);
}

bitset<64> dencrypt(bitset<64> cipher)
{
    bitset<16> I_1, I_2, I_3, I_4;
    for (int i = 0; i < 16; i++)
    {
        I_1[15 - i] = cipher[63 - i];
        I_2[15 - i] = cipher[47 - i];
        I_3[15 - i] = cipher[31 - i];
        I_4[i] = cipher[i];
    }
    for (int i = 0; i < 48; i += 6)
    {
        bitset<16> tmp_1 = Times(inv_sub_key[i], I_1);
        bitset<16> tmp_2 = Plus(inv_sub_key[i + 1], I_2);
        bitset<16> tmp_3 = Plus(inv_sub_key[i + 2], I_3);
        bitset<16> tmp_4 = Times(inv_sub_key[i + 3], I_4);
        bitset<16> tmp_5 = XOR(tmp_1, tmp_3);
        bitset<16> tmp_6 = XOR(tmp_2, tmp_4);
        bitset<16> tmp_7 = Times(inv_sub_key[i + 4], tmp_5);
        bitset<16> tmp_8 = Plus(tmp_6, tmp_7);
        bitset<16> tmp_9 = Times(tmp_8, inv_sub_key[i + 5]);
        bitset<16> tmp_10 = Plus(tmp_7, tmp_9);
        I_1 = XOR(tmp_1, tmp_9);
        I_2 = XOR(tmp_3, tmp_9);
        I_3 = XOR(tmp_2, tmp_10);
        I_4 = XOR(tmp_4, tmp_10);
    }
    bitset<16> Y_1 = Times(I_1, inv_sub_key[48]);
    bitset<16> Y_2 = Plus(I_3, inv_sub_key[49]);
    bitset<16> Y_3 = Plus(I_2, inv_sub_key[50]);
    bitset<16> Y_4 = Times(I_4, inv_sub_key[51]);

    bitset<64> plaint;
    for (int i = 0; i < 16; i++)
    {
        plaint[i] = Y_4[i];
        plaint[i + 16] = Y_3[i];
        plaint[i + 32] = Y_2[i];
        plaint[i + 48] = Y_1[i];
    }
    return plaint;
}

int main()
{
    unsigned int box1[] = {
        0x00000000, 0xC0BA6CAC, 0x5A05DF1B, 0x9ABFB3B7, 0xB40BBE36, 0x74B1D29A,
        0xEE0E612D, 0x2EB40D81, 0xB3667A2F, 0x73DC1683, 0xE963A534, 0x29D9C998, 0x076DC419, 0xC7D7A8B5,
        0x5D681B02, 0x9DD277AE, 0xBDBDF21D, 0x7D079EB1, 0xE7B82D06, 0x270241AA, 0x09B64C2B, 0xC90C2087,
        0x53B39330, 0x9309FF9C, 0x0EDB8832, 0xCE61E49E, 0x54DE5729, 0x94643B85, 0xBAD03604, 0x7A6A5AA8,
        0xE0D5E91F, 0x206F85B3, 0xA00AE279, 0x60B08ED5, 0xFA0F3D62, 0x3AB551CE, 0x14015C4F, 0xD4BB30E3,
        0x4E048354, 0x8EBEEFF8, 0x136C9856, 0xD3D6F4FA, 0x4969474D, 0x89D32BE1, 0xA7672660, 0x67DD4ACC,
        0xFD62F97B, 0x3DD895D7, 0x1DB71064, 0xDD0D7CC8, 0x47B2CF7F, 0x8708A3D3, 0xA9BCAE52, 0x6906C2FE,
        0xF3B97149, 0x33031DE5, 0xAED16A4B, 0x6E6B06E7, 0xF4D4B550, 0x346ED9FC, 0x1ADAD47D, 0xDA60B8D1,
        0x40DF0B66, 0x806567CA, 0x9B64C2B1, 0x5BDEAE1D, 0xC1611DAA, 0x01DB7106, 0x2F6F7C87, 0xEFD5102B,
        0x756AA39C, 0xB5D0CF30, 0x2802B89E, 0xE8B8D432, 0x72076785, 0xB2BD0B29, 0x9C0906A8, 0x5CB36A04,
        0xC60CD9B3, 0x06B6B51F, 0x26D930AC, 0xE6635C00, 0x7CDCEFB7, 0xBC66831B, 0x92D28E9A, 0x5268E236,
        0xC8D75181, 0x086D3D2D, 0x95BF4A83, 0x5505262F, 0xCFBA9598, 0x0F00F934, 0x21B4F4B5, 0xE10E9819,
        0x7BB12BAE, 0xBB0B4702, 0x3B6E20C8, 0xFBD44C64, 0x616BFFD3, 0xA1D1937F, 0x8F659EFE, 0x4FDFF252,
        0xD56041E5, 0x15DA2D49, 0x88085AE7, 0x48B2364B, 0xD20D85FC, 0x12B7E950, 0x3C03E4D1, 0xFCB9887D,
        0x66063BCA, 0xA6BC5766, 0x86D3D2D5, 0x4669BE79, 0xDCD60DCE, 0x1C6C6162, 0x32D86CE3, 0xF262004F,
        0x68DDB3F8, 0xA867DF54, 0x35B5A8FA, 0xF50FC456, 0x6FB077E1, 0xAF0A1B4D, 0x81BE16CC, 0x41047A60,
        0xDBBBC9D7, 0x1B01A57B, 0xEDB88321, 0x2D02EF8D, 0xB7BD5C3A, 0x77073096, 0x59B33D17, 0x990951BB,
        0x03B6E20C, 0xC30C8EA0, 0x5EDEF90E, 0x9E6495A2, 0x04DB2615, 0xC4614AB9, 0xEAD54738, 0x2A6F2B94,
        0xB0D09823, 0x706AF48F, 0x5005713C, 0x90BF1D90, 0x0A00AE27, 0xCABAC28B, 0xE40ECF0A, 0x24B4A3A6,
        0xBE0B1011, 0x7EB17CBD, 0xE3630B13, 0x23D967BF, 0xB966D408, 0x79DCB8A4, 0x5768B525, 0x97D2D989,
        0x0D6D6A3E, 0xCDD70692, 0x4DB26158, 0x8D080DF4, 0x17B7BE43, 0xD70DD2EF, 0xF9B9DF6E, 0x3903B3C2,
        0xA3BC0075, 0x63066CD9, 0xFED41B77, 0x3E6E77DB, 0xA4D1C46C, 0x646BA8C0, 0x4ADFA541, 0x8A65C9ED,
        0x10DA7A5A, 0xD06016F6, 0xF00F9345, 0x30B5FFE9, 0xAA0A4C5E, 0x6AB020F2, 0x44042D73, 0x84BE41DF,
        0x1E01F268, 0xDEBB9EC4, 0x4369E96A, 0x83D385C6, 0x196C3671, 0xD9D65ADD, 0xF762575C, 0x37D83BF0,
        0xAD678847, 0x6DDDE4EB, 0x76DC4190, 0xB6662D3C, 0x2CD99E8B, 0xEC63F227, 0xC2D7FFA6, 0x026D930A,
        0x98D220BD, 0x58684C11, 0xC5BA3BBF, 0x05005713, 0x9FBFE4A4, 0x5F058808, 0x71B18589, 0xB10BE925,
        0x2BB45A92, 0xEB0E363E, 0xCB61B38D, 0x0BDBDF21, 0x91646C96, 0x51DE003A, 0x7F6A0DBB, 0xBFD06117,
        0x256FD2A0, 0xE5D5BE0C, 0x7807C9A2, 0xB8BDA50E, 0x220216B9, 0xE2B87A15, 0xCC0C7794, 0x0CB61B38,
        0x9609A88F, 0x56B3C423, 0xD6D6A3E9, 0x166CCF45, 0x8CD37CF2, 0x4C69105E, 0x62DD1DDF, 0xA2677173,
        0x38D8C2C4, 0xF862AE68, 0x65B0D9C6, 0xA50AB56A, 0x3FB506DD, 0xFF0F6A71, 0xD1BB67F0, 0x11010B5C,
        0x8BBEB8EB, 0x4B04D447, 0x6B6B51F4, 0xABD13D58, 0x316E8EEF, 0xF1D4E243, 0xDF60EFC2, 0x1FDA836E,
        0x856530D9, 0x45DF5C75, 0xD80D2BDB, 0x18B74777, 0x8208F4C0, 0x42B2986C, 0x6C0695ED, 0xACBCF941,
        0x36034AF6, 0xF6B9265A, 0xCCCCCCCC, 0xCCCCCC00, 0x00000100, 0x00000000, 0xF6B9265A, 0xCCCCCCCC,
        0x00000008, 0x00000000};

    uint32_t enc1[]{
        0x46A95BAD,
        0x1CAC84B6,
        0xA67CB2B2,
        0x32188937,
        0x4872D39F,
        0xF2A2E59B,
        0x011B94D2,
    };

    // 爆破前7字节
    for (int i = 0; i < 7; i++)
    {
        for (int c = 28; c < 132; c++)
        {
            if ((~box1[(uint8_t)c ^ 0x79] ^ 0xB0E0E879) == enc1[i])
            {
                printf("%c", c);
                break;
            }
        }
    }

    // 后16字节进行IDEA解密
    unsigned char enc2[16] = {
        0x5C, 0x2F, 0xD0, 0xEC, 0x82, 0x0E, 0x67, 0x57,
        0x6A, 0x9F, 0x91, 0xF6, 0x95, 0xA4, 0xAC, 0x90};
    // unsigned int key[4] = {
    //     0x42B2986C, 0x12345678, 0x0D6D6A3E, 0x89ABCDEF};
    unsigned int key[4] = {
        0x6C98B242, 0x78563412, 0x3E6A6D0D, 0xEFCDAB89};

    code keys_input[8];
    for (int i = 0; i < 4; i++)
    {
        keys_input[2 * i + 1] = key[i] & 0xFFFF;
        keys_input[2 * i] = (key[i] >> 16) & 0xFFFF;
    }

    unsigned char result[16];
    bitset<64> cipher1, cipher2;
    for (int i = 0; i < 8; i++)
    {
        for (int j = 0; j < 8; j++)
        {
            cipher1[63 - (i * 8 + j)] = (enc2[i] >> (7 - j)) & 1;
            cipher2[63 - (i * 8 + j)] = (enc2[i + 8] >> (7 - j)) & 1;
        }
    }
    subkeys_get(keys_input);
    inv_subkeys_get(sub_key);

    bitset<64> plain1 = dencrypt(cipher1);
    bitset<64> plain2 = dencrypt(cipher2);

    uint64_t plain1_val = plain1.to_ullong();
    uint64_t plain2_val = plain2.to_ullong();

    uint8_t dec2[16]{};
    memcpy(dec2, &plain2_val, 8);
    memcpy(dec2 + 8, &plain1_val, 8);
    reverse(dec2, dec2 + 16);

    printf("%.16s\n", dec2);
    return 0;
}
```
