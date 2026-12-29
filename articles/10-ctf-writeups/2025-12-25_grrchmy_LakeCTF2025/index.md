---
title: LakeCTF2025
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2025/12/25/lakectf2025
published_at: '2025-12-25'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: LakeCTF2025 Wordler 人工猜词是不可能的，组合太多了。 感觉可…
license: 版权归原作者所有
content_hash: sha256:f8859b114f1680729e1b6a53e6a94d1af0c96effc9b2dacbff6f2049e83890db
---

> **原文标题**：LakeCTF2025
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2025/12/25/lakectf2025>
> **发布日期**：2025-12-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2025年12月25日2025年12月25日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

# LakeCTF2025

# Wordler

人工猜词是不可能的，组合太多了。

![image.png](https://grrchmy.cn/2025/12/25/lakectf2025/image.png)

感觉可以用脚本枚举？但是感觉不太可能

而且尝试次数很少。想直接手动枚举，但是只给6次机会，之后自动结束。。。

```python
from pwn import *
import re
import time
import random
from collections import Counter

# ================= 配置区域 =================
HOST = 'chall.polygl0ts.ch'
PORT = 6052
WORD_FILE = 'word_list.txt'

# ===========================================

def load_words(filename):
    print(f"[*] 正在读取字典 {filename} ...")
    words = set()
    # 补充极高频词，防止字典缺失导致死局
    common_backups = ['a', 'i', 'the', 'and', 'for', 'are', 'but', 'not', 'you', 'all', 'any', 'can', 'had', 'her',
                      'was', 'one', 'has', 'him', 'his', 'how', 'man', 'new', 'now', 'old', 'see', 'two', 'way', 'who',
                      'boy', 'did', 'its', 'let', 'put', 'say', 'she', 'too', 'use']
    for w in common_backups: words.add(w)
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                w = line.strip().lower()
                if w.isalpha(): words.add(w)
    except FileNotFoundError:
        print(f"[-] 错误：找不到 {filename}")
        exit()
    return list(words)

def get_grouped_words(words):
    grouped = {}
    for w in words:
        l = len(w)
        if l not in grouped: grouped[l] = []
        grouped[l].append(w)
    return grouped

def get_best_guess(candidates):
    # 简单的频率分析，选出包含最多高频字母的词
    if not candidates: return None
    counts = Counter("".join(candidates))
    best_word = max(candidates, key=lambda w: sum(counts[c] for c in set(w)))
    return best_word

def filter_candidates(candidates, guess_word, feedback_str):
    new_candidates = []
    guess_word = guess_word.lower()
    for word in candidates:
        word = word.lower()
        match = True
        for i, (char, color) in enumerate(zip(guess_word, feedback_str)):
            if color == 'G':
                if word[i] != char: match = False; break
            elif color == 'Y':
                if char not in word: match = False; break
                if word[i] == char: match = False; break
            elif color == '-':
                if word[i] == char: match = False; break
        if match: new_candidates.append(word)
    return new_candidates

def parse_ansi_feedback(raw_bytes):
    raw_str = raw_bytes.decode(errors='ignore')
    matches = re.findall(r'\\x1b\\[(\\d+)[;0-9]*m([a-zA-Z])', raw_str)
    if not matches: return None
    feedback_full = ""
    for code, char in matches:
        # 兼容常见绿色(92,32) 黄色(93,33)
        if code in ['92', '32']:
            feedback_full += 'G'
        elif code in ['93', '33']:
            feedback_full += 'Y'
        else:
            feedback_full += '-'
    return feedback_full

def solve():
    context.log_level = 'critical'  # 彻底静音，只看关键输出
    all_words = load_words(WORD_FILE)
    word_db = get_grouped_words(all_words)
    print(f"[*] 字典加载完毕，包含 {len(all_words)} 个单词。")
    print("[*] 开始全自动冲刺，请耐心等待 Flag 出现...")

    attempt_count = 0
    while True:
        attempt_count += 1
        try:
            r = remote(HOST, PORT)

            # 1. 结构解析
            r.recvuntil(b'Structure:')
            raw_struct = r.recvline().decode().strip()
            clean_struct = re.sub(r'\\x1b\\[[0-9;]*m', '', raw_struct)
            parts = clean_struct.replace('_', ' ').split()
            word_lengths = [len(p) for p in parts if len(p) > 0]

            # 2. 初始化候选 (带备份)
            slots = []
            full_slots_backup = []  # 永远保存完整的字典，以备不时之需
            possible = True
            for l in word_lengths:
                if l not in word_db:
                    # 如果字典真没有这个长度的词，只能随便填个占位符防止报错
                    # 比如填 'a'*l，虽然肯定错，但能混过格式检查
                    dummy = ['a' * l]
                    slots.append(dummy)
                    full_slots_backup.append(dummy)
                else:
                    slots.append(word_db[l][:])
                    full_slots_backup.append(word_db[l][:])

            print(f"[{attempt_count}] 新挑战: 长度 {word_lengths}", end="\\r")  # 只在同一行刷新

            # 3. 游戏开始 (6回合)
            for step in range(1, 8):
                try:
                    prompt = r.recvuntil(b'Your guess:', timeout=2)
                    if b'Your guess' not in prompt:
                        # 收到非猜测提示，可能是 Flag！
                        res = r.recvall().decode()
                        if "flag" in res.lower() or "ctf" in res.lower() or "{" in res:
                            print(f"\\n\\n[!!!] 成功了！Flag 在这里:\\n{res}\\n")
                            return
                        break
                except:
                    break

                # 生成猜测
                current_guess = []
                for idx, s in enumerate(slots):
                    best = get_best_guess(s)
                    if not best:
                        # 【救命机制】如果候选列表空了，说明之前过滤错了。
                        # 此时不要放弃，从原始大字典里随便拿一个词来"盲猜"。
                        # 这样既能保住连接，又能万一蒙对几个字母。
                        best = random.choice(full_slots_backup[idx])
                        # 顺便把候选列表重置回全量，给它改过自新的机会
                        slots[idx] = full_slots_backup[idx][:]
                    current_guess.append(best)

                guess_str = "".join(current_guess)
                r.sendline(guess_str.encode())

                # 接收反馈
                response_line = r.recvline()
                feedback_all = parse_ansi_feedback(response_line)

                if not feedback_all or len(feedback_all) != sum(word_lengths):
                    # 可能赢了，或者出错了，检查一下
                    rest = r.recvall().decode()
                    if "flag" in rest.lower() or "{" in rest:
                        print(f"\\n\\n[!!!] 成功了！Flag 在这里:\\n{rest}\\n")
                        return
                    break

                # 更新候选
                cursor = 0
                for i, length in enumerate(word_lengths):
                    fb_part = feedback_all[cursor: cursor + length]
                    cursor += length

                    old_len = len(slots[i])
                    slots[i] = filter_candidates(slots[i], current_guess[i], fb_part)

                    # 如果过滤太狠导致变成0了，触发下一轮的【救命机制】
                    if len(slots[i]) == 0:
                        pass

            r.close()

        except Exception:
            # 默默重连，不打印烦人的报错
            try:
                r.close()
            except:
                pass
            time.sleep(0.5)

if __name__ == '__main__':
    solve()
```

![image.png](https://grrchmy.cn/2025/12/25/lakectf2025/image.png)

```python
[!!!] 成功了！Flag 在这里:
You win! Heres the flag: EPFL{5CR1P71NG_15_CH34T1NG}
```

# zipbomb

```python
import zipfile
import os
import glob

# 这里的名字可以改成你最外层那个zip文件的名字，或者让脚本自动找
# 建议先把最外层的zip解压一次，把里面的那个zip和脚本放在同一个文件夹下运行

def unwrap_bomb():
    step = 0
    while True:
        # 查找当前目录下的所有 .zip 文件
        zip_files = glob.glob("*.zip")

        if not zip_files:
            print("没有发现更多压缩包，已到达底部！")
            # 此时查看最后剩下的文件
            print("当前目录文件:", os.listdir('.'))
            break

        # 假设每次只有一个zip文件
        current_zip = zip_files[0]
        step += 1
        print(f"[{step}] 正在解压: {current_zip}")

        try:
            with zipfile.ZipFile(current_zip, 'r') as zf:
                # 提取所有文件到当前目录
                zf.extractall('.')

                # 可选：读取并打印 txt 文件的内容（防止 flag 藏在 txt 里）
                # 大多数时候 txt 是垃圾数据，但为了保险可以看一眼开头
                for file_in_zip in zf.namelist():
                    if file_in_zip.endswith('.txt'):
                        with open(file_in_zip, 'r', encoding='utf-8', errors='ignore') as f:
                            content = f.read()
                            # 如果内容包含 'flag' 或者 'ctf'，就打印出来
                            if 'flag' in content.lower() or 'ctf' in content.lower():
                                print(f"\\n[!] 在 {file_in_zip} 中发现线索: {content}\\n")
                            # 如果你想看每个txt的内容，取消下面这行的注释（可能会刷屏）
                            # print(f"{file_in_zip}: {content[:50]}...")

            # 删除旧的压缩包，防止堆积
            os.remove(current_zip)

            # 删除旧的文本文件（可选，保持目录干净）
            # 注意：如果最后一层flag在txt里，不要在循环结束前全删了
            # 这里建议先不删 txt，或者只删旧的。
            # 简单的做法是：解压完一个就把旧的zip删掉，txt留着或覆盖。

        except Exception as e:
            print(f"解压出错: {e}")
            break

if __name__ == "__main__":
    unwrap_bomb()
```

上面这个脚本能直接解压到最底层，py文件放在和最外层压缩包同意路径。

用下面的脚本搜索flag.txt或者也可以直接手动搜：

```python
import os

def find_flag():
    # 获取当前目录下的所有文件
    files = [f for f in os.listdir('.') if f.endswith('.txt')]

    print(f"正在扫描 {len(files)} 个文本文件...")

    for file in files:
        try:
            with open(file, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                # LakeCTF 的 flag 格式通常包含 EPFL 或者 Lake
                # 也可以搜 "{"
                if "EPFL" in content or "Lake" in content or "flag{" in content:
                    print(f"\\n[!!!] 找到了！在文件 [{file}] 中:")
                    print(f"内容: {content}")
        except Exception as e:
            pass

if __name__ == "__main__":
    find_flag()
```

![image.png](https://grrchmy.cn/2025/12/25/lakectf2025/image.png)

内容: EPFL{m4yb3_TH3_r3A1_r4M_15_th3_Fr13nd5_w3_m4d3_410ng_th3_w4y}

[LakeCTF2025](https://grrchmy.cn/2025/12/25/lakectf2025/)
<https://grrchmy.cn/2025/12/25/lakectf2025/>

作者
:   清屿

发布于
:   2025年12月25日

更新于
:   2025年12月25日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#LakeCTF](https://grrchmy.cn/tag/lakectf/)
