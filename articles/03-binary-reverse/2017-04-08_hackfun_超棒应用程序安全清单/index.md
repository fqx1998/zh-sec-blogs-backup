---
title: 超棒应用程序安全清单
author: hackfun
blog_name: Hackfun
blog_url: https://hackfun.org/
source_url: https://hackfun.org/2017/04/08/%E8%B6%85%E6%A3%92%E5%BA%94%E7%94%A8%E7%A8%8B%E5%BA%8F%E5%AE%89%E5%85%A8%E6%B8%85%E5%8D%95
published_at: '2017-04-08'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- 代码审计
- 书籍推荐
- awesome
- 安全开发指南
- 博客推荐
- 漏洞挖掘
- 练习靶场
- 应用程序安全
- 学习清单
summary: '#超棒应用程序安全清单超棒应用程序安全清单 AWESOME [HTTPS://CDN.RAWGIT.COM/SINDRESORHUS/AWESOME/D7305F38D29FED78FA85652E3A63E154DD8E8829/MEDIA/BADGE.SVG]
  [HTTPS://GITHUB.COM/SINDRES...'
license: 版权归原作者所有
content_hash: sha256:7e174f833ead4b57c3883a4b006d843a14e93292f079d8903bb00063210e9a6e
---

> **原文标题**：超棒应用程序安全清单
> **作者 / 博客**：hackfun（[Hackfun](https://hackfun.org/)）
> **原文链接**：<https://hackfun.org/2017/04/08/%E8%B6%85%E6%A3%92%E5%BA%94%E7%94%A8%E7%A8%8B%E5%BA%8F%E5%AE%89%E5%85%A8%E6%B8%85%E5%8D%95>
> **发布日期**：2017-04-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 0x00 前言

[Personal Blog](https://www.hackfun.org/)

[Github Adress](https://github.com/sunnyelf/awesome-application-security)

[English Version](https://github.com/paragonie/awesome-appsec)

# 0x01 正文

[English Version](https://github.com/paragonie/awesome-appsec)

学习应用程序安全的资源列表，包含书籍，网站，博客文章和自我评估测验等，由[Paragon Initiative Enterprises](https://paragonie.com)公司维护，由应用安全开发社区贡献，我们[其他社区项目](https://paragonie.com/projects)可能对未来的应用安全领域也有用哦，如果你是应用安全的小白，那可能会从[深入浅出讲应用安全](https://paragonie.com/blog/2015/08/gentle-introduction-application-security)一文中受益。

# 贡献

[请参考贡献指南了解详情](https://github.com/paragonie/awesome-appsec/blob/master/CONTRIBUTING.md).

# 目录

- [通用](#通用)
  - [文章](#文章)
    - [如何安全地生成随机数](http://sockpuppet.org/blog/2014/02/25/safely-generate-random-numbers/) (2014)
    - [加盐哈希密码的正确姿势](https://crackstation.net/hashing-security.htm) (2014)
    - [/dev/urandom不当的使用](http://insanecoding.blogspot.co.uk/2014/05/a-good-idea-with-bad-usage-devurandom.html) (2014)
    - [Why Invest in Application Security?](https://paragonie.com/white-paper/2015-why-invest-application-security) (2015)
    - [警惕多次使用一次性密钥和其他奇葩的加密方式](https://freedom-to-tinker.com/blog/jbonneau/be-wary-of-one-time-pads-and-other-crypto-unicorns/) (2015)
  - [书籍](#书籍)
    - [作为一个渗透测试学习者必知必读的好书推荐](https://zhuanlan.zhihu.com/p/23561475)
    - [作为一个二进制安全学习者必知必读的书籍推荐](https://zhuanlan.zhihu.com/p/23574346)
    - [Web应用黑客手册](http://mdsec.net/wahh) (2011)
    - [密码学工程：设计原理与实践应用](https://www.amazon.com/Cryptography-Engineering-Principles-Practical-Applications/dp/0470474246) (2010)
    - [Python灰帽子：黑客与逆向工程师的Python编程之道](https://www.amazon.com/Gray-Hat-Python-Programming-Engineers/dp/1593271921) (2009)
    - [软件安全评估的艺术:识别与防范软件](https://www.amazon.com/The-Software-Security-Assessment-Vulnerabilities/dp/0321444426/) (2006)
    - [C语言接口与实现：创建可重用软件的技术](https://www.amazon.com/Interfaces-Implementations-Techniques-Creating-Reusable/dp/0201498413/) (1996)
    - [逆向：逆向工程的秘密](https://www.amazon.com/Reversing-Secrets-Engineering-Eldad-Eilam/dp/0764574817) (2005)
    - [JavaScript语言精粹](https://www.amazon.com/JavaScript-Good-Parts-Douglas-Crockford/dp/0596517742) (2008)
    - [Windows内部实现:囊括Windows Server 2008和Windows Vista](https://www.amazon.com/Windows®-Internals-Including-Developer-Reference/dp/0735625301) (2007)
    - [Mac黑客手册](https://www.amazon.com/The-Hackers-Handbook-Charlie-Miller/dp/0470395362) (2009)
    - [IDA Pro权威指南:世界上最受欢迎反汇编者的非正式指南](https://www.amazon.com/The-IDA-Pro-Book-Disassembler/dp/1593271786) (2008)
    - [用TCP/IP进行网际互连（第2卷）：设计、实现与内核（ANSI C版）（第3版）](https://www.amazon.com/Internetworking-TCP-Vol-Implementation-Internals/dp/0139738436) (1998)
    - [网络算法：设计快速网络设备的跨学科方法](https://www.amazon.com/Network-Algorithmics-Interdisciplinary-Designing-Networking/dp/0120884771) (2004)
    - [计算机结构 (麻省理工学院电子电气工程与计算机科学系教材)](https://www.amazon.com/Computation-Structures-Electrical-Engineering-Computer/dp/0262231395) (1989)
    - [软件加密与解密](https://www.amazon.com/Surreptitious-Software-Obfuscation-Watermarking-Tamperproofing/dp/0321549252) (2009)
    - [安全编程：开发安全程序](http://www.dwheeler.com/secure-programs/) (2015)
    - [安全工程：构建可靠分布式系统指南（第二版）](https://www.cl.cam.ac.uk/~rja14/book.html) (2008)
    - [防弹SSL和TLS：理解和部署SSL/TLS和PKI以保护服务器和Web应用安全](https://www.feistyduck.com/books/bulletproof-ssl-and-tls/) (2014)
  - [课程](#课程)
    - [计算机安全攻击（CIS 4930）FSU](https://www.cs.fsu.edu/~redwood/OffensiveComputerSecurity/)
    - [黑客之夜](https://github.com/isislab/Hack-Night)
  - [网站](#网站)
    - [Hack This Site!](https://www.hackthissite.org)
    - [Enigma Group](http://www.enigmagroup.org)
    - [Web App Sec Quiz](https://timoh6.github.io/WebAppSecQuiz/)
    - [SecurePasswords.info](https://securepasswords.info)
    - [Security News Feeds Cheat-Sheet](http://lzone.de/cheat-sheet/Security-News-Feeds)
    - [Open Security Training](http://opensecuritytraining.info/)
    - [MicroCorruption](https://microcorruption.com/login)
    - [The Matasano Crypto Challenges](http://cryptopals.com)
    - [PentesterLab](https://pentesterlab.com)
    - [Juice Shop](https://bkimminich.github.io/juice-shop)
    - [Supercar Showdown](https://hackyourselffirst.troyhunt.com/)
    - [博客](#博客)
      - [Crypto Fails](http://cryptofails.com)
      - [NCC Group](https://www.nccgroup.trust/us/about-us/newsroom-and-events/blog/)
      - [Scott Helme](https://scotthelme.co.uk)
    - [Wiki](#wiki)
      - [OWASP Top Ten Project](https://www.owasp.org/index.php/Category:OWASP_Top_Ten_Project)
    - [工具](#工具)
      - [Qualys SSL Labs](https://www.ssllabs.com/)
      - [securityheaders.io](https://securityheaders.io/)
      - [report-uri.io](https://report-uri.io)
- [Android](#android)
  - [书籍](#书籍-1)
    - [Android安全编码标准](https://www.securecoding.cert.org/confluence/display/android/Android Secure Coding Standard) (2015)
- [C](#c)
  - [书籍](#书籍-2)
    - [C安全编码标准](https://www.securecoding.cert.org/confluence/display/c/SEI CERT C Coding Standard) (2006)
    - [防御性编码：Fedora安全团队提高软件安全指南](https://docs.fedoraproject.org/en-US/Fedora_Security_Team/1/html/Defensive_Coding/index.html) (2016)
- [C](#c-1)
  - [书籍](#书籍-3)
    - [C 安全编码标准](https://www.securecoding.cert.org/confluence/pages/viewpage.action?pageId=637) (2006)
- [C Sharp](#c-sharp)
  - [书籍](#书籍-4)
    - [安全驱动.NET](http://securitydriven.net/) (2015)
- [Java](#java)
  - [书籍](#书籍-5)
    - [Java安全编码标准](https://www.securecoding.cert.org/confluence/display/java/SEI CERT Oracle Coding Standard for Java) (2007)
    - [Java SE安全编指南](http://www.oracle.com/technetwork/java/seccodeguide-139067.html) (2014)
- [Node.js](#nodejs)
  - [文章](#文章-1)
    - [Node.js安全检查清单](https://blog.risingstack.com/node-js-security-checklist/) (2015)
  - [培训](#培训)
    - [Lift Security团队的安全培训](https://liftsecurity.io/training)
- [Perl](#perl)
  - [书籍](#书籍-6)
    - [Perl安全编码标准](https://www.securecoding.cert.org/confluence/display/perl/SEI CERT Perl Coding Standard) (2011)
- [Python](#python)
  - [书籍](#书籍-7)
    - [Fedora防御编码指南中的Python章节](https://docs.fedoraproject.org/en-US/Fedora_Security_Team/1/html/Defensive_Coding/chap-Defensive_Coding-Python.html)
    - [Violent Python](https://www.amazon.com/Violent-Python-Cookbook-Penetration-Engineers/dp/1597499579)
  - [网站](#网站-1)
    - [开放式Web应用程序安全项目中的Python安全Wiki](https://github.com/ebranca/owasp-pysec/wiki) (2014)
- [Ruby](#ruby)
  - [书籍](#书籍-8)
    - [Ruby安全开发指南](https://docs.fedoraproject.org/en-US/Fedora_Security_Team/1/html/Secure_Ruby_Development_Guide/index.html) (2014)
- [PHP](#php)
  - [文章](#文章-2)
    - [关于时间的一切](http://blog.ircmaxell.com/2014/11/its-all-about-time.html) (2014)
    - [实现PHP长期持久性安全认证](https://paragonie.com/blog/2015/04/secure-authentication-php-with-long-term-persistence) (2015)
    - [PHP中防止跨站脚本攻击20个点子](http://blog.astrumfutura.com/2013/04/20-point-list-for-preventing-cross-site-scripting-in-php) (2013)
    - [针对系统管理员最佳PHP安全配置25点建议](http://www.cyberciti.biz/tips/php-security-best-practices-tutorial.html) (2011)
    - [PHP数据加密入门介绍](https://timoh6.github.io/2014/06/16/PHP-data-encryption-cheatsheet.html) (2014)
    - [PHP应用程序防止SQL注入简明指南](https://paragonie.com/blog/2015/05/preventing-sql-injection-in-php-applications-easy-and-definitive-guide) (2014)
    - [你不该使用Base64密码](https://paragonie.com/blog/2015/08/you-wouldnt-base64-a-password-cryptography-decoded) (2015)
    - [PHP应用程序安全数据加密指南](https://paragonie.com/white-paper/2015-secure-php-data-encryption) (2015)
  - [书籍](#书籍-9)
    - [PHP安全：核心理念](https://leanpub.com/securingphp-coreconcepts)
    - [PHP项目中使用Libsodium](https://paragonie.com/book/pecl-libsodium)
  - [干货库](#干货库)
    - [defuse/php-encryption](https://github.com/defuse/php-encryption)
    - [ircmaxell/password_compat](https://github.com/ircmaxell/password_compat)
    - [ircmaxell/RandomLib](https://github.com/ircmaxell/RandomLib)
    - [thephpleague/oauth2-server](https://github.com/thephpleague/oauth2-server)
    - [paragonie/random_compat](https://github.com/paragonie/random_compat)
    - [psecio/gatekeeper](https://github.com/psecio/gatekeeper)
    - [openwall/phpass](http://www.openwall.com/phpass/)
  - [网站](#网站-2)
    - [websec.io](http://websec.io)
    - [博客](#博客-1)
      - [Paragon Initiative Enterprises Blog](https://paragonie.com/blog/)
      - [ircmaxell’s blog](http://blog.ircmaxell.com)
      - [Pádraic Brady’s Blog](http://blog.astrumfutura.com)
    - [订阅](#订阅-1)
      - [Securing PHP Weekly](http://securingphp.com)

# 通用

## 文章

### [如何安全地生成随机数](http://sockpuppet.org/blog/2014/02/25/safely-generate-random-numbers/) (2014)

关于加密安全中的伪随机数生成器的建议。

### [加盐哈希密码的正确姿势](https://crackstation.net/hashing-security.htm) (2014)

[Crackstation](https://crackstation.net)上的一篇文章, [Defuse Security](https://defuse.ca)的一个项目。

### [/dev/urandom不当使用](http://insanecoding.blogspot.co.uk/2014/05/a-good-idea-with-bad-usage-devurandom.html) (2014)

在Linux/BSD上提及了许多使 `/dev/urandom`失效的方法。

### [Why Invest in Application Security?](https://paragonie.com/white-paper/2015-why-invest-application-security) (2015)

经营业务需要具有成本意识，并尽量减少不必要的支出。确保您的应用程序的安全性的好处对于大多数公司来说是不可见的，因此通常他们忽视投资于安全软件开发作为一种节省成本的措施，然而这些公司并没有意识到的潜在的数据泄露威胁，**平均数据泄露造成数百万美元的损失**，因此对于大多数公司来说投入更多的时间和人力开发安全软件是值得的，能尽量减少这种风险。

### [警惕多次使用一次性密钥和其他奇葩的加密方式](https://freedom-to-tinker.com/blog/jbonneau/be-wary-of-one-time-pads-and-other-crypto-unicorns/) (2015)

任何想要够建立加密功能的开发者**必读**的好文。

## 书籍

### [作为一个渗透测试学习者必知必读的好书推荐](https://zhuanlan.zhihu.com/p/23561475)

### [作为一个二进制安全学习者必知必读的书籍推荐](https://zhuanlan.zhihu.com/p/23574346)

### [Web应用黑客手册](http://mdsec.net/wahh) (2011)

### [密码学工程：设计原理与实践应用](https://www.amazon.com/Cryptography-Engineering-Principles-Practical-Applications/dp/0470474246) (2010)

### [Python灰帽子：黑客与逆向工程师的Python编程之道](https://www.amazon.com/Gray-Hat-Python-Programming-Engineers/dp/1593271921) (2009)

### [软件安全评估的艺术:识别与防范软件](https://www.amazon.com/The-Software-Security-Assessment-Vulnerabilities/dp/0321444426/) (2006)

### [C语言接口与实现：创建可重用软件的技术](https://www.amazon.com/Interfaces-Implementations-Techniques-Creating-Reusable/dp/0201498413/) (1996)

### [逆向：逆向工程的秘密](https://www.amazon.com/Reversing-Secrets-Engineering-Eldad-Eilam/dp/0764574817) (2005)

### [JavaScript语言精粹](https://www.amazon.com/JavaScript-Good-Parts-Douglas-Crockford/dp/0596517742) (2008)

### [Windows内部实现:囊括Windows Server 2008和Windows Vista](https://www.amazon.com/Windows%C2%AE-Internals-Including-Developer-Reference/dp/0735625301) (2007)

### [Mac黑客手册](https://www.amazon.com/The-Hackers-Handbook-Charlie-Miller/dp/0470395362) (2009)

### [IDA Pro权威指南:世界上最受欢迎反汇编者的非正式指南](https://www.amazon.com/The-IDA-Pro-Book-Disassembler/dp/1593271786) (2008)

### [用TCP/IP进行网际互连（第2卷）：设计、实现与内核（ANSI C版）（第3版）](https://www.amazon.com/Internetworking-TCP-Vol-Implementation-Internals/dp/0139738436) (1998)

### [网络算法：设计快速网络设备的跨学科方法](https://www.amazon.com/Network-Algorithmics-Interdisciplinary-Designing-Networking/dp/0120884771) (2004)

### [计算机结构 (麻省理工学院电子电气工程与计算机科学系教材)](https://www.amazon.com/Computation-Structures-Electrical-Engineering-Computer/dp/0262231395) (1989)

### [软件加密与解密](https://www.amazon.com/Surreptitious-Software-Obfuscation-Watermarking-Tamperproofing/dp/0321549252) (2009)

### [安全编程：开发安全程序](http://www.dwheeler.com/secure-programs/) (2015)

### [安全工程：构建可靠分布式系统指南（第二版）](https://www.cl.cam.ac.uk/~rja14/book.html) (2008)

### [防弹SSL和TLS：理解和部署SSL/TLS和PKI以保护服务器和Web应用安全](https://www.feistyduck.com/books/bulletproof-ssl-and-tls/) (2014)

## 课程

### [计算机安全攻击（CIS 4930）FSU](https://www.cs.fsu.edu/~redwood/OffensiveComputerSecurity/)

佛罗里达州立大学Owen Redwood教授的漏洞研究和攻击课程。

**一定要看看[讲座](https://www.cs.fsu.edu/~redwood/OffensiveComputerSecurity/lectures.html)！**

### [黑客之夜](https://github.com/isislab/Hack-Night)

由纽约大学理工学院的旧渗透测试和漏洞分析课程发展而来，黑客之夜课程清晰明了地介绍各种安全攻击。

## 网站

### [Hack This Site!](https://www.hackthissite.org)

通过尝试黑掉网站了解应用程序安全。

### [Enigma Group](http://www.enigmagroup.org)

黑客和安全专家训练靶场。

### [Web App Sec Quiz](https://timoh6.github.io/WebAppSecQuiz/)

自我评估测验Web应用安全。

### [SecurePasswords.info](https://securepasswords.info)

在几种语言/框架中安全的密码。

### [Security News Feeds Cheat-Sheet](http://lzone.de/cheat-sheet/Security-News-Feeds)

有关安全新闻来源列表。

### [Open Security Training](http://opensecuritytraining.info/)

有关开放的x86编程，黑客和取证培训的视频课程。

### [MicroCorruption](https://microcorruption.com/login)

CTF比赛形式地学习汇编和嵌入式设备安全。

### [The Matasano Crypto Challenges](http://cryptopals.com)

由[Matasano Security](http://matasano.com)编写的一系列编程练习，Maciej Ceglowski给了详细[介绍](https://blog.pinboard.in/2013/04/the_matasano_crypto_challenges)。

### [PentesterLab](https://pentesterlab.com)

PentesterLab提供[免费的实践练习](https://pentesterlab.com/exercises/) 和[学习规划指南](https://pentesterlab.com/bootcamp/) 。

### [Juice Shop](https://bkimminich.github.io/juice-shop)

存在安全隐患的Javascript Web应用程序练习靶场。

### [Supercar Showdown](https://hackyourselffirst.troyhunt.com/)

通过学习实际的网络攻击来提高自身的安全技能。

### 博客

#### [Crypto Fails](http://cryptofails.com)

详解具有安全隐患的加密技术。

#### [NCC Group](https://www.nccgroup.trust/us/about-us/newsroom-and-events/blog/)

国家计算中心（National Computing Centre）博客

#### [Scott Helme](https://scotthelme.co.uk)

学习有关安全和性能方面的知识。

### Wiki

#### [OWASP Top Ten Project](https://www.owasp.org/index.php/Category:OWASP_Top_Ten_Project)

Web应用程序中常见的十大安全漏洞。

### 工具

#### [Qualys SSL Labs](https://www.ssllabs.com/)

著名的SSL和TLS攻击工具套件。

#### [securityheaders.io](https://securityheaders.io/)

轻松快速地评估HTTP响应标头的安全性。

#### [report-uri.io](https://report-uri.io)

免费的内容安全策略（Content Security Policy，CSP）和HTTP公钥钉扎（HTTP Public Key Pinning，HPKP）报告服务。

# Android

## 书籍

### [Android安全编码标准](https://www.securecoding.cert.org/confluence/display/android/Android+Secure+Coding+Standard) (2015)

由软件工程协会计算机安全应急响应组编写，详细地介绍了Android开发的安全编码标准。

# C

## 书籍

### [C安全编码标准](https://www.securecoding.cert.org/confluence/display/c/SEI+CERT+C+Coding+Standard) (2006)

由软件工程协会计算机安全应急响应组编写，详细地介绍了C开发的安全编码标准。

### [防御性编码：Fedora安全团队提高软件安全指南](https://docs.fedoraproject.org/en-US/Fedora_Security_Team/1/html/Defensive_Coding/index.html) (2016)

通过介绍安全编码来提供提高软件安全的指导。 涵盖常见的编程语言和库，并着重于具体建议。

# C++

## 书籍

### [C++安全编码标准](https://www.securecoding.cert.org/confluence/pages/viewpage.action?pageId=637) (2006)

由软件工程协会计算机安全应急响应组编写，详细地介绍了C++开发的安全编码标准。

# C Sharp

## 书籍

### [安全驱动.NET](http://securitydriven.net/) (2015)

介绍如何开发基于.NET Framework 4.5 安全的应用程序，具体涵盖加密和安全工程领域。

# Java

## 书籍

### [Java安全编码标准](https://www.securecoding.cert.org/confluence/display/java/SEI+CERT+Oracle+Coding+Standard+for+Java) (2007)

由软件工程协会计算机安全应急响应组编写，详细地介绍Java开发的安全编码标准。

### [Java SE安全编指南](http://www.oracle.com/technetwork/java/seccodeguide-139067.html) (2014)

使用Oracle安全的Java编程指南。

# Node.js

## 文章

### [Node.js安全检查清单](https://blog.risingstack.com/node-js-security-checklist/) (2015)

提供了开发安全Node.js应用程序许多有用帮助信息。

## 培训

### [Lift Security团队的安全培训](https://liftsecurity.io/training)

[Node安全培训](https://nodesecurity.io)

# Perl

## 书籍

### [Perl安全编码标准](https://www.securecoding.cert.org/confluence/display/perl/SEI+CERT+Perl+Coding+Standard) (2011)

由软件工程协会计算机安全应急响应组编写，详细地介绍了C++开发的安全编码标准。

# Python

## 书籍

### [Fedora防御编码指南中的Python章节](https://docs.fedoraproject.org/en-US/Fedora_Security_Team/1/html/Defensive_Coding/chap-Defensive_Coding-Python.html)

列出应尽量避免的函数，参考其他介绍有关Python编码安全章节。

### [Violent Python](https://www.amazon.com/Violent-Python-Cookbook-Penetration-Engineers/dp/1597499579)

展示如何从对攻击性计算概念的理论认识转变为实际实现。

## 网站

### [开放式Web应用程序安全项目中的Python安全Wiki](https://github.com/ebranca/owasp-pysec/wiki) (2014)

开放式Web应用程序安全项目中的Python安全Wiki。

# Ruby

## 书籍

### [Ruby安全开发指南](https://docs.fedoraproject.org/en-US/Fedora_Security_Team/1/html/Secure_Ruby_Development_Guide/index.html) (2014)

Fedora安全团队确保Ruby安全开发的指南，可在[Github](https://github.com/jrusnack/secure-ruby-development-guide)上获取。

# PHP

## 文章

### [关于时间的一切](http://blog.ircmaxell.com/2014/11/its-all-about-time.html) (2014)

深入浅出地介绍PHP应用程序中的有关时序攻击。

### [实现PHP长期持久性安全认证](https://paragonie.com/blog/2015/04/secure-authentication-php-with-long-term-persistence) (2015)

讨论密码策略，密码存储，“记住我”，Cookie和帐户恢复相关话题。

### [PHP中防止跨站脚本攻击20个点子](http://blog.astrumfutura.com/2013/04/20-point-list-for-preventing-cross-site-scripting-in-php) (2013)

Padriac Brady给出的关于构建不易受XSS影响的程序建议

### [针对系统管理员最佳PHP安全配置25点建议](http://www.cyberciti.biz/tips/php-security-best-practices-tutorial.html) (2011)

虽然这篇文章有点久了，不过面向PHP 7，其中大部分的建议仍然是极具参考价值的。

### [PHP数据加密入门介绍](https://timoh6.github.io/2014/06/16/PHP-data-encryption-cheatsheet.html) (2014)

@timoh6详细介绍PHP数据加密的实现。

### [PHP应用程序防止SQL注入简明指南](https://paragonie.com/blog/2015/05/preventing-sql-injection-in-php-applications-easy-and-definitive-guide) (2014)

简单明了地介绍如何防止SQL注入。

### [你不该使用Base64密码](https://paragonie.com/blog/2015/08/you-wouldnt-base64-a-password-cryptography-decoded) (2015)

通常被误用的加密术语和基本概念的可读概述，以PHP中的代码为示例，如果您对加密术语感到困惑，就从这里开始学习吧。

### [PHP应用程序安全数据加密指南](https://paragonie.com/white-paper/2015-secure-php-data-encryption) (2015)

讨论端到端网络层加密（HTTPS）的重要性以及静态数据的安全加密，然后介绍开发人员应该为特定用例使用的特定加密工具， [libsodium](https://pecl.php.net/package/libsodium)、[增强防御的安全PHP加密库](https://github.com/defuse/php-encryption)以及OpenSSL。

## 书籍

### [PHP安全：核心理念](https://leanpub.com/securingphp-coreconcepts)

介绍了一些最常见的安全性方面知识，并提供PHP其中常见的一些例子。

### [PHP项目中使用Libsodium](https://paragonie.com/book/pecl-libsodium)

调用libsodium加密库快速开发安全和可靠的应用程序。

## 干货库

### [defuse/php-encryption](https://github.com/defuse/php-encryption)

用于PHP应用程序的对称密钥加密库。

### [ircmaxell/password_compat](https://github.com/ircmaxell/password_compat)

如果你使用PHP 5.3.7+或5.4，可以使用这个库来哈希密码。

### [ircmaxell/RandomLib](https://github.com/ircmaxell/RandomLib)

用于生成随机字符串或数字。

### [thephpleague/oauth2-server](https://github.com/thephpleague/oauth2-server)

安全的OAuth2服务器实现。

### [paragonie/random_compat](https://github.com/paragonie/random_compat)

PHP 7提供了一组新的伪随机数生成器（Cryptographically Secure Pseudo-Random Number Generato，CSPRNG）函数：`random_bytes()`和`random_int()`， 社区致力于在PHP 5（向前兼容）中提供公开统一的API。

### [psecio/gatekeeper](https://github.com/psecio/gatekeeper)

一个安全的认证和授权库，基于角色的访问控制实现和[Paragon Initiative Enterprise公司](https://paragonie.com/blog/2015/04/secure-authentication-php-with-long-term-persistence#title.2)给出的安全“记住我”复选框建议。

### [openwall/phpass](http://www.openwall.com/phpass/)

用于PHP应用程序的便携式公有领域密码哈希框架。

## 网站

### [websec.io](http://websec.io)

致力于通过基础安全知识，新兴技术和PHP安全编码相关的主题来提高开发人员有关安全意识。

### 博客

#### [Paragon Initiative Enterprises Blog](https://paragonie.com/blog/)

位于佛罗里达州奥兰多安全技术咨询公司博客

#### [ircmaxell’s blog](http://blog.ircmaxell.com)

介绍关于PHP安全和性能以及Web应用程序开发的博客。

#### [Pádraic Brady’s Blog](http://blog.astrumfutura.com)

PádraicBrady是Zend Framework领域的安全专家。

### 订阅

#### [Securing PHP Weekly](http://securingphp.com)

每周更新有关PHP安全知识。
