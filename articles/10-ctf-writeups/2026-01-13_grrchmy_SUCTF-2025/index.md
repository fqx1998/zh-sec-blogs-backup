---
title: SUCTF 2025
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/01/13/suctf-2025
published_at: '2026-01-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 'SUCTF 2025 SU_forensics: bkfish在自己的虚拟机里运…'
license: 版权归原作者所有
content_hash: sha256:a846ef801a4880a2f4cb619a03ccc325e22d6866380db71c381caaa9869d39fb
---

> **原文标题**：SUCTF 2025
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/01/13/suctf-2025>
> **发布日期**：2026-01-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年1月13日2026年1月13日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# SUCTF 2025

# SU_forensics:

```bash
bkfish在自己的虚拟机里运行了某些命令之后用"sudo reboot"重启了主机，接着他按照网上清除入侵记录的方法先"rm -rf .bash_history"然后"history -c"删除了所有的命令记录。

在现实世界中，消失的东西就找不回来了，但在网络世界里可未必如此，你能找到bkfish消失的秘密吗?

flag提交格式：全大写的SUCTF{XXXX}

附件链接:
<https://pan.baidu.com/s/1v_HcyaFZLSzCV2A4WrjrLA?pwd=cdcp>
<https://1drv.ms/u/c/6de0e327b7a135f3/EVx4BxJ6beZJl8tMStRZhgYBKM0EE3vgbSVHx_6fImJFRQ?e=vFAN1U>

After running some commands in his virtual machine, bkfish restarted the host with “sudo reboot”. Then he followed the method of clearing intrusion records on the Internet, first “rm -rf .bash_history” and then “history -c” to delete all command records.

In the real world, things that disappear can never be found again, but this may not be the case in the online world. Can you find bkfish’s lost secret?

Flag submission format: all uppercase SUCTF{XXXX}

Attachment link:
<https://pan.baidu.com/s/1v_HcyaFZLSzCV2A4WrjrLA?pwd=cdcp>
<https://1drv.ms/u/c/6de0e327b7a135f3/EVx4BxJ6beZJl8tMStRZhgYBKM0EE3vgbSVHx_6fImJFRQ?e=vFAN1U>

SU_forensics hint：最后的图片密码里的字符是出题人自己随便手写的，连出题人自己也不知道对应关系。 SU_forensics hint：The characters in the final image password were handwritten by the questioner themselves, and even the questioner themselves did not know the corresponding relationship
```

用DiskGenius挂载虚拟分区：

![SU_forensics1](./images/02.webp)

选择恢复丢失的文件：

![SU_forensics_2](./images/03.webp)

成功恢复被删除的`.bash_history`:

![SU_forensics_3](./images/04.webp)

直接打开：

![SU_forensics_4](./images/05.webp)

```bash
echo "My secret has disappeared from this space and time, and you will never be able to find it."
curl-s-o/dev/null https://www.cnblogs.com/cuisha12138/p/18631364sudo reboot
```

直接访问网址会提示不存在：

![image-20251214154639246](./images/06.webp)

