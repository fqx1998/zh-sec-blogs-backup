---
title: 第十八届软件系统安全赛半决赛取证DC
author: xyaxxya
blog_name: Yiyi
blog_url: https://xyaxxya.github.io/
source_url: https://xyaxxya.github.io/posts/caa2ab8d.html
published_at: '2026-02-08'
archived_at: '2027-01-01'
category: 02-redteam-intranet
tags:
- 取证溯源
summary: 1.小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。 攻击者通过AD CS提权至域管理员，在攻击过程中，攻击者使用有问题的证书模版注册了一张证书，该证书的证书模版名、证书序列号是什么？（格式为模版名-序列号，如CertTemplate-2f000000064287f6f5d…
license: 版权归原作者所有
content_hash: sha256:3cc2130d5bc4d6fbdcaa3a4c71cfeaa2defde01a358f62023b5af148d785b741
---

> **原文标题**：第十八届软件系统安全赛半决赛取证DC
> **作者 / 博客**：xyaxxya（[Yiyi](https://xyaxxya.github.io/)）
> **原文链接**：<https://xyaxxya.github.io/posts/caa2ab8d.html>
> **发布日期**：2026-02-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 1.小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。 攻击者通过AD CS提权至域管理员，在攻击过程中，攻击者使用有问题的证书模版注册了一张证书，该证书的证书模版名、证书序列号是什么？（格式为模版名-序列号，如CertTemplate-2f000000064287f6f5d6ff4a91000000000006）'、[#](#1%E5%B0%8F%E6%A2%81%E7%9A%84%E5%9F%9F%E6%8E%A7%E6%9C%BA%E5%99%A8%E8%A2%AB%E9%BB%91%E5%AE%A2%E6%94%BB%E5%87%BB%E4%BA%86%E8%AF%B7%E4%BD%A0%E6%89%BE%E5%87%BA%E4%B8%80%E4%BA%9B%E8%9B%9B%E4%B8%9D%E9%A9%AC%E8%BF%B9-%E6%94%BB%E5%87%BB%E8%80%85%E9%80%9A%E8%BF%87ad-cs%E6%8F%90%E6%9D%83%E8%87%B3%E5%9F%9F%E7%AE%A1%E7%90%86%E5%91%98%E5%9C%A8%E6%94%BB%E5%87%BB%E8%BF%87%E7%A8%8B%E4%B8%AD%E6%94%BB%E5%87%BB%E8%80%85%E4%BD%BF%E7%94%A8%E6%9C%89%E9%97%AE%E9%A2%98%E7%9A%84%E8%AF%81%E4%B9%A6%E6%A8%A1%E7%89%88%E6%B3%A8%E5%86%8C%E4%BA%86%E4%B8%80%E5%BC%A0%E8%AF%81%E4%B9%A6%E8%AF%A5%E8%AF%81%E4%B9%A6%E7%9A%84%E8%AF%81%E4%B9%A6%E6%A8%A1%E7%89%88%E5%90%8D%E8%AF%81%E4%B9%A6%E5%BA%8F%E5%88%97%E5%8F%B7%E6%98%AF%E4%BB%80%E4%B9%88%E6%A0%BC%E5%BC%8F%E4%B8%BA%E6%A8%A1%E7%89%88%E5%90%8D-%E5%BA%8F%E5%88%97%E5%8F%B7%E5%A6%82certtemplate-2f000000064287f6f5d6ff4a91000000000006)

> Windows系统中，CertOCM.log是**Active Directory Certificate Services(AD CS)**安装与配置过程中生成的**设置日志文件**，主要用于记录证书服务角色**安装的详细步骤**、**成功**或**失败**信息，以及相关错误代码，帮助管理员在部署或排错时了解内部执行流程。

挂载后直接找`I:\C___NONAME [NTFS]\[root]\Windows\certocm.log`

![image-20260208131645514](./images/01.webp)

找到可疑证书名称

![image-20260208131916286](./images/02.png)

去挂载的目录下搜索

![image-20260208132423331](./images/03.webp)

发现一个在`I:\C___NONAME [NTFS]\[root]\Windows\System32\certsrv\CertEnroll`

一个在`I:\C___NONAME [NTFS]\[root]\Windows\System32\CertLog`

> 在部署Active Directory Certificate Services(AD CS)时，系统会在%SystemRoot%System32下生成两个关键目录：
>
> CertLog：存放CA的**证书数据库**及**事务日志文件**，用于记录所有对数据库的写操作；
>
> CertEnroll（位于certsrvCertEnroll）：存放CA自动发布的证书（.crt）和撤销列表（.crl）文件，以及在Web注册或自动注册过程中生成的证书请求和响应。

> **CertLog目录主要内容**
>
> **证书数据库文件（.edb）**
>
> 默认会根据CA名称生成一个后缀为.edb的数据库文件，如Contoso Issuing CA 02.edb，该文件保存了已签发和已吊销证书、密钥存档以及证书请求等记录
>
> **事务日志文件（edb.log）**
>
> 目录下包含一系列名称形如edb00001.log至edbFFFFF.log的固定大小（通常 1MB）日志文件，用于快速写入数据库变更；当写满后依次创建新文件，最多可支持约1TB的日志空间
>
> **日志检查点文件（edb.chk）**
>
> edb.chk文件记录了数据库恢复时的日志应用检查点，保障数据库和日志的一致性
>
> **certsrvCertEnroll目录主要内容**
>
> **公共证书文件（.crt）**
>
> ADCS在签发或续订时，会将根CA与下级CA的证书导出为.crt文件，文件名常包含CA名称和时间戳，如corpCA1CA.crt
>
> **撤销列表文件（.crl）**
>
> 包括完整CRL（.crl）和可选的增量CRL（DeltaCRL），文件名同样带有CA名称和发布时间，用于CDP（CRL Distribution Point）通道分发，以便客户端进行证书吊销检查

看到这里直接去看edb文件

在第二张表找到模板名

![image-20260208133152202](./images/04.webp)

倒数第二张表you又找到了一些

![image-20260208133233913](./images/05.png)

对照的看发现多了MyTem

对照的看requestID=3

![image-20260208133401192](./images/06.webp)

![](./images/07.webp)

得到结果

> MyTem-5400000003eedab5344b2e5da5000000000003

## 2.小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。 攻击者在获取域管理员权限后，尝试上传木马文件，但是被杀毒软件查杀，上传的木马文件的绝对路径是什么？（如C:\Windows\cmd.exe） 题目附件同DC-Forensics-1[#](#2%E5%B0%8F%E6%A2%81%E7%9A%84%E5%9F%9F%E6%8E%A7%E6%9C%BA%E5%99%A8%E8%A2%AB%E9%BB%91%E5%AE%A2%E6%94%BB%E5%87%BB%E4%BA%86%E8%AF%B7%E4%BD%A0%E6%89%BE%E5%87%BA%E4%B8%80%E4%BA%9B%E8%9B%9B%E4%B8%9D%E9%A9%AC%E8%BF%B9-%E6%94%BB%E5%87%BB%E8%80%85%E5%9C%A8%E8%8E%B7%E5%8F%96%E5%9F%9F%E7%AE%A1%E7%90%86%E5%91%98%E6%9D%83%E9%99%90%E5%90%8E%E5%B0%9D%E8%AF%95%E4%B8%8A%E4%BC%A0%E6%9C%A8%E9%A9%AC%E6%96%87%E4%BB%B6%E4%BD%86%E6%98%AF%E8%A2%AB%E6%9D%80%E6%AF%92%E8%BD%AF%E4%BB%B6%E6%9F%A5%E6%9D%80%E4%B8%8A%E4%BC%A0%E7%9A%84%E6%9C%A8%E9%A9%AC%E6%96%87%E4%BB%B6%E7%9A%84%E7%BB%9D%E5%AF%B9%E8%B7%AF%E5%BE%84%E6%98%AF%E4%BB%80%E4%B9%88%E5%A6%82cwindowscmdexe-%E9%A2%98%E7%9B%AE%E9%99%84%E4%BB%B6%E5%90%8Cdc-forensics-1)

> Windows系统中，**\Windows\System32\winevt\Logs**是Windows**事件日志服务的主目录**，主要用于管理事件日志的存储和配置，而其中最**核心**的子目录是**Logs**，用于存放所有实际的日志文件。
> Logs目录中包含大量以**.evtx**为扩展名的文件，这些文件采用专有的二进制格式存储事件记录，每个文件对应事件查看器（Event Viewer）中的一个日志通道，如 Application.evtx、System.evtx、Security.evtx 等。

找到defender相关日志 用妙妙小工具瞅一眼

![image-20260208134004608](./images/08.webp)

![image-20260208134631388](./images/09.webp)

![image-20260208134658713](./images/10.webp)

再来看一下1117

![image-20260208134725801](./images/11.webp)

## 3.小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。 攻击者从机器中提取出了用户的连接其他机器的Windows企业凭据，凭据的连接IP、用户名、密码是什么？（格式为IP-用户名-密码，如127.0.0.1-sam-123456） 题目附件同DC-Forensics-1[#](#3%E5%B0%8F%E6%A2%81%E7%9A%84%E5%9F%9F%E6%8E%A7%E6%9C%BA%E5%99%A8%E8%A2%AB%E9%BB%91%E5%AE%A2%E6%94%BB%E5%87%BB%E4%BA%86%E8%AF%B7%E4%BD%A0%E6%89%BE%E5%87%BA%E4%B8%80%E4%BA%9B%E8%9B%9B%E4%B8%9D%E9%A9%AC%E8%BF%B9-%E6%94%BB%E5%87%BB%E8%80%85%E4%BB%8E%E6%9C%BA%E5%99%A8%E4%B8%AD%E6%8F%90%E5%8F%96%E5%87%BA%E4%BA%86%E7%94%A8%E6%88%B7%E7%9A%84%E8%BF%9E%E6%8E%A5%E5%85%B6%E4%BB%96%E6%9C%BA%E5%99%A8%E7%9A%84windows%E4%BC%81%E4%B8%9A%E5%87%AD%E6%8D%AE%E5%87%AD%E6%8D%AE%E7%9A%84%E8%BF%9E%E6%8E%A5ip%E7%94%A8%E6%88%B7%E5%90%8D%E5%AF%86%E7%A0%81%E6%98%AF%E4%BB%80%E4%B9%88%E6%A0%BC%E5%BC%8F%E4%B8%BAip-%E7%94%A8%E6%88%B7%E5%90%8D-%E5%AF%86%E7%A0%81%E5%A6%82127001-sam-123456-%E9%A2%98%E7%9B%AE%E9%99%84%E4%BB%B6%E5%90%8Cdc-forensics-1)

> 在任何Windows机器（包括域控制器）上，通过“凭据管理器”保存的RDP凭据本质上都是以**DPAPI加密**的**“Blob”文件**形式。
>
> 默认写入本地用户配置文件下的%LOCALAPPDATA%MicrosoftCredentials文件夹；
>
> 而%APPDATA%RoamingMicrosoftCredentials仅在启用了凭据漫游（Crede
>
> ntial Roaming）功能时，才会将这些加密Blob同步到域中，以支持跨机器访问。
>
> DPAPI（Data Protection API）是Windows提供的一个简单密码学应用程序接口，用于对任意数据进行**对称加密**，尤其常用于保护**非对称私钥**等敏感信息。它**内置**于Windows 2000及更高版本操作系统中，无需开发者自行设计密钥生成和存储方案，即可调用系统 API 完成加密任务
>
> Blob是“Binary Large Object”或“Basic Large Object”的缩写，用于描述在数据库或文件系统中以**二进制方式**存储的大型、不易直接解析的数据单元。Blob（Binary/Large Object）是一个**通用概念**，用于表示“体积大、结构不定的二进制数据块”。

找`I:\C___NONAME [NTFS]\[root]\Users\john\AppData\Roaming\Microsoft\Credentials`

![image-20260208140305784](./images/12.webp)

由于找到的14396336784B72E4294497641A22A484这个Blob文件是使用**DPAPI 进行对称加密**的，要去找到使用的主密钥（Master Key）加密时使用的**对称加解密密钥 key**值，才能解密Blob文件，得到明文形式的凭据信息。

主密钥（Master Key）的信息以GUID的形式存储在Blob文件中

使用工具对Blob文件进行分析

可以用impacket（<https://github.com/fortra/impacket）和mimikatz（https://github.com/gentilkiwi/mimikatz/）>

这里使用mimikatz查看该Blob文件的主密钥（master key）的GUID

text复制

```
dpapi::cred /in:14396336784B72E4294497641A22A484
```

![image-20260208140641686](./images/13.png)

找到GUID`61e93ed3-5ca2-4e98-a27b-b8a09fcf618d`

> 在Windows环境下，DPAPI加密文件使用的主密钥一般位于%APPDATA%MicrosoftProtectSIDMasterKeyGUID或系统目录中，文件名即为GUID

在`I:\C___NONAME [NTFS]\[root]\Users\john\AppData\Roaming\Microsoft\Protect\S-1-5-21-1507239155-486581747-1996177333-1000`下找到同名主密钥文件

![image-20260208140902548](./images/14.webp)

通过命令尝试解密指定用户的DPAPI主密钥（Master Key）文件，输出解密后的会话密钥等信息，以便后续解密由该主密钥加密的DPAPI数据

text复制

```
dpapi::masterkey /in:61e93ed3-5ca2-4e98-a27b-b8a09fcf618d
```

![image-20260208141035229](./images/15.png)

cmd复制

```cmd
mimikatz # dpapi::masterkey /in:61e93ed3-5ca2-4e98-a27b-b8a09fcf618d
**MASTERKEYS**
  dwVersion          : 00000002 - 2
  szGuid             : {61e93ed3-5ca2-4e98-a27b-b8a09fcf618d}
  dwFlags            : 00000000 - 0
  dwMasterKeyLen     : 00000088 - 136
  dwBackupKeyLen     : 00000068 - 104
  dwCredHistLen      : 00000000 - 0
  dwDomainKeyLen     : 00000174 - 372
[masterkey]
  **MASTERKEY**
    dwVersion        : 00000002 - 2
    salt             : 7e1072fe30262799dc756fb7109366f2
    rounds           : 00004650 - 18000
    algHash          : 00008009 - 32777 (CALG_HMAC)
    algCrypt         : 00006603 - 26115 (CALG_3DES)
    pbKey            : bc75fd0486dc274587d605da3923641dedce3ca5639358b2f620c4330068b753aca0ee6aab3b5db219f045bf82eb03d4bf09179504bd0e3487de134b195ebb863381230970bbc5206c74f6301c19e7714eb21f34c72fa2f80e256a164a03411cd022ae5db2efb619

[backupkey]
  **MASTERKEY**
    dwVersion        : 00000002 - 2
    salt             : 43d5fff1971d0bae2c58631d4a356e41
    rounds           : 00004650 - 18000
    algHash          : 00008009 - 32777 (CALG_HMAC)
    algCrypt         : 00006603 - 26115 (CALG_3DES)
    pbKey            : 2407de9a211d52a0e7273b5a5ad9a29daaccb61d2875a8a6c2c354bca57215fbb46686c9985f4dbd4550c0abbb91734ba1020db070fda515a14a7ea7519ea6596de0cfa8513253ad

[domainkey]
  **DOMAINKEY**
    dwVersion        : 00000002 - 2
    dwSecretLen      : 00000100 - 256
    dwAccesscheckLen : 00000058 - 88
    guidMasterKey    : {439f5cbe-3a71-45e5-9db9-00df588d9386}
    pbSecret         : d3d77abb0ca1c8f68bd2f51e9b495b14988ea88aa8ff42bbbcbf115e176d58e121851554a2ad6f90f76a2badae164ac1e627911b8e5097641b1c4c445f144e11ddcd0ec30115d8a756406587e1dece3cf0d9529680cae044575bdcf52f8f8a3a9ef675d4ba50a4a546368000f44c0b32b4b575a63849b21f74510d7ba4b3aff71cc58bb57e10ed62a8d2e3cd5179554b5ecd1e906db52375148258bb79f7194619bf3d49784051d34db31a22190988ef36c3bfcda3eab83f9f47b91be6d8cc0e46c1adc4671d6748aa0330c33ea7e1bf82f235c4efe602f881290a17ffbd85a3d5496d9a3d58e13c9fe705dbf96eb4392ddb66d7bee90092f7f73371ecb4a415
    pbAccesscheck    : 0a2e0818970d7e065b552659999fcdab93bf183bc48b6915666866c5432d3b4bdd590cb4cad890a254588f7a17f67431d3ef9fb076dd361841a9f6907d3b56bc3798db396009d10db3c79fa5ef02bb7c7418220e481d1dc9
```

但是在结果中并没有给出主密钥中加密使用的**对称加解密密钥 key**值

> 使用**域用户**（Domain User）解密DPAPI的MasterKey文件时，需要依赖**域控制器**（DC）上的**备份密钥**（Domain Backup Key），而在**本地用户**（Local User）场景中则**无需如此**。
>
> **域环境**下，DPAPI（Data Protection API）为每个用户生成的MasterKey文件，除了使用用户密码派生的密钥进行加密外，还会使用“**域备份密钥**”（DPAPI Domain Backup Key）进行**二次加密并存储**，以应对密码重置或漫游场景；而**本地用户**的MasterKey文件**仅依赖**于**本地密码派生密钥**进行加解密，不涉及集中式恢复机制。

Windows DPAPI在**域环境**中为**每个用户**生成的**主密钥**（Master Key）包含**两部分**，一是**用户密码派生密钥**，用于**对主密钥**进行**正常的加解密**，二是**域级备份密钥**，用于用户密码**丢失**时来**对主密钥进行加解密**。

那么对于**攻击者**而言，用户密码肯定是不知道的，那么就要去想办法**得到域级备份密钥**来**对主密钥进行解密**，然后才能使**用主密钥解密**RDP凭据文件获得凭据信息。

**域级备份密钥**的**公私钥对**存储在Active Directory的**ntds.dit**（WindowsNTDS）数据库中，而**私钥本身**又被一个称为**BootKey**（SysKey）的**对称密钥**加密。

那么要想得到**域级备份密钥**，先要得到**BootKey对称密钥**，然后**解密ntds.dit**得到**域级备份密钥**的**私钥**，然后使用这个私钥去**解密主密钥（Master Key）**，得到**对称加解密密钥key**，最后使用这个key解密RDP凭据文件获得凭据信息。

> **BootKey**来源于域控制器的**SYSTEM**注册表配置单元，通过导出DC的SAM和SYSTEM hive，并使用工具secretsdump.py提取BootKey
>
> **SAM**（Security Account Manager）存储本地账户的凭据哈希，位于C:WindowsSystem32configSAM，用于本地登录验证
>
> **SYSTEM**包含系统配置和秘密，用于保护其他hive（包括 SAM）的BootKey，位 C:WindowsSystem32configSYSTEM

### 第一步：获取BootKey[#](#%E7%AC%AC%E4%B8%80%E6%AD%A5%E8%8E%B7%E5%8F%96bootkey)

这里由于mimikatz **不能在仅有 SAM + SYSTEM 离线文件的情况下，直接替代 `secretsdump.py` 来解析 BootKey 并解密 SAM**；
它只适合**在线、有权限的系统**，而 impacket 更适合

所以这里使用impacket

首先把SAM和SYSTEM复制下来

![image-20260208142138337](./images/16.webp)

脚本在`impacket-0.13.0/impacket/examples`

bash复制

```bash
secretsdump.py -sam SAM -system SYSTEM LOCAL
```

![image-20260208142344889](./images/17.webp)

得到bootKey`0x8044866ff95b2378568f795d988d1d3e`

bash复制

```bash
┌──(root㉿kali)-[~/…/impacket-0.13.0/impacket-0.13.0/impacket/examples]
└─# secretsdump.py -sam SAM -system SYSTEM LOCAL
/usr/local/bin/secretsdump.py:4: DeprecationWarning: pkg_resources is deprecated as an API. See https://setuptools.pypa.io/en/latest/pkg_resources.html
  __import__('pkg_resources').run_script('impacket==0.13.0', 'secretsdump.py')
Impacket v0.13.0 - Copyright Fortra, LLC and its affiliated companies

[*] Target system bootKey: 0x8044866ff95b2378568f795d988d1d3e
[*] Dumping local SAM hashes (uid:rid:lmhash:nthash)
Administrator:500:aad3b435b51404eeaad3b435b51404ee:6ebb6fd790e36d56422326bbc53107cc:::
Guest:501:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
DefaultAccount:503:aad3b435b51404eeaad3b435b51404ee:31d6cfe0d16ae931b73c59d7e0c089c0:::
[*] Cleaning up...
```

### 第二步：解密ntds.dit[#](#%E7%AC%AC%E4%BA%8C%E6%AD%A5%E8%A7%A3%E5%AF%86ntdsdit)

然后使用bootKey**解密ntds.dit**得到**域级备份密钥**的**私钥**

**ntds.dit**是Active Directory的Extensible Storage Engine(ESE)数据库文件，通常位于C:WindowsNTDS tds.dit，存放所有AD对象，包括域级DPAPI备份密钥对象

在WindowsNTDS下面找到ntds.dit文件

![image-20260208142618273](./images/18.webp)

接着用DSInternals工具的Get-ADDBBackupKey模块去使用bootKey**解密ntds.dit**得到**域级备份密钥**的**私钥文件（.pvk）**

以管理员运行powershell，然后执行命令Install-Module DSInternals -Force来安装DSInternals，第一次安装会提示先安装nuget，输入Y即可，powershell版本低可以直接去下离线放到powershell文件夹下食用

powershell复制

```powershell
Get-ADDBBackupKey -DBPath ./WindowsPowerShell/ntds.dit -BootKey 8044866ff95b2378568f795d988d1d3e | Save-DPAPIBlob -DirectoryPath ./WindowsPowerShell
```

![image-20260208173739501](./images/19.webp)

**.pvk**文件即为**域级备份密钥**的**私钥文件**

复制到mimikatz.exe的文件夹中

text复制

```
dpapi::masterkey /in:61e93ed3-5ca2-4e98-a27b-b8a09fcf618d /pvk:ntds_capi_439f5cbe-3a71-45e5-9db9-00df588d9386.pvk
```

`61e93ed3-5ca2-4e98-a27b-b8a09fcf618d`是前面的master key

`ntds_capi_439f5cbe-3a71-45e5-9db9-00df588d9386.pvk`是刚才解得得私钥文件

解密主密钥master key得到**对称加解密密钥 key**

`75690187db3d7b10dbad020d97ee3557178b86d34736f60fed190de957366d803c7c46a563bfa08f345a70f7b77578f821c2cc38f5b182c1cfeb7a6b84834125`

![image-20260208174153320](./images/20.png)

这个**对称加解密密钥key**已经加载到内存中了，会自动对匹配的凭证文件进行解密

### 第三步：解密RDP凭证得到明文信息用户名、密码以及ip[#](#%E7%AC%AC%E4%B8%89%E6%AD%A5%E8%A7%A3%E5%AF%86rdp%E5%87%AD%E8%AF%81%E5%BE%97%E5%88%B0%E6%98%8E%E6%96%87%E4%BF%A1%E6%81%AF%E7%94%A8%E6%88%B7%E5%90%8D%E5%AF%86%E7%A0%81%E4%BB%A5%E5%8F%8Aip)

再次运行最初的命令

cmd复制

```cmd
dpapi::cred /in:14396336784B72E4294497641A22A484
```

![image-20260208174916183](./images/21.png)

text复制

```
172.16.6.25-indiana-Xss89cwsb!@#
```

## 4.小梁的域控机器被黑客攻击了，请你找出一些蛛丝马迹。 攻击者创建了一个新用户组和一个新用户，并把这个用户加入了新用户组和域管理员组中，新用户组名、新用户的用户名、新用户的密码是什么？（用户组名和用户名均小写，格式为用户组名-用户名-密码，如admins-sam-123456） 题目附件同DC-Forensics-1[#](#4%E5%B0%8F%E6%A2%81%E7%9A%84%E5%9F%9F%E6%8E%A7%E6%9C%BA%E5%99%A8%E8%A2%AB%E9%BB%91%E5%AE%A2%E6%94%BB%E5%87%BB%E4%BA%86%E8%AF%B7%E4%BD%A0%E6%89%BE%E5%87%BA%E4%B8%80%E4%BA%9B%E8%9B%9B%E4%B8%9D%E9%A9%AC%E8%BF%B9-%E6%94%BB%E5%87%BB%E8%80%85%E5%88%9B%E5%BB%BA%E4%BA%86%E4%B8%80%E4%B8%AA%E6%96%B0%E7%94%A8%E6%88%B7%E7%BB%84%E5%92%8C%E4%B8%80%E4%B8%AA%E6%96%B0%E7%94%A8%E6%88%B7%E5%B9%B6%E6%8A%8A%E8%BF%99%E4%B8%AA%E7%94%A8%E6%88%B7%E5%8A%A0%E5%85%A5%E4%BA%86%E6%96%B0%E7%94%A8%E6%88%B7%E7%BB%84%E5%92%8C%E5%9F%9F%E7%AE%A1%E7%90%86%E5%91%98%E7%BB%84%E4%B8%AD%E6%96%B0%E7%94%A8%E6%88%B7%E7%BB%84%E5%90%8D%E6%96%B0%E7%94%A8%E6%88%B7%E7%9A%84%E7%94%A8%E6%88%B7%E5%90%8D%E6%96%B0%E7%94%A8%E6%88%B7%E7%9A%84%E5%AF%86%E7%A0%81%E6%98%AF%E4%BB%80%E4%B9%88%E7%94%A8%E6%88%B7%E7%BB%84%E5%90%8D%E5%92%8C%E7%94%A8%E6%88%B7%E5%90%8D%E5%9D%87%E5%B0%8F%E5%86%99%E6%A0%BC%E5%BC%8F%E4%B8%BA%E7%94%A8%E6%88%B7%E7%BB%84%E5%90%8D-%E7%94%A8%E6%88%B7%E5%90%8D-%E5%AF%86%E7%A0%81%E5%A6%82admins-sam-123456-%E9%A2%98%E7%9B%AE%E9%99%84%E4%BB%B6%E5%90%8Cdc-forensics-1)

![image-20260208175607745](./images/22.webp)

看到这里将James移到用户组maintainer

![image-20260208185646619](./images/23.webp)

下面找新用户James的密码

> windows系统中，ntds.dit存储了域中所有用户和计算机对象的详细信息，其中包括经过**加密的密码哈希**，ntds.dit是 Active Directory 域控制器上的数据库文件。
>
> SYSTEM 注册表文件则包含了用于**加密和解密**这些哈希的**系统密钥**
>
> 获取这两个文件后，就可以使用Impacket 的 **secretsdump.py提取**出域用户的用户名和对应的**密码哈希值**，然后使用**john爆破**哈希值得到**明文密码**

`I:\C___NONAME [NTFS]\[root]\Windows\System32\config`下找到`SYSTEM`

`I:\C___NONAME [NTFS]\[root]\Windows\NTDS`下找到`ntds.dit`

执行命令

bash复制

```bash
secretsdump.py -ntds ntds.dit -system SYSTEM LOCAL
```

![image-20260208190100243](./images/24.webp)

直接拿网站解了，hashcat直接拿rockyou爆也可以

![image-20260208190258553](./images/25.webp)

text复制

```
maintainer-James-3011liverpool!
```
