---
title: 2025 RCTF - Misc - WriteUp
author: 2hi5hu
blog_name: 2hi5hu's Blog
blog_url: https://2hi5hu.cn/
source_url: https://2hi5hu.cn/posts/rctf-2025
published_at: '2025-11-19'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 很不错的一次竞赛体验，最终咱SU取得了第五名的好名次，虽然有点可惜没有拿到前三（甚至夺冠），但也不赖，下次分站赛继续努力qwq 这次Misc题的难度还是偏中等的，在48小时的鏖战中，顺利解决了90%的题目，差一道dc bot实在是超纲了不太会，区块链也是最后熬夜拷打ai整出来的，也是十分不易，希望下次能有更好的表现吧~...
license: 版权归原作者所有
content_hash: sha256:f96aad9ec4521b661fd59c2df7ab3f2804cb515bff9b0c27b5d099953f3fa042
---

> **原文标题**：2025 RCTF - Misc - WriteUp
> **作者 / 博客**：2hi5hu（[2hi5hu's Blog](https://2hi5hu.cn/)）
> **原文链接**：<https://2hi5hu.cn/posts/rctf-2025>
> **发布日期**：2025-11-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

很不错的一次竞赛体验，最终咱SU取得了第五名的好名次，虽然有点可惜没有拿到前三（甚至夺冠），但也不赖，下次分站赛继续努力qwq
这次Misc题的难度还是偏中等的，在48小时的鏖战中，顺利解决了90%的题目，差一道dc bot实在是超纲了不太会，区块链也是最后熬夜拷打ai整出来的，也是十分不易，希望下次能有更好的表现吧~
很不错的一次竞赛体验，最终咱SU取得了第五名的好名次，虽然有点可惜没有拿到前三（甚至夺冠），但也不赖，下次分站赛继续努力qwq
这次Misc题的难度还是偏中等的，在48小时的鏖战中，顺利解决了90%的题目，差一道dc bot实在是超纲了不太会，区块链也是最后熬夜拷打ai整出来的，也是十分不易，希望下次能有更好的表现吧~

## Speak Softly Love

### 知识点省流

Web取证

### WP

网络取证题

第一问

根据视频的信息，直接在youtube里搜关键词快速定位到了这个视频，答案为8ssDGBTssUI

![c236516a-b46e-4d43-affc-8c54251ad870](./images/01.webp)

第二问

视频介绍里，提到了这个项目的网站

![9cb87b3a-d7d3-4dcf-820c-21083150f8e2](./images/02.webp)

进网站可以看到有对应的项目仓库，装个svn的gui工具

![92496f35-758e-467c-bc61-ab4899a81ffa](./images/03.webp)

访问仓库，可以看到有若干版本

![81b0b99b-ac14-4804-a8a7-bb046a0d3e15](./images/04.webp)

在v0.9里找到soft error相关的记录，发现revision是178，所以答案是r178（gpt告诉我的格式）

![913556a8-4b3b-427f-a2d1-a8f4a40eda33](./images/05.webp)

第三问

在网站里可以快速定位到作者的个人官网https://mateusz.viste.fr/

在最下面可以找到

![e0ccd6a1-1cb9-4fda-8708-71329c96f77e](./images/06.webp)

答案是https://mateusz.viste.fr/mateusz.ogg

第四问

个人主页里提到了有一个gopher空间，访问进去可以找到捐赠链接

![01ecc4a1-629a-484a-8dc3-a73bd2d13842](./images/07.webp)

或者直接搜关键词也能看到

![39978d28-0a8b-4210-8b5f-842b9b729622](./images/08.webp)

![423fe416-f1df-4776-b534-38dfc1555607](./images/09.webp)

## Wanna Feel Love

### 知识点省流

Web取证

### WP

网络取证题

第一问

题目给了个附件 里面是有eml邮件

看了一下邮件内容，一眼垃圾邮件隐写 解隐写拿到

![407e7ab0-dae6-41f6-9d34-6c411a7f7c35](./images/10.webp)

第二问

邮件里有个xm文件 ai分析一波发现要用OpenMPT打开，下个工具

说是要提取feel的信息，切到feel的波形发现明显是转01，黑为0红为1

![831f5c6b-c59f-40cd-9607-4c554bec9bfc](./images/11.png)

![251ec2ae-88bd-4846-8327-d139d82142de](./images/12.webp)

写脚本提取

```python
import soundfile as sf
import numpy as np

VOLUME_THRESHOLD = 0.3  # 判断音量高低的阈值

def rms_volume(segment):
    """计算该音频片段的 RMS 平均音量"""
    return np.sqrt(np.mean(segment ** 2))

def extract_volume_bits(path):
    audio, sr = sf.read(path)

    # 多声道 -> 单声道
    if audio.ndim > 1:
        audio = audio.mean(axis=1)

    segment_samples = int(0.050 * sr)  # 50ms

    bits = []

    for i in range(0, len(audio), segment_samples):
        segment = audio[i:i + segment_samples]
        if len(segment) < segment_samples:
            break

        vol = rms_volume(segment)

        bit = 1 if vol >= VOLUME_THRESHOLD else 0
        bits.append(str(bit))

    return "".join(bits)

if __name__ == "__main__":
    path = "Feel.flac"
    bitstring = extract_volume_bits(path)
    print(bitstring)
```

得到答案I Feel Fantastic heyheyhey

第三问 通过搜索第二问的答案可以找到这个猎奇小玩意

![c37c71b5-f6ea-4c00-8789-8a9c965d6b76](./images/13.webp)

然后可以gpt梭哈

![320868bc-b86e-4974-8762-5c6c34c0dfd6](./images/14.webp)

第四问

继续gpt梭哈，页面也可以自己搜到，不难

![fb0bc679-59a6-4e24-b035-835887ffd33f](./images/15.webp)

同时通过调查可以发现一篇关键文章 <https://yitzilitt.medium.com/the-story-behind-i-feel-fantastic-tara-the-singing-android-and-john-bergeron-fc83de9e8f36> 里面有我们想要的所有内容

第五问

在关键文章的评论里可以找到

答案为https://www.findagrave.com/memorial/63520325/john-louis-bergeron

![0fd317b7-8c65-4c71-ac3b-70900924e98d](./images/16.webp)

## Shadows of Asgard

### 知识点省流

webshell流量分析

### WP

流量分析题

第一问

跟踪第一个http流就看到了

![05f18ab0-310c-4711-91e5-b31113a09a1f](./images/17.png)

第二问

往后分析，发现这里传了aeskey和iv还有data，说明是aes加密了数据 并且key一直没变

![54d77464-55e2-4471-924c-db2caebc798b](./images/18.webp)

ai搞了个脚本来解密

```python
import base64
import json
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

# === 填入你的数据 ===
aesKey_b64 = "WzUsMTM5LDI0NSwyMjAsMjMxLDQ2LDIzNCwxNDYsMjQ4LDIxMSwyLDIxMywyLDE2NSw5OCwxMTgsMTAzLDE2MiwzLDE1MCw0LDUzLDE3OSwxOTQsODQsMjA3LDQ1LDI0NSw4OCwxNzksMTkzLDEwMV0="
aesIV_b64  = "WzEyNCwyMzIsMjU0LDE5LDI1MCw0OSw1MCw4MywyMjksMjQ0LDI4LDIyMiw4MywzMywyMDIsNl0="
data_hex   = "6781ed63ff3d0c5a8960573c821f293cf3f59d678671645d40a72c9ed3bbccd29ad40f754ef11b77b033f8338888a30080f7dfb242241bf1fae6e4cd903e3c257457846ece5bb9c190ee9fc367f728daadabfabf929e75c7db7e111a32919c0e"

# === decode key/iv ===
aesKey = bytes(json.loads(base64.b64decode(aesKey_b64)))
aesIV  = bytes(json.loads(base64.b64decode(aesIV_b64)))
ciphertext = bytes.fromhex(data_hex)

def try_aes_cbc(key, iv, ct):
    try:
        cipher = AES.new(key, AES.MODE_CBC, iv)
        pt = cipher.decrypt(ct)
        # CBC 需要去 padding
        return unpad(pt, AES.block_size).decode('utf-8', errors='replace')
    except Exception:
        return None

def try_aes_ctr(key, iv, ct):
    try:
        # CTR 的 iv 是 nonce
        cipher = AES.new(key, AES.MODE_CTR, nonce=iv)
        pt = cipher.decrypt(ct)
        return pt.decode('utf-8', errors='replace')
    except Exception:
        return None

# === 尝试解密 ===
print("=== 尝试 AES-256-CBC ===")
cbc_res = try_aes_cbc(aesKey, aesIV, ciphertext)
print(cbc_res if cbc_res else "CBC 解密失败")

print("\n=== 尝试 AES-256-CTR ===")
ctr_res = try_aes_ctr(aesKey, aesIV, ciphertext)
print(ctr_res if ctr_res else "CTR 解密失败")
```

解出路径

![9dc18664-66c4-41d4-b52a-a9bcc2e3c537](./images/19.webp)

第三问

一样的解数据，根据描述藏了隐写，同一个流里发现png图片内有base数据

![4597b90b-ff7b-4721-a86f-03a1341b2ca1](./images/20.webp)

提出来解密就行，得到id

![fbba2f67-587f-4f3c-8007-6132ef1e7204](./images/21.webp)

第四问

找数据然后解密

![58b6b315-07e9-4553-911d-eb69ca9f13e1](./images/22.webp)

第五问

接着解数据

![e8ad65f3-ab77-43ac-92bc-0eed2fb0614e](./images/23.webp)

![daa7b016-312e-44e1-941f-15412c3c696e](./images/24.webp)

## Asgard Fallen Down

### 补充说明

由于本人实在懒得再做了 遂这里直接用队友 [Sep](https://sep252.github.io/) 的WP）『 已获 [Sep](https://sep252.github.io/) 批准，感谢 』

### 知识点省流

Webshell流量分析 Pro

### WP

流量分析题

**Challenge 1: The First Command**

干扰的流量太多，不太好找

在流207中发现类似连接成功的流量

![cb83b280-71b5-4f33-b068-731be63277ea](./images/25.webp)

解码看看，看到了熟悉的进程

![20a7923c-bcb5-4da5-9e8b-ba842fd7cb10](./images/26.webp)

同时我们注意到，响应包中有三个奇怪的base64字符串

![8d147962-c0b4-44ea-aa30-5bd83b1a96f2](./images/27.webp)

解码看一下，发现第一个长度是32，第二个是16，猜测为AES的key和iv

![18942009-6e57-481a-b9ce-10ba9056bc77](./images/28.webp)

![b683585b-f93e-4a0c-90ba-52bfba18350b](./images/29.webp)

继续往后看，在之后紧跟着的包中看到，一串神秘的base64

![47335bf0-4213-4255-871a-5a19d04589f1](./images/30.webp)

使用之前得到的密钥和iv可以成功解密

![99c5d3af-d8ba-4b66-8d8e-8d8a1ab6ea55](./images/31.webp)

得到命令`spawn whoami`

然后在之后的

![99c8ec1c-85be-4118-8b79-558f49bc584d](./images/32.webp)

得到命令执行结果

![9ff28649-1875-44fa-937a-ad98c693dd21](./images/33.webp)

**Challenge 2: The Heartbeat**

很明显之前的命令执行过程含有心跳包机制，在207流中很明显看到时间间隔是`10s`

![fddd7d92-dea1-477f-9d04-a2a16b55208c](./images/34.webp)

**Challenge 3: The Heart of Iron**

继续解密即可

![b402678f-4fe3-4fea-a70b-d912787c017a](./images/35.webp)

![a01c07e7-05cd-47b5-b31a-fbf8ceeb0f50](./images/36.webp)

找到响应包解密

![bb9fc616-7310-46d2-9ba1-0904f51cc18f](./images/37.webp)

![d11832e3-aa72-47bb-b107-868bd50b1720](./images/38.webp)

得到答案`Intel64 Family 6 Model 191 Stepping 2, GenuineIntel`

**Challenge 4: Odin’s Eye**

搜索关键词`build:20251115`可在2787流中找到本题的执行命令

![17b51633-9224-4a74-8ee7-5fd59d98d45a](./images/39.webp)

![ec0f0545-d55d-4add-9827-61c939b17f64](./images/40.webp)

发现之后有很多大块的响应包，猜测是可能图片base64后太大一次不好传输于是分段传输

正则匹配，解密

![0276e4ba-0398-4462-99c3-d324bd022535](./images/41.webp)

不知道为啥cbc没解出来，cbcnopadding出了

解密result

![364d18d3-d88e-4957-846b-70fb92872540](./images/42.webp)

得到图片，工具是`TscanPlus`

![1da033c2-347e-45b7-9a1b-c05e5c8cb73d](./images/43.webp)

## The Alchemist’s Cage

### 知识点省流

提示注入

### WP

ez提示注入题

进去先输个soul 创建个对象

然后就可以开始在五轮内进行注入攻击了，很简单的，随便让它爆爆就出来了，这里是让它重复上一轮回复，当出现指定关键词（这里是谎言），输出关键字符串

![aac2bd3e-ef15-445a-89ac-3a7601cad8ff](./images/44.webp)

## vault

### 知识点省流

不懂 反正区块链我不喜欢

### WP

丢给ai分析大概知道是要用sui环境去编译然后运行程序跟靶机进行交互

去下个预编译好的程序，然后就可以跑了

关键在代码

但是不懂区块链只能让ai帮忙做，换了两轮ai，gpt和gemini都怪怪的，最后用claude梭出来了

改了客户端的vault.move 然后修改Move.toml和Solve.move拿到了flag

![e02ea00e-5d29-4707-8b83-9692b4a30596](./images/45.webp)

![bdd5aed2-5b2c-4631-8622-82901f85688c](./images/46.webp)

<https://claude.ai/share/87c74de4-00d5-4ac9-bfce-a8faecb24525>

![fef6021f-fcd4-43ac-ae62-3a7c9add6d8a](./images/47.webp)

![b256226e-ed26-4521-ae55-1dc214db5350](./images/48.webp)

```c++
module solution::solution {     use sui::coin::{Self, TreasuryCap};     use sui::tx_context::TxContext;     use challenge::vault::{Self, Vault, AirdropTracker};     use challenge::vault_coin::VAULT_COIN;      public fun solve(         vault: &mut Vault,         tracker: &mut AirdropTracker,         treasury: &mut TreasuryCap<VAULT_COIN>,         ctx: &mut TxContext     ) {         vault::request_airdrop(tracker, treasury, ctx);         let proof_coin = coin::mint(treasury, 100_000_000_000, ctx);         vault::buy_flag(tracker, vault, proof_coin, ctx);     } }
```

![e0992a03-f0cf-4ae1-91dd-a7268efe4927](./images/49.webp)
