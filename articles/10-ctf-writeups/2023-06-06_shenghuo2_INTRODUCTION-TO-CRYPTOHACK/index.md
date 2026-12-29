---
title: INTRODUCTION TO CRYPTOHACK
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/introduction-to-cryptohack
published_at: '2023-06-06'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- wp
- Crypto
summary: https://cryptohack.org/ A fun, free platform for learning modern cryptography
license: 版权归原作者所有
content_hash: sha256:c26d111a170a8b22a6fc5e1ffb3bf3f5e8c25cb753a0c7e2416fc8cb6c06a835
---

> **原文标题**：INTRODUCTION TO CRYPTOHACK
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/introduction-to-cryptohack>
> **发布日期**：2023-06-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-06-12，文中内容可能已过时。

> <https://cryptohack.org/>
>
> A fun, free platform for learning modern cryptography

### register

KGYZ BGXOUAY SGYY SGSSGR

![image-20230606204344582](./images/01.webp)

ceaser crypto

EAST VARIOUS MASS MAMMAL

## INTRODUCTION TO CRYPTOHACK

> This starter course gets you up and running with CryptoHack. You’ll learn to encode and decode data types that are commonly used in cryptography. Then you’ll get comfortable with the XOR operation which is at the centre of symmetric cryptography. Finally, the course ends with some fun XOR puzzles to test what you’ve learned.
>
> CryptoHack is free to play and browse. If you need help or want to find out more details about the site, please first read the FAQ. If you want to interact with the community, check out the Discord chat linked on the sidebar.

### Finding Flags

> Each challenge is designed to help introduce you to a new piece of cryptography. Solving a challenge will require you to find a “flag”.
>
> These flags will usually be in the format crypto{y0ur_f1rst_fl4g}. The flag format helps you verify that you found the correct solution.
>
> Try submitting this flag into the form below to solve your first challenge.

```
crypto{y0ur_f1rst_fl4g}
```

### Great Snakes

> Modern cryptography involves code, and code involves coding. CryptoHack provides a good opportunity to sharpen your skills.
>
> Of all modern programming languages, Python 3 stands out as ideal for quickly writing cryptographic scripts and attacks. For more information about why we think Python is so great for this, please see the FAQ.
>
> Run the attached Python script and it will output your flag.

```
#!/usr/bin/env python3

import sys
# import this

if sys.version_info.major == 2:
    print("You are running Python 2, which is no longer supported. Please update to Python 3.")

ords = [81, 64, 75, 66, 70, 93, 73, 72, 1, 92, 109, 2, 84, 109, 66, 75, 70, 90, 2, 92, 79]

print("Here is your flag:")
print("".join(chr(o ^ 0x32) for o in ords))
```

```
crypto{z3n_0f_pyth0n}
```

### ASCII

> ASCII is a 7-bit encoding standard which allows the representation of text using the integers 0-127.
>
> Using the below integer array, convert the numbers to their corresponding ASCII characters to obtain a flag.
>
> ```
> [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125]
> ```
>
> In Python, the `chr()` function can be used to convert an ASCII ordinal number to a character (the `ord()` function does the opposite).

```python
secret = [99, 114, 121, 112, 116, 111, 123, 65, 83, 67, 73, 73, 95, 112, 114, 49, 110, 116, 52, 98, 108, 51, 125]
print("".join(chr(i) for i in secret))
```

```
crypto{ASCII_pr1nt4bl3}
```

### Hex

> When we encrypt something the resulting ciphertext commonly has bytes which are not printable ASCII characters. If we want to share our encrypted data, it’s common to encode it into something more user-friendly and portable across different systems.
>
> Hexadecimal can be used in such a way to represent ASCII strings. First each letter is converted to an ordinal number according to the ASCII table (as in the previous challenge). Then the decimal numbers are converted to base-16 numbers, otherwise known as hexadecimal. The numbers can be combined together, into one long hex string.
>
> Included below is a flag encoded as a hex string. Decode this back into bytes to get the flag.
>
> ```
> 63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d
> ```

```python
secret = '63727970746f7b596f755f77696c6c5f62655f776f726b696e675f776974685f6865785f737472696e67735f615f6c6f747d'
import binascii
print(binascii.unhexlify(secret))
```

```
b'crypto{You_will_be_working_with_hex_strings_a_lot}'
```

### Base64

> Another common encoding scheme is Base64, which allows us to represent binary data as an ASCII string using an alphabet of 64 characters. One character of a Base64 string encodes 6 binary digits (bits), and so 4 characters of Base64 encode three 8-bit bytes.
>
> Base64 is most commonly used online, so binary data such as images can be easily included into HTML or CSS files.
>
> Take the below hex string, *decode* it into bytes and then *encode* it into Base64.
>
> ```
> 72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf
> ```

```
secret = '72bca9b68fc16ac7beeb8f849dca1d8a783e8acf9679bf9269f7bf'
import base64
import binascii
print(base64.b64encode(binascii.unhexlify(secret)))
```

```
b'crypto/Base+64+Encoding+is+Web+Safe/'
```

### Bytes and Big Integers