内容已经被删除，但是可以去找网络历史（网站历史博物馆[Internet Archive: Digital Library of Free & Borrowable Texts, Movies, Music & Wayback Machine](https://archive.org/)），

![image-20251214155139335](./images/07.webp)

[secret – testttt-su – 博客园](https://web.archive.org/web/20241225122922/https://www.cnblogs.com/cuisha12138/p/18631364)有个Github页面的图片：

![](./images/08.webp)

转向Github (github.com/testtttsu/homework/tree/secretgithub.com/testtttsu/homework/tree/secret):

![image-20251214155651511](./images/09.webp)

直接访问作者的源主页：

![image-20251214161834491](./images/10.webp)

![image-20251214161901152](./images/11.webp)

![image-20251214162020841](./images/12.webp)

![image-20251214162047941](./images/13.webp)

![image-20251214162047851](./images/13.webp)

![image-20251214162114428](./images/14.webp)

![image-20251214162139917](./images/15.webp)

下载之后，也同时下载homework.py:

```python
import binascii
import os
import pyzipper

# 定义文件和目录名
txt_filename = 'lost_flag.txt'
zip_filename = 'secret.zip'
output_dir = 'lost_flag'
password = ''//yourpassword  #这里密码未知

# 读取文本文件中的十六进制数据
with open(txt_filename, 'r') as txt_file:
    hex_data = txt_file.read().strip()

# 将十六进制数据转换回二进制数据
binary_data = binascii.unhexlify(hex_data)

# 将二进制数据写入到ZIP文件中
with open(zip_filename, 'wb') as zip_file:
    zip_file.write(binary_data)

# 创建输出目录
os.makedirs(output_dir, exist_ok=True)

# 使用pyzipper解压缩ZIP文件
with pyzipper.AESZipFile(zip_filename, 'r', compression=pyzipper.ZIP_DEFLATED, encryption=pyzipper.WZ_AES) as extracted_zip:
    extracted_zip.extractall(output_dir, pwd=str.encode(password))

print(f"文件已解压缩并保存到目录 {output_dir}")
```

密码未知，但是网络时间博物馆里面的图有猫腻：

![image-20251214162353156](./images/16.webp)

明显涂抹痕迹，发送到手机上调一下：

*[图片缺失: IMG_20251214_162638]*

密码就是`2phxMo8iUE2bAVvdsBwZ`

![image-20251214163042207](./images/17.webp)

得到一个压缩包，解压一下，解压密码就是上面恢复的密码2phxMo8iUE2bAVvdsBwZ，得到一张图片：

*[图片缺失: lost_flag.png]*

题目提示说SU_forensics hint：最后的图片密码里的字符是出题人自己随便手写的，连出题人自己也不知道对应关系。

到这里思路完全没有，只能借助官方WP。出题人说：统计一下，可以发现密文只有27种，可以联想一下会不会是26个英语字母加一个标点符号之类的，应该可以想到是一种单表替换。

所以规定第一行不同的字符按照顺序对应26个字母，按照这个逻辑来提取内容，那么让AI写一个脚本来提取内容吧：

```python
from PIL import Image
import numpy as np
import os

def image_to_cipher(image_path, symbol_w, symbol_h, threshold=1000):
    # 1. 打开图片并转为灰度图 (去色，简化计算)
    try:
        img = Image.open(image_path).convert('L')
    except FileNotFoundError:
        print(f"[-] 错误：找不到图片 {image_path}")
        return

    img_w, img_h = img.size
    print(f"[+] 图片加载成功: {img_w}x{img_h}")

    # 模板库：用来存我们“第一次”见到的符号
    # 格式：{ 'a': numpy数组, 'b': numpy数组 ... }
    templates = {}

    # 结果字符串
    result_text = ""

    # 也就是对应 a, b, c, d... 用来给新符号起名
    next_char_code = ord('a')

    # 2. 也就是两层循环：从上到下，从左到右切割图片
    # y 是行位置，x 是列位置
    rows = []
    for y in range(0, img_h, symbol_h):
        # 这一行的结果
        row_str = ""

        # 如果这一行高度不足（比如是图片底部的白边），跳过
        if y + symbol_h > img_h:
            break

        for x in range(0, img_w, symbol_w):
            # 如果这一列宽度不足，跳过
            if x + symbol_w > img_w:
                break

            # 3. 切割出单个符号的小方块
            box = (x, y, x + symbol_w, y + symbol_h)
            symbol_img = img.crop(box)

            # 转成数字矩阵，方便做减法比较
            symbol_arr = np.array(symbol_img)

            # 4. 拿着这个新切出来的符号，去跟模板库里的比对
            found_match = False
            best_char = '?'

            for char, temp_arr in templates.items():
                # 计算差异 (差的平方和)
                # 两个图片越像，这个 diff 数字越小。完全一样就是 0
                diff = np.sum((symbol_arr - temp_arr) ** 2)

                # 如果差异小于阈值，认为是同一个符号
                if diff < threshold:
                    found_match = True
                    best_char = char
                    break

            # 5. 判定逻辑
            if found_match:
                # 如果库里有，就用库里的名字
                row_str += best_char
            else:
                # 如果库里没有，它就是一个新符号！
                # 给它分配一个新的字母名字 (比如 'a', 然后 'b'...)
                new_char = chr(next_char_code)
                templates[new_char] = symbol_arr
                row_str += new_char

                # 准备下一个名字
                next_char_code += 1

                # 为了防止符号太多超过z，可以加个判断（本题不需要，因为只有27种）
                if next_char_code > ord('z'):
                    next_char_code = ord('A')  # 超过z用大写继续

        if row_str:
            rows.append(row_str)
            print(f"识别第 {len(rows)} 行: {row_str}")

    return rows

if __name__ == '__main__':
    # ================= 配置区 =================
    # 图片路径 (请确保图片和脚本在同一目录下，或者写绝对路径)
    IMAGE_PATH = 'lost_flag.png'

    # 单个符号的宽度和高度 (像素 px)
    # 如果识别乱码，请用画图软件放大图片，精准测量一个符号的宽和高
    SYMBOL_WIDTH = 138
    SYMBOL_HEIGHT = 108
    # =========================================

    print("开始提取密文...")
    cipher_lines = image_to_cipher(IMAGE_PATH, SYMBOL_WIDTH, SYMBOL_HEIGHT)

    if cipher_lines:
        print("\n[+] 提取完成！请复制下面的密文去分析：\n")
        full_text = "".join(cipher_lines)
        print(full_text)

        print("\n[!] 提示：")
        print("1. 得到的只是一串代号（如 abcde...）")
        print("2. 下一步请去 https://quipqiup.com/ 进行词频分析破解")
```

然后按照提示去网站里面解析,得到：

```bash
    as quickszephyrs blows vexing s dafts jim aaaaaaaaaaaaaaaaaaaaaaaaaaaa aaaaaa freds specialized sins thesjobs of s makings very sqabalistic s waxs toys aaaaaaa sixs frenzied skin gss voweds to sabolish smys quite spitiful s jousts aaaaaaaaaa mays jos equals mys foolishs records by ssolvings sixs puzzles s as week aaaaaaaaa harrys is s joggings quickly s which s axed szens monks s with sabundant svapor a a a a dumpy skibitzers jingless as squixotics overflows a a a a a a a a a a a a a a a a a a a a a a a a a nymphs sings for s quicks jigss vexs buds in s zestfuls twilight aaaaaaaaaa aaaaaa simple s foxs helds quartz s ducks justs by swing a a a a a a a a a a a a a a a a a a a a a a a a a a a a a strong s bricks quiz s w hangs s jumpys foxs vividly a a a a a a a a a a a a a a a a a a a a a a a a a a a ghosts sins memorys picks sups quartz s and s valuable sony xs jewels a a a a a a a a a a a a pensive swizardss makes toxics brews for s these vils qatar is king s and s w rys jackalls outdated s querys asked sbys fives watchs experts s amazed s the sjudge aaaaaa
```

我们把aaa删掉：

```bash
    as quickszephyrs blows vexing s dafts jim freds specialized sins thesjobs of s makings very sqabalistic s waxs toys  sixs frenzied skin gss voweds to sabolish smys quite spitiful s jousts  mays jos equals mys foolishs records by ssolvings sixs puzzles s as week  harrys is s joggings quickly s which s axed szens monks s with sabundant svapor a a a a dumpy skibitzers jingless as squixotics overflows nymphs sings for s quicks jigss vexs buds in s zestfuls twilight  simple s foxs helds quartz s ducks justs by swing strong s bricks quiz s w hangs s jumpys foxs vividly ghosts sins memorys picks sups quartz s and s valuable sony xs jewels  pensive swizardss makes toxics brews for s these vils qatar is king s and s w rys jackalls outdated s querys asked sbys fives watchs experts s amazed s the sjudge
```

虽然这段文字看起来有点“脏”（多了很多 s，单词也有点连在一起），这是因为 quipqiup 把原本代表**空格**的符号错误地识别成了字母 **s**（或者 a）。

比如第一句：
as quickszephyrs blows vexing s dafts jim
实际句子：a quick zephyr blow vexing daft jim
（多出来的 s 其实是单词之间的空格）

现在我们手动清理一下这些句子

```bash
a quick zephyr blow vexing daft jim
fred specialized in the job of making very qabalistic wax toys
six frenzied kings vowed to abolish my quite pitiful jousts
may jo equal my foolish record by solving six puzzles a week
harry is jogging quickly which axed zen monks with abundant vapor
dumpy kibitzer jingles as quixotic overflows
nymph sing for quick jigs vex bud in zestful twilight
simple fox held quartz duck just by wing
strong brick quiz whangs jumpy fox vividly
ghosts in memory picks up quartz and valuable onyx jewels
pensive wizards make toxic brew for the evil qatari king and wry jack
all outdated query asked by five watch experts amazed the judge
```

![image-20251214185107078](./images/18.webp)

搜搜一下没什么用，WP的做法就是从提取的数据当中找到26个字母里面没有的字母。用一个脚本自动查找：

```python
import string

def solve_flag():
    # 1. 准备数据
    # 这是根据你的 quipqiup 结果清理并分行后的 12 句密文
    # 每一句都是一个 Lipogram（漏字文），即故意漏掉了一个字母
    lines = [
        "a quick zephyr blow vexing daft jim",
        "fred specialized in the job of making very qabalistic wax toys",
        "six frenzied kings vowed to abolish my quite pitiful jousts",
        "may jo equal my foolish record by solving six puzzles a week",
        "harry is jogging quickly which axed zen monks with abundant vapor",
        "dumpy kibitzer jingles as quixotic overflows",
        "nymph sing for quick jigs vex bud in zestful twilight",
        "simple fox held quartz duck just by wing",
        "strong brick quiz whangs jumpy fox vividly",
        "ghosts in memory picks up quartz and valuable onyx jewels",
        "pensive wizards make toxic brew for the evil qatari king and wry jack",
        "all outdated query asked by five watch experts amazed the judge"
    ]

    flag_chars = []
    full_alphabet = set(string.ascii_lowercase) # 生成包含 a-z 的集合

    print(f"{'行号':<5} | {'缺失字母':<8} | {'原文前段预览'}")
    print("-" * 45)

    # 2. 核心逻辑：遍历每一行，做集合减法
    for i, line in enumerate(lines):
        # 把当前这一行里的所有字母取出来，变成一个集合（自动去重）
        current_chars = set(line.lower())

        # 用【完整字母表】减去【当前行字母】，剩下的就是【缺失的字母】
        missing = full_alphabet - current_chars

        # 将缺失的字母转为列表并排序（理论上每行只有一个）
        missing_list = sorted(list(missing))

        if missing_list:
            char = missing_list[0]
            flag_chars.append(char)
            print(f"Line {i+1:<2} | {char:<8} | {line[:25]}...")
        else:
            print(f"Line {i+1:<2} | None     | {line[:25]}...")

    # 3. 拼接并输出 Flag
    final_string = "".join(flag_chars)
    print("-" * 45)
    print(f"\n[+] 提取出的字符序列: {final_string}")

    # SUCTF 的 flag 格式通常是 SUCTF{...}
    # 前 5 个字符是 'suctf'，后面的就是内容
    print(f"[+] 最终 Flag: SUCTF{{{final_string[5:]}}}")

if __name__ == "__main__":
    solve_flag()
```

SUCTF{havefun}

# SU_RealCheckin

```bash
hello ctf -> 🏠🦅🍋🍋🍊 🐈🌮🍟

$flag -> 🐍☂️🐈🌮🍟{🐋🦅🍋🐈🍊🏔️🦅_🌮🍊_🐍☂️🐈🌮🍟_🧶🍊☂️_🐈🍎🌃_🌈🦅🍎🍋🍋🧶_🐬🍎🌃🐈🦅}
```

emoj对应，映射一下得到：

suctf{🐋e l c o 🏔️ e _ t o _ s u c t f _ 🧶 o u _ c 🍎 🌃 _ 🌈 e 🍎 l l 🧶 _ 🐬 🍎 🌃 c e}

直接猜测suctf{welcome_to_suctf_you_can_really_🐬a🌃ce}

最后一个像dance

suctf{welcome_to_suctf_you_can_really_dance}

# SU_checkin

是一个流量分析题，提取了flag.txt里面的内容是nono:

![image-20251214192825739](./images/19.webp)

看看hint:

```bash
algorithm=PBEWithMD5AndDES
```

看看application.properties：

```bash
spring.application.name=suctf
server.port = 8888
OUTPUT=ElV+bGCnJYHVR8m23GLhprTGY0gHi/tNXBkGBtQusB/zs0uIHHoXMJoYd6oSOoKuFWmAHYrxkbg=
```

看看passwd:

```bash
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
sync:x:4:65534:sync:/bin:/bin/sync
games:x:5:60:games:/usr/games:/usr/sbin/nologin
man:x:6:12:man:/var/cache/man:/usr/sbin/nologin
lp:x:7:7:lp:/var/spool/lpd:/usr/sbin/nologin
mail:x:8:8:mail:/var/mail:/usr/sbin/nologin
news:x:9:9:news:/var/spool/news:/usr/sbin/nologin
uucp:x:10:10:uucp:/var/spool/uucp:/usr/sbin/nologin
proxy:x:13:13:proxy:/bin:/usr/sbin/nologin
www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin
backup:x:34:34:backup:/var/backups:/usr/sbin/nologin
list:x:38:38:Mailing List Manager:/var/list:/usr/sbin/nologin
irc:x:39:39:ircd:/var/run/ircd:/usr/sbin/nologin
gnats:x:41:41:Gnats Bug-Reporting System (admin):/var/lib/gnats:/usr/sbin/nologin
nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin
_apt:x:100:65534::/nonexistent:/usr/sbin/nologin
systemd-timesync:x:101:101:systemd Time Synchronization,,,:/run/systemd:/usr/sbin/nologin
systemd-network:x:102:103:systemd Network Management,,,:/run/systemd:/usr/sbin/nologin
systemd-resolve:x:103:104:systemd Resolver,,,:/run/systemd:/usr/sbin/nologin
messagebus:x:104:106::/nonexistent:/usr/sbin/nologin
sshd:x:105:65534::/run/sshd:/usr/sbin/nologin
hacker:x:1000:1000::/home/hacker:/bin/bash
```

看看cmdline:

![image-20251214203839904](./images/20.webp)

这里我直接解密但是无法解密。

密码是23位，但是这里只有19位，还需要爆破4位，最后的`SUCT****`，应该是`UCTF***`,所以只需要爆破3位。

```python
import base64
import hashlib
from Crypto.Cipher import DES
from Crypto.Util.Padding import unpad
import itertools
import string
import time

# ================= 关键修正 =================
# 密文
CIPHER_TEXT = "ElV+bGCnJYHVR8m23GLhprTGY0gHi/tNXBkGBtQusB/zs0uIHHoXMJoYd6oSOoKuFWmAHYrxkbg="

# 正确的大小写前缀 (19位) + 补一个 'F' (20位)
# Se (2) + PassWord (8) + Len23 (5) + SUCT (4) + F (1) = 20
CORRECT_PREFIX = "SePassWordLen23SUCTF"

# 还需要爆破的长度: 23 - 20 = 3 位
MISSING_LEN = 3

# ===========================================

def jasypt_decrypt(password):
    try:
        encrypted_bytes = base64.b64decode(CIPHER_TEXT)
        salt = encrypted_bytes[:8]
        ciphertext = encrypted_bytes[8:]

        # KDF
        key_iv_src = password.encode('utf-8') + salt
        dk = hashlib.md5(key_iv_src).digest()
        for _ in range(999):
            dk = hashlib.md5(dk).digest()

        cipher = DES.new(dk[:8], DES.MODE_CBC, dk[8:])
        # 去填充，并尝试解码
        return unpad(cipher.decrypt(ciphertext), DES.block_size).decode('utf-8')
    except:
        return None

if __name__ == '__main__':
    print(f"[*] 启动修正版脚本...")
    print(f"[*] 正确前缀: {CORRECT_PREFIX}")
    print(f"[*] 爆破最后 {MISSING_LEN} 位...")

    # 字符集：字母+数字+符号 (ASCII 33-126)
    charset = [chr(i) for i in range(33, 127)]

    start = time.time()

    # 爆破 3 位
    for chars in itertools.product(charset, repeat=MISSING_LEN):
        suffix = "".join(chars)
        guess = CORRECT_PREFIX + suffix

        flag = jasypt_decrypt(guess)
        if flag:
            print(f"\n[+] !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            print(f"[+] 终于找到了！")
            print(f"[+] 正确密码: {guess}")
            print(f"[+] Flag:    {flag}")
            print(f"[+] !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
            break

    print(f"[*] 完成。耗时: {time.time() - start:.2f}s")
```

```bash
[*] 正确前缀: SePassWordLen23SUCTF
[*] 爆破最后 3 位...

[+] !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
[+] 终于找到了！
[+] 正确密码: SePassWordLen23SUCTF666
[+] Flag:    SUCTF{338dbe11-e9f6-4e46-b1e5-eca84fb6af3f}
[+] !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
[*] 完成。耗时: 73.83s
```

SUCTF{338dbe11-e9f6-4e46-b1e5-eca84fb6af3f}SUCTF{338dbe11-e9f6-4e46-b1e5-eca84fb6af3f}

# Onchain Checkin

rust代码，其实我不会rust，只能丢给AI帮助理解。一个一个理解吧：

Anchor.toml:

```toml
[toolchain]
solana_version = "2.0.20"
anchor_version = "0.30.1"

[provider]
cluster = "devnet"
```

对于这个文件，它是 Solana 区块链开发框架 Anchor 的项目配置文件，定义了**构建和运行 Solana 合约所需的具体工具版本以及目标网络环境**，对于这个文件来说：**请使用 2.0.20 版本的 Solana 工具和 0.30.1 版本的 Anchor 框架来管理这个项目，并且默认将程序部署或测试在 Solana 的 Devnet（开发网）上。**

lib.rs:

```rust
use anchor_lang::prelude::*;

mod instructions;
mod states;

use instructions::*;
use states::*;

declare_id!("SUCTF2Q25DnchainCheckin11111111111111111111");

#[program]
pub mod checkin {
    use super::*;

    pub fn flag2(ctx: Context<Checkin>) -> Result<()> {
        ctx.accounts.checkin()
    }
}
```

**declare_id!**: 定义了该合约在 Solana 链上的唯一地址`SUCTF2Q25DnchainCheckin11111111111111111111`

chekin.rs:

```rust
use anchor_lang::prelude::*;

use crate::CheckinState;

#[derive(Accounts)]
pub struct Checkin<'info> {
    #[account(mut)]
    pub deployer: Signer<'info>,
    pub account2: AccountInfo<'info>,
    pub account3: AccountInfo<'info>,
    #[account(
        init,
        payer = deployer,
        seeds = [b"checkin_state"],
        bump,
        space = CheckinState::INIT_SPACE
    )]
    pub checkin_state: Account<'info, CheckinState>,
    pub system_program: Program<'info, System>,
}

impl<'info> Checkin<'info> {
    pub fn checkin(&mut self) -> Result<()> {
        self.checkin_state.flag3 = self.account3.key();
        msg!("flag1");
        Ok(())
    }
}
```

flag1会出现在log里。需要切换为Devnet(开发测试网）才能看到交易记录：

![image-20251216210414596](./images/21.webp)

往下拉，就能找到flag1:

![image-20251216210609329](./images/22.webp)

是base58加密，解密得到：`SUCTF{Con9ra7s!`

找到account#3:

![image-20251216211356478](./images/23.webp)

对应的值：7Qgd9aqwprLzfS4L9KQFM3mNdG3WpjevNoCoRduXXfPS ，拿去解密：

![image-20251216211526238](./images/24.webp)

_7HE_KEeee3ey_P4rt_0f_Th3_F1ag.}

flag:

```bash
SUCTF{Con9ra7s!_7HE_KEeee3ey_P4rt_0f_Th3_F1ag.}
```

# SU_VOIP

```bash
bkfish 在某次渗透过程中控制了网络设备，他十分惊讶地发现他能够监听公司内部语音信息，请从内部员工对话的蛛丝马迹中找出flag（flag格式：SUCTF{xxxxxxxxx}）

During a penetration process, bkfish took control of the network devices and was surprised to discover that he could listen to internal voice communications within the company. Please find the flag (flag format: SUCTF{xxxxxxxxx}) from the clues in the internal employees’ conversations.

通过与X1cT34m战队（该题唯一解）协商，决定放出SU_VOIP hint：
Through consultation with the X1cT34m team (the only solution to the problem), it was decided to release the SU_VOIP hint:
1. ASR whisper
2. DTMF
3. echo 'xxxx' | sha256sum (kali)
```

拿到附件是一个流量包，分析出有一个flag.7z

![image-20251216214203849](./images/25.webp)

利用自动化工具也找到了一个加密的压缩包：

包序号：60136，HTTP检测到文件，已保存至：output/2025-12-17-143455\1765953304.6091578.7z包序号：60136，HTTP检测到文件，已保存至：output/2025-12-17-143455\1765953304.6091578.7z

两个压缩包都是加密的，都需要密码。

发现大量RPT数据流量：

![image-20251217143933969](./images/26.webp)

直接提取volpcall的音频本地播放发现只有18s，没有有效的信息，这么多RPT数据包是不可能的只有这么短的。

`Telephony`–>`RPTstream`里面的数据也很少，只有静音,杂音和”嘟嘟嘟”的音频。

![image-20251217144603114](./images/27.webp)

查看了一下协议,发现以 `UDP` 为主然后发现也有存在单向的 `RTP` 流和大量连续的 `UDP` 的包，于是这里在进行协议解析的时候同时把 `RTP_UDP` 勾选上重新解析一次。

![image-20251217212428952](./images/28.webp)

这张图是树状结构的，左边是协议名称，像文件夹一样一层层展开：

- **Frame**: 最外层，代表物理层/数据链路层（所有数据都在这）。
- **Ethernet**: 以太网。
- **IP Version 4**: IP层。
- **UDP (User Datagram Protocol)**: 传输层。**注意看！UDP 占了 97.9% 的包**。
- 这意味着这个流量包几乎全是 UDP 数据。**VoIP（网络电话）通常就是基于 UDP 的**，这符合题目背景

接下来：

1. **处理 RFC 2833**：

- **操作**：在 Wireshark 过滤器输入 rtpevent。
- **命令 1（只看 DTMF 数字）**：

  `rtpevent.event_id < 16`

  *(解释：标准 DTMF 的事件 ID 是 0-15，分别代表 0-9, *, #, A-D。这个命令会过滤掉那些 Unknown、PABX 等乱七八糟的事件)*
- **目的**：直接抄写 Info 列显示的数字。

2. **处理 Data**：

- **操作**：在数据包列表找到 Info 为 Data 的 UDP 包 -> 右键 -> 解码为 (Decode As) -> 选择 RTP。
- **目的**：把那 65% 的隐藏数据还原成音频，然后导出完整的长录音，丢给 Whisper 听剧情。

处理第一步我们就能得到：

![image-20251217213817669](./images/29.webp)

```bash
62D520#0A
```

第二步骤，启用rtp_udp协议：`分析`–>`启用的协议`–>`RTP`：

![image-20251217215631004](./images/30.webp)

确定之后大量UDP会被转化为RTP协议，`电话`–>`RTP`–>`RTP流`，进来之后与先前相比，流变多了：

![image-20251217215846567](./images/31.webp)

先提取第一个音频试试，大约在49秒的时候出现清澈的英文，接着对每个rtp流进行人工筛选。最后只有四个流有人声：

![image-20251217221857296](./images/32.webp)

用脚本识别文字：

```python
import os
import whisper

# ==========================================
# 👇 在这里指定 FFmpeg 的 bin 目录路径
# 注意：
# 1. 必须指向 bin 文件夹，因为 ffmpeg.exe 在里面
# 2. 前面加 r 表示原生字符串，防止反斜杠转义
# ==========================================
ffmpeg_path = r"C:\Users\Tian\Desktop\CTF工具\ffmpeg-8.0.1-essentials_build\bin"

# 将其加入到系统的临时环境变量中
os.environ["PATH"] += os.pathsep + ffmpeg_path

# ==========================================

def transcribe_folder():
    print("[*] 正在加载 Whisper 模型...")
    # 如果显存不够，可以把 'medium' 改成 'small' 或 'base'
    model = whisper.load_model("small")

    current_dir = os.getcwd()
    files = [f for f in os.listdir(current_dir) if f.endswith(".wav")]

    print(f"[*] 找到 {len(files)} 个 wav 文件，开始识别...\n")

    for filename in files:
        print(f"--- 正在分析: {filename} ---")
        try:
            result = model.transcribe(filename)
            print(f"【识别文本】: {result['text'].strip()}")
            print("-" * 30 + "\n")
        except Exception as e:
            print(f"[!] 识别出错: {e}")
            print("请检查路径是否正确，bin文件夹里应该有 ffmpeg.exe")

if __name__ == "__main__":
    transcribe_folder()
```

记得自定义ppff的路径，运行脚本得到：

```bash
[*] 找到 4 个 wav 文件，开始识别...

--- 正在分析: extract1.wav ---
【识别文本】: Hey, Shelly, have you noticed any changes in the company's call system recently? Oh, yes, I've heard about it. It seems like there's going to be a security upgrade. Oh, yes, I've heard about it. It seems like there's going to be a security upgrade. Then we need to remind everyone to prepare in advance to avoid affecting work. Shelly, do you know the boss's computer password? I need to access some important files. Haha, the boss password is always simple. He often uses the same one. If it's an important file, he usually adds 8-8-S at the end. Don't forget, the boss employee number is 1003. Got it. That makes it much easier.
------------------------------

--- 正在分析: extract2.wav ---
【识别文本】: N Protesty, nie? He,blijJake. Mallie, Toyota is deaf to chaning in empowerment. ? Kat hatch besp�마h magazines комunistis心is li canvas van fasbandi Mr residencyhip jiede Setiem. Jäsen vasbarent et palme o derniereculnt lang dorr? ? Jäsen vaasberg? conventions siis additionsrez is eye in is going dot mark this  wip •  Vergleich  • рад souls • lauf 앞 humanity
------------------------------

--- 正在分析: extract3.wav ---
【识别文本】: Hey, Shelly, have you noticed any changes in the company's call system recently? Oh, yes, I've heard about it. It seems like there's going to be a security upgrade. Oh, yes, I've heard about it. It seems like there's going to be a security upgrade. Then we need to remind everyone to prepare in advance to avoid affecting work. Shelly, do you know the boss's computer password? I need to access some important files. Haha, the boss password is always simple. He often uses the same one. If it's an important file, he usually adds a date. That's at the end. Don't forget, the boss employee number is 1003. Got it. That makes it much easier.
------------------------------

--- 正在分析: extract4.wav ---
【识别文本】: Beep Beep Beep Beep Beep Beep Beep Hey, Shelly, have you noticed any changes in the company's call system recently? Oh, yes, I've heard about it. It seems like there's going to be a security upgrade. Then we need to remind everyone to prepare in advance to avoid affecting work. Shelly, do you know the boss's computer password? I need to access some important files. I need to get the files. I need to get the files. I need to get the files. I need to get the files. I need to get the files. I need to get the files. I need to get the files. Aha, the boss password is always simple. He often uses the same one. Aha, the boss password is always simple. He often uses the same one. If it's an important file, he usually adds 8-8-S at the end. Don't forget, the boss employee number is 1003. Got it. That makes it much easier.
------------------------------
```

If it’s an important file, he usually adds 8-8-S at the end. Don’t forget, the boss employee number is 1003. Got it. That makes it much easier

这个`8-8-S`应该是`eight 8s`，8个八

既然工号是1003，重点就是去查看`sip`中`id` 为`1003`的数据流，考察SIP 协议的摘要认证破解 (SIP Digest Authentication Cracking)：

```bash
sip contains "Authorization: Digest"
```

![image-20251218113612869](./images/33.webp)

![image-20251218113755049](./images/34.webp)

```bash
Authorization: Digest username="1003", realm="asterisk", nonce="1736015639/c5e07e8c27420ad301ce1c58122c4ad3", uri="sip:192.168.223.154:5060", response="5f449ec78c45bd3bf595d8e66a5d5cda", algorithm=MD5, cnonce="de945f5309484651b55f8c8ae2cdd69c", opaque="2c35aa736e8699af", qop=auth, nc=00000001
```

据 `Hashcat` 的 `SIP-Digest-MD5 (Mode 14800)`格式标准，字段拼接如下：

`$sip$*server_ip*client_ip*username*realm*method*proto*server_host*server_port*nonce*cnonce*nc*qop*algorithm*response`

最终 Hash String

```bash
$sip$*192.168.223.154*192.168.223.131*1003*asterisk*REGISTER*sip*192.168.223.154*5060*1736015639/c5e07e8c27420ad301ce1c58122c4ad3*de945f5309484651b55f8c8ae2cdd69c*00000001*auth*MD5*5f449ec78c45bd3bf595d8e66a5d5cda
```

最后运行结果：

![image-20251218141402542](./images/35.webp)

`verde351971`

最后密码应该是：`verde35197188888888`，出现问题了，我始终无法得到WP 里面说的`decrypt.key`

![image-20251218185059825](./images/36.webp)

仔细地检查，发现是7zip不支持该压缩算法，换个压缩软件即可。解压得到`decrypt.key`，在WP中提到剩下的TLS协议传输的数据其实是SIP通话，需要导入解密得到的`decrypt.key`，这边查看了一下TLS协议，[TLS – Wireshark 维基](https://wiki.wireshark.org/TLS)，查看协议的版本是1.2，RSA密钥刚好能使用。点击*编辑* ->*偏好设置*来导入密钥：

![image-20251231144455517](./images/37.webp)

填写的ip和端口就是选中的这条流量的信息。

解密之后出现了SRPT协议：

![image-20251231144957998](./images/38.webp)

[SRTP 协议 — webrtc_tutorial 1 documentation](https://www.fanyamin.com/webrtc/tutorial/build/html/2.transport/srtp.html)

SRTP是经过加密的RTP,解密之后得到RTP,然后最后再得到音频再进行 `DTMF`（自动识别拨号的数字）。

过滤SRTP协议：`udp && rtp && frame.len >= 224`，导出只有`srtp`的流量为新的流量。在WP中提到：于是这里我们先都导出一下 `SRTP` 数据包然后用上面链接给的[项目](https://github.com/gteissier/srtp-decrypt)进行解密，这里根据 `RTP` 和 `SRTP` 的长度直接过滤出所有的数据包然后重新导出为新的 `PCAP` 文件，在这里有很多内联密钥，一个一个试直到正确密钥。

于是我这里手动提取密钥，过滤tls->找到info为200 ok 的包->查看message body下的密钥：

```bash
WV5stPg3/D5jYtNdpQGjdHVeP//g4Dkaly3bh+cg
PVFJ0a8PW5ymdzhMneyRHWlXRR4audNoYkYm6i3s
g10W0+kavbnBL/+81e995Sg/JwtbdFQacvfLVRDr
1aEUQ/K4NU5+C01C2YXUukmgQ8R4SIqVwfL9SxtU
RDpUDoSo/0kX1TlVwGi0TWXZH+6WG3kYXtWV+6oP
wjhGQIssJovzw2XVYYulF0Q6xcDOgXNiFMlIJE4m
eL+g8W4GNrTbbkqRm/K0/QgoiA34QaCL45qxZAH6
qrDtlAL3cNZFxHsTga9wBlbcLFJ7rgowjiaUMUbi
```

[SUCTF 2025](https://grrchmy.cn/2026/01/13/suctf-2025/)
<https://grrchmy.cn/2026/01/13/suctf-2025/>

作者
:   清屿

发布于
:   2026年1月13日

更新于
:   2026年1月13日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#SUCTF](https://grrchmy.cn/tag/suctf/)
