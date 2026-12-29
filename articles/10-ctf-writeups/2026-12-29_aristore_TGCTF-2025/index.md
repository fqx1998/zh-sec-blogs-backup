---
title: TGCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/TGCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: TGCTF 2025 比赛 Misc 题目 Writeup，涵盖 OSINT 图片定位、文件夹套娃、歌词猜数字、GIF 帧分解汉信码解析、帧间隔隐写、Docker 容器 MySQL ibd 文件取证。
license: 版权归原作者所有
content_hash: sha256:788b1a23353afea589fb178d015278814a112bb5a37db19fa8064513b7d18d84
---

> **原文标题**：TGCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/TGCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 比赛地址：[TGCTF2025](https://tgctf.woooo.tech/)
>
> 比赛时间：12 Apr 2025 09:00 CST - 13 Apr 2025 21:00 CST
>
> 复现的题目用🔁标注

# Misc

## where it is(osint)

### Challenge

> 小明骑着机车在路上驰骋的时候给我拍了一张照片，说找得到他在哪里就请我吃海鲜，你能把他揪出来吗？（flag形式为TGCTF{右上角轨道到站的站名}）

![TGCTF2025-1](./images/01.webp)

### 解题思路

![TGCTF2025-2](./images/02.webp)

截取图片的关键部分识图

![TGCTF2025-3](./images/03.webp)

在谷歌地图搜索对应位置

![TGCTF2025-4](./images/04.webp)

flag

```
🚩TGCTF{港墘站}
```

## next is the end

### Challenge

> 没有人知道那一天J1nghong被看到了什么东西，人们只知道从那以后再也没有人能手动的点开看到他任何一个文件夹里的宝藏（请提交形式为flag{}的最终答案）

### Solution

![TGCTF2025-5](./images/05.webp)

文件夹套娃，用 VSCode 打开这个文件夹直接秒了

flag

```
🚩flag{so_great!}
```

## 你的运气是好是坏？

### Challenge

> 好運來 祝你好運來 好運帶來了喜和愛 好運來 我們好運來 迎著好運興旺發達通四海 疊個千紙鶴 再系個紅飄帶 願善良的人們天天好運來 你勤勞生活美 你健康春常在 你一生的忙碌為了笑逐顏開 打個中國結 請春風剪個彩 願祖國的日月年年好運來 你鳳舞太平年 你龍騰新時代 你幸福的家園迎來百花盛開 好運來 祝你好運來 好運帶來了喜和愛 好運來 我們好運來 迎著好運興旺發達通四海 疊個千紙鶴 再系個紅飄帶 願善良的人們天天好運來 你勤勞生活美 你健康春常在 你一生的忙碌為了笑逐顏開 打個中國結 請春風剪個彩 願祖國的日月年年好運來 你鳳舞太平年 你龍騰新時代 你幸福的家園迎來百花盛開 好運來 祝你好運來 好運帶來了喜和愛 好運來 我們好運來 迎著好運興旺發達通四海 好運來 祝你好運來 好運帶來了喜和愛 好運來 我們好運來 迎著好運興旺發達通四海 好運來 祝你好運來 好運帶來了喜和愛 好運來 我們好運來 迎著好運興旺發達通四海 通四海 好運來 flag为TGCTF{1~99999999中的某一个数字}

### Solution

![TGCTF2025-6](./images/06.webp)

![TGCTF2025-7](./images/07.webp)

猜测依据如上

flag

```
🚩TGCTF{114514}
```

## 🔁这是啥o_o

### Challenge

> 最近某人突然喜欢上了ai绘画的产物，这简直不可饶恕！但是他为了让别人也有机会欣赏，居然夹带私货把”鬼图“放进了题目里（请提交形式为 TGCTF{}的最终答案）

![TGCTF2025-8](./images/08.webp)

### Solution

分解帧得到 30 张图片

在最后 9 张图片的左上角发现了不知道是什么码的碎片

![TGCTF2025-9](./images/09.webp)

写一个脚本读取这 9 张图片，截取每张图片的左上角 38*38 的部分，然后再按名字顺序把这九张正方形的图片拼接起来

python

```python
1from PIL import Image
2import os
3
4# 输入路径和输出路径
5input_dir = "Zhe_Shi_Sha_o_o/gifframe"
6output_path = "Zhe_Shi_Sha_o_o/output_image.png"
7
8# 裁剪尺寸
9crop_size = (38, 38)
10
11# 图片编号范围
12image_numbers = range(22, 31)  # 22 到 30
13
14# 读取并裁剪图片
15cropped_images = []
16for num in image_numbers:
17    file_name = f"{num}.png"
18    file_path = os.path.join(input_dir, file_name)
19
20    # 裁剪
21    with Image.open(file_path) as img:
22        cropped_img = img.crop((0, 0, crop_size[0], crop_size[1]))
23        cropped_images.append(cropped_img)
24
25# 创建一个新的空白图片，用于拼接
26new_image_size = (crop_size[0] * 3, crop_size[1] * 3)
27new_image = Image.new("RGBA", new_image_size)
28
29# 将裁剪后的图片拼接到新图片中
30for i, img in enumerate(cropped_images):
31    row = i // 3  # 计算行号
32    col = i % 3   # 计算列号
33    new_image.paste(img, (col * crop_size[0], row * crop_size[1]))
34
35# 保存拼接后的图片
36new_image.save(output_path)
37print(f"拼接完成，结果已保存到 {output_path}")
```

![TGCTF2025-10](./images/10.webp)

拼接得到的是一个汉信码，找了一个在线网站扫描[在线汉信码识别](https://tuzim.net/hxdecode/)

![TGCTF2025-11](./images/11.webp)

得到结果 `time is your fortune ,efficiency is your life`

这提醒我们要关注时间，联想到 gif 的帧间隔隐写

python

```python
1from PIL import Image, ImageSequence
2
3def decode_message_from_gif(gif_path, time_scale_factor=1):
4
5    img = Image.open(gif_path)
6
7    durations = []
8
9    print("Extracting frame durations:")
10    for i, frame in enumerate(ImageSequence.Iterator(img)):
11        duration = frame.info.get('duration')  # 获取当前帧的时间间隔
12        if duration is None:
13            print(f"Warning: Frame {i + 1} has no duration information. Skipping...")
14            continue
15
16        scaled_duration = int(duration / time_scale_factor)  # 缩放时间间隔
17        durations.append(scaled_duration)
18        print(f"Frame {i + 1}: Original Duration = {duration}, Scaled Duration = {scaled_duration}")
19
20    print("\nFull Scaled Durations:", durations)
21
22    # 尝试将时间间隔值直接转换为字符
23    try:
24        message = ''.join(chr(d) for d in durations if 32 <= d <= 126)  # 过滤可打印字符
25        print("\nDecoded Message (ASCII):", message)
26    except ValueError as e:
27        print(f"Error decoding durations: {e}")
28        message = "Decoding failed. Check the durations manually."
29
30    return message
31
32
33# 从GIF中解码消息
34gif_path = "Zhe_Shi_Sha_o_o/有一天我们会接受ai吗.gif"
35decoded_message = decode_message_from_gif(gif_path,10)
36print("\nFinal Decoded Message:", decoded_message)
```

运行得到 flag

flag

```
🚩TGCTF{You_caught_up_with_time!}
```

## 🔁TeamGipsy&ctfer

### Challenge

> 通过网盘分享的文件：TeamGipsy&ctfer(1).zip
>
> 链接: <https://pan.baidu.com/s/1ssrn654ByHi0oiQRV5k7DA?pwd=GAME>
>
> 提取码: GAME
>
> 解压密码为66cffa039811fb39

### Solution

![TGCTF2025-12](./images/12.webp)

text

```
1    1  passwd hznuctfer
2    2  reboot
3    3  pass
4    4  passwd hznuctfer
5    5  reboot
6    6  sudo apt update
7    7  sudo apt install docker.io
8    8  clear
9    9  docker -v
10   10  docker run -d --name TeamGipsyctf1 -e MYSQL_ROOT_PASSWORD=password_is_me mysql
11   11  docker exec -it TeamGipsy1 bash
12   12  docker exec -it TeamGipsyctf1 bash
13   13  docker run -d --name TeamGipsyctf2 -e MYSQL_ROOT_PASSWORD=password_is_me mysql
14   14  docker exec -it TeamGipsy2 bash
15   15  docker exec -it TeamGipsyctf2 bash
16   16  docker -l
17   17  docker ps
18   18  docker stop TeamGipsyctf1
19   19  docker stop TeamGipsyctf2
20   20  docker ps
21   21  exit
22   22  history
23   23  history > mimi.txt
```

发现这里启动了两个 MySQL 容器然后又关了，于是去 `/var/lib/docker/volumes/` 看看卷存了些啥

经过一番搜索得知 `TeamGipsy` 文件夹下的两个 `.ibd` 是 InnoDB存储引擎用来存储表数据和索引的物理文件，也就是说数据都存在这里面

然后再找个解析工具，发现了[ddcw/ibd2sql](https://github.com/ddcw/ibd2sql/blob/main/README_zh.md)

经尝试， flag 藏在 `1783d31445c82f27a817f947a32249bd2f15738dbb9906685aea05a339df20ba\_data\TeamGipsy\TG.ibd` 下，运行命令 `python main.py .\1783d31445c82f27a817f947a32249bd2f15738dbb9906685aea05a339df20ba\_data\TeamGipsy\TG.ibd --sql --ddl` 解析，返回如下

text

```
1CREATE TABLE IF NOT EXISTS `TeamGipsy`.`TG`(
2    `id` int NOT NULL AUTO_INCREMENT,
3    `flaghere` varchar(255) NULL,
4    PRIMARY KEY  (`id` )
5) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci ;
6INSERT INTO `TeamGipsy`.`TG` VALUES (1, 'HZNUCTF{0H!_YOu_are_really_the_TeamGipsy_ctfer}');
```

flag

```
🚩HZNUCTF{0H!_YOu_are_really_the_TeamGipsy_ctfer}
```
