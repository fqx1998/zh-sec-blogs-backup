---
title: CSAW CTF Qualification Round 2013 Misc 200 deadbeef
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2016/08/17/CSAW-CTF-Qualification-Round-2013--Misc-200-deadbeef
published_at: '2016-08-17'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- ctf
- forensics
- misc
- steganography
- crc error in chunk ihdr
- pngdebugger
- exiftool
summary: '#0X00-题目0X00 题目 IMG_0707.png [https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/deeeeeeaaaaaadbeeeeeeeeeef-200/IMG_0707.png]
  #0X01-解题0X01...'
license: 版权归原作者所有
content_hash: sha256:b8c4935ba699d4090aceb8f3ce0ca5c1ae9425576731f54e1fe9fbc9c0dc702b
---

> **原文标题**：CSAW CTF Qualification Round 2013 Misc 200 deadbeef
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2016/08/17/CSAW-CTF-Qualification-Round-2013--Misc-200-deadbeef>
> **发布日期**：2016-08-17 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 题目

[IMG_0707.png](https://github.com/ctfs/write-ups-2013/blob/master/csaw-quals-2013/misc/deeeeeeaaaaaadbeeeeeeeeeef-200/IMG_0707.png)

## 0x01 解题

下载图片能在Windows上能成功浏览图片：

![IMG_0707.gif](https://www.hackfun.org/usr/uploads/2016/08/3623850114.gif)

但是当在Linux打开却发现CRC error:

![CSAW CTF Qualification Round 2013 Misc 200 deadbeef crc error.gif](https://www.hackfun.org/usr/uploads/2016/08/1545138618.gif)

使用[PNGDebugger](https://github.com/rvong/png-debugger)检查图片CRC

```shell
C:\png-debugger-master\Debug>PNGDebugger.exe IMG_0707.png        ----file-path=IMG_0707.pngfile-size=6214620 bytes0x00000000      png-signature=0x89504E470D0A1A0A0x00000008      chunk-length=0x0000000D (13)0x0000000C      chunk-type='IHDR'0x00000010      width=0x00000CC0        (3264)0x00000014      height=0x00000691       (1681)0x00000018      bit-depth=80x00000019      color-type=6    (truecolour with alpha)0x0000001A      compression-method=0    (deflate/inflate)0x0000001B      filter-method=0         (adaptive)0x0000001C      interlace-method=0      (standard)0x0000001D      crc-code=0xC1D0B3E4>> (CRC CHECK)  crc-computed=0xFCC410A8         =>      CRC FAILED...
```

参考资料:[PNG文件结构分析](http://blog.chinaunix.net/uid-20622737-id-3130430.html)
发现图片的IHDR(文件头数据块)的CRC(循环冗余检测)不对，而其他的数据块的CRC都是正确的，根据题目意思推测：原本的CRC应该是0xC1D0B3E4，但是可能修改IHDR里的某个域的值导致计算出CRC为0xFCC410A8，从而导致校对失败。

![CSAW CTF Qualification Round 2013 Misc 200 deadbeef IHDR.gif](https://www.hackfun.org/usr/uploads/2016/08/2616766907.gif)

综合下来，推测最有可能修改的域应该就是宽度和高度，之后通过[exiftool](http://www.sno.phy.queensu.ca/~phil/exiftool/)又了解了一些[exif信息](http://baike.baidu.com/view/22006.htm)：

```shell
E:\exiftool-10.25>"exiftool(-k).exe" IMG_0707.pngExifTool Version Number         : 10.25File Name                       : IMG_0707.pngDirectory                       : .File Size                       : 5.9 MBFile Modification Date/Time     : 2016:08:17 12:46:20+08:00File Access Date/Time           : 2016:08:17 19:04:02+08:00File Creation Date/Time         : 2016:08:17 19:04:02+08:00File Permissions                : rw-rw-rw-File Type                       : PNGFile Type Extension             : pngMIME Type                       : image/pngImage Width                     : 3264Image Height                    : 1681Bit Depth                       : 8Color Type                      : RGB with AlphaCompression                     : Deflate/InflateFilter                          : AdaptiveInterlace                       : NoninterlacedSRGB Rendering                  : PerceptualGamma                           : 2.2Pixels Per Unit X               : 2835Pixels Per Unit Y               : 2835Pixel Units                     : metersSource                          : iPhone 5Software                        : 6.1.4Modify Date                     : 2013:09:10 22:03:32Creation Time                   : 2013:09:10 22:03:32Image Size                      : 3264x1681Megapixels                      : 5.5
```

得知可能是由iPhone 5手机拍摄，然后通过[搜索](http://bbs.feng.com/read-htm-tid-5657274.html)发现iPhone 5拍摄默认分辨率为3264×2448，也就是可能修改了图片的高度，所以试着修改图片高度：

![CSAW CTF Qualification Round 2013 Misc 200 deadbeef original.gif](https://www.hackfun.org/usr/uploads/2016/08/1628300722.gif)

题图给出的高度是1681(0x00000691)，修改为2448(0x00000990)

![CSAW CTF Qualification Round 2013 Misc 200 deadbeef modified.gif](https://www.hackfun.org/usr/uploads/2016/08/2335060224.gif)

之后再用PNGDebugger检测图片CRC：

```shell
C:\png-debugger\Debug>PNGDebugger.exe --verbose solved.png        ----file-path=solved.pngfile-size=6214620 bytes0x00000000      png-signature=0x89504E470D0A1A0A0x00000008      chunk-length=0x0000000D (13)0x0000000C      chunk-type='IHDR'0x00000010      width=0x00000CC0        (3264)0x00000014      height=0x00000990       (2448)0x00000018      bit-depth=80x00000019      color-type=6    (truecolour with alpha)0x0000001A      compression-method=0    (deflate/inflate)0x0000001B      filter-method=0         (adaptive)0x0000001C      interlace-method=0      (standard)0x0000001D      crc-code=0xC1D0B3E4>> (CRC CHECK)  crc-computed=0xC1D0B3E4         =>      CRC OK!...
```

现在CRC校对成功，说明图片的原始高度是2448，打开图片得到flag:

![CSAW CTF Qualification Round 2013 Misc 200 deadbeef original solved.gif](https://www.hackfun.org/usr/uploads/2016/08/780738801.gif)
