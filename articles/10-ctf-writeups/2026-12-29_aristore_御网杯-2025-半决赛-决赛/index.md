---
title: 御网杯 2025 半决赛&决赛
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/ywbCTF2025final
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 御网杯2025半决赛与决赛Writeup，涵盖Misc文件隐写、键盘流量分析，Crypto图片隐写与Base62编码，Reverse的Python反编译与C代码分析，Web SQL盲注，内网渗透中的目录扫描与永恒之蓝漏洞利用，以及应急响应中的webshell识别、隐藏用户排查、恶意程序SharpHunter分析与Gan...
license: 版权归原作者所有
content_hash: sha256:a2af190b7c27f3dc185e381f5381efa88ce60de690c510046c6c651add4ad806
---

> **原文标题**：御网杯 2025 半决赛&决赛
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/ywbCTF2025final>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 半决赛

## Misc

### YWB_Misc_文件隐写01

#### Challenge

> 文件隐写

#### Solution

附件是加密压缩包，纯数字爆破得到解压密码`882401`

![ywbCTF2025final-1](./images/01.webp)

解压得到的Word文档把图片移开得到flag

![ywbCTF2025final-2](./images/02.webp)

flag

```
🚩flag{12axzaq1sz}
```

### YWB_Misc_键盘流量分析

#### Challenge

> 我们在监控网络时捕获到一组可疑的流量，现在需要你通过流量包来分析操作者是否传递了某些信息。 注：提交格式为 flag{xxx}。

#### Solution

一把梭

![ywbCTF2025final-3](./images/03.webp)

flag

```
🚩flag{inop97bc6g9}
```

## Crypto

### 《图像谜途：解锁隐藏的真相》

#### Challenge

> 《图像谜途：解锁隐藏的真相》 描述：在一个看似普通的图片中，暗藏着通往密码的秘密。找到正确的图片，成功解压后，揭开加密的flag，才能获得最终的胜利。

#### Solution

修复文件头得到解压密码`ctf@welcome`

![ywbCTF2025final-4](./images/04.webp)

解压得到的图片的exif信息中找到`Y3RmX3lvdV9wYXNzZWQ=`，base64解码得到flag:`ctf_you_passed`

flag

```
🚩flag{ctf_you_passed}
```

### crypto

#### Challenge

> crypto

#### Solution

![ywbCTF2025final-5](./images/05.webp)

flag

```
🚩flag{hnctfqwer34567}
```

### YWB_Crypto_10

#### Challenge

> 在修复古代星象馆的穹顶壁画时，你们在黄道十二宫的镶嵌缝隙中发现一卷残缺的羊皮纸。泛黄的纸面上用褪色墨水写着：5uwSOphsp4poQVBJyTUQfsgxFELy 纸背隐约有抄写者潦草的注释： “此乃大图书馆禁室之钥，须以62星轨重排时序。当心，缺失的日月符号会吞噬自身，正如沙漏倒转时消逝的刻度…”

#### Solution

![ywbCTF2025final-6](./images/06.webp)

flag

```
🚩flag{nisp_9i7u_0kj3e}
```

## Reverse

### re_python

#### Challenge

> easy python

#### Solution

pyinstxtractor解包得到`1.pyc`，反编译得到以下代码

text

```
1# Source Generated with Decompyle++
2# File: 1.pyc (Python 3.7)
3
4
5def check():
6    a = input('plz input your flag:')
7    c = [
8        144,
9        163,
10        158,
11        177,
12        121,
13        39,
14        58,
15        58,
16        91,
17        111,
18        25,
19        158,
20        72,
21        53,
22        152,
23        78,
24        171,
25        12,
26        53,
27        105,
28        45,
29        12,
30        12,
31        53,
32        12,
33        171,
34        111,
35        91,
36        53,
37        152,
38        105,
39        45,
40        152,
41        144,
42        39,
43        171,
44        45,
45        91,
46        78,
47        45,
48        158,
49        8]
50    if len(a) != 42:
51        print('wrong length')
52        return 0
53    b = None
54    for i in range(len(a)):
55        if ord(a[i]) * 33 % b != c[i]:
56            print('wrong')
57            return None
58
59    print('win')
60
61check()
```

