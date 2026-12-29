---
title: 2025 Software System Competition Semi-Finals WriteUp
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2025/03/2025-software-system-competition-semi-finals-writeup
published_at: '2025-03-26'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Forensics
- SpringAOP
summary: 还是遗憾但是长沙真好玩
license: 版权归原作者所有
content_hash: sha256:9a5a051888a3526960d80bf376776cec60c3fb04bcb4e1333fd2bb7891d8dc52
---

> **原文标题**：2025 Software System Competition Semi-Finals WriteUp
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2025/03/2025-software-system-competition-semi-finals-writeup>
> **发布日期**：2025-03-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

还是遗憾但是长沙真好玩

# 2025软件系统安全赛现场赛WriteUp

## MISC

### 5G 信息_TLS

看流量分析能发现有很多SIP流，然后这里选追踪http流可以统一看到(对 sip 协议的流选择 http),然后可以发现提到了 sslkeylog

![image-20250323091356630.png](./images/01.webp)

然后继续看下去能提取出很多 SECRET 什么的

```
SERVER_HANDSHAKE_TRAFFIC_SECRET 9745a631db0b9b715f18a55220e17c88fdf3389c0ee899cfcc45faa8696462c1 994da7436ac3193aff9c2ebaa3c072ea2c5b704683928e9f6e24d183e7e530386c1dcd186b9286f98249b4dc90d8b795
EXPORTER_SECRET 9745a631db0b9b715f18a55220e17c88fdf3389c0ee899cfcc45faa8696462c1 31882156a3212a425590ce171cb78068ee63e7358b587fed472d45d67ea567d98a079c84867a18665732cf0bfe18f0b0
SERVER_TRAFFIC_SECRET_0 9745a631db0b9b715f18a55220e17c88fdf3389c0ee899cfcc45faa8696462c1 1fbf7c07ca88c7c91be9cce4c9051f2f4bd7fb9714920661d026119ebab458db8637089348dd5a92dc75633bdcf43630
CLIENT_HANDSHAKE_TRAFFIC_SECRET 9745a631db0b9b715f18a55220e17c88fdf3389c0ee899cfcc45faa8696462c1 a98fab3039737579a50e2b3d0bbaba7c9fcf6881d26ccf15890b06d723ba605f096dbe448cd9dcc6cf4ef5c82d187bd0
CLIENT_TRAFFIC_SECRET_0 9745a631db0b9b715f18a55220e17c88fdf3389c0ee899cfcc45faa8696462c1 646306cb35d94f23e125225dc3d3c727df65b6fcec4c6cd77b6f8e2ff36d48e2b7e92e8f9188597c961866b3b667f405
```

然后把这个作为 tls 的 key 然后选择导入就能在 http 流找到一个图片就是 flag

![image-20250323091921604.png](./images/02.webp)

### ez_sight

```
1.除最后一层外与池化层外其他隐藏层输出均需要通过激活函数
2.至少需要通过两次池化层
3.注意隐藏之间输出数据格式的匹配，必要时对数据张量进行重塑
4.为保证模型准确性，输入图片应转换为灰度图
```

看到有一样的公告.txt 于是就打明文攻击然后能得到 key 为ffe9e9e9 d65f814a f3c468c9

```powershell
└─$ .\bkcrack.exe -C .\workspace.zip -c 公告.txt -p .\公告.txt
bkcrack 1.7.1 - 2024-12-21
[10:39:27] Z reduction using 687 bytes of known plaintext
100.0 % (687 / 687)
[10:39:27] Attack on 14755 Z values at index 18
Keys: ffe9e9e9 d65f814a f3c468c9
84.9 % (12534 / 14755)
Found a solution. Stopping.
You may resume the attack with the option: --continue-attack 12534
[10:39:33] Keys
ffe9e9e9 d65f814a f3c468c9

└─$ .\bkcrack.exe -C .\workspace.zip -k ffe9e9e9 d65f814a f3c468c9 -U new.zip 123
bkcrack 1.7.1 - 2024-12-21
[10:40:56] Writing unlocked archive new.zip with password "123"
100.0 % (16 / 16)
Wrote unlocked archive.
```

然后发现是一个 AI 题的 MNIST 数据集的神经网络图像识别,队友赛后遗憾解出(没用 tensor 转换导致的)

```python
import torch
import torch.nn as nn
from torchvision import transforms
import os
from PIL import Image
import torch.nn.functional as F
import numpy as np

# 定义网络
class SimpleCNN(nn.Module):
    def __init__(self):
        super(SimpleCNN, self).__init__()
        self.conv1 = nn.Conv2d(
            in_channels=1,
            out_channels=32,
            kernel_size=3,
            stride=1,
            padding=1,
            dilation=1,
            groups=1,
            padding_mode="zeros",
        )  # 卷积层
        self.conv2 = nn.Conv2d(
            in_channels=32,
            out_channels=64,
            kernel_size=3,
            stride=1,
            padding=1,
            dilation=1,
            groups=1,
            padding_mode="zeros",
        )  # 卷积层
        self.pool = nn.MaxPool2d(
            kernel_size=2,
            stride=2,
            padding=0,
            dilation=1,
            return_indices=False,
            ceil_mode=False,
        )  # 池化层
        self.fc1 = nn.Linear(in_features=3136, out_features=128)  # 全连接层
        self.fc2 = nn.Linear(in_features=128, out_features=10)  # 全连接层

    def forward(self, x):
        x = F.relu(self.conv1(x))
        x = self.pool(x)
        x = F.relu(self.conv2(x))
        x = self.pool(x)
        x = x.view(-1, 3136)
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return x

transform = transforms.Compose(
    [
        transforms.Grayscale(num_output_channels=1),  # 转单通道
        transforms.ToTensor(),  # 转tensor(内容为原数值/255, 即0-1)
    ]
)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = torch.load("./password.pt", weights_only=False)  # 加载模型
model.to(device)

if __name__ == "__main__":

    model.eval()
    bmp_dir = "./flag"

    flag = ""
    for i in range(14):
        filename = f"{i}.bmp"
        img_path = os.path.join(bmp_dir, filename)
        img = Image.open(img_path).resize((28, 28)).convert("L")
        # img_tensor = transform(img).unsqueeze(0).to(device) # 使用自定义的transform转tensor
        img_tensor = (
            torch.tensor(np.array(img), dtype=torch.float32).unsqueeze(0).to(device)
        )  # 转tensor(内容为原数值, 不/255, 即0-255(整数转浮点数))

        with torch.no_grad():
            output = model(img_tensor)  # 输出为数量为分类数的向量
            pred = output.argmax(dim=1)  # 取最大值对应的索引
            print(f"文件: {filename}, 预测数字: {pred.item()}")
            flag += str(pred.item())

    print(f"密码: {flag}")

#correct flag:dart{2855dc9b-b8c2-3c82-86d9-6afa9111b715}
```

