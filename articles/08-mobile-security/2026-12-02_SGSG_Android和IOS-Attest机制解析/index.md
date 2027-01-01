---
title: Android和IOS Attest机制解析
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/%E6%9D%82%E9%A1%B9/%E5%8F%8D%E4%BD%9C%E5%BC%8A/ios_android_TEE
published_at: '2026-12-02'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- 反作弊
summary: 复习Android和IOS的Attest设备可信证明机制
license: 版权归原作者所有
content_hash: sha256:9f4d63252d220edad16341ed3b738890a634f460833739bdee13c7bd5ae5a975
---

> **原文标题**：Android和IOS Attest机制解析
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/%E6%9D%82%E9%A1%B9/%E5%8F%8D%E4%BD%9C%E5%BC%8A/ios_android_TEE>
> **发布日期**：2026-12-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2026-12-02Updated 2026-12-03[杂项](/categories/%E6%9D%82%E9%A1%B9/) / [反作弊](/categories/%E6%9D%82%E9%A1%B9/%E5%8F%8D%E4%BD%9C%E5%BC%8A/)18 minutes read (About 2653 words)

复习Android和IOS的Attest设备可信证明机制

### 何为 Attest

想象一台设备，rom是魔改的，内核挂了一堆hook，sdk采上来的所有设备环境特征项都是隐藏或者monk过的，设备prop全部做过魔改，无法分辨bl是否解锁，avb签名是否正常，或者更极端的情况，这根本不是一台手机，而是成本更低的多开虚拟机，或者压根连设备都没有，直接是协议刷的，所有的设备参数都是拼上去的
在高强度的对抗场景下，常规的采集方式取得的设备信息是无法保证可信的，但是Android和IOS都有一条保底机制，用于保证在设备的rom高强度魔改时，仍然有办法判断设备是否可信，那就是包含在TEE模块(可信执行环境)里的`Attest`机制

### 可以从Attest中拿到什么信息

无论IOS还是Android，Attest证明的主体都是一条3层证书链，最关心的风控信息都是附加在证书拓展字段中的

#### Android

Android Attestation证明叶证书拓展中包含以下字段

- **attestationVersion** 认证结构版本
- **attestationSecurityLevel** TEE认证等级，分为 **Software**,**TrustedEnvironment**,**StrongBox**三种，其中Software不可信
- **keyMintVersion** KeyMint实现版本号
- **keyMintSecurityLevel** 密钥载体安全等级，同上
- **attestationChallenge** APP请求签发证明时传入的随机数，用于防止请求重放
- **softwareEnforced** keystore服务写入的策略列表，root后可改
- **teeEnforced** 由tee硬件写入的策略列表，除非tee漏洞否则不可改

**softwareEnforced** 和 **teeEnforced** 包含以下字段

- **rootOfTrust**
  - **verifiedBootKey** 系统rom签名(sha256摘要)
  - **deviceLocked** bl锁状态
  - **verifiedBootState** 镜像状态，官方或自签镜像，
  - **verifiedBootHash** 系统启动分区所有镜像的哈希摘要
