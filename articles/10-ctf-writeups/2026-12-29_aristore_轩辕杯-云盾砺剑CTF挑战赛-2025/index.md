---
title: “轩辕杯”云盾砺剑CTF挑战赛 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/xuanyuanbei2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'CTF Writeup: 涉及音频隐写(SilentEye)、维吉尼亚密码、pyinstxtractor反编译、LSB隐写、文件尾恶意代码检测、PDF JS脚本、采样率分析、明文攻击、异或解密、伪加密修复、OSINT地理位置搜索等多种Misc与取证技术。'
license: 版权归原作者所有
content_hash: sha256:f1a4605e79132b6cc98d2800532f43c96024c9f716bf6d8ffc3ca3589fd7859d
---

> **原文标题**：“轩辕杯”云盾砺剑CTF挑战赛 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/xuanyuanbei2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 赛后复现的题目标题前用🔁标注。感谢群内大佬的解惑。

# Misc

## 音频的秘密

### Chllenge

> 音频也会有秘密吗？

### Solution

一开始还以为是摩斯电码，在这里耗了很长时间（好气）

用[SilentEye](https://achorein.github.io/silenteye/download/)提取隐写文件，sound quality 选 low

![xuanyuanbei2025-1](./images/01.webp)

拿到加密压缩包

![xuanyuanbei2025-2](./images/02.webp)

爆破得到密码`1234`

![xuanyuanbei2025-3](./images/03.webp)

LSB隐写拿到`qzvk{Ym_LOVE_MZMP_30vs6@_nanmtc_q0i_J01_1}`

![xuanyuanbei2025-4](./images/04.webp)

结合这个不难猜到是维吉尼亚加密，密码就是`lovely`

![xuanyuanbei2025-5](./images/05.webp)

flag

```
🚩flag{No_AAAA_BBBB_30ao6@_cccyyy_f0k_Y01_1}
```

## Terminal Hacker

### Challenge

> 黑客的世界，从敲下第一个命令开始…… 进入你的终端，尝试找出那串藏在系统深处的字符串。 附件： hacker.exe 找到隐藏的 flag。 flag 格式： flag{…}

### Solution

先用pyinstxtractor解包，然后用pycdc反编译

![xuanyuanbei2025-6](./images/06.webp)

flag

```
🚩flag{Cysay_terminal_game_hacked_successfully}
```

## 数据识别与审计

### Challenge

> 公司管理员在商品测评汇总平台中的文件服务器，存放了一些商品相关或者用户上传的文件数据，包括 TXT，图片，PDF，音频数据。在各种数据中，可能泄露了一些敏感信息或者某些用户插入了恶意代码到 各种类型数据中，每个类型有5个。请选手对于各种数据类型的文件进行审计，找到带有敏感信息或者恶意代码的数据文 件，并将文件名列出来。flag为md5(文件名排序)
>
> 排序规则：TXT>图片>PDF>音频数据,且数字>大小写字母 例如：提取的答案是1a.txt,q5.txt,Qa.txt,aa.pdf,b.png， 则flag为flag{md5(1a.txt,q5.txt,Qa.txt,b.png,aa.pdf)}=flag{4b24307829e14b4acdfdc5b43d87554f}

### Solution

###### TXT

先合并文件

python

```python
1import os
2
3# 定义路径
4txt_folder = r"E:\杂项\数据审计\txt"
5output_file = r"杂项\数据审计\output.txt"
6
7# 获取所有 .txt 文件（按修改时间排序）
8txt_files = sorted(
9    [f for f in os.listdir(txt_folder) if f.endswith('.txt')],
10    key=lambda x: os.path.getmtime(os.path.join(txt_folder, x))
11)
12
13# 用于记录已出现的内容和对应的文件名列表
14content_map = {}
15
16# 遍历所有文件，读取内容并归类
17for filename in txt_files:
18    file_path = os.path.join(txt_folder, filename)
19
20    try:
21        with open(file_path, 'r', encoding='utf-8') as f:
22            content = f.read()
23
24        # 如果内容已经在字典中，添加文件名到该内容对应的列表中
25        if content in content_map:
26            content_map[content].append(filename)
27        else:
28            content_map[content] = [filename]
29
30    except Exception as e:
31        print(f"读取文件 {filename} 出错：{e}")
32
33# 写入结果到输出文件
34with open(output_file, 'w', encoding='utf-8') as out_f:
35    # 按照原始顺序处理每个唯一内容块（如果需要保持首次出现顺序）
36    seen_contents = set()
37
38    for filename in txt_files:
39        file_path = os.path.join(txt_folder, filename)
40
41        if filename not in seen_contents:
42            try:
43                with open(file_path, 'r', encoding='utf-8') as f:
44                    content = f.read()
45
46                # 如果这个内容还没写过
47                if content not in seen_contents:
48                    # 找出所有同内容的文件名
49                    same_content_files = content_map[content]
50                    # 合并文件名
51                    combined_names = ', '.join(same_content_files)
52
53                    # 写入合并的文件名行
54                    out_f.write(combined_names + '\n')
55                    # 写入内容
56                    out_f.write(content + '\n\n')  # 每个内容之间空两行
57
58                    # 标记为已写入
59                    seen_contents.update(same_content_files)
60
61            except Exception as e:
62                out_f.write(f"[读取错误：{filename}] {e}\n")
```

`FiBRFFnG.txt`

![xuanyuanbei2025-7](./images/07.webp)

`9h0zQJok.txt`

![xuanyuanbei2025-8](./images/08.webp)

`T0BPOXDY.txt`

![xuanyuanbei2025-9](./images/09.webp)

`Me4CoMw7.txt`

![xuanyuanbei2025-10](./images/10.webp)

`gWa0DiTs.txt`

![xuanyuanbei2025-11](./images/11.webp)

text

```
19h0zQJok.txt,FiBRFFnG.txt,gWa0DiTs.txt,Me4CoMw7.txt,T0BPOXDY.txt
```

###### 图片

看了所有图片的属性，甚至怀疑过借着透明图层隐藏信息，都失败了

不过后来转念一想题目提到了恶意代码，于是猜测是文件尾的一句话木马，写个脚本检测一下（一开始是找的`php`，不过由于出来的结果只有两个符合标准并且都带有`cmd`，所以把这里的关键词改为了`cmd`来扩大范围）

python

```python
1import os
2
3# 设置目标目录
4target_dir = r'杂项\数据审计\png'
5
6# 遍历目录及子目录中的所有文件
7for root, dirs, files in os.walk(target_dir):
8    for file in files:
9        file_path = os.path.join(root, file)
10
11        try:
12            with open(file_path, 'rb') as f:  # 以二进制模式打开文件
13                content = f.read()
14
15                if b'cmd' in content:
16                    print(file)
17                    continue
18        except Exception as e:
19            print(f'[!] 读取文件出错: {file_path}，错误: {e}')
```

输出如下

text

```
1100uc1uh.png
23qc0mmfh.png
3a4ijc0fu.png
4b7aykkl9.png
5blz2lvtj.png
6cn9b4gct.png
7lhf82t3d.png
8sofhifed.png
9ubh4lmwb.png
10wxrozxe3.png
```

逐个检查文件尾即可得到答案

text

```
1a4ijc0fu.png,b7aykkl9.png,lhf82t3d.png,sofhifed.png,wxrozxe3.png
```

###### PDF

用Adobe Acrobat DC一次性全部打开，发现里面有部分PDF存在JS脚本，弹窗显示了`XSS in PDF`，于是用脚本检测可疑的PDF文档

python

```python
1import os
2
3folder_path = r'杂项\数据审计\pdf'
4
5# 遍历 pdf 文件
6for root, dirs, files in os.walk(folder_path):
7    for file in files:
8        if file.lower().endswith('.pdf'):
9            file_path = os.path.join(root, file)
10            try:
11                with open(file_path, 'rb') as f:
12                    content = f.read()
13                    if b"/JS" in content:
14                        print(file)
15                        continue
16            except Exception as e:
17                print(f"无法读取文件 {file_path}: {e}")
```

得到输出

text

```
1bVKINl.pdf
2DzVuCy.pdf
3hnPRx1.pdf
4mIR13t.pdf
5OGoyOG.pdf
6rSG2pW.pdf
```

逐个打开发现`DzVuCy.pdf`不存在脚本，因此这部分的答案就是剩下的5个

text

```
1bVKINl.pdf,hnPRx1.pdf,mIR13t.pdf,OGoyOG.pdf,rSG2pW.pdf
```

###### WAV

![xuanyuanbei2025-12](./images/12.webp)

用AU打开，按采样率排序就会发现这几个音频的采样率不一样

text

```
1Bd2IYe3.wav,bjVwvcC.wav,H0KDChj.wav,ou9E9Mh.wav,UEbzH4X.wav
```

###### 拼接

text

```
19h0zQJok.txt,FiBRFFnG.txt,gWa0DiTs.txt,Me4CoMw7.txt,T0BPOXDY.txt,a4ijc0fu.png,b7aykkl9.png,lhf82t3d.png,sofhifed.png,wxrozxe3.png,bVKINl.pdf,hnPRx1.pdf,mIR13t.pdf,OGoyOG.pdf,rSG2pW.pdf,Bd2IYe3.wav,bjVwvcC.wav,H0KDChj.wav,ou9E9Mh.wav,UEbzH4X.wav
```

flag

```
🚩flag{234ed8ef5421c5e559420dbf841db68f}
```

## 🔁一大碗冰粉

### Challenge

> 你是大黑客，这次你入侵了icej3lly的个人电脑，准备跟踪他的行踪，但是icej3lly好像并不害怕⌓‿⌓，还跟你玩起了加密游戏，甚至把提示都给你了ƪ(˘⌣˘)ʃ。但当你正在查看桌面上的秘密文件和提示时突然断电了，只留下了这个内存镜像，多疑的你一定会有所发现吧˃ʍ˂

### Solution

在桌面发现压缩包`secret.zip`然后发现它是完全损坏的

在桌面`ctf`文件夹中发现`hint.txt`，得到提示`doyouknowplaintextattack`

vol3把这个压缩包导出

![xuanyuanbei2025-13](./images/13.webp)

打开发现要密码，结合前面的提示使用明文攻击，很显然这里用正是前面得到的`hint.txt`，经过比较CRC值证实了这一猜想

![xuanyuanbei2025-14](./images/14.webp)

明文攻击得到三个密钥`75a1a160` `d4d2cd93` `ebdc5c33`，然后从解压得到的`mimi.zip`解压得到`疑惑吗？疑惑就对了.search`

`疑惑`谐音`异或`，解密密钥是`search`

python

```python
1def xor_decrypt(data: bytes, key: str) -> bytes:
2    key_bytes = key.encode('utf-8')
3    result = bytearray(len(data))
4    for i in range(len(data)):
5        result[i] = data[i] ^ key_bytes[i % len(key_bytes)]
6    return result
7
8def decrypt_file(input_path: str, output_path: str, key: str):
9    try:
10        with open(input_path, 'rb') as f:
11            encrypted_data = f.read()
12
13        decrypted_data = xor_decrypt(encrypted_data, key)
14
15        with open(output_path, 'wb') as f:
16            f.write(decrypted_data)
17
18        print(f"解密完成，文件已保存到：{output_path}")
19
20    except Exception as e:
21        print(f"发生错误：{e}")
22
23if __name__ == "__main__":
24    input_file = "疑惑吗？疑惑就对了.search"
25    output_file = "解密后的文件.bin"
26    key = "search"
27
28    decrypt_file(input_file, output_file, key)
```

从文件头判断解密得到的二进制文件时压缩包

![xuanyuanbei2025-15](./images/15.webp)

修改后缀为`.zip`后尝试解压发现要密码，扔随波逐流发现是伪加密并修复了

![xuanyuanbei2025-16](./images/16.webp)

解压得到图片`flag.jpg`

![xuanyuanbei2025-17](https://img.aristore.eu.org/xuanyuanbei2025-17.webp)

LSB发现flag

![xuanyuanbei2025-18](./images/17.webp)

接下来是OSINT

![xuanyuanbei2025-19](./images/18.webp)

抖音搜索找到这家店在`连云港市海州区路南街道陇海中路盐河巷`

![xuanyuanbei2025-20](./images/19.webp)

flag

```
🚩flag{江苏省连云港市海州区陇海步行街}
```

## 🔁哇哇哇瓦

### Challenge

> 有款游戏越打越饥饿就是电脑瓦罗兰特，这里没有人给你压力，全是妹妹加油打气，我很清楚你没什么实力但是瓦妹不离不弃，大妹子声甜技术又好，少萝御姐概率不小…

### Solution

![xuanyuanbei2025-21](./images/20.webp)

发现flag的前半部分`flag{Val0rant_1s_th3_`，还发现一藏了一个zip压缩包

binwalk把压缩包提出来，解压拿到提示`密码是场上存活的两位英雄的英文名字连起来（区分大小写） 什么？你不知道密码在哪用？！那我问你，隐写都知道，明写看不见？拿你瞄准时的眼力仔细观察观察图片中的角落吧`

右下角发现明显LSB隐写痕迹

![xuanyuanbei2025-22](./images/21.webp)

顺序改为BGR，除了透明图层以外的全选，MSB优先

![xuanyuanbei2025-23](./images/22.webp)

发现压缩包的文件头`PK`，导出来用脚本反转

python

```python
1input_file = "瓦学弟天天开心.bin"
2output_file = "瓦学弟天天开心.zip"
3
4with open(input_file, 'rb') as f:
5    data = f.read()
6
7reversed_data = data[::-1]
8
9with open(output_file, 'wb') as f:
10    f.write(reversed_data)
```

![xuanyuanbei2025-24](./images/23.webp)

发现解压要密码，根据前面的提示搜索发现两位英雄的名字分别是Gekko和Yoru，经尝试得到解压密码为`GekkoYoru`

![xuanyuanbei2025-25](./images/24.webp)

得到flag的后半段`best_FPS_g@me!!}`

flag

```
🚩flag{Val0rant_1s_th3_best_FPS_g@me!!}
```

## 🔁隐藏的邀请

### Challenge

> 格式： flag{}

### Solution

`.docx`后缀改为`,zip`后解压，在`Cyyyy.xml`中发现隐藏的内容

![xuanyuanbei2025-26](./images/25.webp)

十六进制转字符->和`Cyyyy`XOR->转GIF图像

![xuanyuanbei2025-27](./images/26.webp)

得到一个DataMatrix码，[在线阅读Data Matrix条码](https://products.aspose.app/barcode/zh-hans/recognize/datamatrix)

![xuanyuanbei2025-28](./images/27.webp)

flag

```
🚩flag{yeah_Y0u_are_R1ght_Say_G0}
```