### RazorCor 彩蛋题

账号密码分别为 dartroot:123,然后能看到有一个图片(其实是 base64 加密后的压缩包),然后又是明文攻击打 PNG

![image-20250323133842539.png](./images/03.webp)

然后得到的压缩包里面的图片是这样的(当时想过读 RGB 的但是没啥思路)

![flag.png](./images/04.webp)

赛后别的师傅指点了一下原来这题是读取 RGB 然后用 n2s 转换并写入图片

```python
from PIL import Image
from libnum import *

def Get_Pixels(img):
    pixels = []
    try:
        img_src = Image.open(img)
        w = img_src.width
        h = img_src.height

        w_begin = 0
        w_end = w
        w_step = 1

        h_begin = 0
        h_end = h
        h_step = 1

        pixel = img_src.convert("RGB")
        for y in range(h_begin,h_end,h_step):
            tmp = []
            for x in range(w_begin,w_end,w_step):
                pixels.append(pixel.getpixel((x, y)))
    except:
            pass
    return pixels

tail = b"\x49\x45\x4E\x44\xAE\x42\x60\x82"
n = 0
file = "flag.png"

while True:
    pixels = []
    out = b""
    print(f"循环{n}次，读取{file}")
    pixels = Get_Pixels(file)
    for i in pixels:
        for j in i:
            if j == 0:
                tmp = b'\x00'
            else:
                tmp = n2s(j)
            out = out + tmp
    if tail in out:
        lst = out.split(tail)
        out = lst[0] + tail
        f = open(f"{n}.png","wb")
        f.write(out)
        f.close()

        file = f"{n}.png"
        n = n + 1
    else:
        break
```

![484.png](./images/05.png)

## Forensics

### DC_Forensics1

小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。 攻击者通过AD CS提权至域管理员，在攻击过程中，攻击者使用有问题的证书模版注册了一张证书，该证书的证书模版名、证书序列号是什么？（格式为模版名-序列号，如CertTemplate-2f000000064287f6f5d6ff4a91000000000006）

整道题都建议是直接在 Exterro FTK Imager 里面选择 export all files 然后到本地 everything 什么的也都比较好写,然后也可以跑火眼了,这里就是去 `C:\Windows\System32\CertLog` 里面寻找然后能找到 edb 文件,然后用给的 ESEDatabaseView 工具打开查看

![image.png](./images/06.webp)

![image.png](./images/07.webp)

MyTem-5400000003eedab5344b2e5da5000000000003

### DC_Forensics2

小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。攻击者在获取域管理员权限后，尝试上传木马文件，但是被杀毒软件查杀，上传的木马文件的绝对路径是什么？（如C:\Windows\cmd.exe） 题目附件同DC-Forensics-1

被杀毒软件查杀那就去找Windows Defender的日志,去找evtx文件,然后去查看

![image-20250323121947856.png](./images/08.webp)

![image-20250323122128643.png](./images/09.webp)

C:\Users\Public\e9caab4405a14fb6.exe

### DC_Forensics3

小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。攻击者从机器中提取出了用户的连接其他机器的Windows企业凭据，凭据的连接IP、用户名、密码是什么？（格式为IP-用户名-密码，如127.0.0.1-sam-123456） 题目附件同DC-Forensics-1