- **osVersion** 安卓版本号
- **osPatchLevel** 安全补丁年月(部分高敏app可能通过这一条直接屏蔽所有ghostlock等root漏洞未修复的机型)
- **vendorPatchLevel**/**bootPatchLevel** 厂商和启动分区补丁日期
- **moduleHash** KeyMint4以上启用，记录了系统apex目录下所有模块的hash
- **attestationApplicationId**
  - **packageInfos** 和请求APP共享同一uid的app包名列表
  - 请求APP的sha256签名
- 设备机型参数
  - **attestationIdBrand** 品牌
  - **attestationIdDevice** 设备代号
  - **attestationIdProduct** 产品名
  - **attestationIdManufacturer** 制造商
  - **attestationIdModel** 机型型号

可以看到至少这里就让改机和虚拟机相当难搞了，虚拟机连TEE设备都没有，只能签`Software`级别的证书，等于没用，而协议也得想办法去魔改安卓设备把TEE服务代理出来，而且不能1机拖多号，这一点在后续的RKP密钥更新机制中会讲到

#### IOS

IOS和Android稍有不同，给出的风控信息也相对克制，简单地说就是IOS Attest提供两种风控功能，一种是初始化App的Attest时Apple服务器会发给客户端一个`Receipt`,客户端再把这个`Receipt`发给App服务端，服务端可以定期把`Receipt`再发送到Apple服务器来换取这台设备的风控数据
Apple提供以下几个重要的数据

- `App ID` 包名
- `Attested Public Key` Attest初始化时创建的公钥，这一点在后续Attest机制解析时会说明
- `Creation Time` 签发时间，用于防重放
- `Client Hash` 初始化Attest时的challenge hash，用于绑定receipt和接受初始化请求的客户端
- `Risk Metric` 该设备为请求的APP 30天内初始化Attest(从Apple服务器签发密钥)的次数

这个实际上是不经常查询的，下面这个`Assertion`是更加常用的
`Assertion`的字段很简单，就`rpIdHash`(包名hash)，`counter`(每生成一次都会递增，只有重新初始化Attest才重置，用于防重放)和`signature`3个重要字段
其中`signature`的风控思路和Android不大一样，`signature`实质上和APP自身的请求签名服务的功能完全一样，主要是为了防协议刷的请求，`signature`会将请求参数，counter，包名，APP签名全部混在一起用TEE设备里的私钥签出一份签名保证请求来自一台真实ios设备

### Attest的密码学保障

Attest通过非对称加密保证从TEE设备生成的报告是未被篡改的，且只能从TEE设备生成
这里稍微扯一点密码学的内容，所谓签名，就是跑椭圆曲线算法，椭圆曲线算法定义下的加法为 `画一条直线穿过曲线上的点 P 和 Q，找到第三个交点 R，满足 P + Q + R = 0`(一个字也看不懂)
然后有一个公开约定好的起点G，约定等式 $G * d = Q$ ，其中d就是私钥，Q就是公钥
这套算法的好处在于，生成一对密钥非常快，只需要跑d次计算就能直接得到公钥，但是破解非常难(至少现在很难)，现在还不存在一种优于暴力枚举的算法能通过Q反推出d

签名过程就是先生成一个随机数k，然后计算一个临时点 $R=G*k$，然后取R的横坐标为r,然后再取签名对象的sha256 hash，代入表达式 $s = k^{-1} \cdot (h + r \cdot d) \bmod n$
这个时候(r,s)这一对数就是签名的结果
验证的过程就不细说了，总之就是有一种算法，可以用公钥Q和签名结果(r,s)以及接收方收到的原文hash快速验证等式是否成立，如果成立则说明确实是对于的私钥签的，且hash匹配

在证书链体系中，中间证书的签发首先需要组装根CA名，中间CA名，中间CA公钥等信息用于提出申请，根证书将这些信息sha256后产出一份根证书担保的签名，然后中间证书再用自己的私钥给Attest结果证明，如果直接修改Attest结果的明文，签名结果无法验证，如果自签证书修改Attest结果后重签，服务端可根据证书链向上检查证书可信程度，自签的证书的签发方不是google根证书，也无法伪造签发方，因为没有上一级证书对签发申请生成签名（证书主体包含公钥和上一级证书生成的签名结果）

### Attest实现细节

#### Android

安卓的Attest流程完全在设备本地进行，采用3级证书链，根证书是google管理的信任证书，不会进入设备，设备签发证明使用的是由google使用根证书签发的中间证书，以防止根证书泄露导致整个信任体系瓦解，由中间证书再签发叶证书
在以前，证书通常是预先烧录在keybox设备中的，但证书泄露的问题无法忽视，一旦证书泄露，相当于整一批次设备的可信前提都不存在了，因此google引入了RKP机制并在Android 16 后强制执行，将中间证书改为由google服务器签发，并设置短有效期，这一点还有另外一个好处就是每台设备的证书现在都是不一样的了，以前为了保护用的隐私，同一批设备的keybox的证书都是完全一样的，也就是就算把Attest服务代理出来1拖10也不会有什么问题，而RKP机制下所有设备的证书都是完全不同且定期更新的，因此这时再1拖10，在后台看到就是10个用户共享一个证书公钥

安卓的Attestation请求接受一个challenge值，可以用于绑定请求hash，然后App调用keystore服务通过binder调用HAL调用TEE设备生成硬件证明，中间数据通过parcel传输

#### 对抗尝试

当数据在TEE设备内部时，我们无能为力，如果我们想攻破这层可信设备，我们只能在数据已经来到binder时做动作，同时想要对数据做篡改也是不可能的，上文的密码学保障已经保证了在证书不泄露的前提下绝无可能伪造attestation报告的内容，所以主流的做法是 `TEE转发`
我们注意到，当数据离开TEE设备后，我们实际上可以随意读取和传输，我们还注意到，因为请求是APP通过binder发送的，因此如果我们在不可信设备上把binder hook了，先拦截APP调用的参数，然后把参数传递给另一台正常的设备（我们在正常的设备发起请求，在正常的设备提取结果，完全不需要root），然后再把正常设备生成的结果传输回binder塞给APP做伪造，所以似乎这里确实存在伪造的可能性

核心调用链为
`APP` -> `IKeystoreSecurityLevel::generateKey(descriptor, attestKey, keyParams[], flags, entropy)` -> `keystore2 service` -> `IKeyMintDevice::generateKey(keyParams[], attestationKey)` -> `ioctl(/dev/trusty-ipc 或 /dev/tee0) 进入TEE设备`

`KeyMint 设备` -> `keystore2` -> `证书链保存至sql缓存，返回handle` -> `IKeystoreSecurityLevel::generateKey()` -> `APP 获取key metadata`
随后APP需要调用`KeyStore.getCertificateChain(alias)`获取缓存的证书链

两次IPC都是走binder调用，所以显而易见我们在客户端可以拦截`IKeystoreSecurityLevel::generateKey`和`KeyStore.getCertificateChain(alias)`，密钥缓存等都保存在服务端，然后走每次拉去密钥都从服务端取，或者只拦截`IKeystoreSecurityLevel::generateKey`，把密钥存在客户端的sql缓存

这里看着很美好，但是有一个问题，我们之前提到的证书拓展字段中，有一条**attestationApplicationId**记录了调用方的包名，而在干净的转发服务端上我们无论如何也没法改这个参数，这个参数由keystore2服务自行填入，也就是我们签出的证书，**调用方的包名是错误的**

Android和IOS Attest机制解析

<https://sgsgsama.github.io/杂项/反作弊/ios_android_TEE/>

###### Author

SGSG

###### Posted on

2026-12-02

###### Updated on

2026-12-03

###### Licensed under

#[反作弊](/tags/%E5%8F%8D%E4%BD%9C%E5%BC%8A/)
