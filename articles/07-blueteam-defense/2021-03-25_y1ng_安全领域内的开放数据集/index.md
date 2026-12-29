---
title: 安全领域内的开放数据集
author: y1ng
blog_name: y1ng's Blog
blog_url: https://y1ng.org/
source_url: https://y1ng.org/2021/03/25/%E5%BC%80%E6%94%BE%E5%AE%89%E5%85%A8%E6%95%B0%E6%8D%AE%E9%9B%86%E6%95%B4%E7%90%86
published_at: '2021-03-25'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- 安全数据分析
- 机器学习
summary: 安全领域内的开放数据集整理、汇总网络安全方面的开放数据集，在awesome-ml-for-cybersecurity和wstart师傅的文章[1]基础上进行补充和修改。 同步更新位于安全运营之路文档：Link 网络安全相关 Samples
  of Security Related Data DARPA Intrusion...
license: 版权归原作者所有
content_hash: sha256:6843e922ecec0880cc553f1b710a34085cc33478876730d8695cf40e6fb911f2
---

> **原文标题**：安全领域内的开放数据集
> **作者 / 博客**：y1ng（[y1ng's Blog](https://y1ng.org/)）
> **原文链接**：<https://y1ng.org/2021/03/25/%E5%BC%80%E6%94%BE%E5%AE%89%E5%85%A8%E6%95%B0%E6%8D%AE%E9%9B%86%E6%95%B4%E7%90%86>
> **发布日期**：2021-03-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

整理、汇总网络安全方面的开放数据集，在[awesome-ml-for-cybersecurity](https://github.com/jivoi/awesome-ml-for-cybersecurity)和[**wstart**](https://xz.aliyun.com/u/395)师傅的文章[1]基础上进行补充和修改。

同步更新位于[安全运营之路](https://y1ng.org/TheRoadOfSO/)文档：[Link](https://y1ng.org/TheRoadOfSO/0x4_%E5%AE%89%E5%85%A8%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90/%3E%3E%3E%20%E6%95%B0%E6%8D%AE%E9%9B%86/0x0_%E5%BC%80%E6%94%BE%E5%AE%89%E5%85%A8%E6%95%B0%E6%8D%AE%E9%9B%86%E6%95%B4%E7%90%86/)

## 网络安全相关

- [Samples of Security Related Data](http://www.secrepo.com/)
- [DARPA Intrusion Detection Data Sets](https://www.ll.mit.edu/r-d/datasets) [ [1998](https://www.ll.mit.edu/r-d/datasets/1998-darpa-intrusion-detection-evaluation-dataset) / [1999](https://www.ll.mit.edu/r-d/datasets/1999-darpa-intrusion-detection-evaluation-dataset) ]
- [Stratosphere IPS Data Sets](https://stratosphereips.org/category/dataset.html)
- [Open Data Sets](http://csr.lanl.gov/data/)
- [Data Capture from National Security Agency](http://www.westpoint.edu/crc/SitePages/DataSets.aspx)
- [The ADFA Intrusion Detection Data Sets](https://www.unsw.adfa.edu.au/australian-centre-for-cyber-security/cybersecurity/ADFA-IDS-Datasets/)

  - **ADFA IDS Datasets** 是澳大利亚国防大学发布的一套关于HIDS的数据集。分为Linux（ADFA-LD）和Windows（ADFA-WD）
  - 内容类型：主机行为
  - 是否特征化：是
  - 使用范围：入侵检测
- [NSL-KDD Data Sets](https://github.com/defcom17/NSL_KDD)
- [Malicious URLs Data Sets](http://sysnet.ucsd.edu/projects/url/)
- [Multi-Source Cyber-Security Events](http://csr.lanl.gov/data/cyber1/)
- [KDD Cup 1999 Data](http://kdd.ics.uci.edu/databases/kddcup99/kddcup99.html)

  - KDD竞赛在1999年举行时采用的数据集。1998年美国国防部高级规划署（DARPA）在MIT林肯实验室进行了一项入侵检测评估项目收集而来的数据
  - 内容类型：网络流量、主机行为
  - 是否特征化：是
  - 适用范围：主机入侵检测、异常流量监控
- [Web Attack Payloads](https://github.com/foospidy/payloads)
- [WAF Malicious Queries Data Sets](https://github.com/faizann24/Fwaf-Machine-Learning-driven-Web-Application-Firewall)
- [Malware Training Data Sets](https://github.com/marcoramilli/MalwareTrainingSets)
- [Aktaion Data Sets](https://github.com/jzadeh/Aktaion/tree/master/data)
- [CRIME Database from DeepEnd Research](https://www.dropbox.com/sh/7fo4efxhpenexqp/AADHnRKtL6qdzCdRlPmJpS8Aa/CRIME?dl=0)
- [Publicly available PCAP files](http://www.netresec.com/?page=PcapFiles)
- [2007 TREC Public Spam Corpus](https://plg.uwaterloo.ca/~gvcormac/treccorpus07/)
- [Drebin Android Malware Dataset](https://www.sec.cs.tu-bs.de/~danarp/drebin/)
- [PhishingCorpus Datset](https://monkey.org/~jose/phishing/)
- [EMBER](https://github.com/endgameinc/ember)
- [Vizsec Research](https://vizsec.org/data/)
- [SHERLOCK](http://bigdata.ise.bgu.ac.il/sherlock/index.html#/)
- [Probing / Port Scan - Dataset](https://github.com/gubertoli/ProbingDataset)
- [Aegean Wireless Intrusion Dataset (AWID)](http://icsdweb.aegean.gr/awid/)
- [HTTP DATASET CSIC 2010](http://www.isi.csic.es/dataset/)

  - **HTTP DATASET CSIC 2010** 包含已经标注过的针对web服务的请求。数据量约5w条。下载地址已经为我们分类好了训练用的正常数据，测试用的正常数据，测试用的异常数据
  - 内容类型：网络流量
  - 是否特征化：否
  - 使用范围：WAF类产品、异常流量监控
- [honeypot.json](http://www.secrepo.com/honeypot/honeypot.json.zip)

  - honeypot 是由多种类型的蜜罐采集回来的数据。主要是WEB请求。约99万条数据。由于没有分类和规整，需要自己数据清洗，也可以用作校验模型的数据
  - 内容类型：网络流量
  - 是否特征化：否
  - 使用范围：WAF类产品、异常流量监控
- [Masquerading User Data](https://xz.aliyun.com/t/1879)

  - **Masquerading User Data**（也被称为SEA数据集） 是Matthias Schonlau 教授通过正常数据构造出来用于训练和检测 Masquerading User攻击的数据集(内部攻击者分为两种，一种是内鬼[Traitor]，一种是窃取了身份凭证的正常用户的伪装者[Masquerading User]）由于是构造出来的数据，缺乏实际攻击的真实性，在一定程度上，训练出来的模型会存在一定的过拟
  - 内容类型：主机行为
  - 是否特征化：否
  - 使用范围：入侵检测类、用户异常行为识别
- [360DGA](http://data.netlab.360.com/dga/)

  - 360安全厂商提供的DGA数据集，用于DAG域名检测，可作为黑样本
  - 内容类型：文本样本
  - 是否特征化：否
  - 使用范围：入侵检测、异常流量、WAF
- [Gameover Zeus DGA sample](https://www.secrepo.com/misc/zeus_dga_domains.txt.zip) 2014

  - Zeus P2P僵尸网络的DGA恶意样本数据
  - 内容类型：文本样本
  - 是否特征化：否
  - 使用范围：入侵检测、异常流量、WAF
- [auth.log](http://www.secrepo.com/auth.log/auth.log.gz)

  - **auth.log** 主要是都是登录失败的日志 适合用作判断是爆破登录还是正常的输错密码
  - 内容类型：主机行为
  - 是否特征化：否
  - 使用范围：入侵检测、异常流量、WAF
- [malicious-URLs](https://github.com/faizann24/Using-machine-learning-to-detect-malicious-URLs)

  - **malicious-URLs** 在Github上面一个 使用机器学习去检测恶意URL的项目 ，里面有一个训练集，有做标记是正常的URL还是恶意的URL
  - 内容类型：文本样本
  - 是否特征化：否
  - 使用范围：入侵检测、异常流量、WAF
- [The Malware Capture Facility Project](https://mcfp.weebly.com/mcfp-dataset.html)

  - **MCFP** 是捷克理工大学 (CTU)用于捕抓恶意软件的而抓去的网络流量。里面的数据非常多，有他们自己分析出来的恶意流量，也有所有的流量，包括网络文件、日志、DNS请求等
  - 内容类型：网络流量
  - 是否特征化：否
  - 使用范围：异常流量、WAF
- [MalwareDB](https://github.com/BaRRaKudaRain/MalwareDB)

  - 恶意软件库，包含恶意软件列表hash、检测结果、所属域名等数据
  - 内容类型：文本样本
  - 使用范围:：特征库、入侵检测
- [flightsim](https://github.com/alphasoc/flightsim)

  - 一个工具，可以生成数据恶意流量数据，模拟DNS隧道、DGA通信、对活跃的C2服务器请求和其他一些可疑的流量数据
  - 内容类型：网络流量（模拟）
  - 是否特征化：否
  - 使用范围：异常流量、WAF、入侵检测
- [mordor](https://github.com/OTRF/mordor)

  - 模拟攻防对抗生成的安全事件数据，以JSON格式提供，并且按照[ATT＆CK框架](https://attack.mitre.org/wiki/Main_Page)的定义。可以用于对攻防技术（TTPs）的检测。[说明文档](https://mordordatasets.com/introduction.html)。
  - 内容类型：文本样本
  - 是否特征化：否
  - 适用范围：入侵检测、行为识别

## 邮件相关

- [SpamBase](http://archive.ics.uci.edu/ml/datasets/Spambase)
  - 一个入门级的垃圾邮件分类训练集，已被特征化处理。特征为统计的关键字、特殊符号的词频等，一共58个属性，最后一位是垃圾邮件标记位
  - 内容类型：文本样本、邮件（特征化）
  - 是否特征化：是
  - 适用范围：垃圾邮件检测

## 综合

- SecRepo.com - Samples of Security Related Data

  - 整理大量安全相关的数据集，包括网络、恶意软件、文件等
  - [官网](https://www.secrepo.com/)、[GitHub](https://github.com/sooshie/secrepo)
- Security Data Analysis

  - 总共4个lab，包含http，连接记录，域名，host等
  - [GitHub](https://github.com/sooshie/Security-Data-Analysis)
- webshell收集项目

  - [GitHub](https://github.com/tennc/webshell)
- AZSecure

  - [官网](https://www.azsecure-data.org/)
  - 收集来自不同渠道的暗网论坛、市场和社交媒体数据

## References

[1] 机器学习之安全数据集，[**wstart**](https://xz.aliyun.com/u/395)，<https://xz.aliyun.com/t/1879>
