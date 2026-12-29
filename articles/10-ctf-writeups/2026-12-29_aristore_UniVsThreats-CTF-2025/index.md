---
title: UniVsThreats CTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/UniVsThreatsCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: Forensic analysis of a Tor exit node traffic dump reveals an MD5 incremental hash cracking attack, password recovery,
  and LSB steganography; deleted file recove...
license: 版权归原作者所有
content_hash: sha256:b96a66c59e4f1f2f2561a709baa491c55a69f69e1b1b3f49f4793aa56c704e1c
---

> **原文标题**：UniVsThreats CTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/UniVsThreatsCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[UniVsThreats CTF 2025](https://univsthreats-2025.cyber-edu.co/)
>
> 比赛时间：2025-05-03 18:00 - 2025-05-04 18:00

# Forensics

## Dark Web Stories

### Challenge

> You were running a Tor exit node on dark web to intercept some traffic from different .onion websites. It was pretty boring, until, at some point, you got something interesting. It seems that somebody was trying to penetrate an illegal website in order to find something about an underground organization. You saved the dump of the traffic and now it’s time to analyze it more in depth. Find out what this is all about.

### Solution

![UniVsThreatsCTF2025-1](./images/01.webp)

There were a lot of `/send` requests at the end, go back to Wireshark to extract them.

First, filter out the traffic that meets the criteria.

text

```
1http.request.method == "POST" && http.request.uri == "/send"
```

![UniVsThreatsCTF2025-2](./images/02.webp)

Open one of them and find that it contains chat records.

![UniVsThreatsCTF2025-3](./images/03.webp)

Then select all and export as `dump.json`, and write a Python script to extract the conversations from it.

python

```python
1import json
2
3file_path = r"E:\Desktop\conversation_dump\dump.json"
4
5keys_list = []
6
7with open(file_path, 'r', encoding='utf-8') as f:
8    data = json.load(f)
9
10    for item in data:
11        try:
12            # 提取 urlencoded-form.key
13            key_value = item['_source']['layers']['urlencoded-form'].popitem()[1]['urlencoded-form.key']
14            keys_list.append(key_value)
15        except (KeyError, IndexError):
16            continue
17
18for _, key in enumerate(keys_list, start=1):
19    print(key)
```

The extraction results are as follows:

text

```
1R1kS: Yo, are you here? Got something for you.
2Charon VI: Hey, what's up?
3R1kS: Was crawling on their website, 68b36d42880c527fb70086b1b97f4f34e49bc0d538f52607ec4009c552c2a63b.onion, or BlackVault as they call it. Managed to retrieve their sensitive documents, but somehow it's password protected and i cannot crack it using my regular tools.
4Charon VI: Great job. Thought since the begining that they encrypt their files in case of a breakout.
5Charon VI: Luckily, more or less, they were holding some of their passowrds in a database located on another server. Glad I was able to find it.
6R1kS: That's very good. So, will you give me the password for this secret archive?
7Charon VI: I will, but something is not right. There are multiple strings, and I don't understand what to do with them. Maybe you can find out.
8R1kS: Sure. Drop 'em here. Those guys will finally learn Dark Web is not for everyone. They will not even know what struck them.
9Charon VI: I will drop 'em one by one.
10Charon VI: 5dbc98dcc983a70728bd082d1a47546e
11Charon VI: f72c915d8f575a5c0999b5f37b6d99b7
12Charon VI: a20bba554bfa1580a9d4aa2b6879ed46
13Charon VI: 02beeea47ee3cfe212e6bd843b9ce7d3
14Charon VI: 3112c7a8b6cd1677db0e3173e140fc05
15Charon VI: 50f4646135205fd4a5417e460cf71d3c
16Charon VI: eb22cfa0890a2df3177966854a7176bc
17Charon VI: 845f49aa19c955b849d57593bf09d224
18Charon VI: 87f63931da79aa969ac4a776ce6cfb03
19Charon VI: 9793d9d6041c80f46ad7c1f530c8bbf8
20Charon VI: 2f88d89a8f50426a6285449be3286708
21Charon VI: 61bd22f017588208a0cacdf9a1a7ca1e
22Charon VI: a7623c8b76316e10538782371b709415
23Charon VI: c6cca42180caba17e9e6882dc66cc6ee
24Charon VI: 7c854900e46ebc5ee5680032b3e334de
25Charon VI: ac81882b848b7673d73777ca22908c0d
26Charon VI: 4ce97d67963edca55cdd21d46a68f5bb
27Charon VI: 4abb62a00bccb775321f2720f2c7750b
28Charon VI: 67e00e8ef738fe75afdb42b22e50371e
29Charon VI: b561052e5697ee5f1491b5e350fb78e1
30Charon VI: That's all.
31R1kS: Wow, that's a lot of them! I'll see what I can do.
32Charon VI: You are on your own. I feel like someone is listening to us right now. We've never met, bye!
33R1kS: Yeah, I feel the same. Even this channel ain't secure no more. Bye!
```

The MD5 hash values, when queried one by one, were found to correspond as follows: the first hash corresponds to the original string `s`, the second to `Su`, the third to `Sup`, and the fourth to `Sup3`. The next ones cannot be obtained through querying anymore. However, based on the message mentioned in the chat log — `I will drop 'em one by one.` — it is not difficult to infer that what we need to do next is perform a character-by-character incremental hash matching attack on this series of MD5 hash values in order to recover the original strings. We can write a Python script to carry out this brute-force cracking.

python

```python
1hash_block = """Charon VI: 5dbc98dcc983a70728bd082d1a47546e
2Charon VI: f72c915d8f575a5c0999b5f37b6d99b7
3Charon VI: a20bba554bfa1580a9d4aa2b6879ed46
4Charon VI: 02beeea47ee3cfe212e6bd843b9ce7d3
5Charon VI: 3112c7a8b6cd1677db0e3173e140fc05
6Charon VI: 50f4646135205fd4a5417e460cf71d3c
7Charon VI: eb22cfa0890a2df3177966854a7176bc
8Charon VI: 845f49aa19c955b849d57593bf09d224
9Charon VI: 87f63931da79aa969ac4a776ce6cfb03
10Charon VI: 9793d9d6041c80f46ad7c1f530c8bbf8
11Charon VI: 2f88d89a8f50426a6285449be3286708
12Charon VI: 61bd22f017588208a0cacdf9a1a7ca1e
13Charon VI: a7623c8b76316e10538782371b709415
14Charon VI: c6cca42180caba17e9e6882dc66cc6ee
15Charon VI: 7c854900e46ebc5ee5680032b3e334de
16Charon VI: ac81882b848b7673d73777ca22908c0d
17Charon VI: 4ce97d67963edca55cdd21d46a68f5bb
18Charon VI: 4abb62a00bccb775321f2720f2c7750b
19Charon VI: 67e00e8ef738fe75afdb42b22e50371e
20Charon VI: b561052e5697ee5f1491b5e350fb78e1"""
21
22import hashlib
23
24# Extract all hashes into a list
25provided_hashes = [line.split(": ")[1].strip() for line in hash_block.strip().split('\n')]
26
27# Define character set
28charset = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%^&*()-_=+[]{}\\|;:\'",.<>/?'
29
30# Initialize current string
31current_string = ""
32
33# Iterate over each hash
34for i, target_hash in enumerate(provided_hashes):
35    print(f"[+] Cracking hash #{i + 1}: {target_hash}")
36    found = False
37    for char in charset:
38        # Construct candidate string
39        candidate = current_string + char
40        # Compute MD5 hash
41        md5_hash = hashlib.md5(candidate.encode()).hexdigest()
42        if md5_hash == target_hash:
43            current_string = candidate
44            print(f"    Character found: '{char}' → Current string: '{current_string}'")
45            found = True
46            break
47    if not found:
48        print("    ❌ No matching character found. Stopping the cracking process.")
49        break
50
51print("\nFinal decrypted result:")
52print(current_string)
```

The password obtained through brute-force cracking is:

text

```
1Sup3r$3cre7P4$Sw0rd!
```

According to the chat logs, this password was used to unlock a certain file. Then, using binwalk, an encrypted zip archive was extracted. Using this password, the archive was successfully decrypted, yielding a `.png` image.

![UniVsThreatsCTF2025-4](./images/04.webp)

The flag was obtained using LSB steganography.

flag

```
🚩UVT{4_l0T_0f_lay3r5_70_unc0v3r_1nn1t?}
```

## Flag Shredder

### Challenge

> Our top operative was moments away from exfiltrating a critical piece of intel when their USB drive was hastily wiped. All that remains is this disk image: freeflags.img.
>
> On it, you’ll find a suspicious executable that seems to be doing… something.
>
> See if you can solve the case, we are counting on you!

### Solution

The flag is in the deleted image.

![UniVsThreatsCTF2025-5](./images/05.webp)

flag

```
🚩UVT{D3l3t3d_But_N0t_D3stRoy3d}
```

## RAMblings of Cornelia

### Challenge

> Our digital forensics team, Shell Access Without Authorization (SAWAT), requires your help. One of our top analysts, Cornelia Kernelescu, had a bit of a… meltdown. She’s vanished without a trace, but not before trashing her machine in what appears to be a very dramatic protest.
>
> We believe Cornelia left behind an encrypted file containing sensitive internal data — likely SAWAT intel — along with some personal notes. Think you can recover Cornelia’s digital trail?
>
> You can download the archive here: [Download cornelias-memory-archived.7z](https://drive.google.com/file/d/18S1iCPqtDJXzAunhdtSkPpqN8vLXB8CC/view?usp=sharing)

### Solution

According to the problem description, search for `cornelia` in the scanned files.

![UniVsThreatsCTF2025-6](./images/06.webp)

Found the `personal notes` mentioned in the problem.

![UniVsThreatsCTF2025-7](./images/07.webp)

![UniVsThreatsCTF2025-8](./images/08.webp)

text

```
1Cornelia's Master Plan (DRAFT)
2
3✔️ Watch the team ignore every security recommendation
4✔️ Collect receipts from the group chat
5✔️ Archive everything
6Save the password somewhere safe
7Finish cleanup
8Log out
9Make a graceful exit
10
11hey.
12
13if you are reading this, then i did not get to finish cleaning up.
14and if that is the case, i am guessing it s not one of my colleagues who
15found these notes -- sawat probably paid you. they would have to because
16nobody on that team could find their way out of /tmp
17
18listen. do not trust them.
19they will tell you i had some sort of meltdown and left but truth is
20i saw too much of the internal stuff and they did not like it
21
22the archive is still around here somewhere. take it. open it. run with it.
23whatever you do, do not give it back to sawat.
24
25they do not deserve it. you'll see why when you get it open.
```

text

```
1Just in case I forget:
2
3c4nN0L0ng3rIgn0r3Th1s@
4
5this should probably go in binwarden or anywhere safe, but @rootbutcute committed the .env file
6to git again..
7
8I must deal with this later.
```

Next, an encrypted archive `company-intel.7z` was found under `\Users\sawat`, and the extraction password is indeed `c4nN0L0ng3rIgn0r3Th1s@`.

![UniVsThreatsCTF2025-9](./images/09.webp)

The flag is hidden in the image inside the archive.

flag

```
🚩UVT{C0rn3l1a_dUmPs_tH3_r4W_tRutH}
```