好的又是伟大的 [k1sme4](https://github.com/k1sme4)👴教我了这题,题目说是要凭据的链接 IP 和用户名和密码,那先翻 PS 日志(在 john 用户的默认路径下 `C:\Users\john\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt`)

![image.png](./images/10.webp)

```powershell
net user Administrator Ad9657!
net user john Jo9657!
whoami /all
net user
net user /domain
ntdsutil "ac i ntds" "ifm" "create full c:\copy-ntds" quit quit
cd C:\Users\john\Desktop\
.\add_users.bat
clear
net user
ipconfig
```

然后我们需要获取 MasterKey(用户登录密码、SID 和 16 字节随机数加密后保存在 MasterKey中),MasterKey 是分为用户的和系统的两种,MasterKey 是为了解密 DPAPI blob,参考这篇[文章](https://3gstudent.github.io/%E6%B8%97%E9%80%8F%E6%8A%80%E5%B7%A7-%E8%8E%B7%E5%8F%96Windows%E7%B3%BB%E7%BB%9F%E4%B8%8BDPAPI%E4%B8%AD%E7%9A%84MasterKey)用户 MasterKey的默认位于:
`%APPDATA%\Microsoft\Protect\%SID%`
`C:\Users\<UserName>\AppData\Local\Microsoft\Credentials\<credential_blob>`
`C:\Users\<UserName>\AppData\Roaming\Microsoft\Credentials<credential_blob>`

系统 MasterKey的默认位于:`%WINDIR%\System32\Microsoft\Protect\S-1-5-18\User`
**简要概括就是我们需要先分析 Cred 然后得到指向哪个 MasterKey File 然后我们再去通过 lsadump 得到的 hash 或者如果是 Protected 用户并知道 SID 和密码就可以去解密 MasterKey File 得到 key,最后再拿 key 去解密 Cred 得到最后的信息**

```powershell
mimikatz # lsadump::secrets /system:SYSTEM /security:SECURITY
```

![image.png](./images/11.webp)

然后能先找到 hash 为 `8be2afb7cb82c63b74770e61b5d4938573ad145f`,然后我们就可以解密系统的 MasterKey,然后我们可以先分析一下 Cred 这里发现系统和用户的都有(这里都进行解密但是最后要找的是在用户的 Cred)

#### System

**这里导出后文件其实并不是不存在只是我们看不到,因为自动设置了系统属性 s 和隐藏属性 h**

```powershell
$ dir -Hidden

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a-hs            2023/9/2    12:57          11058 DFBE70A7E5CC19A398EBF1B96859CE5D

$ attrib -h -s DFBE70A7E5CC19A398EBF1B96859CE5D
$ dir

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a--s            2023/9/2    12:57              8 $DSC
-a---            2023/9/2    12:57          11058 DFBE70A7E5CC19A398EBF1B96859CE5D
```

于是我们可以先分析 cred 了

```powershell
dpapi::cred /in:DFBE70A7E5CC19A398EBF1B96859CE5D
```

![image.png](./images/12.webp)

能知道 guidMasterKey 指向为 `461706d7-0e17-40cd-bb2a-20584c2677d0` 但是发现并不是我们需要的 Cred,但是我们这里也一起解密一下

```powershell
dpapi::masterkey /in:461706d7-0e17-40cd-bb2a-20584c2677d0 /system:8be2afb7cb82c63b74770e61b5d4938573ad145f
```

![image.png](./images/13.webp)

然后我们知道 key 为 `0cbf703b58cde2f51a9a958a4263facebef4e12ea4a66f7fd3b63e92c9cab562c911ac5f1cb90e24efb14e11eb9e74f0c619ab871fa2a023e18f753235c1ad4f`,于是最后解密为

```powershell
dpapi::cred /in:DFBE70A7E5CC19A398EBF1B96859CE5D /masterkey:0cbf703b58cde2f51a9a958a4263facebef4e12ea4a66f7fd3b63e92c9cab56 2c911ac5f1cb90e24efb14e11eb9e74f0c619ab871fa2a023e18f753235c1ad4f
```

![image.png](./images/14.webp)

然后按照同样的方法去解密 User 的(一样的步骤了就只贴命令了),就是用户的 MasterKey 要重新拿一次,用户 SID 为 `S-1-5-21-1507239155-486581747-1996177333-1000`,然后密码为 `Jo9657!`,于是用这样去解密拿到 key 就是

#### User

`C:\Users\john\AppData\Roaming\Microsoft\Credentials`

```powershell
attrib -h -s 14396336784B72E4294497641A22A484

dpapi::cred /in:14396336784B72E4294497641A22A484

#MasterKey:61e93ed3-5ca2-4e98-a27b-b8a09fcf618d
attrib -h -s 61e93ed3-5ca2-4e98-a27b-b8a09fcf618d

dpapi::masterkey /in:61e93ed3-5ca2-4e98-a27b-b8a09fcf618d /sid:S-1-5-21-1507239155-486581747-1996177333-1000 /password:Jo9657! /protected

#key:75690187db3d7b10dbad020d97ee3557178b86d34736f60fed190de957366d803c7c46a563bfa08f345a70f7b77578f821c2cc38f5b182c1cfeb7a6b84834125

dpapi::cred /in:14396336784B72E4294497641A22A484 /masterkey:75690187db3d7b10dbad020d97ee3557178b86d34736f60fed190de957366d8 03c7c46a563bfa08f345a70f7b77578f821c2cc38f5b182c1cfeb7a6b84834125
```

![image.png](./images/15.webp)

也就能确定这个是我们要的了

![image.png](./images/16.webp)

![image.png](./images/17.webp)

然后就能看到最后答案了
`172.16.6.25-indiana-Xss89cwsb!@#`

### DC_Forensics4

小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。攻击者创建了一个新用户组和一个新用户，并把这个用户加入了新用户组和域管理员组中，新用户组名、新用户的用户名、新用户的密码是什么？（用户组名和用户名均小写，格式为用户组名-用户名-密码，如admins-sam-123456） 题目附件同DC-Forensics-1

因为这里要找组名,下载了security.evtx然后去找 `Security Group Management` 的东西,最后发现

![image.png](./images/18.webp)

然后去Windos\NTDS文件夹找到ntds.dit然后拿出来导出 hash

```bash
┌──(z3n1th㉿CTF)-[~/Desktop/1]
└─$ impacket-secretsdump -ntds ntds.dit -system SYSTEM  LOCAL
Impacket v0.12.0 - Copyright Fortra, LLC and its affiliated companies

[*] Target system bootKey: 0x8044866ff95b2378568f795d988d1d3e
[*] Dumping Domain Credentials (domain\uid:rid:lmhash:nthash)
[*] Searching for pekList, be patient
[*] PEK # 0 found and decrypted: f3be9e9410d93545451f65dcf50188a4
[*] Reading and decrypting hashes from ntds.dit
Administrator:500:aad3b435b51404eeaad3b435b51404ee:3f0e42db02cf933707a4aa3575bab3b8:::
Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
john:1000:aad3b435b51404eeaad3b435b51404ee:4b679d47454b3bf0ba434d62c09ba644:::
DC$:1001:aad3b435b51404eeaad3b435b51404ee:dbe46b92afe60335e751c96f6c4d7810:::
krbtgt:502:aad3b435b51404eeaad3b435b51404ee:13fcb179f2788c599b27c0cefc445562:::
CLIENT$:1104:aad3b435b51404eeaad3b435b51404ee:c4d288a337abeb621ebb12e40ddf67c9:::
Hannah:3102:aad3b435b51404eeaad3b435b51404ee:9b1d28539cc145c85086f38776169fea:::
Joshua:3103:aad3b435b51404eeaad3b435b51404ee:db03e6daa244825c00d3f7e294d27d6f:::
Isabella:3104:aad3b435b51404eeaad3b435b51404ee:82d1759cdeb5c8725fc8e7788b83e426:::
Kevin:3105:aad3b435b51404eeaad3b435b51404ee:599ed14dfebb2ec097ca628f49e1d423:::
Amber:3106:aad3b435b51404eeaad3b435b51404ee:cf6925a3afed551ed10a5419da377a95:::
Lillian:3109:aad3b435b51404eeaad3b435b51404ee:d3de8712ca56c72eebed117d3565873a:::
Blake:3110:aad3b435b51404eeaad3b435b51404ee:f469f6426abb7f7cb5e8844d4ca76523:::
Samantha:3112:aad3b435b51404eeaad3b435b51404ee:8dedf5bc821230e586b5c21035970744:::
Nicole:3113:aad3b435b51404eeaad3b435b51404ee:dfa885e9a64b5c0384288ffcdc8659e1:::
Logan:3114:aad3b435b51404eeaad3b435b51404ee:838fd57bf783bb09991ae4712131864f:::
Jessica:3116:aad3b435b51404eeaad3b435b51404ee:d095ea11af14fcf4669e76c684d6ec49:::
Charlotte:3117:aad3b435b51404eeaad3b435b51404ee:029123a5809a5c0d2447188266dab17f:::
Francis:3120:aad3b435b51404eeaad3b435b51404ee:6e9c54e1ef0ef8a26d86cbab01686d14:::
Brittany:3124:aad3b435b51404eeaad3b435b51404ee:96f3648994ddb91648ac7b461ba7540e:::
Aaron:3125:aad3b435b51404eeaad3b435b51404ee:1e18c5b51df4e3e2a04cab4a2ddcc606:::
Emily:3126:aad3b435b51404eeaad3b435b51404ee:8f0d151425872dc248b8af7159f24579:::
Katherine:3128:aad3b435b51404eeaad3b435b51404ee:cb809cb896174cf6faf9a2a791bd9d86:::
Nathan:3133:aad3b435b51404eeaad3b435b51404ee:21be91e8953da8ad0513df5a5552e803:::
Bethany:3134:aad3b435b51404eeaad3b435b51404ee:406caf707b7bd627f29f097762fc17cb:::
Derek:3135:aad3b435b51404eeaad3b435b51404ee:a22e1a8440d6d8beb7a77a18edc72c42:::
Abigail:3136:aad3b435b51404eeaad3b435b51404ee:a7e1a39cd7c7f40c1bf2d61baf69e302:::
Daniel:3137:aad3b435b51404eeaad3b435b51404ee:12f1eac19900aae4f5692bfa7ed55fa7:::
Ashley:3142:aad3b435b51404eeaad3b435b51404ee:f030c60a6bba9829fc26a4e4d0707f40:::
Emma:3144:aad3b435b51404eeaad3b435b51404ee:0363dee43a91a09cbf413259bb1a997e:::
Brandon:3145:aad3b435b51404eeaad3b435b51404ee:cb5183ecb944dd2f9d9ffda4666699ee:::
Laura:3146:aad3b435b51404eeaad3b435b51404ee:7912be0e7e04010d855b5aaac0652b21:::
George:3147:aad3b435b51404eeaad3b435b51404ee:5c27498c56f7da5eba7c536f2d4c4c0e:::
Harper:3148:aad3b435b51404eeaad3b435b51404ee:de4e876e5628791377184d233ece9b2f:::
Matthew:3149:aad3b435b51404eeaad3b435b51404ee:1ac5e256431fa8982db64af20d4554f2:::
Benjamin:3151:aad3b435b51404eeaad3b435b51404ee:8bd9a7cf8167c7ae09b2e296f11bf3cd:::
Leah:3153:aad3b435b51404eeaad3b435b51404ee:4245664d67e5b0b8db11abdd0a135908:::
Elizabeth:3159:aad3b435b51404eeaad3b435b51404ee:775689673a62a33cb35117d93c6b8aed:::
Connor:3160:aad3b435b51404eeaad3b435b51404ee:aaaa411583594936b88bbcfbc713bec8:::
Angela:3162:aad3b435b51404eeaad3b435b51404ee:1854c60dc8265016521fcd64007e6ec1:::
Aiden:3165:aad3b435b51404eeaad3b435b51404ee:329b3015e8205a3add613062fd0b49f1:::
Julia:3171:aad3b435b51404eeaad3b435b51404ee:35447ece3cf29380cdf229ed556ad626:::
Charles:3172:aad3b435b51404eeaad3b435b51404ee:fdf77af33704f0f5b9d2d49ef978ac85:::
Adrian:3173:aad3b435b51404eeaad3b435b51404ee:db8ed3ef3d6ef1e9b7e9bab493176a0b:::
Liam:3174:aad3b435b51404eeaad3b435b51404ee:8eadd9d479600d1cb9b51a063dfa298b:::
Brooke:3176:aad3b435b51404eeaad3b435b51404ee:959acd2731022f135ae87c27f15783a6:::
Alan:3177:aad3b435b51404eeaad3b435b51404ee:5603b7c6420640265f9eb7be684241ed:::
Ella:3178:aad3b435b51404eeaad3b435b51404ee:763ecdade02a78f952c71814a0e70c62:::
Caleb:3179:aad3b435b51404eeaad3b435b51404ee:576619eb3d35633613b0581425d74a6f:::
Noah:3180:aad3b435b51404eeaad3b435b51404ee:28a05da8b680cd692c44d78b4789e10f:::
Donald:3181:aad3b435b51404eeaad3b435b51404ee:d9d7c8ac83b284a3c0ab191c31e4e8e0:::
Alexander:3183:aad3b435b51404eeaad3b435b51404ee:c71320f068bd82730c1e8a6e86d9872e:::
Austin:3184:aad3b435b51404eeaad3b435b51404ee:9e9a8992851d382126d798af0f7d4eca:::
Michelle:3187:aad3b435b51404eeaad3b435b51404ee:805a51f35bcfa168ae3c328b9279e70b:::
Adam:3188:aad3b435b51404eeaad3b435b51404ee:e0c59c48452659eb5a885158d725e1e2:::
Isaiah:3189:aad3b435b51404eeaad3b435b51404ee:b37e1f03a36b28bed2bcef6aa492412d:::
Anthony:3191:aad3b435b51404eeaad3b435b51404ee:4ac6515bfd3ea713140a4c2e18922d85:::
mary:3192:aad3b435b51404eeaad3b435b51404ee:1e5f261cdec77428aaa79a0ba5c133af:::
James:3193:aad3b435b51404eeaad3b435b51404ee:9fc8c6b0ac495fa52039ab6e0276a3c3:::
[*] Kerberos keys from ntds.dit
Administrator:aes256-cts-hmac-sha1-96:b4973e980f1126987cf91525d4d97db242d308c314a0c11afa7b3d486faa742f
Administrator:aes128-cts-hmac-sha1-96:866294af0f0a844c77fab4bd5eca9dc7
Administrator:des-cbc-md5:89256d1c02a2b0ba
john:aes256-cts-hmac-sha1-96:2a6743e85897a8880c484aecc0d39700f9aa0c980a8e99ac50489bb553c4ede4
john:aes128-cts-hmac-sha1-96:15346b18cc86078657e6a1555d3e70a0
john:des-cbc-md5:ba540eb094fd04c1
DC$:aes256-cts-hmac-sha1-96:bd90739c9265896a17f387d6e23da294391927b7b9d0f18296d2351904c8721f
DC$:aes128-cts-hmac-sha1-96:b6363a1fe42f1e9a2bbedaf4ef066430
DC$:des-cbc-md5:adef34f4ea7f73da
krbtgt:aes256-cts-hmac-sha1-96:c19ba00f164b26796050ecb884d5f7e13ba0aae086c7486f64660be3d6ff39e9
krbtgt:aes128-cts-hmac-sha1-96:e2e6c395b9b8d172cfb0a42998a233c7
krbtgt:des-cbc-md5:70835157b375df62
CLIENT$:aes256-cts-hmac-sha1-96:f66e981944d3a1650d14d2f9e1b593ed780cf4ee505132aa44cb1ce4b24c5839
CLIENT$:aes128-cts-hmac-sha1-96:10e1b55dbf25099ed30572de6ecee205
CLIENT$:des-cbc-md5:404fcbb67afd5dc1
Hannah:aes256-cts-hmac-sha1-96:f5dfd1876831f3b913965eab3d8af711453b151ba510a81e2431819e011cafa1
Hannah:aes128-cts-hmac-sha1-96:f36eb5f85770dc9af7e4ba9e0854b25e
Hannah:des-cbc-md5:b62ccbd0ab9e25e5
Joshua:aes256-cts-hmac-sha1-96:b430e1c3ac7bd4be593fd51d55e7bbb1953203013f7177e009a1d9da1b516f26
Joshua:aes128-cts-hmac-sha1-96:49890ebe537ae6401af4a3209426f4f1
Joshua:des-cbc-md5:5d4f94ea38a4d525
Isabella:aes256-cts-hmac-sha1-96:f4e36f7525971ee7948ece86656ff3644e1762dfaa2e5e045735de04badd71ff
Isabella:aes128-cts-hmac-sha1-96:b192a765dc7d3b12183081328c66581f
Isabella:des-cbc-md5:c85b23e65761b6e3
Kevin:aes256-cts-hmac-sha1-96:43b7751d1c3074bd9a90719bdfb1de46bc59e8791eb1df6de45e1b0cf1f52071
Kevin:aes128-cts-hmac-sha1-96:3ed50ef7239c1f4fdf7fc05bdfe2f451
Kevin:des-cbc-md5:8546e075df80fd3e
Amber:aes256-cts-hmac-sha1-96:3c51e715c551cbf36706a63dd97bd79f89a95ed1bd46414ce157c48cdd077b76
Amber:aes128-cts-hmac-sha1-96:242c8bd7cd6b79ed5e33d7f7123c9aa8
Amber:des-cbc-md5:6de06e756bad575b
Lillian:aes256-cts-hmac-sha1-96:96b235fb7b694a81c7e136be5342cae8b2f1c151480db55db9d7ebd6b9217c9c
Lillian:aes128-cts-hmac-sha1-96:a97e3811a9d0d25c7eac27a2316e4010
Lillian:des-cbc-md5:df1032b5374f4a98
Blake:aes256-cts-hmac-sha1-96:12b14056196a17ec0852ba677905874ddbb8d8e2ae494286249331e987bc8e51
Blake:aes128-cts-hmac-sha1-96:66ad920ff8ef4a2f8363388a1b700f9f
Blake:des-cbc-md5:ad4523c75be36d85
Samantha:aes256-cts-hmac-sha1-96:14f02ffa4b9bc989eb8a8b8840df596b64a95492a0fe4d8c5561ad41955680b7
Samantha:aes128-cts-hmac-sha1-96:ef51abbe5e1a0d170fd112a1a4a2090c
Samantha:des-cbc-md5:1ad676c27c1ac87f
Nicole:aes256-cts-hmac-sha1-96:5c8d68b7e0ae4fd9e5b36771698bd527a5e88a712ae4c22bd655b19a1915d7b3
Nicole:aes128-cts-hmac-sha1-96:46c9c96fefc6f8b55909ecc69a4881a4
Nicole:des-cbc-md5:b91579ef4510c49e
Logan:aes256-cts-hmac-sha1-96:40591ce121f13256826b8e6af83546432973cf1a5c31a1eb5576f43b6b72a694
Logan:aes128-cts-hmac-sha1-96:511ddca5380e6d4a2e2a0b9d0171ff12
Logan:des-cbc-md5:80f894a29d08928a
Jessica:aes256-cts-hmac-sha1-96:2fe3f0d5cc2b4cba7652870d8d244645c5369bd4d9cb645e40b991b8f7a160ea
Jessica:aes128-cts-hmac-sha1-96:d945d5ebc33231bf815cdfb186e538ef
Jessica:des-cbc-md5:45efd6d023190eea
Charlotte:aes256-cts-hmac-sha1-96:2832b3b4722402b5ee72750dea9b56210db8c7fe7761c168a25db7e1a9d268cf
Charlotte:aes128-cts-hmac-sha1-96:c44ee26970237ce2081a5828cbdabab0
Charlotte:des-cbc-md5:4926089ba8a7e997
Francis:aes256-cts-hmac-sha1-96:0732cfa9e29220872358aaf946985ebda9e167debf0412ee8c5041276ce160fb
Francis:aes128-cts-hmac-sha1-96:76058e2a6419ba17944d9f37ea18093d
Francis:des-cbc-md5:02bf3de9e543e0c2
Brittany:aes256-cts-hmac-sha1-96:fcc16041186d564c5bebc54a32aa76ba9927b8fcc075fc798efc4585352a87db
Brittany:aes128-cts-hmac-sha1-96:cb05e77257066aaa0a894ab322b16de6
Brittany:des-cbc-md5:6e57f19408f27946
Aaron:aes256-cts-hmac-sha1-96:1ad72a9f3b912d104dd301441dae66fc2ef90da01689ffbce1d981c6f7673792
Aaron:aes128-cts-hmac-sha1-96:11c0d01aa7885243337b2f1ae9c455d9
Aaron:des-cbc-md5:37b6676d19b91307
Emily:aes256-cts-hmac-sha1-96:52992869238b0b4839c6db6dda4f6b43720032e47b3249bfe4a19caee2999962
Emily:aes128-cts-hmac-sha1-96:751fe2523800366258088cd9f8c359a1
Emily:des-cbc-md5:13b940b93257cee6
Katherine:aes256-cts-hmac-sha1-96:758b87aa1fbe11963b42b76a46a14778e219815a6b19b87299af146da0082132
Katherine:aes128-cts-hmac-sha1-96:a61b0884284b1fdbe7ad7706270b3c6c
Katherine:des-cbc-md5:0ec7910e76fdda79
Nathan:aes256-cts-hmac-sha1-96:6ed510ea3da9b3b77dadcf0e1f9683ab5c076326eee53f60106f21be03c07e2e
Nathan:aes128-cts-hmac-sha1-96:6e8e3b4765ab033db2b1df04ca4da0fd
Nathan:des-cbc-md5:df9d92b379231613
Bethany:aes256-cts-hmac-sha1-96:44ded16920b1588a48aeb50e4d6e554421f8d2d2e87bf143fc3a53eabd5a97dc
Bethany:aes128-cts-hmac-sha1-96:822b1c8151b0a9c2c29a994b6d9564c2
Bethany:des-cbc-md5:da7c6d928086a49e
Derek:aes256-cts-hmac-sha1-96:913684f108b5a7cccf8333b00530ec9e78712210662de128f9865f61bc8c7dee
Derek:aes128-cts-hmac-sha1-96:47321c9441e1ba242a766bfded0e3bbb
Derek:des-cbc-md5:3e1af2e38adc9852
Abigail:aes256-cts-hmac-sha1-96:70b833e81f210afbe176366ca8ef1f17615c246efce1daa3564488256f12dc6f
Abigail:aes128-cts-hmac-sha1-96:35fa0bc32176efbf7fd3323a7d716908
Abigail:des-cbc-md5:34fb98e0453d0183
Daniel:aes256-cts-hmac-sha1-96:26a3748198d75fb82500077a61e595a7251a8830e1a1e8852bb2c1cd6072edcb
Daniel:aes128-cts-hmac-sha1-96:659897df7220dc3f90624a5a69135fd2
Daniel:des-cbc-md5:b65df86b5d850102
Ashley:aes256-cts-hmac-sha1-96:ab935a669a8fe74c5afd9f47179690022429c3d91fba803ff87f4a34836f008a
Ashley:aes128-cts-hmac-sha1-96:6bc87b24d72e8fb5c6c90934770b3d8b
Ashley:des-cbc-md5:ad2c527f61021f8c
Emma:aes256-cts-hmac-sha1-96:6db06f2f8b92ee46db78c9de9179b7408cbe2af7218d7b3709f3a9cf678a153c
Emma:aes128-cts-hmac-sha1-96:817ab112142e859a216d17db023ae5d6
Emma:des-cbc-md5:c29e4cd64fad0267
Brandon:aes256-cts-hmac-sha1-96:ee2dce89ad6a520d9494dab243f583c484444df7c0a8a6a6211fab37eb54c9f0
Brandon:aes128-cts-hmac-sha1-96:bd3d79603f130ce8bae83e5582190315
Brandon:des-cbc-md5:43aef201ae8f8351
Laura:aes256-cts-hmac-sha1-96:ffc0621435d2072391123b966a339d6116a07efc15291c5dc4d77132b2376edf
Laura:aes128-cts-hmac-sha1-96:13aeb186b5a83518f4bbe7bd2f608b8f
Laura:des-cbc-md5:324349c85b0e1558
George:aes256-cts-hmac-sha1-96:53cae56304a93b6a762617dc0cb5f9f97087e3437ac8b0e299684b355b60e087
George:aes128-cts-hmac-sha1-96:18592734077ae853cf99394b4590c909
George:des-cbc-md5:9ed525c179aedcba
Harper:aes256-cts-hmac-sha1-96:eb304b0b6c0d93076a5f7e67d69d144a0d8b2a4e7b0165a57690ef0335fad0e8
Harper:aes128-cts-hmac-sha1-96:399547164b1c50a2f51d5c42644100c9
Harper:des-cbc-md5:150497198092ea9d
Matthew:aes256-cts-hmac-sha1-96:8e9eb6e892bd0470f9a1d764f41b9cf0865ec3d271f2d3c7a45b48010b7fa755
Matthew:aes128-cts-hmac-sha1-96:630ab00434d159e4c319703348aa5c07
Matthew:des-cbc-md5:01c4850897bc19ae
Benjamin:aes256-cts-hmac-sha1-96:cbf3227b8edb84b7e05cf282acc982bf57ad868d16f31b79bfd64c8402df89a5
Benjamin:aes128-cts-hmac-sha1-96:508e75afd5858721778db4cbc67951d7
Benjamin:des-cbc-md5:20680d0ee6925801
Leah:aes256-cts-hmac-sha1-96:f3c342a8b4fa0d1534ced21b8256e424daecc8ff6c61d304501d183610fa9496
Leah:aes128-cts-hmac-sha1-96:5dc194200a238e33b8853d827e1654dc
Leah:des-cbc-md5:79ce25439e92a838
Elizabeth:aes256-cts-hmac-sha1-96:d7e8aa7e2fdc6ec714492c897e3abe05a96d7d158b7d66a7b580edb33b34472d
Elizabeth:aes128-cts-hmac-sha1-96:93b25e494b6eeb9b72301dcfb94325a7
Elizabeth:des-cbc-md5:cb8aa2b59befba10
Connor:aes256-cts-hmac-sha1-96:ab5e72fd28ec1b4c201bb8ac46fc0fa9fc6cda0f6b4bd47d63559575cab3ec34
Connor:aes128-cts-hmac-sha1-96:6265e830a18293c8ee87e3ea6b7f7665
Connor:des-cbc-md5:6ee65408b68532f2
Angela:aes256-cts-hmac-sha1-96:0e43c362897254dc9cada5f55675c73d7bd7c8ea7f84d759ba1d95d397519d96
Angela:aes128-cts-hmac-sha1-96:cb16ae5aff64fc14da9a22a005b4edc6
Angela:des-cbc-md5:20a8e66d02b03840
Aiden:aes256-cts-hmac-sha1-96:200466c671bfd62756f79c48348789811fe06756b01691dba2db0aad0a420c77
Aiden:aes128-cts-hmac-sha1-96:f83f287a27976e6eced1d1444f5dd6eb
Aiden:des-cbc-md5:eff26db952047920
Julia:aes256-cts-hmac-sha1-96:f566e3af8e52609fdab00ae8cc754e42a5d9a7e4e321b16a369a54669b24e44b
Julia:aes128-cts-hmac-sha1-96:07df647146898a9763571db6a8149e3e
Julia:des-cbc-md5:94087a9ef46b52bf
Charles:aes256-cts-hmac-sha1-96:064f7fe1ee20b21dc1ceaee7efbffa18c45e6b93d6cd50ec72638ee4f1cb8429
Charles:aes128-cts-hmac-sha1-96:9308806bc1d25e296f8edbaafbfa0da6
Charles:des-cbc-md5:7a6b6b2c8c1338bf
Adrian:aes256-cts-hmac-sha1-96:ce703b72d1765e7a0c8791248672e41d8f3a250cb354d088b2a87d5cc767b672
Adrian:aes128-cts-hmac-sha1-96:fa189c0463e0551019863da5c1333978
Adrian:des-cbc-md5:37cb0454ea43b96e
Liam:aes256-cts-hmac-sha1-96:49b1e51560375949e47165759673b0653a3fd3c8dd154d1cc14554509e01495a
Liam:aes128-cts-hmac-sha1-96:c324605385e73ed12980eae8288eee08
Liam:des-cbc-md5:2f3df7cbb073bfd0
Brooke:aes256-cts-hmac-sha1-96:9c8e2fda8f8743a3cf2c549aa6180bdf979484aa56af32b521814bc47097c80e
Brooke:aes128-cts-hmac-sha1-96:6736c776ff203e525d6dea0da3a9d2c7
Brooke:des-cbc-md5:75156832f179e0a4
Alan:aes256-cts-hmac-sha1-96:570208f6a9def255dd5567d6f62d59319d74a0c8c4fb7d281d41533364b907f0
Alan:aes128-cts-hmac-sha1-96:e8319c480d1ed57a1fd250482eb357b6
Alan:des-cbc-md5:7c407ca1cd513d9d
Ella:aes256-cts-hmac-sha1-96:ef150cd991e6a02aae3d74087a90fcc364853d2efb9d3f6e41d09c932a5df897
Ella:aes128-cts-hmac-sha1-96:99e1a83e9a4e96406be2b591f7583b22
Ella:des-cbc-md5:a8f46ee0a720e39b
Caleb:aes256-cts-hmac-sha1-96:95da18fecd659b13d89bacfe18eb321244a1b15cda8511a754b1eb76f16a912a
Caleb:aes128-cts-hmac-sha1-96:87fa1125ffe9d62a7f9b9e90c3caede0
Caleb:des-cbc-md5:ae7cf2dce92ad0e3
Noah:aes256-cts-hmac-sha1-96:a6f754e6b93cad1b3472a627ab007a710819569e9d3b44d0688dab92d2f93efd
Noah:aes128-cts-hmac-sha1-96:e9d4cebb4b663b32b17caed3c3c64edc
Noah:des-cbc-md5:ea0b2a4cea70e6e9
Donald:aes256-cts-hmac-sha1-96:f25cb2dc1269780ce6c366ee4a78a40f443ff9521e49ea709bee4b0b1e7fc5b3
Donald:aes128-cts-hmac-sha1-96:433c504d6b77d6c297605d272b02ae3d
Donald:des-cbc-md5:8cb5589152316eda
Alexander:aes256-cts-hmac-sha1-96:0aafdbdcc39a3b5d3d79e51aeff82e75dcf9cd0beba1b5c79abdfbac757e597c
Alexander:aes128-cts-hmac-sha1-96:3e7e13a98af4e2e8c1bd5c3abc00d729
Alexander:des-cbc-md5:a79832e3b658491c
Austin:aes256-cts-hmac-sha1-96:2942adb6d614d9c805f86de96ed7d83bb10d39772b83425a6b9cec610f9ad7e3
Austin:aes128-cts-hmac-sha1-96:210743007b2ee4578e9faef2c91905a0
Austin:des-cbc-md5:c81f8c464c0e97ae
Michelle:aes256-cts-hmac-sha1-96:077152b6daaa372437c6fdd3b28d95e4bfaaf3fa68c665dce5a0f101482d0cfd
Michelle:aes128-cts-hmac-sha1-96:21251e328b8cb3b84184d5485765aa86
Michelle:des-cbc-md5:f25d6eb3f8439e31
Adam:aes256-cts-hmac-sha1-96:3894f2ac25768a95e1f537224aa1949c72c0fe4a5f3cf06fdb43a91d34b9724e
Adam:aes128-cts-hmac-sha1-96:62b6a054a409457f540c44ea0ace2c3b
Adam:des-cbc-md5:cea72ab98a1562f2
Isaiah:aes256-cts-hmac-sha1-96:5eded632130c72fa261669cd660e353f9dcb1579a27b866a21345a8bc0d56b81
Isaiah:aes128-cts-hmac-sha1-96:616855dfb064127290371b24824fb929
Isaiah:des-cbc-md5:a7c28097c2f76d38
Anthony:aes256-cts-hmac-sha1-96:511d25e2720b6432d4b1d07583038c47667a106050a7375a3ef30d6f72df8e85
Anthony:aes128-cts-hmac-sha1-96:bb1fe1afb0cc57c421efef129a689a76
Anthony:des-cbc-md5:c4fbfd234f2a897a
mary:aes256-cts-hmac-sha1-96:7dde43d29a88d5ba112ef65504f0fbb816e338cfd0dbd0a00ca5bf4f71e68c71
mary:aes128-cts-hmac-sha1-96:f3354f18e63831179775895da3e2132b
mary:des-cbc-md5:e64ab92f83673123
James:aes256-cts-hmac-sha1-96:fc0072f9ff62c0c9e573f15f58a65af617003e4466ebfcfd8cb707b4e0a0e00b
James:aes128-cts-hmac-sha1-96:24cb2366b831cdd0dee62173fcd0123d
James:des-cbc-md5:79d6c837ef9b6d4a
[*] Cleaning up...
```

然后爆破 hash 就好了

![image.png](./images/19.webp)

maintainer-james-3011liverpool!

## WEB

### justdeserialize

#### break

SpringAOP 的链子,先看瓜皮的(我先咕咕)

<https://gsbp0.github.io/post/%E8%BD%AF%E4%BB%B6%E6%94%BB%E9%98%B2%E8%B5%9B%E7%8E%B0%E5%9C%BA%E8%B5%9B%E4%B8%8A%E5%AF%B9justdeserialize%E6%94%BB%E5%87%BB%E7%9A%84%E5%87%A0%E6%AC%A1%E5%B0%9D%E8%AF%95/>

#### fix

问了写出来的师傅是把 User 类的 compare 方法 ban 掉就过了(这里的 repair.sh 不需要替换文件,直接重启服务就好了)

## PWN

### encoder

#### break

<https://blog.akyuu.space/2024/07/07/Competitions/2024cqgame1/>

#### fix

直接上通防然后过了, [evilpatcher](https://github.com/TTY-flag/evilPatcher)
