---
title: 基于树莓派、RTL-SDR 与 3.5 寸屏幕搭建便携式频谱扫描仪
author: Ner0p1r
blog_name: Ner0p1r's Blog
blog_url: https://iloli.moe/
source_url: https://iloli.moe/posts/portable-rtl-sdr-frequency-scanner-raspberry-pi
published_at: '2017-08-03'
archived_at: '2026-12-29'
category: 14-hardware-iot-ics
tags:
- Engineering
- Notes
- RTL-SDR
- and a 3.5" Display
- Ner0p1r
- IceCliffs
- iloli.moe
summary: Here’s the finished product first 查看全图
license: 版权归原作者所有
content_hash: sha256:c69f650edba447872074c22820c9b6b1491f80838cff9b0879d8a0629e1d9471
---

> **原文标题**：基于树莓派、RTL-SDR 与 3.5 寸屏幕搭建便携式频谱扫描仪
> **作者 / 博客**：Ner0p1r（[Ner0p1r's Blog](https://iloli.moe/)）
> **原文链接**：<https://iloli.moe/posts/portable-rtl-sdr-frequency-scanner-raspberry-pi>
> **发布日期**：2017-08-03 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Here’s the finished product first

![img](./images/01.webp)

查看全图

## What you’ll need

- A Raspberry Pi
- A 3.5-inch display
- An SDR receiver
- Your brilliant brain

If you need a 3.5-inch screen mirror, contact me. Flashing the official website image directly will result in a weird resolution (probably).

![img](./images/02.webp)

查看全图

## Let’s get started

After flashing, remember to enable SSH to your network (recommended: `systemctl enable ssh`), which makes operations easier.

Then remember to update your software sources. We recommend using the official source, but using a Chinese Raspberry Pi source is also acceptable.

![img](./images/03.webp)

查看全图

Here’s the official source to avoid getting lost.

```
deb http://raspbian.raspberrypi.org/raspbian/ stretch main contrib non-free rpi
# Uncomment the line below, then 'apt-get update' to enable 'apt-get source'
#deb-src http://raspbian.raspberrypi.org/raspbian/ stretch main contrib non-free rpi
```

First, install the dependencies.

```
sudo apt-get update sudo apt-get install git cmake build-essential python3-pip libusb-1.0-0-dev libsdl2-2.0-0 libatlas-base-dev librtlsdr0
```

Then install some Python modules.

```
sudo pip3 install numpy pygame -i https://pypi.tuna.tsinghua.edu.cn/simple some-package
sudo pip install pyrtlsdr -i https://pypi.tuna.tsinghua.edu.cn/simple some-package
```

Go to the repository <https://github.com/adafruit/FreqShow> and clone it to your Raspberry Pi.

```
cd ~
git clone https://github.com/adafruit/FreqShow.git
cd FreqShow
```

Note the installation of rtlsdr Otherwise, you’ll get some strange errors.

```
apt-get install libusb-1.0-0-dev git cmake
git clone https://github.com/rtlsdrblog/rtl-sdr-kerberos.git
cd rtl-sdr-kerberos
mkdir build
cd build
cmake ../ -DINSTALL_UDEV_RULES=ON
make
make install
ldconfig
```

![img](./images/04.webp)

查看全图

Here’s a tip from the author:

> If using the official 7” Raspberry Pi Touchscreen instead of a PiTFT, edit the file **freqshow.py** and comment out the following lines as shown (starting around line 73). Do NOT do this if using a PiTFT!

```
#os.putenv('SDL_VIDEODRIVER', 'fbcon')
#os.putenv('SDL_FBDEV', '/dev/fb1')
#os.putenv('SDL_MOUSEDRV', 'TSLIB')
#os.putenv('SDL_MOUSEDEV', '/dev/input/touchscreen')
```

In essence, if you’re not using the PiTFT as your display, you need to delete the above lines of code in freqshow.py.

Once everything is ready, simply run `python freqshow.py` That’s it

![img](./images/05.webp)

查看全图

**Demonstration video**

## References

- (Freq Show: Raspberry Pi RTL-SDR
  Scanner) [<https://cdn-learn.adafruit.com/downloads/pdf/freq-show-raspberry-pi-rtl-sdr-scanner.pdf]>
- (Rtl-sdr - rtl-sdr - Open Source Mobile Communications) [<https://osmocom.org/projects/rtl-sdr/wiki/Rtl-sdr]>