exp如下：

text

```
1a = ["f","l","a","g"]
2c = [
3    144,
4    163,
5    158,
6    177,
7    121,
8    39,
9    58,
10    58,
11    91,
12    111,
13    25,
14    158,
15    72,
16    53,
17    152,
18    78,
19    171,
20    12,
21    53,
22    105,
23    45,
24    12,
25    12,
26    53,
27    12,
28    171,
29    111,
30    91,
31    53,
32    152,
33    105,
34    45,
35    152,
36    144,
37    39,
38    171,
39    45,
40    91,
41    78,
42    45,
43    158,
44    8]
45
46b = 0
47for k in range(4):
48    for i in range(1,256):
49        if ord(a[k]) * 33 % i == c[k]:
50            b = i
51
52
53for s in c[4:]:
54    for j in range(0,128):
55        if j * 33 % b == s:
56            a.append(chr(j))
57
58
59flag = "".join(a).replace("e","4")
60print(flag)
```

### RE_C

#### Challenge

> 代码分析

#### Solution

分析代码找到这个字符串`102 108 97 103 123 72 78 67 84 70 109 110 103 49 50 51 52 53 125`

![ywbCTF2025final-7](./images/07.webp)

10进制转字符得到flag

flag

```
🚩flag{HNCTFmng12345}
```

## Web

### YWB_Web_SQL注入_boolblind

#### Challenge

> 获得数据库中flag值

#### Solution

sqlmap一把梭

text

```
1sqlmap -u "http://192.168.20.215:46592/?id=1" -D mylabs -T flagage --dump
```

![ywbCTF2025final-8](./images/08.webp)

flag

```
🚩flag{jKmFcMh5qbzR}
```

# 决赛

## 渗透靶场二

> 完全仿真业务系统，企业场景包含不同类型虚拟机。在该综合场景下完全仿真相关的系统业务考察内容丰富；考察参赛队伍的信息收集、外网打点、经典漏洞、内网横向、内网信息收集、内网提权等。

### 1.通过目录扫描获取flag

text

