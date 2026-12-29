---
title: 某习惯app的Signature分析与vip破解
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2025/05/10/%E6%9F%90%E4%B9%A0%E6%83%AFapp%E7%9A%84Signature%E5%88%86%E6%9E%90%E4%B8%8Evip%E7%A0%B4%E8%A7%A3
published_at: '2025-05-10'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hexo Theme Redefine
- 实战
- Reverse
- 安卓
summary: '脱壳 360的壳，这里上frida-dexdump就可以了 请求Signature分析测试一下激活码的接口 12345678910111213141516171819POST /daily/app/flag/flagShow
  HTTP/1.1Host: xianbeikeji.comAccept-Language: z...'
license: 版权归原作者所有
content_hash: sha256:1614925240b30a36d7585f140ff9c92e2c23d1b326249faeb02f8a6b3c102b75
---

> **原文标题**：某习惯app的Signature分析与vip破解
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2025/05/10/%E6%9F%90%E4%B9%A0%E6%83%AFapp%E7%9A%84Signature%E5%88%86%E6%9E%90%E4%B8%8Evip%E7%A0%B4%E8%A7%A3>
> **发布日期**：2025-05-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 脱壳

![image-20250510132247271](./images/01.webp)

360的壳，这里上frida-dexdump就可以了

# 请求Signature分析

测试一下激活码的接口

![image-20250510121157773](./images/02.webp)

```iseeu
POST /daily/app/flag/flagShow HTTP/1.1
Host: xianbeikeji.com
Accept-Language: zh-CN,zh;q=0.8
User-Agent: okhttp-okgo/jeasonlzy
Token: eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJzdWIiOiI2OGRlNDJkNmZjYjI0ZmFjOTQyOWFkNzE3NjY2YmE5YSIsImlhdCI6MTc0NjgzMTUwMH0.FtiqJoz-h1gBTRPtvU72QeQc1OVe_Abf_XUGgIrPzbteRsPkxUYPvidHGMuzAn-18n1XLiQeUTTjvmR1fhpu_A
Channel: _vivo
Deviceinfo: Xiaomi|M2007J22C|13
Platform: 1
Clientversion: 6.25
Deviceid: 0000000025a6708625a6708600000000
Timestamp: 1746842045674
Nonce: 0006a765c4cf43d298a506739fbee1ac
Signature: 3b018283c1bde1b5ba53140ef95a48ec9d0358a2bee2886e7b4a1a6c7a1b1cfe
Content-Type: application/json;charset=utf-8
Content-Length: 0
Accept-Encoding: gzip, deflate, br
Connection: keep-alive
```

![image-20250510100821848](./images/03.webp)

Frida-dexdump出来，class05中可找到api

![image-20250510100912169](./images/04.webp)

在classes中可找到参数

![image-20250510101248535](./images/05.webp)

```iseeu
POST /daily/app/user/loginV2 HTTP/1.1
Host: xianbeikeji.com
Accept-Language: zh-CN,zh;q=0.8
User-Agent: okhttp-okgo/jeasonlzy
Channel: _vivo
Deviceinfo: Xiaomi|M2007J22C|13
Platform: 1
Clientversion: 6.25
Deviceid: 0000000025a6708625a6708600000000
Timestamp: 1746831380032
Nonce: b0e5757c386c4fb085f61216a751a244
Signature: ce2f0ea7ab92e705ec6ba95e5e99efe252707924600960a3dc96f43effc8a6a5
Content-Type: application/json;charset=utf-8
Content-Length: 58
Accept-Encoding: gzip, deflate, br
Connection: keep-alive

{"account":"17304085257","captcha":"724975","loginType":2}
```

![image-20250510070236594](./images/06.webp)

最后在class02找到DailyCallBack类

![image-20250510102129920](./images/07.webp)

追踪到sb.e，发现是hmac算法

![image-20250510102837949](./images/08.webp)

```iseeu
function hook_sign(){
    Java.perform(function(){
        var sign1 = Java.use("sb.d")
        var enc = sign1.e
        enc.implementation = function(key, parms){
            printStack()
            console.log("key -> ", key, "params =>", parms)
            var result = this.e(key, parms);
            console.log(result)
            return result
        }
    })
}
```

hook结果与抓包一致

![image-20250510103223829](./images/09.webp)

python成功重构

![image-20250510112058303](./images/10.webp)

python伪造请求

```iseeu
import hmac
import hashlib
import requests
import json
import time
import uuid
# 请求 URL

def getSignature(headers, data):
    # 请求体
    param_list = []

    param_list.append(headers['Channel'])
    param_list.append(headers['Deviceinfo'])
    param_list.append(headers['Deviceid'])
    param_list.append(headers['Clientversion'])
    param_list.append(headers['Nonce'])
    param_list.append(headers['Platform'])
    param_list.append(headers['Timestamp'])
    param_list.append(data)
    param_list.sort()
    param_str = ''.join(str(item) for item in param_list)
    #print(param_str)
    key = b"06fdrlDr625oTBbW"
    message = (param_str).encode()
    hmac_sha256 = hmac.new(key, message, hashlib.sha256)

    # 输出结果（返回的是一个字节对象）
    return hmac_sha256.hexdigest()

# 请求头
headers = {
    'Accept-Language': 'zh-CN,zh;q=0.8',
    'User-Agent': 'okhttp-okgo/jeasonlzy',
    'Channel': '_vivo',
    'Deviceinfo': 'Xiaomi|M2007J22C|13',
    'Platform': '1',
    'Clientversion': '6.25',
    'Deviceid': '0000000025a6708625a6708600000000',
    'Token': 'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzUxMiJ9.eyJzdWIiOiI2OGRlNDJkNmZjYjI0ZmFjOTQyOWFkNzE3NjY2YmE5YSIsImlhdCI6MTc0NjgzMTUwMH0.FtiqJoz-h1gBTRPtvU72QeQc1OVe_Abf_XUGgIrPzbteRsPkxUYPvidHGMuzAn-18n1XLiQeUTTjvmR1fhpu_A',
    'Timestamp': str(int(time.time())),
    'Nonce': str(uuid.uuid4()).replace("-", ""),
    'Signature': None,
    'Content-Type': 'application/json;charset=utf-8',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
}

data = {
    "activeCode": "1919810"
}

data = json.dumps(data).replace(" ", "")

Signature = getSignature(headers, data)
print(Signature)
headers['Signature'] = Signature
#print(headers)

url = 'https://xianbeikeji.com/daily/app/user/exchangeActiveCode'

response = requests.post(url, headers=headers, data=data)

print(response.status_code)
print(response.text)
```

![image-20250510120457892](./images/11.webp)

# Vip破解

![image-20250510121013521](./images/12.webp)

![image-20250510124702778](./images/13.webp)

追踪到u3.e这个类

![image-20250510124644197](./images/14.webp)

```iseeu
function hook_user(){
    Java.perform(function(){
        var User = Java.use("com.itally.base.data.bean.UserInfo")
        var isVip = User.isVip
        isVip.implementation = function () {
                let res = this.isVip()
                this.setVipFlag(1)
                this.setVipType(1)
                console.log(res)
                return true;
        };

    })
}
```

hook这两处位置

![image-20250510131537303](./images/15.webp)

现在已经是永久会员了

![image-20250510131932044](./images/16.webp)

![image-20250510131949424](./images/17.webp)
