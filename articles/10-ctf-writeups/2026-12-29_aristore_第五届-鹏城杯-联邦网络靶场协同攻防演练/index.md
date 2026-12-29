---
title: 第五届“鹏城杯”联邦网络靶场协同攻防演练
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/PengChengBei2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 第五届“鹏城杯”CTF Misc全解：SMB流量NTLMv2哈希爆破与ZipCrypto明文攻击、Docker镜像whiteout文件恢复与overlay2层取证、CAN总线干扰数据剥离与车速峰值定位、GNU Radio流程图逆向与FM解调还原摩斯密码、多图隐写与盲水印、Word文档XML颜色提取及Arnold猫变换破...
license: 版权归原作者所有
content_hash: sha256:3b78bd4f2fc1deb6f1118f25e58d71adef10e681a5a55101733f5b0f3f8e144a
---

> **原文标题**：第五届“鹏城杯”联邦网络靶场协同攻防演练
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/PengChengBei2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 下午要考六级，考完之后立马收拾东西赶飞机去了，导致只有早上有空做题。只有 `SMB`，`whiteout`，`The_Rogue_Beacon` 是赛中做的，其余为赛后复现。
>
> 题目见 [CTF-Archives/2025-pengchengcup-quals](https://github.com/CTF-Archives/2025-pengchengcup-quals)

# Misc

## SMB

### Challenge

> Do you know SMB?

### Solution

使用在线工具 <https://apackets.com/upload> 提取 NTLMv2 哈希

参考 SwampCTF 2025 的 MuddyWater，我之前写的 WriteUp：<https://www.aristore.top/posts/SwampCTF2025/#%F0%9F%94%81Planetary-Storage>

![PengChengBei2025-1](./images/01.webp)

用 hashcat 爆破哈希，密码本用 rockyou

![PengChengBei2025-2](./images/02.webp)

得到密码 `12megankirwin12`

回到 Wireshark ，`编辑` -> `首选项` -> `NTLMSSP` 填入密码

![PengChengBei2025-3](./images/03.webp)

`文件` -> `导出对象` -> `SMB` 将 `letter.zip` 导出

`letter.zip` 的加密算法是 ZipCrypto，因此可以尝试明文攻击

bash

```bash
1bkcrack.exe -C letter.zip -c letter.exe -x 0 4D5A -x 64 0E1FBA0E00B409CD21B8014CCD21546869732070726F6772616D2063616E6E6F742062652072756E20696E20444F53206D6F64652E0D0D0A2400000000000000
2bkcrack 1.7.1 - 2024-12-21
3[10:04:22] Z reduction using 56 bytes of known plaintext
4100.0 % (56 / 56)
5[10:04:22] Attack on 141108 Z values at index 71
6Keys: 68cc45ab 864060ce ac958caa
775.7 % (106781 / 141108)
8Found a solution. Stopping.
9You may resume the attack with the option: --continue-attack 106781
10[10:07:22] Keys
1168cc45ab 864060ce ac958caa
```

得到 Keys 为 `68cc45ab 864060ce ac958caa`

运行 `bkcrack -C letter.zip -c letter.exe -k 68cc45ab 864060ce ac958caa -d letter.exe` 解压缩

逆向工程 `letter.exe` 发现程序在地址 `0x1400A22A8` 存储了 19 字节的加密数据，使用了异或加密，XOR key 是 `0x42`，密文是 `24 2e 23 25 39 0c 72 35 1d 17 6f 14 73 21 36 2d 30 3b 3f`

![PengChengBei2025-4](./images/04.webp)

### FLAG

flag

```
🚩flag{N0w_U-V1ctory}
```

## whiteout

### Challenge

> 一份离线备份的 Docker 镜像。

### Solution

镜像是为 arm64 架构构建的，但 Kali 是 amd64 架构

先安装 QEMU 用户模式模拟器

bash

```bash
1sudo apt update
2sudo apt install -y qemu-user-static qemu-user binfmt-support
```

然后重启系统服务

bash

```bash
1sudo systemctl restart systemd-binfmt.service
2sudo systemctl restart docker
```

验证安装是否成功

bash

```bash
1ls /proc/sys/fs/binfmt_misc/ | grep qemu-aarch64
```

看到 qemu-aarch64 的输出说明已成功配置

以交互模式运行容器

bash

```bash
1docker run --platform linux/arm64 -it --name whiteout_container misc_docker_whiteout
2root@08e66dc2317c:/opt/app# ls
3decode.py  log.txt
4root@08e66dc2317c:/opt/app# cat decode.py
5# decode.py
6KEY = 0x37
7
8def decode(path):
9    with open(path, "rb") as f:
10        data = f.read()
11    return bytes(b ^ KEY for b in data)
12
13if __name__ == "__main__":
14    print(decode("/opt/.data/.logs/syslog.bin"))
15root@08e66dc2317c:/opt/app# cat log.txt
16cleanup done
17root@08e66dc2317c:/opt/app# ls -ah /opt/.data/.logs
18.  ..
```

在 Docker 中 **whiteout** 是一种删除文件的机制，文件在容器层中被标记为已删除，实际数据可能仍存在于下层镜像中，因此可以尝试恢复 `/opt/.data/.logs/syslog.bin`

在宿主机查找镜像层存储位置

bash

```bash
1┌──(root㉿kali)-[~]
2└─# docker inspect misc_docker_whiteout | grep -A 10 "LowerDir"
3                "LowerDir": "/var/lib/docker/overlay2/baea9fd8e87c332fd0252c7d0244ce33d764a776186af5d3cd6e0a90f4a0f2e7/diff:/var/lib/docker/overlay2/0307dc3238f0a22adbbec6b0c9014846164f3da11ea10aeda872d446937a77c3/diff:/var/lib/docker/overlay2/ab17a839c8b202fca45d45f3acb2284a82f5c3de316f4de4f32e91d63856566f/diff:/var/lib/docker/overlay2/92b6636503fa03f103c0c737a634e3ab0225df9cc125f8355ecf3a035de9f97b/diff:/var/lib/docker/overlay2/f71662a75b1dd27faf57b4ec3205795ff6dca31240dda9c0d02ca3a0d5db7dc9/diff:/var/lib/docker/overlay2/d75503f05017f8d71d5cd479c9c9b384a20fb33d96fa9679bf0025abcff27c23/diff",
4                "MergedDir": "/var/lib/docker/overlay2/b01d7efeb8cd62c830ebf157dcdfec628aad47a86a924c641da123057f73781a/merged",
5                "UpperDir": "/var/lib/docker/overlay2/b01d7efeb8cd62c830ebf157dcdfec628aad47a86a924c641da123057f73781a/diff",
6                "WorkDir": "/var/lib/docker/overlay2/b01d7efeb8cd62c830ebf157dcdfec628aad47a86a924c641da123057f73781a/work"
7            },
8            "Name": "overlay2"
9        },
10        "RootFS": {
11            "Type": "layers",
12            "Layers": [
13                "sha256:b3f74c31dcaee85c6efbb1c8b30081ee1e7f2b11e841d4492217caa7d1681539",
```

在宿主机逐个搜索每个层目录寻找 `syslog.bin`

bash

```bash
1find /var/lib/docker/overlay2/baea9fd8e87c332fd0252c7d0244ce33d764a776186af5d3cd6e0a90f4a0f2e7/diff -name "syslog.bin" 2>/dev/null
2find /var/lib/docker/overlay2/0307dc3238f0a22adbbec6b0c9014846164f3da11ea10aeda872d446937a77c3/diff -name "syslog.bin" 2>/dev/null
3find /var/lib/docker/overlay2/ab17a839c8b202fca45d45f3acb2284a82f5c3de316f4de4f32e91d63856566f/diff -name "syslog.bin" 2>/dev/null
4find /var/lib/docker/overlay2/92b6636503fa03f103c0c737a634e3ab0225df9cc125f8355ecf3a035de9f97b/diff -name "syslog.bin" 2>/dev/null
5find /var/lib/docker/overlay2/f71662a75b1dd27faf57b4ec3205795ff6dca31240dda9c0d02ca3a0d5db7dc9/diff -name "syslog.bin" 2>/dev/null
6find /var/lib/docker/overlay2/d75503f05017f8d71d5cd479c9c9b384a20fb33d96fa9679bf0025abcff27c23/diff -name "syslog.bin" 2>/dev/null
7┌──(root㉿kali)-[~]
8└─# find /var/lib/docker/overlay2/ab17a839c8b202fca45d45f3acb2284a82f5c3de316f4de4f32e91d63856566f/diff -name "syslog.bin" 2>/dev/null
9/var/lib/docker/overlay2/ab17a839c8b202fca45d45f3acb2284a82f5c3de316f4de4f32e91d63856566f/diff/opt/.data/.logs/syslog.bin
```

将文件复制到宿主机

bash

```bash
1┌──(root㉿kali)-[~]
2└─# cp /var/lib/docker/overlay2/ab17a839c8b202fca45d45f3acb2284a82f5c3de316f4de4f32e91d63856566f/diff/opt/.data/.logs/syslog.bin /home/kali/Desktop
3
4┌──(root㉿kali)-[~]
5└─# cd /home/kali/Desktop/
6
7┌──(root㉿kali)-[/home/kali/Desktop]
8└─# hexdump -C syslog.bin
900000000  51 5b 56 50 4c 53 58 54  5c 52 45 68 40 5f 5e 43  |Q[VPLSXT\REh@_^C|
1000000010  52 58 42 43 68 51 58 45  52 59 44 5e 54 44 68 5e  |RXBChQXERYD^TDh^|
1100000020  44 68 51 42 59 4a                                 |DhQBYJ|
1200000026
```

用 Docker 容器中的 decode.py 解密即可

### FLAG

flag

```
🚩flag{docker_whiteout_forensics_is_fun}
```

## The_Rogue_Beacon

### Challenge

> 某自动驾驶初创公司的测试车在进行极限速度测试时发生了数剧中断。竞争对手截获了测试期间的 CAN 总线广播数据。我们需要评估这辆原型车的动力性能极限。附件是一个.pcap 文件，记录了底盘动力域（Chassis Domain）的所有通信。请剥离出干扰数据，锁定车速信号，并向总部报告车辆达到的峰值速度发生的确切位置。

### Solution

流量数据包带有空格在命令行可能出现问题，重命名为 `The_Rogue_Beacon.pcapng`

用 tshark 导出 CAN 数据

bash

```bash
1tshark -r The_Rogue_Beacon.pcapng -Y can -T fields -e frame.number -e can.id -e data > can_data.txt
```

这是一个 CAN 总线数据分析问题

1. **干扰数据识别逻辑**：

   - 在 CAN 总线中正常底盘数据是周期性的
   - 干扰数据通常具有统计异常性，要么发送频率极低，要么发送间隔极度不规律
   - 统计每个 ID 的出现频率，频率显著低于平均水平且 ID 孤立的判定为干扰帧
2. **车速信号识别逻辑**：

   - **排除控制/开关量**：控制指令只有几种状态（0/1，开/关），数值种类极少
   - **排除循环计数器**：计数器数值随时间呈锯齿状线性增长，但由于其位数短，唯一值数量远少于物理量
   - **锁定物理模拟量**：车速是一个高频变化的物理值，在测试中它是唯一一个不重复数值比例最高且数值分布呈现单峰平滑变化的信号

python

```python
1import os
2from collections import Counter
3
4def can_analysis(file_path):
5    if not os.path.exists(file_path):
6        print(f"Error: {file_path} not found.")
7        return
8
9    # 1. 原始数据解析
10    raw_packets = []
11    id_list = []
12
13    with open(file_path, 'r', encoding='utf-8') as f:
14        for line in f:
15            parts = line.strip().split()
16            if len(parts) < 3: continue
17            try:
18                raw_packets.append({
19                    'line': int(parts[0]),
20                    'id': parts[1],
21                    'hex': parts[2],
22                    'val': int(parts[2], 16)
23                })
24                id_list.append(parts[1])
25            except ValueError:
26                continue
27
28    # 2. 统计每个 ID 的出现频率
29    id_counts = Counter(id_list)
30    avg_freq = sum(id_counts.values()) / len(id_counts)
31
32    # 3. 锁定干扰数据
33    # 干扰数据通常是发送次数最少，或者明显偏离正常周期频率的 ID
34    # 这里我们取出现频率最低的 ID
35    sorted_by_freq = sorted(id_counts.items(), key=lambda x: x[1])
36    interference_id = sorted_by_freq[0][0]
37
38    # 4. 锁定车速信号
39    # 物理信号 ID 拥有最多的“唯一数值数量”
40    # 因为它在加速和减速过程中几乎每一帧产生的物理值都不同
41    id_uniqueness = {}
42    for packet in raw_packets:
43        if packet['id'] == interference_id: continue # 排除干扰帧
44
45        if packet['id'] not in id_uniqueness:
46            id_uniqueness[packet['id']] = set()
47        id_uniqueness[packet['id']].add(packet['hex'])
48
49    # 找到不重复数值最多的 ID
50    speed_id = max(id_uniqueness, key=lambda k: len(id_uniqueness[k]))
51
52    # 5. 在锁定的车速信号中寻找峰值
53    speed_packets = [p for p in raw_packets if p['id'] == speed_id]
54    peak_packet = max(speed_packets, key=lambda x: x['val'])
55
56    # --- 输出结论 ---
57    print(f"[*] 发现干扰数据 ID      : {interference_id}")
58    print(f"    (判定依据: 该 ID 出现频率最低，共 {id_counts[interference_id]} 次)")
59
60    print(f"[*] 锁定车速信号 ID      : {speed_id}")
61    print(f"    (判定依据: 数据熵最高，拥有 {len(id_uniqueness[speed_id])} 个独立物理状态)")
62
63    print("-" * 50)
64    print(f"[*] 车辆达到的极限峰值   : {peak_packet['val']}")
65    print(f"[*] 峰值数据原始载荷     : {peak_packet['hex']}")
66    print(f"[*] 峰值发生的行位置 : 第 {peak_packet['line']} 行")
67
68if __name__ == "__main__":
69    can_analysis('can_data.txt')
```

得到数据包序号为 12149

结果格式为 `flag{sha256(数据包序号)}`

### FLAG

flag

```
🚩flag{9db878fd06dd7587a91c0fb600e0e9f7c3ea310e75f36253ef57ac2d92dd8c29}
```

## ZipCracker

### Challenge

> do u know zip and fm？

### Solution

拿到压缩包的第一件事当然是试试是不是伪加密了，事实证明确实是

首先用 foremost 从 `something in it.jpg` 里提取出一个压缩包，里面有文件 `flag1.txt` 和 `flag2.txt`

接着看 `do u know it`，这是一个看起来像是配置文件的东西，直接拿去问 AI 就能判断出这是什么

![PengChengBei2025-5](./images/05.webp)

从题目描述里的 fm 就能猜到 AI 给的答复应该没什么大问题

Loading...

```mermaid
flowchart TD
    subgraph Input_Sources [输入源]
        A[blocks_wavfile_source_0<br/>password.wav音频文件]
        B[analog_sig_source_x_0<br/>PL Tone生成器<br/>频率: pl_freq]
    end

    subgraph Audio_Processing [音频处理链]
        C[blocks_repeat_0_0_0<br/>12倍重复采样]
        D[band_pass_filter_0<br/>带通滤波<br/>300-5000Hz]
        E[blocks_multiply_const_vxx_0<br/>音量增益<br/>倍数: volume]
    end

    subgraph Modulation [调制与处理]
        F[blocks_add_xx_0<br/>混合音频与PL Tone]
        G[analog_nbfm_tx_0<br/>NBFM调制器<br/>5kHz频偏]
        H[virtual_sink_0 → virtual_source_0<br/>虚拟连接]
    end

    subgraph Output_Processing [输出处理]
        I[low_pass_filter_0<br/>低通滤波器]

        subgraph Output_Branch_1 [输出分支1: 文件输出]
            J[blocks_complex_to_float_0<br/>复数转浮点]
            K1[blocks_file_sink_0<br/>保存到flag1.txt]
            K2[blocks_file_sink_0_0<br/>保存到flag2.txt]
        end

        subgraph Output_Branch_2 [输出分支2: 实时输出]
            L[blocks_repeat_0_0<br/>重复采样<br/>usrp_rate/if_rate倍]
            M[zeromq_pub_sink_0<br/>ZeroMQ发布<br/>tcp://127.0.0.1:49201]
        end

        subgraph Output_Branch_3 [输出分支3: 可视化]
            N[qtgui_sink_x_0<br/>频谱显示器]
        end
    end

    subgraph Control_Variables [控制变量]
        V1[samp_rate = 48000]
        V2[usrp_rate = 576000]
        V3[if_rate = usrp_rate/3]
        V4[volume = 0-10可调]
        V5[pl_freq = 0-250.3Hz可选]
    end

    %% 信号流连接
    A --> C
    C --> D
    D --> E
    E --> F
    B --> F
    F --> G
    G --> H

    H --> I

    I --> J
    J --> K1
    J --> K2

    I --> L
    L --> M

    I --> N

    %% 变量连接（控制关系）
    V1 -.-> B
    V1 -.-> D
    V2 -.-> V3
    V3 -.-> G
    V3 -.-> L
    V4 -.-> E
    V5 -.-> B

    style Input_Sources fill:#e1f5fe
    style Audio_Processing fill:#f3e5f5
    style Modulation fill:#e8f5e8
    style Output_Processing fill:#fff3e0
    style Control_Variables fill:#fce4ec
```

根据正向逻辑编写脚本还原输入的音频文件 `password.wav`

python

```python
1import numpy as np
2from scipy.io import wavfile
3from scipy import signal
4
5def restore_audio():
6    print("[-] Loading raw data files...")
7    # GNU Radio File Sink 保存的是 raw binary float32
8    try:
9        i_data = np.fromfile('flag1.txt', dtype=np.float32)
10        q_data = np.fromfile('flag2.txt', dtype=np.float32)
11    except FileNotFoundError:
12        print("[!] Error: flag1.txt or flag2.txt not found.")
13        return
14
15    # 确保两个文件长度一致
16    min_len = min(len(i_data), len(q_data))
17    i_data = i_data[:min_len]
18    q_data = q_data[:min_len]
19
20    print(f"[-] Data loaded. Samples: {min_len}")
21
22    # 1. 组合 I/Q 信号 (Complex IQ)
23    # Z = I + jQ
24    iq_signal = i_data + 1j * q_data
25
26    print("[-] Demodulating FM signal...")
27
28    # 2. FM 解调 (Quadrature Demodulation)
29    # 原理: FM 信号的信息包含在瞬时频率中。
30    # 离散域中，瞬时频率与相邻采样点的相位差成正比。
31    #通过计算 sample[n] * conj(sample[n-1]) 的角度来获得相位差。
32
33    # 将信号错位 1 位进行共轭相乘
34    # angle( Z[n] * Z[n-1]* )
35    demodulated_signal = np.angle(iq_signal[1:] * np.conj(iq_signal[:-1]))
36
37    # 3. 降采样 (Decimation)
38    # 流图参数:
39    #   USRP Rate = 576k
40    #   IF Rate (quad_rate) = 576k / 3 = 192k (这是 flag 文件的采样率)
41    #   Audio Rate (samp_rate) = 48k
42    # 因此需要进行 192k -> 48k 的降采样，因子为 4。
43    # 使用 scipy.signal.decimate 可以自动进行低通滤波防止混叠。
44
45    print("[-] Decimating (192kHz -> 48kHz)...")
46    decimation_factor = 4
47    audio_output = signal.decimate(demodulated_signal, decimation_factor)
48
49    # 4. 去加重 (Optional but Recommended)
50    # NBFM 发射端通常有预加重 (Pre-emphasis)，接收端应该去加重 (De-emphasis)。
51    # 这里可以简单地使用一个低通滤波器，或者如果不做也能听清内容。
52    # 为了简化，这里我们只依靠 decimate 自带的滤波，通常足够还原语音。
53
54    # 5. 归一化并保存
55    # 归一化到 -1.0 到 1.0 之间，防止爆音
56    print("[-] Normalizing and saving...")
57    audio_output = audio_output / np.max(np.abs(audio_output))
58
59    # 写入 WAV 文件 (48kHz)
60    output_filename = 'password.wav'
61    wavfile.write(output_filename, 48000, audio_output.astype(np.float32))
62
63    print(f"[+] Audio saved to {output_filename}")
64
65if __name__ == '__main__':
66    restore_audio()
```

很明显的摩斯电码，用在线工具 [Morse Code World](https://morsecode.world/international/decoder/audio-decoder-adaptive.html) 解密

![PengChengBei2025-6](./images/06.webp)

结果的最后一位有问题，但不难看出是 `114514350234114514`

用这个字符串作为密码解压缩 `flag.zip`

`flag.zip` 里的 `flag.txt` 内容是 `flag{Y0u*****************!!!}`

`flag.zip` 里的 `flag.zip` 里的 `flag.txt` 使用的加密算法是 ZipCrypto，压缩方法是 Store，原始大小是 29（与 `flag{Y0u*****************!!!}` 长度一致），已知前 8 字节和后 4 字节，满足已知连续 8 字节以及总共已知 12 字节的要求，很显然是明显得不能再明显的明文攻击了

text

```
1bkcrack.exe -C flag.zip -c flag.txt -x 0 666c61677b593075 -x 25 2121217d
2bkcrack 1.7.1 - 2024-12-21
3[00:46:51] Z reduction using 1 bytes of known plaintext
4100.0 % (1 / 1)
5[00:46:52] Attack on 2555904 Z values at index 6
6Keys: 33b19021 93c4a78d 9ceed931
713.3 % (339321 / 2555904)
8Found a solution. Stopping.
9You may resume the attack with the option: --continue-attack 339321
10[00:51:55] Keys
1133b19021 93c4a78d 9ceed931
12
13bkcrack -C flag.zip -c flag.txt -k 33b19021 93c4a78d 9ceed931 -d flag.txt
14bkcrack 1.7.1 - 2024-12-21
15[00:53:11] Writing deciphered data flag.txt
16Wrote deciphered data (not compressed).
```

### FLAG

flag

```
🚩flag{Y0u_r_th3_Z1p_k1ng!!!!!}
```

## Hidden

### Challenge

> 我们从一名嫌疑人的硬盘中恢复了这张图片。我们认为它不仅仅是一张普通的图片。对文件属性的初步分析没有结果，但我们怀疑需要一个密码才能解开秘密。请找出其中隐藏的数据。

### Solution

zsteg 看看有没有 LSB 隐写先

text

```
1zsteg treasure.bmp
2[.] treasure.bmp
3imagedata           .. text: "z`}~`}~_"
4b2,lsb,bY           .. text: "$,7#F,`f"
5b1,rgb,lsb,xY       .. text: "PixelWhisper"
6b3,g,msb,xY         .. text: "$@IR\"Kr\""
7b4,r,lsb,xY         .. text: "gwvfgvgfgwvg"
8b4,r,msb,xY         .. text: "UUUUUUUUU"
9b4,g,lsb,xY         .. text: "\"\"\"\"#DEUDVUUfwffeeDC3"
10b4,b,lsb,xY         .. text: "FDETUDEETDEEV"
11b4,rgb,lsb,xY       .. text: "iGugVthG"
12b4,bgr,lsb,xY       .. text: "IewWdvHd"
```

拿到明显有语义的字符串 `PixelWhisper`

题目描述说“需要一个密码才能解开秘密”，猜测这个密码指的就是 `PixelWhisper`，那么这个图片就有可能还用到了别的隐写，并且还是支持加密的，首先试试常见的 steghide

text

```
1steghide extract -sf treasure.bmp -p PixelWhisper
2wrote extracted data to "flag.txt".
```

### FLAG

flag

```
🚩flag{a9a3c2872e428b6d859a0e63458a43f8}
```

## blue

### Challenge

> 蓝色的世界。

### Solution

![PengChengBei2025-7](./images/07.webp)

勾选整个蓝色位平面会发现藏了一个 Zip 压缩包，需要间隔一位提取出来，编写脚本：

python

```python
1import numpy as np
2from PIL import Image
3
4img = Image.open('blue.png')
5img_array = np.array(img)
6blue_channel = img_array[:, :, 2]
7blue_bytes = blue_channel.tobytes()
8
9high_nibbles = []
10for byte in blue_bytes:
11    high_nibble = (byte >> 4) & 0x0F
12    high_nibbles.append(high_nibble)
13
14combined_bytes = bytearray()
15for i in range(0, len(high_nibbles) - len(high_nibbles) % 2, 2):
16    combined_byte = (high_nibbles[i] << 4) | high_nibbles[i + 1]
17    combined_bytes.append(combined_byte)
18
19with open('blue.zip', 'wb') as f:
20    f.write(combined_bytes)
```

内有 xor.png，压缩包的加密算法是 ZipCrypto，使用明文攻击

cmd

```cmd
1bkcrack -C blue.zip -c xor.png -x 0 89504E470D0A1A0A0000000D49484452
2bkcrack 1.7.1 - 2024-12-21
3[22:32:15] Z reduction using 9 bytes of known plaintext
4100.0 % (9 / 9)
5[22:32:16] Attack on 707085 Z values at index 6
6Keys: 68cc45ab 864060ce ac958caa
729.1 % (206111 / 707085)
8Found a solution. Stopping.
9You may resume the attack with the option: --continue-attack 206111
10[22:34:01] Keys
1168cc45ab 864060ce ac958caa
12
13bkcrack -C blue.zip -k 68cc45ab 864060ce ac958caa -D blue_.zip
14bkcrack 1.7.1 - 2024-12-21
15[22:35:03] Writing decrypted archive blue_.zip
16100.0 % (1 / 1)
17Zip error: could not find end of central directory record.
```

直接解压缩发现有问题，用 foremost 分离出两张图片

![PengChengBei2025-8](./images/08.webp)

先用 StegSolve 的 `Analyse` - `Image Combiner` - `XOR` 将 `00000000.png` 与 `00010969.png` 合成得到 `xor.bmp`

双图盲水印，这里用到的项目是 [chishaxie/BlindWaterMark](https://github.com/chishaxie/blindwatermark) 原图是 `00000000.png`，有盲水印的图是 `xor.bmp`

cmd

```cmd
1python bwmforpy3.py decode 00000000.png xor.bmp output.png
2image<00000000.png> + image(encoded)<xor.bmp> -> watermark<output.png>
3[ WARN:0@4.538] global loadsave.cpp:848 cv::imwrite_ Unsupported depth image for selected encoder is fallbacked to CV_8U.
```

![PengChengBei2025-9](./images/09.webp)

### FLAG

flag

```
🚩flag{a5e2ffeb-133e-4eb0-9855-d4d0078326ee}
```

## PunkFace

### Challenge

> look。

### Solution

直接用 Word 打开会卡退，所以把后缀改成 zip 之后看里面的数据

`document.xml` 格外地大，先分析这个吧

前面是正常的内容，后面出现了大量的 `<w:r>` 标签，结构如下：

xml

```xml
1<w:r>
2    <w:rPr>
3        <w:color w:val="1A23A5"/>
4    </w:rPr>
5    <w:t xml:space="preserve"> </w:t>
6</w:r>
```

这里每一个 `<w:r>` 代表文档中的一个字符：

- **内容**：`<w:t xml:space="preserve"> </w:t>` 说明这个字符只是一个**空格**
- **颜色**：`<w:color w:val="XXXXXX"/>` 说明这个空格被赋予了特定的 **十六进制颜色代码**

很明显接下来需要提取 `w:val` 值，将它们视为 RGB 颜色值，然后拼接还原成一张图片

python

```python
1import re
2from PIL import Image
3import math
4
5def get_closest_dimensions(total):
6    root = int(math.sqrt(total))
7    for w in range(root, 0, -1):
8        if total % w == 0:
9            h = total // w
10            return w, h
11    return 1, total
12
13def main():
14    try:
15        with open('document.xml', 'r', encoding='utf-8') as f:
16            content = f.read()
17    except FileNotFoundError:
18        return
19
20    # 提取被单独封装在一个 Run 里的彩色空格
21    pattern = r'<w:r><w:rPr><w:color w:val="([0-9A-Fa-f]{6})"/></w:rPr><w:t xml:space="preserve"> </w:t></w:r>'
22
23    colors = re.findall(pattern, content)
24    total_pixels = len(colors)
25
26    if total_pixels == 0:
27        return
28
29    # 计算宽高
30    w_base, h_base = get_closest_dimensions(total_pixels)
31
32    dimensions = [(w_base, h_base)]
33    if w_base != h_base:
34        dimensions.append((h_base, w_base))
35
36    for _, (width, height) in enumerate(dimensions):
37        img = Image.new('RGB', (width, height))
38
39        for i in range(total_pixels):
40            hex_color = colors[i]
41            r = int(hex_color[0:2], 16)
42            g = int(hex_color[2:4], 16)
43            b = int(hex_color[4:6], 16)
44
45            x = i % width
46            y = i // width
47            img.putpixel((x, y), (r, g, b))
48
49        img.save('result.png')
50
51if __name__ == '__main__':
52    main()
```

![PengChengBei2025-10](./images/10.webp)

没看懂是何意味

然后在搜 wp 的时候找到了这篇博客 [2025 第五届 “鹏城杯” 联邦网络靶场协同攻防演练（初赛）个人 Writeup | GamerNoTitle](https://bili33.top/posts/CTF-PCB2025-Preliminary-Round-Writeup/#PunkFace)

这篇 wp 里面说 `word/media/image1.png` 的 4 通道有东西（也不知道是怎么找到的，暂且先用着吧）

![PengChengBei2025-11](./images/11.webp)

`Save Bin` 导出图片

![PengChengBei2025-12](./images/12.webp)

OCR 识别文字得到：

text

```
14e 65 74 77 6f 72 6b 20 73 65 63 75 72 69 74 79 20 69 73 20 61 6e 20 75 6d 62 72
265 6c 6c 61 20 74 65 72 6d 20 74 6f 20 64 65 73 63 72 69 62 65 20 73 65 63 75 72
369 74 79 20 63 6f 6e 74 72 6f 6c 73 2c 20 70 6f 6c 69 63 69 65 73 2c 20 70 72 6f 63
465 73 73 65 73 20 61 6e 64 20 70 72 61 63 74 69 63 65 73 20 61 64 6f 70 74 65 64
520 74 6f 20 70 72 65 76 65 6e 74 2c 20 64 65 74 65 63 74 20 61 6e 64 20 6d 6f 6e 69
674 6f 72 20 75 6e 61 75 74 68 6f 72 69 7a 65 64 20 61 63 63 65 73 73 2c 20 6d 69 73
775 73 65 2c 20 6d 6f 64 69 66 69 63 61 74 69 6f 6e 2c 20 6f 72 20 64 65 6e 69 61 6c
820 6f 66 20 61 20 63 6f 6d 70 75 74 65 72 20 6e 65 74 77 6f 72 6b 20 61 6e 64 20 6e
965 74 77 6f 72 6b 2d 61 63 63 65 73 73 69 62 6c 65 20 72 65 73 6f 75 72 63 65 73 2e
104e 65 74 77 6f 72 6b 20 73 65 63 75 72 69 74 79 20 69 6e 76 6f 6c 76 65 73 20 74 68
1165 20 61 75 74 68 6f 72 69 7a 61 74 69 6f 6e 20 6f 66 20 61 63 63 65 73 73 20 74 6f
1220 64 61 74 61 20 69 6e 20 61 20 6e 65 74 77 6f 72 6b 20 76 65 72 61 63 72 79 70
1374 2c 20 77 68 69 63 68 20 69 73 20 63 6f 6e 74 72 6f 6c 6c 65 64 20 62 79 20 74 68
1465 20 6e 65 74 77 6f 72 6b 20 61 20 69 73 20 36 3f 2c 20 62 20 69 73 20 3f 37 2c 20
1573 20 69 73 20 3f 2c 20 61 64 6d 69 6e 69 73 74 72 61 74 6f 72 2e 20 55 73 65 72 73
1620 63 68 6f 6f 73 65 20 6f 72 20 61 72 65 20 61 73 73 69 67 6e 65 64
```

十六进制转字符得到：

text

```
1Network security is an umbrella term to describe security controls, policies, processes and practices adopted to prevent, detect and monitor unauthorized access, misuse, modification, or denial of a computer network and network-accessible resources.Network security involves the authorization of access to data in a network veracrypt, which is controlled by the network a is 6?, b is ?7, s is ?, administrator. Users choose or are assigned
```

其中有一个关键信息 `a is 6?, b is ?7, s is ?`

联想到这个文档的另一张图片 `image2.png`，这个很明显是猫变换的参数，掩码攻击即可

用这个参数爆破得到的图片没一张是对的，经过 [Alexander](https://www.cnblogs.com/alexander17) 师傅的提醒得知 a 和 b 是反的

经过爆破得到参数是 `a is 68, b is 77, s is 8`

（这里爆破使用的工具是 [aristorechina/arnold_decoder](https://github.com/aristorechina/arnold_decoder)，如果觉得好用的话还请点点 star）

![PengChengBei2025-13](./images/13.webp)

得到 `CCC35EF6EC2A7F5C67B2A3DA51C78DBB`

接下来参考 Lunatic 师傅的博客进行复现：[2025 鹏城杯联邦网络靶场协同攻防演练 Misc Writeup - ⚡Lunatic BLOG⚡](https://goodlunatic.github.io/posts/8bf5633/#%E9%A2%98%E7%9B%AE%E5%90%8D%E7%A7%B0-punkface)

接上前面 `document.xml` 提取出的正方形图片，把每个像素的 hex 值提取并拼接起来，拼接顺序是 RGB

python

```python
1from PIL import Image
2
3input_filename = 'result.png'
4output_filename = 'result'
5
6try:
7    with Image.open(input_filename) as img:
8        img = img.convert('RGB')
9        pixels = list(img.getdata())
10
11    total_pixels = len(pixels)
12    print(f"原始图片总像素数: {total_pixels}")
13
14    hex_parts = []
15
16    # 遍历有效的像素
17    for r, g, b in pixels:
18        # 拼接顺序 R, G, B
19        hex_r = format(r, '02x')
20        hex_g = format(g, '02x')
21        hex_b = format(b, '02x')
22
23        hex_parts.append(hex_r)
24        hex_parts.append(hex_g)
25        hex_parts.append(hex_b)
26
27    full_hex_string = "".join(hex_parts)
28    binary_data = bytes.fromhex(full_hex_string)
29
30    with open(output_filename, 'wb') as f_out:
31        f_out.write(binary_data)
32
33except Exception as e:
34    print(f"处理过程中发生错误: {e}")
```

将得到的文件作为 VC 容器挂载，挂载密码为 `CCC35EF6EC2A7F5C67B2A3DA51C78DBB`

容器内有一张图：

![PengChengBei2025-14](./images/14.webp)

拼图题，拆散重新拼

![PengChengBei2025-15](./images/15.webp)

### FLAG

flag

```
🚩flag{0671b07f6b7908bd718dc969b056ab26}
```
