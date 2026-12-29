---
title: 2024年春秋杯网络安全联赛冬季赛
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/2024cqgames2
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 2024年春秋杯网络安全联赛冬季赛Writeup，涵盖Misc、Crypto、Web方向，涉及Aztec条码识别、XOR异或爆破、镜像文件提取与修复、嵌套压缩包Base64解码爆破、HTTP流量分析结合RSA私钥解密、BASE58-Ripple与SM4-ECB解码、SHA-1哈希碰撞还原明文、Flask
  SSTI模板注...
license: 版权归原作者所有
content_hash: sha256:b0b1a38f8e6de321609ec39a2ff546a85a0bd8de60a31595be79ba281225c6af
---

> **原文标题**：2024年春秋杯网络安全联赛冬季赛
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/2024cqgames2>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## See anything in these pics?

> 题目内容：
>
> TBH THERE ARE SO MANY PICS NOT ONLY JUST 2 PIC
>
> [附件下载](https://pan.baidu.com/s/12pEyE3tSsP1JlMB6yaR1_A) 提取码（GAME）[备用下载](https://share.weiyun.com/SS2S8ih7)

附件是一张png图片`Aztec.png`和一个加密的zip压缩包`YVL.zip`

![2024cqgames2-1](./images/01.webp)

根据图片特征以及它的名字可以知道这是Aztec条码，找个[免费的在线扫码网站](https://products.aspose.app/barcode/zh-hans/recognize/aztec)扫一下得到了`5FIVE`

![2024cqgames2-2](./images/02.webp)

用`5FIVE`成功解开压缩包，得到一张jpg图片`YVL.png`

![2024cqgames2-3](./images/03.webp)

把图片丢到随波逐流，发现藏了东西，foremost提取出了一张黑色的png图片，再丢回随波逐流发现图片宽度和高度被修改过，可能存在隐写，恢复后得到图片

![2024cqgames2-4](./images/04.webp)

flag

```
🚩flag{opium_00pium}
```

## 简单算术

> 题目内容：
>
> 想想异或
>
> [附件下载](https://pan.baidu.com/s/1lQ00KRqITtwVhh6uR4Vgqw) 提取码（GAME）[备用下载](https://share.weiyun.com/V2Hq8KpE)

附件的内容是`ys~xdg/m@]mjkz@vl@z~lf>b`，根据提示可以知道要对明文进行简单的异或解密操作

python

```python
1cipher_text = "ys~xdg/m@]mjkz@vl@z~lf>b"
2for key in range(256):
3    plain_text = ''.join([chr(ord(c) ^ key) for c in cipher_text])
4    if "flag" in plain_text:
5        print(plain_text)
```

写个脚本就能得到flag了

flag

```
🚩flag{x0r_Brute_is_easy!}
```

## 简单镜像提取

> 题目内容：
>
> RR_studio
>
> [附件下载](https://pan.baidu.com/s/14N-3sJrLTZcD_DCyjYV5dA) 提取码（GAME）[备用下载](https://share.weiyun.com/MXesg7xy)

附件是`data.pcapng`，丢到随波逐流就发现文件头不对了

接着用foremost提取出一个压缩包，解压得到`disk-recovery.img`，再次丢到随波逐流就发现文件头不对

还是用foremost提取，这次发现提取出了一个Excel文档

![2024cqgames2-5](./images/05.webp)

flag

```
🚩flag{E7A10C15E26AA5750070EF756AAA1F7C}
```

## 压力大，写个脚本吧

> 题目内容：
>
> 爆破
>
> [附件下载](https://pan.baidu.com/s/1WcPeW10LkDtMECbo948mnQ) 提取码（GAME）[备用下载](https://share.weiyun.com/VOmGOyW6)

附件是一个带密码的zip压缩包`zip_99.zip`和一个txt文档`password_99.txt`，文档的内容是`RkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZH`

先试了一下发现不是伪加密，然后直接拿文档的内容作为密码也失败了，接着我还试了下重复的片段`RkdGR0ZH`发现也不对

没试出来我就看了下里面的文档的CRC校验值竟然和外面这个是一样的

![2024cqgames2-6](./images/06.webp)

又联想到题目的“爆破”，我就天真地以为是明文爆破，结果就是爆破了六个小时😡

![2024cqgames2-7](./images/07.webp)

后来才发现不对劲，把`RkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZHRkdGR0ZH`用base64解码的结果当作密钥试了下就解开了😭

解开了发现是层层嵌套的，并且每一层的压缩包的密码就是和压缩包放在一起那个txt文档里的内容用base64解码后的结果，写个脚本就搞定了（压缩包后面没用就先删掉了，txt还有用就先留着不删）

python

```python
1import zipfile
2import os
3import base64
4
5# 设置初始参数
6folder_path = r'E:\Downloads\zip_100' # 这里改成实际的地址
7
8def get_password_from_txt(password_filename):
9    if not os.path.exists(password_filename):
10        print(f"警告: 密码文件 {password_filename} 不存在。")
11        return None
12
13    with open(password_filename, 'r') as file:
14        encoded_password = file.read().strip()
15
16    try:
17        # Base64解码
18        password = base64.b64decode(encoded_password).decode('utf-8')
19        return password
20    except Exception as e:
21        print(f"错误: 解码密码时出错 - {e}")
22        return None
23
24def unzip_and_cleanup(zip_path, folder_path):
25    zip_filename = os.path.basename(zip_path)
26    password_num = zip_filename.split('.')[0].split('_')[1]  # 提取数字部分如'99'
27    password_filename = os.path.join(folder_path, f"password_{password_num}.txt")
28
29    password = get_password_from_txt(password_filename)
30
31    if password is None:
32        return False
33
34    try:
35        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
36            # 尝试使用给定的密码解压
37            zip_ref.extractall(path=folder_path, pwd=password.encode())
38            print(f"成功解压: {zip_filename}")
39            return True
40    except RuntimeError as e:
41        print(f"解压失败: {zip_filename} - 错误信息: {e}")
42        return False
43
44def process_nested_zips(folder_path, start_num):
45    current_num = start_num
46
47    while True:
48        zip_filename = f"zip_{current_num}.zip"
49        full_zip_path = os.path.join(folder_path, zip_filename)
50
51        # 检查文件是否存在
52        if not os.path.exists(full_zip_path):
53            print(f"文件 {zip_filename} 不存在，停止解压。")
54            break
55
56        if unzip_and_cleanup(full_zip_path, folder_path):
57            # 清理工作：删除原始ZIP文件和对应的TXT文件
58            password_filename = f"password_{current_num}.txt"
59            password_full_path = os.path.join(folder_path, password_filename)
60
61            # 删除文件
62            os.remove(full_zip_path)
63            # if os.path.exists(password_full_path):
64            #     os.remove(password_full_path)
65
66            print(f"已删除: {zip_filename} 和 {password_filename}")
67
68            # 继续处理下一个层级
69            next_zip_filename = f"zip_{current_num - 1}.zip"
70            next_full_zip_path = os.path.join(folder_path, next_zip_filename)
71            if os.path.exists(next_full_zip_path):
72                current_num -= 1
73                continue
74            else:
75                print("没有更多层级的压缩包了，解压完成。")
76                break
77        else:
78            print("解压过程中出现问题，停止进一步操作。")
79            break
80
81# 解压缩
82process_nested_zips(folder_path, 99)
```

解压到最后发现最后一层是`flag-hint.txt`，内容是`PASSWORD+PASSWORD.png`

根据最后一层的解压密码`89504E470D0A1A0A0000000D494844520000019000000190`不难看出这题是要把这些密码按顺序拼起来凑出一个png图片（png的文件头是`89 50 4e 47 0d 0a 1a 0a`）

于是在上面代码的基础上加上下面的代码，把字符串拼起来拼凑出一张png图片

python

```python
1# 根据提示把密码文件解码得到的字符串拼接起来并传换成png图片
2def concatenate_base64_decoded_from_txt_files(folder_path, start_num, end_num):
3    decoded_string = ''
4
5    for num in range(start_num, end_num + 1):
6        password_filename = os.path.join(folder_path, f"password_{num}.txt")
7
8        if not os.path.exists(password_filename):
9            print(f"警告: 密码文件 {password_filename} 不存在")
10            continue
11
12        with open(password_filename, 'r') as file:
13            encoded_password = file.read().strip()
14
15        try:
16            # Base64解码
17            decoded_data = base64.b64decode(encoded_password)
18            # 将解码后的二进制数据转换为字符串并拼接
19            decoded_string += decoded_data.decode(errors='replace')
20        except Exception as e:
21            print(f"错误: 解码 {password_filename} 时出错 - {e}")
22
23    return decoded_string
24
25# 获取所有密码并解码为字符串
26hex_string = concatenate_base64_decoded_from_txt_files(folder_path, 0, 99)
27
28# 如果字符串以 'FG' 结尾，则移除 'FG'
29while hex_string.endswith('FG'):
30    hex_string = hex_string[:-2]
31
32# 将十六进制字符串转换为字节对象
33try:
34    byte_data = bytes.fromhex(hex_string)
35except ValueError as e:
36    print(f"Error converting hex to bytes: {e}")
37    exit(1)
38
39# 指定输出文件名
40output_filename = os.path.join(folder_path, "output_image.png")
41
42# 写入二进制数据到文件
43with open(output_filename, 'wb') as image_file:
44    image_file.write(byte_data)
```

完整代码如下

python

```python
1import zipfile
2import os
3import base64
4
5# 设置初始参数
6folder_path = r'E:\Downloads\zip_100'
7
8def get_password_from_txt(password_filename):
9    if not os.path.exists(password_filename):
10        print(f"警告: 密码文件 {password_filename} 不存在")
11        return None
12
13    with open(password_filename, 'r') as file:
14        encoded_password = file.read().strip()
15
16    try:
17        # Base64解码
18        password = base64.b64decode(encoded_password).decode('utf-8')
19        return password
20    except Exception as e:
21        print(f"错误: 解码密码时出错 - {e}")
22        return None
23
24def unzip_and_cleanup(zip_path, folder_path):
25    zip_filename = os.path.basename(zip_path)
26    password_num = zip_filename.split('.')[0].split('_')[1]  # 提取数字部分
27    password_filename = os.path.join(folder_path, f"password_{password_num}.txt")
28
29    password = get_password_from_txt(password_filename)
30
31    if password is None:
32        return False
33
34    try:
35        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
36            # 尝试使用给定的密码解压
37            zip_ref.extractall(path=folder_path, pwd=password.encode())
38            return True
39    except RuntimeError as e:
40        print(f"解压失败: {zip_filename} - 错误信息: {e}")
41        return False
42
43def process_nested_zips(folder_path, start_num):
44    current_num = start_num
45
46    while True:
47        zip_filename = f"zip_{current_num}.zip"
48        full_zip_path = os.path.join(folder_path, zip_filename)
49
50        # 检查文件是否存在
51        if not os.path.exists(full_zip_path):
52            print(f"文件 {zip_filename} 不存在，停止解压")
53            break
54
55        if unzip_and_cleanup(full_zip_path, folder_path):
56            # 清理工作：删除原始ZIP文件和对应的TXT文件
57            password_filename = f"password_{current_num}.txt"
58            password_full_path = os.path.join(folder_path, password_filename)
59
60            # 删除文件
61            os.remove(full_zip_path)
62            # if os.path.exists(password_full_path):
63            #     os.remove(password_full_path)
64
65            # 继续处理下一个层级
66            next_zip_filename = f"zip_{current_num - 1}.zip"
67            next_full_zip_path = os.path.join(folder_path, next_zip_filename)
68            if os.path.exists(next_full_zip_path):
69                current_num -= 1
70                continue
71            else:
72                break
73        else:
74            print("解压过程中出现问题，停止进一步操作")
75            break
76
77# 解压缩
78process_nested_zips(folder_path, 99)
79
80# 根据提示把密码文件解码得到的字符串拼接起来并传换成png图片
81def concatenate_base64_decoded_from_txt_files(folder_path, start_num, end_num):
82    decoded_string = ''
83
84    for num in range(start_num, end_num + 1):
85        password_filename = os.path.join(folder_path, f"password_{num}.txt")
86
87        if not os.path.exists(password_filename):
88            print(f"警告: 密码文件 {password_filename} 不存在")
89            continue
90
91        with open(password_filename, 'r') as file:
92            encoded_password = file.read().strip()
93
94        try:
95            # Base64解码
96            decoded_data = base64.b64decode(encoded_password)
97            # 将解码后的二进制数据转换为字符串并拼接
98            decoded_string += decoded_data.decode(errors='replace')
99        except Exception as e:
100            print(f"错误: 解码 {password_filename} 时出错 - {e}")
101
102    return decoded_string
103
104# 获取所有密码并解码为字符串
105hex_string = concatenate_base64_decoded_from_txt_files(folder_path, 0, 99)
106
107# 如果字符串以 'FG' 结尾，则移除 'FG'
108while hex_string.endswith('FG'):
109    hex_string = hex_string[:-2]
110
111# 将十六进制字符串转换为字节对象
112try:
113    byte_data = bytes.fromhex(hex_string)
114except ValueError as e:
115    print(f"Error converting hex to bytes: {e}")
116    exit(1)
117
118# 指定输出文件名
119output_filename = os.path.join(folder_path, "output_image.png")
120
121# 写入二进制数据到文件
122with open(output_filename, 'wb') as image_file:
123    image_file.write(byte_data)
```

得到的图片是一张二维码，扫码就能得到flag了

![2024cqgames2-8](./images/08.webp)

flag

```
🚩flag{_PASSWORDs_is_fl@g!_}
```

## NetHttP

> 题目内容：
>
> 在凌晨一两点，公司内网有一台私人服务器被入侵，攻击者非常挑衅的留下了明显的痕迹。
>
> [附件下载](https://pan.baidu.com/s/1sprGNOYkKgCv76U7BkT6yA) 提取码（GAME）[备用下载](https://share.weiyun.com/ETi1DGEu)

附件是`NetHttP.pcapng`，那就先用wireshark打开分析一下，随便滑了两下就发现了这个（确实明显）

![2024cqgames2-9](./images/09.webp)

`GET /rce?name=%7B%7Blipsum.__globals__.__builtins__.eval(%22__import__('os').popen('echo%20aWYgWyAkKGNhdCAvYXBwL3NlY3JldC9tdy9tNXxiYXNlNjQgLXcgMHwgYXdrIE5SPT0xIHwgY3V0IC1jIDEpID09ICdTJyBdOyB0aGVuIGVjaG8gInJjZSI7Zmk=%20%7C%20base64%20`这条恶意代码里面夹杂着一段base64编码后的字符串`aWYgWyAkKGNhdCAvYXBwL3NlY3JldC9tdy9tNXxiYXNlNjQgLXcgMHwgYXdrIE5SPT0xIHwgY3V0IC1jIDEpID09ICdTJyBdOyB0aGVuIGVjaG8gInJjZSI7Zmk=`，解码得到`if [ $(cat /app/secret/mw/m5|base64 -w 0| awk NR==1 | cut -c 1) == 'S' ]; then echo "rce";fi`

这段脚本的意思是，如果文件 `/app/secret/mw/m5` 的内容被base64编码后第一个字符是大写的 `'S'`，那么就输出 `"rce"`。因此，只需要找查找包含`rce`的结果就能根据它对应的链接判断出这个文件经过bese64编码后某个位置所对应的字符，进而可以解出这个文件。

![2024cqgames2-10](./images/10.webp)

发现这样的记录都是12字节的

![2024cqgames2-11](./images/11.webp)

根据这点筛选一下`http.response && http.content_length == 12`就可以得到全部的结果了

![2024cqgames2-12](./images/12.webp)

全选保存到txt文档里

![2024cqgames2-13](./images/13.webp)

然后写个脚本把帧号提取出来

python

```python
1with open('log.txt', 'r') as file:
2    lines = file.readlines()
3
4with open('frame_numbers.txt', 'w') as file:
5    for line in lines:
6        frame_number = line.split()[0]
7        file.write(frame_number + '\n')
```

这样就得到了

text

```
124311
224461
325890
426849
527760
6...
```

丢给ai帮我写了一个power shell脚本，从特定帧号对应的HTTP响应中提取出准确的GET请求行，并且只输出完整的GET请求行而不包括其他头部信息

powershell

```powershell
1# FindHttpRequests.ps1
2
3# 定义捕获文件路径（这里填附件的地址）
4$CAPTURE_FILE = 'NetHttP.pcapng'
5
6# 定义包含响应帧号的文件路径（这里填帧号的地址）
7$FRAME_NUMBERS_FILE = 'frame_numbers.txt'
8
9# 读取响应帧号列表
10try {
11    $frameNumbers = Get-Content -Path $FRAME_NUMBERS_FILE
12    Write-Output "Read frame numbers: $($frameNumbers -join ', ')"
13} catch {
14    Write-Error "Failed to read frame numbers from file: $_"
15    exit 1
16}
17
18# 检查是否读取到任何帧号
19if ($frameNumbers.Count -eq 0) {
20    Write-Error "No frame numbers found in the file."
21    exit 1
22}
23
24# 定义tshark路径（这里填tshark的地址）
25$TSHARK_PATH = 'tshark.exe'
26
27# 确保tshark存在
28if (-not (Test-Path $TSHARK_PATH)) {
29    Write-Error "tshark not found at path: $TSHARK_PATH"
30    exit 1
31}
32
33# 遍历每个帧号，查找对应的HTTP GET请求行
34foreach ($frameNumber in $frameNumbers) {
35    Write-Output "Processing frame number: ${frameNumber}"
36
37    # 获取响应包的TCP流标识符
38    try {
39        $streamIndex = & $TSHARK_PATH -r $CAPTURE_FILE -Y "frame.number == ${frameNumber}" -T fields -e tcp.stream | Out-String
40        $streamIndex = $streamIndex.Trim()
41        if ([string]::IsNullOrEmpty($streamIndex)) {
42            Write-Warning "No stream index found for frame number ${frameNumber}"
43            continue
44        }
45        Write-Output "Stream index: ${streamIndex}"
46    } catch {
47        Write-Error "Failed to get stream index for frame number ${frameNumber}: $_"
48        continue
49    }
50
51    # 查找属于同一TCP流的GET请求行
52    try {
53        # 使用tcp.stream过滤条件查找GET请求行，并提取完整请求行
54        $getRequestLine = & $TSHARK_PATH -r $CAPTURE_FILE -Y "tcp.stream eq ${streamIndex} && http.request.method == ""GET""" -T fields -e http.request.method -e http.request.uri -e http.request.version | Out-String
55        if (-not [string]::IsNullOrEmpty($getRequestLine.Trim())) {
56            Write-Output "Found GET request line(s) for frame number ${frameNumber}:"
57            $getRequestLines = $getRequestLine -split "`n"
58            foreach ($line in $getRequestLines) {
59                if ($line -match "\S") {  # 忽略空行
60                    # 构建完整的GET请求行
61                    $fields = $line.Split(' ')
62                    $fullRequestLine = "$($fields[0]) $($fields[1]) $($fields[2])"
63                    Write-Output $fullRequestLine
64                }
65            }
66        } else {
67            Write-Warning "No GET request line found in stream ${streamIndex}"
68        }
69    } catch {
70        Write-Error "Failed to find GET request line for frame number ${frameNumber}: $_"
71    }
72}
```

在power shell运行`.\FindHttpRequests.ps1 > output.txt`就可以得到所有符合条件的GET请求行的信息了，下面是输出结果的片段

text

```
1Processing frame number: 239758
2Stream index: 17673
3Found GET request line(s) for frame number 239758:
4GET	/rce?name=%7B%7Blipsum.__globals__.__builtins__.eval(%22__import__('os').popen('echo%20aWYgWyAkKGNhdCAvZmxhZ3xiYXNlNjQgLXcgMHwgYXdrIE5SPT0xIHwgY3V0IC1jIDI0KSA9PSAnSycgXTsgdGhlbiBlY2hvICJyY2UiO2Zp%20%7C%20base64%20-d%7Cbash').read()%22)%7D%7D	HTTP/1.1
```

写个脚本提取一下

python

```python
1import re
2import base64
3
4filename = 'output.txt' # 文件路径
5
6pattern = re.compile(r'echo%20([^%]+)%20')
7
8with open(filename, 'r', encoding='utf-16-le') as file:
9    for line in file:
10        matches = pattern.findall(line)
11
12        for match in matches:
13            decoded_bytes = base64.b64decode(match)
14            decoded_string = decoded_bytes.decode('utf-8')
15            print(decoded_string)
```

这时能提取出来下面两种命令，经过尝试发现`/flag`里面的是假的，所以保留`/app/secret/mw/m5`里面的

text

```
1if [ $(cat /app/secret/mw/m5|base64 -w 0| awk NR==1 | cut -c 1) == 'U' ]; then echo "rce";fi
2if [ $(cat /flag|base64 -w 0| awk NR==1 | cut -c 1) == 'R' ]; then echo "rce";fi
```

根据这个再写一个脚本匹配并进行base64解码

python

```python
1logs = """
2if [ $(cat /app/secret/mw/m5|base64 -w 0| awk NR==1 | cut -c 232) == '=' ]; then echo "rce";fi
3if [ $(cat /app/secret/mw/m5|base64 -w 0| awk NR==1 | cut -c 231) == '=' ]; then echo "rce";fi
4if [ $(cat /app/secret/mw/m5|base64 -w 0| awk NR==1 | cut -c 230) == 'Q' ]; then echo "rce";fi
5...太长了下面省略
6"""
7import re
8import base64
9pattern = r"'(.*?)'"
10matches = re.findall(pattern, logs)
11print(base64.b64decode(''.join(matches[::-1])).decode('utf-8'))
```

运行得到`S0I3iWhvszKbOM/OalKTA0fpm5O5chVVnYGyKd5nV4erAzRbV6V6w8b/UiOfQEc3Ijh00hFjYFU1HaxNub9GnlPS/lcam5mATkf2sJS6JgpJo6AShVRxWDYKKrojeUeBZj5MEPI8/4DGGGuHFxmx2bxAahdDe1cGnjTZGWONpNI=`

到这里没什么头绪了，回去翻一下流量发现攻击者在最开始的时候拿到了源码

![2024cqgames2-14](./images/14.webp)

python

```python
1from flask import Flask,request,render_template_string,Response,session
2
3app = Flask(__name__)
4app.config['SECRET_KEY'] = 'gdkfksy05lx0nv8dl'
5@app.route("/")
6def index():
7    return open(__file__).read()
8
9@app.route("/rce",methods=["GET"])
10def rce():
11    data = request.args.get("name","Guest")
12    return render_template_string(f"Welcome {data}")
13
14if __name__ == "__main__":
15    app.run(host="0.0.0.0",port=8989,debug=False)
```

接着又拿到了加密过后的私钥，把他保存到`encrypted_private.pem`里

![2024cqgames2-15](./images/15.webp)

text

```
1-----BEGIN ENCRYPTED PRIVATE KEY-----
2MIIC1DBOBgkqhkiG9w0BBQ0wQTApBgkqhkiG9w0BBQwwHAQIirzza4niI8QCAggA
3MAwGCCqGSIb3DQIJBQAwFAYIKoZIhvcNAwcECEXSIcOIuwGaBIICgHLW3Qb39/+E
40uKiOi8yevcztF5toCOGsh6Fi23zSIwCjH8VPO1lbpFCkW9789ldbxBbSwtXwMmF
5kTyFjOmymL/zktmt8PyExcWOGA481/IkpCPTmKAT8+67FJEdAf9BAZVPjqpu1Lla
6Ohnp3JFZ8SStSUWwvjLZafi4Ucf7ajJexwCTkkvB7mF8kostYaBOsNJ1GORRdL3c
7s73GxvX98MTLvF1DW5xujgdcl28msB3GHTxe7sSgScKfFUyfCViivW8FCqa6lfJo
8Tj3JZtNlpPiOr1PXPfIWBt0wEQaF3+ovTEVu7x1r1Q3mq61GpO3s4n6kdeGg9Dkp
9BYErmG76JdZtOWTZ88SrD7EDkh12EOdtM0ywR1DTYk4+fjKifkhPPrIGn8Nm07PE
10yTAS7UG0Ut2Ut722rOBsgIZlnk2vF8qbIvKJj1JGzedMLabnafF5/L2N4wP8ZeL8
11fO1Asxy0o/Hk89rl7ZI8Aocc1ZRMHKfxg/XV2bFHv2q1M1y3CI9wUrGnvk+8oX0H
12T/5vFtfGb4QNiy+p6aTi+UEJOau5O0t4f2kAL6L/pgmLEMulKWVMK8u+p6os0cbt
13KbVBmjNE/uA8SCv8E9XcL+/LWsSVInrYwJQzWbLIYx5FTRk4479taV3BGEN+hbmU
14RqlIK8IwsVxWc4wC+oHoLMY4RllUZ9D2rBasMt6DOLA31Jjrabciv03zJPyqXcfi
15DVTFu9JfT1fF7eOClQzTvIlTDVIDMPfAqR6B+/AbZDiQ2aK/54i10kohmXT2qWoT
16pDYPWV2JGTXICaRyP8FYu26ZTdIKVB3PovfJEXR3yex14U5T8zFVpUQnoDJfNyPG
17qUVmlGScmkU=
18-----END ENCRYPTED PRIVATE KEY-----
```

查看源码拿到解密所需的短语`gdkfksy05lx0nv8dl`

运行命令`openssl rsa -in encrypted_private.pem -out private.pem`得到解密后的私钥`private.pem`

text

```
1-----BEGIN PRIVATE KEY-----
2MIICdQIBADANBgkqhkiG9w0BAQEFAASCAl8wggJbAgEAAoGAaxYIU7D5lIndIBLu
3bRRywJZiAQ90QiRjuHAIsyyka69Wl1n9K4W9/hjNDeI5BP14oADSmOqLKmj8nw2w
4bk0mDZ0KbWfT3eCxttGoplMEoCqKizTMdHGe7MUaK9A2CKIHOsHQhkpAmwLcDzNr
5bLg9nx0hjPUDefqwCn1q7B/IQPMCAwEAAQKBgEQaQ/ttrpwfvUhbodQvT/dY7ET+
6XhJ+cAjo/y9r8bkmTmx853xZVwYVIbt1pouc46zmOQjVCOJU2GwS2aScXdkx8Fm1
7YQJqzbxcZ4oEA/f66E99560um3RRsa7DWKwNdIcU4wukyfgx5fILoiuE8ThjG23V
8b3oDOzaIhyCrcO65AkEApZJjxmMk0AB8ZUkhIqw+2gD4N5SPisae+aFfLgLt14H4
9VwSZxl2kRs7yhZGl5spFlxdotym3YS/30aY3/+3GPQJBAKWSY8ZjJNAAfGVJISKs
10PtoA+DeUj4rGnvmhXy4C7deB+FcEmcZdpEbO8oWRpebKRZcXaLcpt2Ev99GmN//t
11xu8CQQCf2DInBvQ1MyLlDbLFrJCJGsKHtg7WJWa5DQe8fetsUPeV2sUycpj0Gzqb
12pL8Ljl+cvGbF3apCU3LmnZgWplDpAkB+i1EYqmPTWdu5adgacP0kj4Mmr7O5xC5y
136kQdnX18rchJcam5843/1GGFdpkOuF/Rp8GP5CFU9V157Yl1YJ0fAkAvcGpACEWD
14gZPSO8jGVr6XoVtA0tW2JMX/nPoxI1soLG38Kwaqc/+bepMmRQ50dlvZUA4uufmT
15N3OWrL+BavU0
16-----END PRIVATE KEY-----
```

写个脚本解密一下

text

```
1from base64 import b64decode
2from Crypto.PublicKey import RSA
3from Crypto.Util.number import long_to_bytes, inverse
4
5# 加载私钥
6with open('private.pem', 'rb') as f:
7    private_key = RSA.import_key(f.read())
8
9# 提取私钥参数
10n = private_key.n
11e = private_key.e
12d = private_key.d
13p = private_key.p
14q = private_key.q
15
16# 计算其他必要的参数
17dp = d % (p - 1)
18dq = d % (q - 1)
19qinv = inverse(q, p)
20
21# 解码Base64字符串
22base64_encoded_ciphertext = "S0I3iWhvszKbOM/OalKTA0fpm5O5chVVnYGyKd5nV4erAzRbV6V6w8b/UiOfQEc3Ijh00hFjYFU1HaxNub9GnlPS/lcam5mATkf2sJS6JgpJo6AShVRxWDYKKrojeUeBZj5MEPI8/4DGGGuHFxmx2bxAahdDe1cGnjTZGWONpNI="
23encrypted_data = b64decode(base64_encoded_ciphertext)
24
25# 将加密数据转换为整数
26ciphertext_int = int.from_bytes(encrypted_data, byteorder='big')
27
28# 使用中国剩余定理（CRT）加速解密
29mp = pow(ciphertext_int, dp, p)
30mq = pow(ciphertext_int, dq, q)
31h = (qinv * (mp - mq)) % p
32plaintext_int = mq + h * q
33
34# 将解密后的整数转换回字节串
35plaintext = long_to_bytes(plaintext_int)
36
37# 解码为UTF-8字符串
38original_message = plaintext.decode('utf-8')
39print(original_message)
```

运行得到`flag\{343907d2-35a3-4bfe-a5e1-5d6615157851\}`

flag

```
🚩flag{343907d2-35a3-4bfe-a5e1-5d6615157851}
```

## Infinity

> 题目内容：
>
> Infinity comes from the Latin word infinitas, meaning “without boundaries”.
>
> [附件下载](https://pan.baidu.com/s/1AxRMCxX5iQ0CTNUt5IIPcQ) 提取码（GAME）[备用下载](https://share.weiyun.com/XLu5fkzq)
>
> 题目提示：BASE58-Ripple、SM4-ECB

附件是一张png图片`Infinity.png`

![2024cqgames2-16](./images/16.webp)

binwalk提取出一个tar压缩包`zMjiQdMYLHK.tar`，这是个套娃压缩包，我一开始无聊手动解开了（大概130层左右吧）😂解到最后是一个txt文档`SeCr3t.txt`，内容是`Inf1nityIsS0CoOL`，题目提示了有SM4-ECB那么这个大概就是解密时要用到的Key了

接着注意到这些文件的名字长度都差不多，又想到题目提示BASE58-Ripple，就写个脚本把文件名给拼起来（这里的顺序要反转一下）

python

```python
1import os
2import shutil
3from pathlib import Path
4import py7zr
5
6def extract_zip(archive_path, output_dir):
7    shutil.unpack_archive(str(archive_path), output_dir)
8
9def extract_tar(archive_path, output_dir):
10    shutil.unpack_archive(str(archive_path), output_dir)
11
12def extract_7z(archive_path, output_dir):
13    with py7zr.SevenZipFile(str(archive_path), mode='r') as z:
14        z.extractall(path=output_dir)
15
16def find_archives(directory):
17    return list(Path(directory).glob('*.zip')) + \
18           list(Path(directory).glob('*.7z')) + \
19           list(Path(directory).glob('*.tar'))
20
21def recursive_extract(file_path, archive_list):
22    archive_name = file_path.stem
23    archive_list.append(archive_name)
24
25    extract_to = file_path.parent / ('extracted_' + archive_name)
26    os.makedirs(extract_to, exist_ok=True)
27
28    try:
29        if file_path.suffix == '.zip':
30            extract_zip(file_path, extract_to)
31        elif file_path.suffix == '.7z':
32            extract_7z(file_path, extract_to)
33        elif file_path.suffix == '.tar':
34            extract_tar(file_path, extract_to)
35        else:
36            raise ValueError(f"Unsupported file format: {file_path}")
37
38        archives = find_archives(extract_to)
39        if archives:
40            next_archive = archives[0]
41            recursive_extract(next_archive, archive_list)
42    except Exception as e:
43        print(f"{file_path}提取失败: {e}")
44        raise
45
46if __name__ == '__main__':
47    start_file = Path('zMjiQdMYLHK.tar')  # 换成实际的文件路径
48    archive_history = []
49    recursive_extract(start_file, archive_history)
50    print(''.join(archive_history)) # 反转合并输出
```

运行得到

text

```
1zMjiQdMYLHK6c69b2nqwz2iYMtivbWMUHxi9d6pw4mLYYHtMsKZ9wuXKbwk4at4AHjdRPuEdHCG4d3gR1bg5U8YNJNoFPxJCSQVq5yn3gHbKg6Avpr7Kpj8sDam3p4WHR3fifpgyMHpeAgVacz8HEJyvgfdCVcJepagGRB7EsL11wcuvyXwZGh3ot37xqstfWn6LHtXEbjV2pKJeHtrjrMMjCFDZRPg6RNirwd11zXsXaQaq9euJcvgotRUjpYRYWbKB6A25qtQiwA4Gf8QjfHDyccqkRVjtoMp8SvPf9cR3iiRvwKyEypi7FVfi2FwxdUw3wh8torJsdXXeVLKMdzgiE7geiPvFtfA9qEAsqV7vqk7JncqDHoEDPrsUByKTpvypAjmuQxyaNF9GU22MxYLDZDrbqGyaLQrhaqP5Kn26CC44egaMVpYJSN4irp67f4KLv9LpD3WSHqKgJAtGV7KtUQ3MjJ8duxA8CwuadryMdkuasrZXj3c9YDQ1Nf7LbXKvzAXye64M1JNNUks3yrzaPJoUjXqkveanCgLHqaXutHiQMside1jYU2mNuBpjTuZb4mTzKcoamcw6qD7PeWL7qGBeBzzEKG4G51Q43EF4125LwYQeAS721ji7e9M8Lmf8CU315v3unatngTkGLFUGkFuhAmvnvaaCKPS7M3J8XSjdh9ofRFpX8xHdTUBoQutbHXE8uYLFaibrg5ohzAbrhPjhSdH2Aei1X3ztdQPxH1rm2PHhm2qQazwAuJDk9LLg3csdtRiTXb1qmeYoUmudRWkTTgxUf6gd53ckZZj9BigJrG5jQfNQ9RfRAhDFBreFU1nLXdyXLnmiVtD6s7Gtb4qXVaLtuRCtFyNW5yu2zyqaSdpXLjfPQxB3vzvqCzeDjFyaUMKQS4NsfBNmiYfRK95ErWieUL24eL28UzqnH65fhevYKzvN461Hq43Pw8vDDMcJwy4tjLhtFCkLvj8YUoZaWDDTKgRvTPzrK8bzxbsbUMg1mxYTZdt3KH2s5nzUHP1xBE9E8fknBQ5d5ezC5sRwk412eEEhKv2qohJZ3gW8JGczKZVqh6ks9aXhxDgNyJMANRqmLYZakCKVjv5fqdJRsy2NXJcXSmsbmaxoECWzoAaQrY8BAVZHSVbmFb5JACanfgDv3ExPNmMNCdoe4rN4Wg8hX2BxrNFhP27NxFSHUx57o7LHre1NDheyJvG8jiE7i5xmse7EY5oq1fyCcNkB9bFiXj8rb1CMtbBWUdTP3QifiuAtYdNH1bYWx4YRfH3JPFGHfGRaYX5jHQz5upm9f1qtnyM32bYLCXotjV6FSFajeaEG3RG6tsVNBZD8scRnEHTaP8qM67cH9SzHC6sNeuMqn1nAWUWY4X2BW7EUjDg1xPsJvpzLrucbCqdBnN9XKvC9oW3fdLYY96nFQwYN4vUki
```

接下来拿到CyberChef去解密。需要注意的是，Base58-Ripple指的是Ripple网络中使用的Base58编码的一种特定实现或变种，Ripple使用了一套稍微不同的字符集作为其Base58编码的字母表，具体如下：

text

```
1rpshnaf39wBUDNEGHJKLM4PQRST7VWXYZ2bcdeCg65jkm8oFqi1tuvAxyz
```

按照提示的顺序，先BASE58-Ripple，后SM4-ECB

![2024cqgames2-17](./images/17.webp)

拿到了一个Data Matrix条码

![2024cqgames2-18](./images/18.webp)

找个[免费的在线扫码网站](https://products.groupdocs.app/zh/scanner/scan-datamatrix)扫一下就拿到flag了

![2024cqgames2-19](./images/19.webp)

flag

```
🚩flag{a72dd260-f64d-4116-ab50-b26b40d69883}
```

# Crypto

## 通往哈希的旅程

> 题目内容：
>
> 在数字城，大家都是通过是通过数字电话进行的通信,常见是以188开头的11位纯血号码组成，亚历山大抵在一个特殊的地方截获一串特殊的字符串”ca12fd8250972ec363a16593356abb1f3cf3a16d”，通过查阅发现这个跟以前散落的国度有点相似，可能是去往哈希国度的。年轻程序员亚力山大抵对这个国度充满好奇，决定破译这个哈希值。在经过一段时间的摸索后，亚力山大抵凭借强大的编程实力成功破解，在输入对应字符串后瞬间被传送到一个奇幻的数据世界，同时亚力山大抵也开始了他的进修之路。(提交格式：flag{11位号码}）

根据题意，开头3位数`188`已经知道了，那就只需要尝试后面的8位数

python

```python
1import hashlib
2
3# 给定的哈希值
4target_hash = "ca12fd8250972ec363a16593356abb1f3cf3a16d"
5
6# 尝试所有的11位数
7for i in range(10**8):  # 从0到99999999 (总共1亿个可能性)
8    phone_number = f"188{i:08d}"  # 构建电话号码
9    hash_object = hashlib.sha1(phone_number.encode())
10    hex_dig = hash_object.hexdigest()
11
12    if hex_dig == target_hash:
13        print(f"Found match: {phone_number}") # Found match: 18876011645
14        break
```

1分钟左右就试出来了

flag

```
🚩flag{18876011645}
```

## 你是小哈斯?

> 题目内容：
>
> 年轻黑客小符参加CTF大赛，他发现这个小哈斯文件的内容存在高度规律性，并且文件名中有隐藏信息，他成功找到了隐藏的信息，并破解了挑战。得意地说：“成功在于探索与质疑，碰撞是发现真相的关键！”
>
> [附件下载](https://pan.baidu.com/s/1QPmutYxxvWKepgFSc_E1dw) 提取码（GAME）[备用下载](https://share.weiyun.com/3F2ocEDp)

题目内容如下

text

```
1356a192b7913b04c54574d18c28d46e6395428ab
2da4b9237bacccdf19c0760cab7aec4a8359010b0
377de68daecd823babbb58edb1c8e14d7106e83bb
41b6453892473a467d07372d45eb05abc2031647a
5ac3478d69a3c81fa62e60f5c3696165a4e5e6ac4
6c1dfd96eea8cc2b62785275bca38ac261256e278
7902ba3cda1883801594b6e1b452790cc53948fda
8fe5dbbcea5ce7e2988b8c69bcfdfde8904aabc1f
90ade7c2cf97f75d009975f4d720d1fa6c19f4897
10b6589fc6ab0dc82cf12099d1c2d40ab994e8410c
113bc15c8aae3e4124dd409035f32ea2fd6835efc9
1221606782c65e44cac7afbb90977d8b6f82140e76
1322ea1c649c82946aa6e479e1ffd321e4a318b1b0
14aff024fe4ab0fece4091de044c58c9ae4233383a
1558e6b3a414a1e090dfc6029add0f3555ccba127f
164dc7c9ec434ed06502767136789763ec11d2c4b7
178efd86fb78a56a5145ed7739dcb00c78581c5375
1895cb0bfd2977c761298d9624e4b4d4c72a39974a
1951e69892ab49df85c6230ccc57f8e1d1606caccc
20042dc4512fa3d391c5170cf3aa61e6a638f84342
217a81af3e591ac713f81ea1efe93dcf36157d8376
22516b9783fca517eecbd1d064da2d165310b19759
234a0a19218e082a343a1b17e5333409af9d98f0f5
2407c342be6e560e7f43842e2e21b774e61d85f047
2586f7e437faa5a7fce15d1ddcb9eaeaea377667b8
2654fd1711209fb1c0781092374132c66e79e2241b
2760ba4b2daa4ed4d070fec06687e249e0e6f9ee45
28d1854cae891ec7b29161ccaf79a24b00c274bdaa
297a81af3e591ac713f81ea1efe93dcf36157d8376
3053a0acfad59379b3e050338bf9f23cfc172ee787
31042dc4512fa3d391c5170cf3aa61e6a638f84342
32a0f1490a20d0211c997b44bc357e1972deab8ae3
3353a0acfad59379b3e050338bf9f23cfc172ee787
344a0a19218e082a343a1b17e5333409af9d98f0f5
3507c342be6e560e7f43842e2e21b774e61d85f047
3686f7e437faa5a7fce15d1ddcb9eaeaea377667b8
3754fd1711209fb1c0781092374132c66e79e2241b
38c2b7df6201fdd3362399091f0a29550df3505b6a
3986f7e437faa5a7fce15d1ddcb9eaeaea377667b8
40a0f1490a20d0211c997b44bc357e1972deab8ae3
413c363836cf4e16666669a25da280a1865c2d2874
424a0a19218e082a343a1b17e5333409af9d98f0f5
4354fd1711209fb1c0781092374132c66e79e2241b
4427d5482eebd075de44389774fce28c69f45c8a75
455c2dd944dde9e08881bef0894fe7b22a5c9c4b06
4613fbd79c3d390e5d6585a21e11ff5ec1970cff0c
4707c342be6e560e7f43842e2e21b774e61d85f047
48395df8f7c51f007019cb30201c49e884b46b92fa
4911f6ad8ec52a2984abaafd7c3b516503785c2072
5084a516841ba77a5b4648de2cd0dfcb30ea46dbb4
517a38d8cbd20d9932ba948efaa364bb62651d5ad4
52e9d71f5ee7c92d6dc9e92ffdad17b8bd49418f98
53d1854cae891ec7b29161ccaf79a24b00c274bdaa
546b0d31c0d563223024da45691584643ac78c96e8
555c10b5b2cd673a0616d529aa5234b12ee7153808
564a0a19218e082a343a1b17e5333409af9d98f0f5
5707c342be6e560e7f43842e2e21b774e61d85f047
5886f7e437faa5a7fce15d1ddcb9eaeaea377667b8
5954fd1711209fb1c0781092374132c66e79e2241b
6060ba4b2daa4ed4d070fec06687e249e0e6f9ee45
6154fd1711209fb1c0781092374132c66e79e2241b
6286f7e437faa5a7fce15d1ddcb9eaeaea377667b8
636b0d31c0d563223024da45691584643ac78c96e8
6458e6b3a414a1e090dfc6029add0f3555ccba127f
6553a0acfad59379b3e050338bf9f23cfc172ee787
6684a516841ba77a5b4648de2cd0dfcb30ea46dbb4
6722ea1c649c82946aa6e479e1ffd321e4a318b1b0
68e9d71f5ee7c92d6dc9e92ffdad17b8bd49418f98
6953a0acfad59379b3e050338bf9f23cfc172ee787
70042dc4512fa3d391c5170cf3aa61e6a638f84342
71a0f1490a20d0211c997b44bc357e1972deab8ae3
72042dc4512fa3d391c5170cf3aa61e6a638f84342
73a0f1490a20d0211c997b44bc357e1972deab8ae3
7453a0acfad59379b3e050338bf9f23cfc172ee787
7584a516841ba77a5b4648de2cd0dfcb30ea46dbb4
7611f6ad8ec52a2984abaafd7c3b516503785c2072
7795cb0bfd2977c761298d9624e4b4d4c72a39974a
78395df8f7c51f007019cb30201c49e884b46b92fa
79c2b7df6201fdd3362399091f0a29550df3505b6a
803a52ce780950d4d969792a2559cd519d7ee8c727
8186f7e437faa5a7fce15d1ddcb9eaeaea377667b8
82a0f1490a20d0211c997b44bc357e1972deab8ae3
833c363836cf4e16666669a25da280a1865c2d2874
844a0a19218e082a343a1b17e5333409af9d98f0f5
8554fd1711209fb1c0781092374132c66e79e2241b
8627d5482eebd075de44389774fce28c69f45c8a75
875c2dd944dde9e08881bef0894fe7b22a5c9c4b06
8813fbd79c3d390e5d6585a21e11ff5ec1970cff0c
8907c342be6e560e7f43842e2e21b774e61d85f047
90395df8f7c51f007019cb30201c49e884b46b92fa
9111f6ad8ec52a2984abaafd7c3b516503785c2072
9284a516841ba77a5b4648de2cd0dfcb30ea46dbb4
937a38d8cbd20d9932ba948efaa364bb62651d5ad4
94e9d71f5ee7c92d6dc9e92ffdad17b8bd49418f98
95d1854cae891ec7b29161ccaf79a24b00c274bdaa
966b0d31c0d563223024da45691584643ac78c96e8
975c10b5b2cd673a0616d529aa5234b12ee7153808
983a52ce780950d4d969792a2559cd519d7ee8c727
9922ea1c649c82946aa6e479e1ffd321e4a318b1b0
100aff024fe4ab0fece4091de044c58c9ae4233383a
10158e6b3a414a1e090dfc6029add0f3555ccba127f
1024dc7c9ec434ed06502767136789763ec11d2c4b7
1038efd86fb78a56a5145ed7739dcb00c78581c5375
10495cb0bfd2977c761298d9624e4b4d4c72a39974a
10551e69892ab49df85c6230ccc57f8e1d1606caccc
106042dc4512fa3d391c5170cf3aa61e6a638f84342
1077a81af3e591ac713f81ea1efe93dcf36157d8376
108516b9783fca517eecbd1d064da2d165310b19759
1094a0a19218e082a343a1b17e5333409af9d98f0f5
11007c342be6e560e7f43842e2e21b774e61d85f047
11186f7e437faa5a7fce15d1ddcb9eaeaea377667b8
11254fd1711209fb1c0781092374132c66e79e2241b
11360ba4b2daa4ed4d070fec06687e249e0e6f9ee45
114d1854cae891ec7b29161ccaf79a24b00c274bdaa
1157a81af3e591ac713f81ea1efe93dcf36157d8376
11653a0acfad59379b3e050338bf9f23cfc172ee787
117042dc4512fa3d391c5170cf3aa61e6a638f84342
118a0f1490a20d0211c997b44bc357e1972deab8ae3
11953a0acfad59379b3e050338bf9f23cfc172ee787
1204a0a19218e082a343a1b17e5333409af9d98f0f5
12107c342be6e560e7f43842e2e21b774e61d85f047
12286f7e437faa5a7fce15d1ddcb9eaeaea377667b8
12354fd1711209fb1c0781092374132c66e79e2241b
124c2b7df6201fdd3362399091f0a29550df3505b6a
125356a192b7913b04c54574d18c28d46e6395428ab
126da4b9237bacccdf19c0760cab7aec4a8359010b0
12777de68daecd823babbb58edb1c8e14d7106e83bb
1281b6453892473a467d07372d45eb05abc2031647a
129ac3478d69a3c81fa62e60f5c3696165a4e5e6ac4
130c1dfd96eea8cc2b62785275bca38ac261256e278
131902ba3cda1883801594b6e1b452790cc53948fda
132fe5dbbcea5ce7e2988b8c69bcfdfde8904aabc1f
1330ade7c2cf97f75d009975f4d720d1fa6c19f4897
134b6589fc6ab0dc82cf12099d1c2d40ab994e8410c
1353bc15c8aae3e4124dd409035f32ea2fd6835efc9
13621606782c65e44cac7afbb90977d8b6f82140e76
```

看了下题目描述猜测这些是哈希值，搜了下`356a192b7913b04c54574d18c28d46e6395428ab`发现是`SHA-1`，附上[免费的转换网站](https://sha1.gromweb.com/?hash=356a192b7913b04c54574d18c28d46e6395428ab)

![2024cqgames2-20](./images/20.webp)

大胆猜测每一行就代表一个字符，flag就藏在里面

然后针对常用的字符做一个彩虹表，查表拼接起来就好了（后来发现只用到了数字、小写字母和`_{}`）

python

```python
1# 哈希值列表
2hashes_string = """356a192b7913b04c54574d18c28d46e6395428ab
3da4b9237bacccdf19c0760cab7aec4a8359010b0
477de68daecd823babbb58edb1c8e14d7106e83bb
51b6453892473a467d07372d45eb05abc2031647a
6ac3478d69a3c81fa62e60f5c3696165a4e5e6ac4
7c1dfd96eea8cc2b62785275bca38ac261256e278
8902ba3cda1883801594b6e1b452790cc53948fda
9fe5dbbcea5ce7e2988b8c69bcfdfde8904aabc1f
100ade7c2cf97f75d009975f4d720d1fa6c19f4897
11b6589fc6ab0dc82cf12099d1c2d40ab994e8410c
123bc15c8aae3e4124dd409035f32ea2fd6835efc9
1321606782c65e44cac7afbb90977d8b6f82140e76
1422ea1c649c82946aa6e479e1ffd321e4a318b1b0
15aff024fe4ab0fece4091de044c58c9ae4233383a
1658e6b3a414a1e090dfc6029add0f3555ccba127f
174dc7c9ec434ed06502767136789763ec11d2c4b7
188efd86fb78a56a5145ed7739dcb00c78581c5375
1995cb0bfd2977c761298d9624e4b4d4c72a39974a
2051e69892ab49df85c6230ccc57f8e1d1606caccc
21042dc4512fa3d391c5170cf3aa61e6a638f84342
227a81af3e591ac713f81ea1efe93dcf36157d8376
23516b9783fca517eecbd1d064da2d165310b19759
244a0a19218e082a343a1b17e5333409af9d98f0f5
2507c342be6e560e7f43842e2e21b774e61d85f047
2686f7e437faa5a7fce15d1ddcb9eaeaea377667b8
2754fd1711209fb1c0781092374132c66e79e2241b
2860ba4b2daa4ed4d070fec06687e249e0e6f9ee45
29d1854cae891ec7b29161ccaf79a24b00c274bdaa
307a81af3e591ac713f81ea1efe93dcf36157d8376
3153a0acfad59379b3e050338bf9f23cfc172ee787
32042dc4512fa3d391c5170cf3aa61e6a638f84342
33a0f1490a20d0211c997b44bc357e1972deab8ae3
3453a0acfad59379b3e050338bf9f23cfc172ee787
354a0a19218e082a343a1b17e5333409af9d98f0f5
3607c342be6e560e7f43842e2e21b774e61d85f047
3786f7e437faa5a7fce15d1ddcb9eaeaea377667b8
3854fd1711209fb1c0781092374132c66e79e2241b
39c2b7df6201fdd3362399091f0a29550df3505b6a
4086f7e437faa5a7fce15d1ddcb9eaeaea377667b8
41a0f1490a20d0211c997b44bc357e1972deab8ae3
423c363836cf4e16666669a25da280a1865c2d2874
434a0a19218e082a343a1b17e5333409af9d98f0f5
4454fd1711209fb1c0781092374132c66e79e2241b
4527d5482eebd075de44389774fce28c69f45c8a75
465c2dd944dde9e08881bef0894fe7b22a5c9c4b06
4713fbd79c3d390e5d6585a21e11ff5ec1970cff0c
4807c342be6e560e7f43842e2e21b774e61d85f047
49395df8f7c51f007019cb30201c49e884b46b92fa
5011f6ad8ec52a2984abaafd7c3b516503785c2072
5184a516841ba77a5b4648de2cd0dfcb30ea46dbb4
527a38d8cbd20d9932ba948efaa364bb62651d5ad4
53e9d71f5ee7c92d6dc9e92ffdad17b8bd49418f98
54d1854cae891ec7b29161ccaf79a24b00c274bdaa
556b0d31c0d563223024da45691584643ac78c96e8
565c10b5b2cd673a0616d529aa5234b12ee7153808
574a0a19218e082a343a1b17e5333409af9d98f0f5
5807c342be6e560e7f43842e2e21b774e61d85f047
5986f7e437faa5a7fce15d1ddcb9eaeaea377667b8
6054fd1711209fb1c0781092374132c66e79e2241b
6160ba4b2daa4ed4d070fec06687e249e0e6f9ee45
6254fd1711209fb1c0781092374132c66e79e2241b
6386f7e437faa5a7fce15d1ddcb9eaeaea377667b8
646b0d31c0d563223024da45691584643ac78c96e8
6558e6b3a414a1e090dfc6029add0f3555ccba127f
6653a0acfad59379b3e050338bf9f23cfc172ee787
6784a516841ba77a5b4648de2cd0dfcb30ea46dbb4
6822ea1c649c82946aa6e479e1ffd321e4a318b1b0
69e9d71f5ee7c92d6dc9e92ffdad17b8bd49418f98
7053a0acfad59379b3e050338bf9f23cfc172ee787
71042dc4512fa3d391c5170cf3aa61e6a638f84342
72a0f1490a20d0211c997b44bc357e1972deab8ae3
73042dc4512fa3d391c5170cf3aa61e6a638f84342
74a0f1490a20d0211c997b44bc357e1972deab8ae3
7553a0acfad59379b3e050338bf9f23cfc172ee787
7684a516841ba77a5b4648de2cd0dfcb30ea46dbb4
7711f6ad8ec52a2984abaafd7c3b516503785c2072
7895cb0bfd2977c761298d9624e4b4d4c72a39974a
79395df8f7c51f007019cb30201c49e884b46b92fa
80c2b7df6201fdd3362399091f0a29550df3505b6a
813a52ce780950d4d969792a2559cd519d7ee8c727
8286f7e437faa5a7fce15d1ddcb9eaeaea377667b8
83a0f1490a20d0211c997b44bc357e1972deab8ae3
843c363836cf4e16666669a25da280a1865c2d2874
854a0a19218e082a343a1b17e5333409af9d98f0f5
8654fd1711209fb1c0781092374132c66e79e2241b
8727d5482eebd075de44389774fce28c69f45c8a75
885c2dd944dde9e08881bef0894fe7b22a5c9c4b06
8913fbd79c3d390e5d6585a21e11ff5ec1970cff0c
9007c342be6e560e7f43842e2e21b774e61d85f047
91395df8f7c51f007019cb30201c49e884b46b92fa
9211f6ad8ec52a2984abaafd7c3b516503785c2072
9384a516841ba77a5b4648de2cd0dfcb30ea46dbb4
947a38d8cbd20d9932ba948efaa364bb62651d5ad4
95e9d71f5ee7c92d6dc9e92ffdad17b8bd49418f98
96d1854cae891ec7b29161ccaf79a24b00c274bdaa
976b0d31c0d563223024da45691584643ac78c96e8
985c10b5b2cd673a0616d529aa5234b12ee7153808
993a52ce780950d4d969792a2559cd519d7ee8c727
10022ea1c649c82946aa6e479e1ffd321e4a318b1b0
101aff024fe4ab0fece4091de044c58c9ae4233383a
10258e6b3a414a1e090dfc6029add0f3555ccba127f
1034dc7c9ec434ed06502767136789763ec11d2c4b7
1048efd86fb78a56a5145ed7739dcb00c78581c5375
10595cb0bfd2977c761298d9624e4b4d4c72a39974a
10651e69892ab49df85c6230ccc57f8e1d1606caccc
107042dc4512fa3d391c5170cf3aa61e6a638f84342
1087a81af3e591ac713f81ea1efe93dcf36157d8376
109516b9783fca517eecbd1d064da2d165310b19759
1104a0a19218e082a343a1b17e5333409af9d98f0f5
11107c342be6e560e7f43842e2e21b774e61d85f047
11286f7e437faa5a7fce15d1ddcb9eaeaea377667b8
11354fd1711209fb1c0781092374132c66e79e2241b
11460ba4b2daa4ed4d070fec06687e249e0e6f9ee45
115d1854cae891ec7b29161ccaf79a24b00c274bdaa
1167a81af3e591ac713f81ea1efe93dcf36157d8376
11753a0acfad59379b3e050338bf9f23cfc172ee787
118042dc4512fa3d391c5170cf3aa61e6a638f84342
119a0f1490a20d0211c997b44bc357e1972deab8ae3
12053a0acfad59379b3e050338bf9f23cfc172ee787
1214a0a19218e082a343a1b17e5333409af9d98f0f5
12207c342be6e560e7f43842e2e21b774e61d85f047
12386f7e437faa5a7fce15d1ddcb9eaeaea377667b8
12454fd1711209fb1c0781092374132c66e79e2241b
125c2b7df6201fdd3362399091f0a29550df3505b6a
126356a192b7913b04c54574d18c28d46e6395428ab
127da4b9237bacccdf19c0760cab7aec4a8359010b0
12877de68daecd823babbb58edb1c8e14d7106e83bb
1291b6453892473a467d07372d45eb05abc2031647a
130ac3478d69a3c81fa62e60f5c3696165a4e5e6ac4
131c1dfd96eea8cc2b62785275bca38ac261256e278
132902ba3cda1883801594b6e1b452790cc53948fda
133fe5dbbcea5ce7e2988b8c69bcfdfde8904aabc1f
1340ade7c2cf97f75d009975f4d720d1fa6c19f4897
135b6589fc6ab0dc82cf12099d1c2d40ab994e8410c
1363bc15c8aae3e4124dd409035f32ea2fd6835efc9
13721606782c65e44cac7afbb90977d8b6f82140e76"""
138
139import hashlib
140
141# 定义字符集
142charset = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()-_=+[]{}\\|;:\'\",.<>/?'
143
144# 创建字符到哈希值的映射
145hash_to_char = {}
146for char in charset:
147    # 计算每个字符的SHA-1哈希值
148    hash_object = hashlib.sha1(char.encode())
149    hex_dig = hash_object.hexdigest()
150    hash_to_char[hex_dig] = char
151
152# 使用splitlines()方法将字符串按行分割成列表
153provided_hashes = hashes_string.splitlines()
154
155result = []
156for hash_value in provided_hashes:
157    # 检查哈希值是否存在于映射中
158    if hash_value in hash_to_char:
159        result.append(hash_to_char[hash_value])
160    else:
161        result.append('⬛') # 不在映射中的哈希值用黑色方块占位
162
163print("".join(result))
```

运行得到结果`1234567890-=qwertyuiopflag{no_is_flag}asdfghjklzxcvbnm,flag{game_cqb_isis_cxyz}.asdfghjklzxcvbnm,.qwertyuiopflag{no_is_flag}1234567890-=`

flag

```
🚩flag{game_cqb_isis_cxyz}
```

# Web

## easy_flask

焚靖秒了

![2024cqgames2-21](./images/21.webp)

flag

```
🚩flag{48ad0cde8345c8b2608933ac4e85147e}
```