> Cryptosystems like RSA works on numbers, but messages are made up of characters. How should we convert our messages into numbers so that mathematical operations can be applied?
>
> The most common way is to take the ordinal bytes of the message, convert them into hexadecimal, and concatenate. This can be interpreted as a base-16/hexadecimal number, and also represented in base-10/decimal.
>
> To illustrate:
>
> message: HELLO
> ascii bytes: [72, 69, 76, 76, 79]
> hex bytes: [0x48, 0x45, 0x4c, 0x4c, 0x4f]
> base-16: 0x48454c4c4f
> base-10: 310400273487
>
> Python’s PyCryptodome library implements this with the methods `bytes_to_long()` and `long_to_bytes()`. You will first have to install PyCryptodome and import it with `from Crypto.Util.number import *`. For more details check the [FAQ](https://cryptohack.org/faq/#install).
>
> Convert the following integer back into a message:
>
> ```
> 11515195063862318899931685488813747395775516287289682636499965282714637259206269
> ```

```python
secret = 11515195063862318899931685488813747395775516287289682636499965282714637259206269
from Crypto.Util.number import long_to_bytes
print(long_to_bytes(secret))
```

```
b'crypto{3nc0d1n6_4ll_7h3_w4y_d0wn}'
```

### XOR Starter

> XOR is a bitwise operator which returns 0 if the bits are the same, and 1 otherwise. In textbooks the XOR operator is denoted by ⊕, but in most challenges and programming languages you will see the caret `^` used instead.
>
> | A | B | Output |
> | --- | --- | --- |
> | 0 | 0 | 0 |
> | 0 | 1 | 1 |
> | 1 | 0 | 1 |
> | 1 | 1 | 0 |
>
> For longer binary numbers we XOR bit by bit: `0110 ^ 1010 = 1100`. We can XOR integers by first converting the integer from decimal to binary. We can XOR strings by first converting each character to the integer representing the Unicode character.
>
> Given the string `label`, XOR each character with the integer `13`. Convert these integers back to a string and submit the flag as `crypto{new_string}`.
>
> The Python `pwntools` library has a convenient `xor()` function that can XOR together data of different types and lengths. But first, you may want to implement your own function to solve this.

```python
from pwn import xor

print(xor('label',13))
```

```
crypto{aloha}
```

### XOR Properties

> In the last challenge, you saw how XOR worked at the level of bits. In this one, we’re going to cover the properties of the XOR operation and then use them to undo a chain of operations that have encrypted a flag. Gaining an intuition for how this works will help greatly when you come to attacking real cryptosystems later, especially in the block ciphers category.
>
> There are four main properties we should consider when we solve challenges using the XOR operator
>
> Commutative: A ⊕ B = B ⊕ A
> Associative: A ⊕ (B ⊕ C) = (A ⊕ B) ⊕ C
> Identity: A ⊕ 0 = A
> Self-Inverse: A ⊕ A = 0
>
> Let’s break this down. Commutative means that the order of the XOR operations is not important. Associative means that a chain of operations can be carried out without order (we do not need to worry about brackets). The identity is 0, so XOR with 0 “does nothing”, and lastly something XOR’d with itself returns zero.
>
> Let’s put this into practice! Below is a series of outputs where three random keys have been XOR’d together and with the flag. Use the above properties to undo the encryption in the final line to obtain the flag.
>
> KEY1 = a6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313
> KEY2 ^ KEY1 = 37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e
> KEY2 ^ KEY3 = c1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1
> FLAG ^ KEY1 ^ KEY3 ^ KEY2 = 04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf
>
> Before you XOR these objects, be sure to decode from hex to bytes.

```
KEY1 = 0xa6c8b6733c9b22de7bc0253266a3867df55acde8635e19c73313
KEY2 = 0x37dcb292030faa90d07eec17e3b1c6d8daf94c35d4c9191a5e1e ^ KEY1
KEY3 = 0xc1545756687e7573db23aa1c3452a098b71a7fbf0fddddde5fc1 ^ KEY2

FLAG = 0x04ee9855208a2cd59091d04767ae47963170d1660df7f56f5faf ^ KEY1 ^ KEY3 ^ KEY2

print(bytes.fromhex(hex(FLAG)[2:]))
```

```
b'crypto{x0r_i5_ass0c1at1v3}'
```

### Favourite byte

> For the next few challenges, you’ll use what you’ve just learned to solve some more XOR puzzles.
>
> I’ve hidden some data using XOR with a single byte, but that byte is a secret. Don’t forget to decode from hex first.
>
> ```
> 73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d
> ```

```
secret = '73626960647f6b206821204f21254f7d694f7624662065622127234f726927756d'
from pwn import xor
for i in range(256):
    flag = xor(bytes.fromhex(secret),i)
    if b'crypto{' in flag:
        print(flag)
```

```
b'crypto{0x10_15_my_f4v0ur173_by7e}'
```

You either know, XOR you don’t

> I’ve encrypted the flag with my secret key, you’ll never be able to guess it.
>
> Remember the flag format and how it might help you in this challenge!
>
> ```
> 0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104
> ```

```
secret = '0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104'
tmp = bytes.fromhex(secret)
for i,v in enumerate('crypto{'):
    print(chr(tmp[i]^ord(v)),end='')
# myXORke
```

guess key is `myXORkey`

```
secret = '0e0b213f26041e480b26217f27342e175d0e070a3c5b103e2526217f27342e175d0e077e263451150104'
tmp = bytes.fromhex(secret)
key = b'myXORkey'
[print(chr(key[i%len(key)]^v),end='') for i,v in enumerate(tmp)]
```

```
crypto{1f_y0u_Kn0w_En0uGH_y0u_Kn0w_1t_4ll}
```
