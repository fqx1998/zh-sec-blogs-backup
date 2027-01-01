---
title: 国城杯2024 Writeup
author: St4rr
blog_name: St4rr's Blog
blog_url: https://www.blog.st4rr.top/
source_url: https://www.blog.st4rr.top/posts/e40160ef
published_at: '2024-12-06'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- Writeup
- CTF
- 国城杯
summary: 这次跟校队的几位同届的大师傅一起打的，师傅们都很强，又是被师傅们带着冲的一集。可惜我们缺个pwn手，这次的pwn从解题人数来看应该不难，但是我们一题都没做。。。 Writeup部分Writeup点我复现部分 不懂的还是太多了，好好复现一下吧。
  MiscJust_F0r3n51Cs 这题当时是找到了第三第四个flag，第...
license: 版权归原作者所有
content_hash: sha256:77b0bb9a3aed71c5187fe50a6401790e2f3173183ced9a54cc5fb198d4dc3c4a
---

> **原文标题**：国城杯2024 Writeup
> **作者 / 博客**：St4rr（[St4rr's Blog](https://www.blog.st4rr.top/)）
> **原文链接**：<https://www.blog.st4rr.top/posts/e40160ef>
> **发布日期**：2024-12-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 这次跟校队的几位同届的大师傅一起打的，师傅们都很强，又是被师傅们带着冲的一集。可惜我们缺个pwn手，这次的pwn从解题人数来看应该不难，但是我们一题都没做。。。

## Writeup部分

#### [Writeup点我](https://123starr.github.io/writeups/%E5%9B%BD%E5%9F%8E%E6%9D%AF2024Writeup.pdf)

## 复现部分

> 不懂的还是太多了，好好复现一下吧。

### Misc

#### Just_F0r3n51Cs

> 这题当时是找到了第三第四个flag，第一个flag找到了密钥但是没找到密文。

##### flag1

在桌面上可以找到beginning.pcapng

![image-20241207185904257](./images/01.webp)

追踪一下http流可以看到传输了一张jpg图片，保存下来

![image-20241207190018698](./images/02.webp)

图片结尾有一串base64

![image-20241207190302519](./images/03.webp)

解出来提示oursecret，用oursecret提取得到hidden.txt

![image-20241207190353388](./images/04.webp)

![image-20241207190505330](./images/05.webp)

内容如下

```txt
ECB's key is
N11c3TrYY6666111
记得给我秋秋空间点赞
```

查看流量包中的oicq流，可以看到一个QQ号

![image-20241207190631379](./images/06.webp)

看一下其空间，找到密文

![FEFD121B2F9676AB28DFE7834E11BB28](./images/07.webp)

![image-20241207190927635](./images/08.webp)

##### flag2

找到SYSTEM，右键解析注册表

![image-20241207191051755](./images/09.webp)

查看环境变量，找到第二个flag存放的路径，前往将其导出

![image-20241207191309431](./images/10.webp)

文件名字叫2，但是从特征不难发现这是个压缩包，有注释。

![image-20241207191511072](./images/11.webp)

根据要求找到相关信息，得到密码D0g3xGC_Windows_7_Ultimate_115.0

![image-20241207192038615](./images/12.webp)

![image-20241207192104491](./images/13.webp)

base85

![image-20241207192304255](./images/14.webp)

##### flag3

不难找到original.zip，到处都是它的痕迹。同时在图片文件夹下可以找到一张特殊的图片。

![image-20241207192522212](./images/15.webp)

压缩包有注释

![image-20241207192609657](./images/16.webp)

根据要求找到相关信息，得到密码qwe123!@#_Y0u_f1Nd^_^m3_233

![image-20241207192723500](./images/17.webp)

![image-20241207192801229](./images/18.webp)

![image-20241207192901376](./images/19.webp)

根据水印图片的名字CatWaterMark_666.png可知，用github上的[这个工具](https://github.com/Konano/CatWatermark)提取盲水印，参数为666

```bash
python decode.py Original.png CatWaterMark_666.png output.png 6 6 6
```

![image-20241207193442527](./images/20.webp)

##### flag4

不难找到flag4.zip，到处都是它的痕迹。

![image-20241207193653243](./images/21.webp)

flag4.zip里面有个python打包的exe和一个加密的bin文件，python逆向一下

![image-20241207194149584](./images/22.webp)

![image-20241207194230130](./images/23.webp)

```python
# uncompyle6 version 3.9.1
# Python bytecode version base 3.8.0 (3413)
# Decompiled from: Python 3.10.11 (tags/v3.10.11:7d4cc5a, Apr  5 2023, 00:38:17) [MSC v.1929 64 bit (AMD64)]
# Embedded file name: enc_png.py

def xor_encrypt(data, key):
    encrypted_data = bytearray()
    for i in range(len(data)):
        encrypted_data.append(data[i] ^ key[i % len(key)])
    else:
        return encrypted_data

def read_file(file_path):
    with open(file_path, "rb") as file:
        data = file.read()
    return data

def write_file(file_path, data):
    with open(file_path, "wb") as file:
        file.write(data)

def encrypt_file(input_file_path, output_file_path, key):
    data = read_file(input_file_path)
    encrypted_data = xor_encrypt(data, key)
    write_file(output_file_path, encrypted_data)

if __name__ == "__main__":
    key = b'GCcup_wAngwaNg!!'
    input_file = "flag4.png"
    encrypted_file = "flag4_encrypted.bin"
    encrypt_file(input_file, encrypted_file, key)

# okay decompiling enc_png.pyc
```

什么都不用改就能解密：

```python
def xor_decrypt(data, key):
    encrypted_data = bytearray()
    for i in range(len(data)):
        encrypted_data.append(data[i] ^ key[i % len(key)])
    else:
        return encrypted_data

def read_file(file_path):
    with open(file_path, "rb") as file:
        data = file.read()
    return data

def write_file(file_path, data):
    with open(file_path, "wb") as file:
        file.write(data)

def decrypt_file(input_file_path, output_file_path, key):
    data = read_file(input_file_path)
    decrypted_data = xor_decrypt(data, key)
    write_file(output_file_path, decrypted_data)

if __name__ == "__main__":
    key = b'GCcup_wAngwaNg!!'
    input_file = "flag4_encrypted.bin"
    decrypted_file = "flag4.png"
    decrypt_file(input_file, decrypted_file, key)
```

flag4.png:

![img](./images/24.webp)

合起来

```txt
D0g3xGC{Y0u_h4V3_f0und_7H3_F1N4L_s3CR3t_0F_Th15_F0R3N51c5_Ch4Ll3N93}
```

#### eZ_Steg0

图片名叫01.png，写个python脚本遍历每个像素，黑色记为0，白色记为1，输出二进制字符串

```python
from PIL import Image
def image_to_binary_string(image_path, threshold=127):
    with Image.open(image_path) as img:
        img = img.convert('L')
        binary_string = ""
        for y in range(img.height):
            for x in range(img.width):
                pixel_value = img.getpixel((x, y))
                if pixel_value < threshold:
                    binary_string += "0"
                else:
                    binary_string += "1"
    return binary_string.strip()
image_path = '01.png'
result_string = image_to_binary_string(image_path)
print(result_string)
```

cyberchef转换一下，删去一些0以后发现结尾有倒着的png头

![image-20241209184653844](./images/25.webp)

处理一下保存为png

![image-20241209184747610](./images/26.webp)

![image-20241209185016483](./images/27.webp)

这就是key.zip的密码。解压得到的key开头有段base64

![image-20241209185254500](./images/28.webp)

![image-20241209185317446](./images/29.webp)

提示了这是一个stl文件，删去开头的base64，修改后缀名为.stl，用[这个网站](https://www.3dpea.com/cn/view-STL-online)查看，即可看到key

![image-20241209185656525](./images/30.webp)

用这个key去对不知道是什么东西的flag文件异或一下，可以得到一个wav文件

![image-20241209185954584](./images/31.webp)

提取[音频lsb隐写](https://sumit-arora.medium.com/audio-steganography-the-art-of-hiding-secrets-within-earshot-part-2-of-2-c76b1be719b3)，得到flag

```python
import wave
song = wave.open("download.wav", mode='rb')
# Convert audio to byte array
frame_bytes = bytearray(list(song.readframes(song.getnframes())))

# Extract the LSB of each byte
extracted = [frame_bytes[i] & 1 for i in range(len(frame_bytes))]
# Convert byte array back to string
string = "".join(chr(int("".join(map(str,extracted[i:i+8])),2)) for i in range(0,len(extracted),8))
# Cut off at the filler characters
decoded = string.split("###")[0]

# Print the extracted text
print("Sucessfully decoded: "+decoded)
song.close()
```

```txt
D0g3xGC{U_4rE_4_WhI2_4t_Ste9An09r4pHY}
```