```
1┌──(root㉿kali)-[~]
2└─# dirsearch -u http://192.168.1.202
3/usr/lib/python3/dist-packages/dirsearch/dirsearch.py:23: DeprecationWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html
4  from pkg_resources import DistributionNotFound, VersionConflict
5
6  _|. _ _  _  _  _ _|_    v0.4.3
7 (_||| _) (/_(_|| (_| )
8
9Extensions: php, aspx, jsp, html, js | HTTP method: GET | Threads: 25 | Wordlist size: 11460
10
11Output File: /root/reports/http_192.168.1.202/_25-07-12_18-07-02.txt
12
13Target: http://192.168.1.202/
14
15[18:07:02] Starting:
16[18:07:03] 403 -    2KB - /.config.inc.php.swp
17[18:07:03] 403 -    2KB - /.config.php.swp
18[18:07:03] 403 -    2KB - /.configuration.php.swp
19[18:07:03] 403 -    2KB - /.idea/
20[18:07:03] 200 -  750B  - /.idea/compiler.xml
21[18:07:03] 301 -  170B  - /.idea  ->  http://192.168.1.202/.idea/
22[18:07:03] 200 -  987B  - /.idea/encodings.xml
23[18:07:03] 200 -  569B  - /.idea/misc.xml
24[18:07:03] 200 -  191B  - /.idea/vcs.xml
25[18:07:03] 200 -    6KB - /.idea/workspace.xml
26[18:07:03] 403 -    2KB - /.index.php.swp
27[18:07:03] 403 -    2KB - /.localsettings.php.swp
28[18:07:04] 403 -    2KB - /.php-version
29[18:07:04] 403 -    2KB - /.php3
30[18:07:04] 403 -    2KB - /.php-ini
31[18:07:04] 403 -    2KB - /.php_cs
32[18:07:04] 403 -    2KB - /.php_history
33[18:07:04] 403 -    2KB - /.phpcs.xml
34[18:07:04] 403 -    2KB - /.php_cs.dist
35[18:07:04] 403 -    2KB - /.phpspec.yml
36[18:07:04] 403 -    2KB - /.phpunit.result.cache
37[18:07:04] 403 -    2KB - /.phpintel
38[18:07:04] 403 -    2KB - /.php_cs.cache
39[18:07:04] 403 -    2KB - /.phptidy-cache
40[18:07:04] 403 -    2KB - /.phpversion
41[18:07:04] 403 -    2KB - /.settings.php.swp
42[18:07:04] 403 -    2KB - /.settings/org.eclipse.php.core.prefs
43[18:07:04] 403 -    2KB - /.svn/text-base/index.php.svn-base
44[18:07:04] 403 -    2KB - /.wp-config.php.swp
45[18:07:05] 400 -    2KB - /\..\..\..\..\..\..\..\..\..\etc\passwd
46[18:07:06] 403 -    2KB - /admin.php3
47[18:07:06] 403 -    2KB - /admin/includes/configure.php~
48[18:07:08] 403 -    2KB - /app/bootstrap.php.cache
49[18:07:08] 403 -    2KB - /app/etc/local.xml.phpunit
50[18:07:09] 403 -    2KB - /bitrix/.settings.php.bak
51[18:07:09] 403 -    2KB - /bitrix/php_interface/dbconn.php2
52[18:07:09] 403 -    2KB - /bitrix/settings.php.bak
53[18:07:10] 403 -    2KB - /conf.inc.php~
54[18:07:10] 403 -    2KB - /conf.php.swp
55[18:07:10] 403 -    2KB - /conf.php.bak
56[18:07:10] 403 -    2KB - /conf.php.old
57[18:07:10] 403 -    2KB - /config.inc.php.txt
58[18:07:10] 403 -    2KB - /config.inc.php~
59[18:07:10] 403 -    2KB - /config.local.php_old
60[18:07:10] 403 -    2KB - /config.local.php~
61[18:07:10] 403 -    2KB - /config.php-eb
62[18:07:10] 403 -    2KB - /config.php.bak
63[18:07:10] 403 -    2KB - /config.php.bkp
64[18:07:10] 403 -    2KB - /config.php.inc
65[18:07:10] 403 -    2KB - /config.php.dist
66[18:07:10] 403 -    2KB - /config.php.inc~
67[18:07:10] 403 -    2KB - /config.php.save
68[18:07:10] 403 -    2KB - /config.php.old
69[18:07:10] 403 -    2KB - /config.php.new
70[18:07:10] 403 -    2KB - /config.php.swp
71[18:07:10] 403 -    2KB - /config.php.txt
72[18:07:10] 403 -    2KB - /config.php.zip
73[18:07:10] 403 -    2KB - /config.php~
74[18:07:10] 403 -    2KB - /configuration.php.old
75[18:07:10] 403 -    2KB - /configuration.inc.php~
76[18:07:10] 403 -    2KB - /configuration.php.dist
77[18:07:10] 403 -    2KB - /configuration.php.save
78[18:07:10] 403 -    2KB - /configuration.php.bak
79[18:07:10] 403 -    2KB - /configuration.php.swp
80[18:07:10] 403 -    2KB - /configuration.php.txt
81[18:07:10] 403 -    2KB - /configuration.php.zip
82[18:07:10] 403 -    2KB - /configuration.php~
83[18:07:11] 403 -    2KB - /configure.php.bak
84[18:07:11] 301 -  170B  - /doc  ->  http://192.168.1.202/doc/
85[18:07:11] 403 -    2KB - /doc/
86[18:07:12] 301 -  170B  - /error  ->  http://192.168.1.202/error/
87[18:07:12] 403 -    2KB - /error/
88[18:07:12] 403 -    2KB - /file_upload.php3
89[18:07:12] 200 -   29B  - /flag.txt
90[18:07:14] 403 -    2KB - /includes/configure.php~
91[18:07:14] 403 -    2KB - /index.pHp
92[18:07:14] 403 -    2KB - /index.php-bak
93[18:07:14] 403 -    2KB - /index.php.
94[18:07:14] 403 -    2KB - /index.php.bak
95[18:07:14] 403 -    2KB - /index.php/login/
96[18:07:14] 403 -    2KB - /index.php3
97[18:07:14] 403 -    2KB - /index.php4
98[18:07:14] 403 -    2KB - /index.php5
99[18:07:14] 400 -    2KB - /index.php::$DATA
100[18:07:14] 403 -    2KB - /index.php~
101[18:07:14] 301 -  170B  - /index_files  ->  http://192.168.1.202/index_files/
102[18:07:14] 200 -    1KB - /license
103[18:07:14] 200 -    1KB - /LICENSE
104[18:07:15] 403 -    2KB - /local_conf.php.bac
105[18:07:15] 403 -    2KB - /local_conf.php.bak
106[18:07:15] 403 -    2KB - /localsettings.php.dist
107[18:07:15] 403 -    2KB - /localsettings.php.bak
108[18:07:15] 403 -    2KB - /localsettings.php.old
109[18:07:15] 403 -    2KB - /localsettings.php.save
110[18:07:15] 403 -    2KB - /localsettings.php.swp
111[18:07:15] 403 -    2KB - /localsettings.php.txt
112[18:07:15] 403 -    2KB - /localsettings.php~
113[18:07:17] 403 -    2KB - /painel/config/config.php.example
114[18:07:17] 403 -    2KB - /phpinfo.php3
115[18:07:17] 403 -    2KB - /phpinfo.php4
116[18:07:17] 403 -    2KB - /phpinfo.php5
117[18:07:18] 403 -    2KB - /pi.php5
118[18:07:18] 200 -    3KB - /pom.xml
119[18:07:18] 200 -    4KB - /ReadMe.md
120[18:07:18] 200 -    4KB - /Readme.md
121[18:07:18] 200 -    4KB - /README.MD
122[18:07:18] 200 -    4KB - /README.md
123[18:07:18] 200 -    4KB - /readme.md
124[18:07:19] 403 -    2KB - /settings.php.dist
125[18:07:19] 403 -    2KB - /settings.php.save
126[18:07:19] 403 -    2KB - /settings.php.old
127[18:07:19] 403 -    2KB - /settings.php.bak
128[18:07:19] 403 -    2KB - /settings.php.swp
129[18:07:19] 403 -    2KB - /settings.php~
130[18:07:19] 403 -    2KB - /settings.php.txt
131[18:07:20] 301 -  170B  - /sql  ->  http://192.168.1.202/sql/
132[18:07:20] 403 -    2KB - /sql/
133[18:07:22] 400 -    2KB - /Trace.axd::$DATA
134[18:07:22] 403 -    2KB - /upload.php3
135[18:07:22] 403 -    2KB - /var/bootstrap.php.cache
136[18:07:23] 400 -    2KB - /web.config::$DATA
137[18:07:23] 403 -    2KB - /wp-config.php.0
138[18:07:23] 403 -    2KB - /wp-config.php.1
139[18:07:23] 403 -    2KB - /wp-config.php.2
140[18:07:24] 403 -    2KB - /wp-config.php-bak
141[18:07:24] 403 -    2KB - /wp-config.php.3
142[18:07:24] 403 -    2KB - /wp-config.php.4
143[18:07:24] 403 -    2KB - /wp-config.php.5
144[18:07:24] 403 -    2KB - /wp-config.php.bak
145[18:07:24] 403 -    2KB - /wp-config.php.6
146[18:07:24] 403 -    2KB - /wp-config.php.8
147[18:07:24] 403 -    2KB - /wp-config.php.7
148[18:07:24] 403 -    2KB - /wp-config.php.backup
149[18:07:24] 403 -    2KB - /wp-config.php.cust
150[18:07:24] 403 -    2KB - /wp-config.php.9
151[18:07:24] 403 -    2KB - /wp-config.php.bak1
152[18:07:24] 403 -    2KB - /wp-config.php.dist
153[18:07:24] 403 -    2KB - /wp-config.php.disabled
154[18:07:24] 403 -    2KB - /wp-config.php.new
155[18:07:24] 403 -    2KB - /wp-config.php.bk
156[18:07:24] 403 -    2KB - /wp-config.php.inc
157[18:07:24] 403 -    2KB - /wp-config.php.old
158[18:07:24] 403 -    2KB - /wp-config.php.orig
159[18:07:24] 403 -    2KB - /wp-config.php.original
160[18:07:24] 403 -    2KB - /wp-config.php.save
161[18:07:24] 403 -    2KB - /wp-config.php.swn
162[18:07:24] 403 -    2KB - /wp-config.php.swo
163[18:07:24] 403 -    2KB - /wp-config.php.txt
164[18:07:24] 403 -    2KB - /wp-config.php.swp
165[18:07:24] 403 -    2KB - /wp-config.php.zip
166[18:07:24] 403 -    2KB - /wp-config.php_
167[18:07:24] 403 -    2KB - /wp-config.php~
168[18:07:24] 403 -    2KB - /wp-config.php_bak
169[18:07:24] 403 -    2KB - /wp-config.php_1
170[18:07:24] 403 -    2KB - /wp-config.php_Old
171[18:07:24] 403 -    2KB - /wp-config.php_new
172
173Task Completed
```

