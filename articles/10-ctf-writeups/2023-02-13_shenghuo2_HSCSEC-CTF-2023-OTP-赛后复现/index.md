---
title: HSCSEC CTF 2023 OTP 赛后复现
author: shenghuo2
blog_name: shenghuo2's Blog
blog_url: https://blog.shenghuo2.top/
source_url: https://blog.shenghuo2.top/posts/hscsec-ctf-2023-otp-%E8%B5%9B%E5%90%8E%E5%A4%8D%E7%8E%B0
published_at: '2023-02-13'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 知识
- Misc
- Crypto
summary: 考点 PGP加密系统是采用公开密钥加密与传统密钥加密相结合的一种加密技术。它使用一对数学上相关的钥匙，其中一个（公钥）用来加密信息，另一个（私钥）用来解密信息。 一次性密码（One Time Password，简称OTP），又称“一次性口令”，是指只能使用一次的密码。
license: 版权归原作者所有
content_hash: sha256:b14dbfd93785c4e485f24a1fac922172fb48bf8d721b8ff14211644c48493c7a
---

> **原文标题**：HSCSEC CTF 2023 OTP 赛后复现
> **作者 / 博客**：shenghuo2（[shenghuo2's Blog](https://blog.shenghuo2.top/)）
> **原文链接**：<https://blog.shenghuo2.top/posts/hscsec-ctf-2023-otp-%E8%B5%9B%E5%90%8E%E5%A4%8D%E7%8E%B0>
> **发布日期**：2023-02-13 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

警告

本文最后更新于 2023-02-13，文中内容可能已过时。

考点

PGP加密系统是采用公开密钥加密与传统密钥加密相结合的一种加密技术。它使用一对数学上相关的钥匙，其中一个（公钥）用来加密信息，另一个（私钥）用来解密信息。

一次性密码（One Time Password，简称OTP），又称“一次性口令”，是指只能使用一次的密码。

这道题有些没见过的知识点，加上附件有些问题，赛后复现一下

解压压缩包，压缩包注释

### 获得密钥

```
@4VM*2U959%9-:UI*5&I66%%Z47I253%:4%0P.5!4,#D`
`
```

解码顺序uuencode base64 base32

根据提示 解码的每一步都有用，把解码过程存一份

```
@4VM*2U959%9-:UI*5&I66%%Z47I253%:4%0P.5!4,#D`
`

SkJKVUdVMkZJTjVXQzQzRU1ZPT09PT09

JBJUGU2FIN5WC43EMY======

HSCSEC{asdf
```

用VeraCrypt挂载，密码是 `HSCSEC{asdf`

[![image-20230213202226225](./images/01.webp)](https://file.shenghuo2.top/typecho/202302132022321.png?size=large)

得到一个邮件文件eml和备忘录.txt 还有pgp私钥

[![image-20230213203644089](./images/02.webp)](https://file.shenghuo2.top/typecho/202302132036130.png?size=large)

备忘录里面是flag3 用uuencode解密

```
flag3:}
```

双击打开eml，默认win10会用自带的邮件打开

[![image-20230213202358596](./images/03.webp)](https://file.shenghuo2.top/typecho/202302132023656.png?size=large)

保存所有附件

### PGP解密

> *ASC文件*通常被用作由PGP使用的装甲ASCII文件

asc是使用PGP密钥加密的文件，可以用PGP Desktop解密

不过需要破解版，这里使用免费的Kleopatra软件

官网下载www.gpg4win.org

安装后选择证书，导入

[![image-20230213203114928](./images/04.webp)](https://file.shenghuo2.top/typecho/202302132031985.png?size=large)

或者，双击pgp打开也可以导入证书

[![image-20230213203815633](./images/05.webp)](https://file.shenghuo2.top/typecho/202302132038678.png?size=large)

然后双击asc解密即可

密码是刚才解密过程中得到的

```
SkJKVUdVMkZJTjVXQzQzRU1ZPT09PT09
```

[![image-20230213204101034](./images/06.png)](https://file.shenghuo2.top/typecho/202302132041083.png?size=large)

解密成功后全部保存

[![image-20230213204259005](./images/07.webp)](https://file.shenghuo2.top/typecho/202302132042053.png?size=large)

得到encrypted文件，其实还是个eml文件，重命名打开

### OTP解密

保存附件OTP.rar 解压得到OTP.exe

这里本意是让我们通过OTP（一次性密码）来进行解密，输入正确的密钥可以得到flag

#### 方法一

但是这里已知这是用python打包的exe，尝试逆向

[![image-20230213204657533](./images/08.webp)](https://file.shenghuo2.top/typecho/202302132046602.png?size=large)

[![image-20230213204705032](./images/09.webp)](https://file.shenghuo2.top/typecho/202302132047149.png?size=large)

因为出题的时候没有混淆，所以也可以用逆向的方式获得flag2

```
flag2:T0tpls_sAv3
```

然后我们尝试一下使用正常方法获取OTP

#### 方法二

OTP的密钥是以base32的方式存储的

也就是刚才得到的

```
JBJUGU2FIN5WC43EMY======
```

这里这道题是使用的TOTP (Time-based OTPs) 基于时间的OTP

密钥是根据时间动态变化的

用到python的一个库pyotp <https://github.com/pyauth/pyotp>

```python
import pyotp
totp = pyotp.TOTP('JBJUGU2FIN5WC43EMY======')
print(totp.now())
```

这样可以生成现在的密钥

[![image-20230213205620296](./images/10.webp)](https://file.shenghuo2.top/typecho/202302132056354.png?size=large)

可以看到正确生成了

#### 方法三

也可以使用OTP管理器 比如电脑端的`Thetis Key Manager`

安卓端的`Authenticators`，

是否见过微软的动态验证码，扫描二维码绑定，那个就是TOTP

生成二维码的话可以用这段代码

```
import pyotp
import qrcode

qr_uri = pyotp.totp.TOTP('JBJUGU2FIN5WC43EMY======').provisioning_uri('test')
img = qrcode.make(qr_uri)
img.get_image().show()
```

[![image-20230213205909222](./images/11.webp)](https://file.shenghuo2.top/typecho/202302132059280.png?size=large)

用手机软件扫描也是一样的，得到6位动态密钥

然后我们拼起来得到flag

```
HSCSEC{asdfT0tpls_sAv3}
```