<http://192.168.1.202/flag.txt>

text

```
1flag1:
2flag{HNZJS01qwaszx1m}
```

### 2.通过获取管理员权限得到flag

![ywbCTF2025final-9](./images/09.webp)

扫描找到永恒之蓝漏洞

![ywbCTF2025final-10](./images/10.webp)

flag

```
🚩flag{HNZJS01erdfcv2n}
```

## 应急响应

> 某天客户反馈：服务器操作过一段时间就会非常卡，重启以后就会好一段时间并且重要文件被加密破坏；请你按照下面相关提示完成应急响应帮助客户进行安全加固。

### 1.请你获取攻击者的webshell文件（提交如下例：abc.asp ）

![ywbCTF2025final-11](./images/11.webp)

text

```
1driver.php
```

### 2.请你获取攻击者的webshell密码

![ywbCTF2025final-12](./images/12.webp)

text

```
1hack1234
```

### 3.请你获取攻击者的隐藏用户名

text

```
1Get-LocalUser
```

![ywbCTF2025final-13](./images/13.webp)

text

```
1hack887$
```

### 4.根据内网信息排查，发现攻击者投放了恶意信息收集程序是并且定期执行，排查清理恶意程序并且获取恶意信息收集软件名称（提交如下例：shell ）

![ywbCTF2025final-14](./images/14.webp)

text

```
1SharpHunter
```

### 6.请你恢复被病毒感染的文件获取到敏感信息flag

赛中没做出来，我的工具要联网才能用

首先从勒索信的内容判断出来是GandCrabV5.1，找对应的解密工具解密即可

![ywbCTF2025final-15](./images/15.webp)

![ywbCTF2025final-16](./images/16.webp)

flag

```
🚩flag{fngD_vwfW_JTqI_E4Kl}
```

### 7.请你对恶意样本（.bat文件）进行分析获取恶意域名

火绒剑找到可疑启动项

![ywbCTF2025final-17](./images/17.webp)

打开恶意脚本就看到了

![ywbCTF2025final-18](./images/18.webp)

text

```
1pro.csocools.com
```
