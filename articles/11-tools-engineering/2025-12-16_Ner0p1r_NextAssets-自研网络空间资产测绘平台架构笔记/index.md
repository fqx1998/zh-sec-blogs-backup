---
title: NextAssets：自研网络空间资产测绘平台架构笔记
author: Ner0p1r
blog_name: Ner0p1r's Blog
blog_url: https://iloli.moe/
source_url: https://iloli.moe/posts/nextassets-cyberspace-asset-mapping-platform
published_at: '2025-12-16'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- Engineering
- Notes
- NextAssets
- Ner0p1r
- IceCliffs
- iloli.moe
summary: 本文为个人技术学习与工程实践笔记，所涉操作仅应在获得授权的环境中进行。因不当使用造成的后果由使用者自行承担。 NextAssets 是一款面向网络安全从业者与互联网情报分析人员的自动化资产发现与整理平台，支持多维度的网络空间测绘采集与多维度资产管理，覆盖域名/IP/端口等基础信息，支持HTTP/S、安全扫描、漏洞扫描、...
license: 版权归原作者所有
content_hash: sha256:d6b746033ed4cbf5c0946dc34b37e83d6cfb77b526d5901500a2e3b490e939b4
---

> **原文标题**：NextAssets：自研网络空间资产测绘平台架构笔记
> **作者 / 博客**：Ner0p1r（[Ner0p1r's Blog](https://iloli.moe/)）
> **原文链接**：<https://iloli.moe/posts/nextassets-cyberspace-asset-mapping-platform>
> **发布日期**：2025-12-16 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

免责声明

本文为个人技术学习与工程实践笔记，所涉操作仅应在获得授权的环境中进行。因不当使用造成的后果由使用者自行承担。

> NextAssets，一个聚焦资产发现与整理的轻量级网络空间测绘平台

---

![NextAssets Logo](./images/01.webp)

> 项目地址，欢迎 Star：<https://github.com/Gh0xE9/NextAssets>

## 简介

**NextAssets** 是一款面向网络安全从业者与互联网情报分析人员的自动化资产发现与整理平台，支持多维度的网络空间测绘采集与多维度资产管理，覆盖域名/IP/端口等基础信息，支持HTTP/S、安全扫描、漏洞扫描、组件识别、指纹识别、自动化FUZZ、JS安全分析、SSL证书分析等功能，便于高效网络空间测绘与威胁关联分析，本系统会自动化对扫描到的数据进行数据清洗和去重，并且可以针对 SRC 项目进行自动化监控。

在此之前，曾使用 Python 写过一个早期版本：[http://github.com/icecliffs/Cliffscan](https://github.com/icecliffs/Cliffscan)

本项目所使用的技术仅供安全人员使用，出了事情后果自负，本项目仅供学习交流

## 功能

- 网站结构解析与 JS 路径提取、多维度 XSS 扫描（无头实时编译网站并捕获 XSS 端点信息）
- 数据可视化支持（可拓展）、端口 / 协议 / 中间件识别，使用 DeepSeek 分析请求数据，自动化提取敏感信息和风险信息
- 资产多维度识别（域名 / IP / 组件 / 指纹）、多维资产自动关联（如：关联 `bilibili.com` 相关 IP）
- SSL 证书关联与证书信息提取、网站截图与 HTTP 响应分类、语法搜索功能、分布式扫描、HOST碰撞等技术发现隐藏资产
- IPv6 支持、扫描器认证机制、蜜罐 / 蜜网识别、周期扫描、SRC 定制扫描、请求/响应分析
- 全球资产测绘进度（娱乐用）

  ![](https://img.shields.io/badge/%E8%BF%9B%E5%BA%A6-0.80%25(30000000/3706585103)-brightgreen))

  ，自2025年7月9日以来

## 安装

1. 数据库服务最好跑在 Docker 里，如果宿主出了问题我担负不起，只需要跑 Redis 和 MySQL 即可
2. 然后运行扫描器 `nextassets_scanner-v0.0.1-macos-arm64`
3. ~~接着配置 nextassets 扫描器里的 `config.yaml`，需要到 [Next Assets 授权中心](https://nextassets.iloli.moe/) 进行一机一码认证授权，将授权码贴到配置文件里~~，当前版本已取消授权校验，只需要配置 mysql 即可，请自行确保扫描目标已获得合法授权
4. 下载 nextassets 分析平台 `nextassets_platform-v0.0.1-macos-arm64`
5. 接着配置 nextassets 分析平台里的 `config.yaml`

```yaml
server:
  host: 127.0.0.1
  port: 8080

mysql:
  host: 127.0.0.1
  port: 3306
  username: nextassets
  password: 123456
  database: nextassets

redis:
  host: 127.0.0.1
  port: 6379
  password: "123456"
```

5. 启动扫描器对资产进行扫描，扫描器最好下载 GeoLite2-City.mmdb 和 GeoLite2-ASN.mmdb 来获取 ASN 和地理位置（如果扫全网的话），具体参数自己看吧，不想写了

```
https://raw.githubusercontent.com/Gh0xE9/NextAssets/main/nextassets_scanner-v0.0.1-macos-arm64 -t 64 -h 192.168.1.0/24 -p 198,2003
```

![image-20250713155509753](./images/03.webp)

查看全图

6. 在分析平台查看对应的扫描结果（分析平台的数据来自授权范围内的资产测绘，缓存时间设置为12小时🧐，建议前期使用语法搜索你扫描的网段 `ip="192.168.50.0/24"`）**分析平台汇会自动初始化数据库，建议设置数据库名为 nextassets**，然后查询也有缓存，具体12分钟刷新一次，所以还是建议等扫描完后在查询。。。

```
https://raw.githubusercontent.com/Gh0xE9/NextAssets/main/nextassets_platform-v0.0.1-macos-arm64
```

![image-20250713155517716](./images/04.webp)

查看全图

7. 最后到分析平台看看你扫了什么东西吧，enjoy :)

## 技术实现

目前主要分为三个端，分别是探针（扫描器，初步完成）、分析平台（态势整理，已完成）和研判平台（已基本实现，能对所有资产进行安全分析，引入 fscan 进行安全风险检测）

![image-20250709001409876](./images/05.webp)

查看全图

probe 端只需要负责扫描即可，而 trend 和 hunter 端需要考虑的东西可多了，probe 只负责采集资产信息然后推送到分析平台，而分析平台会对探针数据，做资产归类等分析，并且将结果可视化识别

扫描器独立运行，可分布在不同的机子上面，只需要保证数据库和平台消息队列配置没有出错即可

我的扫描方：亚马逊、Vultr 等 VPS 各有 3 台机子，节点分别为日本、香港、美国、新加坡、中国台湾，然后发起扫描，最后返回数据到某台服务器上

## 语法说明

首页有搜索框，可以输入相对应的语法进行资产搜索

> 搜索

![image-20250713162049187](./images/06.webp)

查看全图

- 具体语法

```bash
ip  查询资产IP  ip="116.62.191.10"
ip.port 端口 (context.ports)  支持 IN、=、!=
domain  域名  domain="iloli.moe"
hash  资产hash  hash="c4ca4238a0b923820dcc509a6f75849b"
country 国家  country="cn"
province  省份  province="福建"
create_time 创建时间  create_time>="1989-01-01"
update_time 更新时间  update_time>="1989-01-01"
```

## 数据展示

> 态势大屏

![image-20250713164642611](./images/07.webp)

查看全图

> 数据展示

![image-20250713160959980](./images/08.webp)

查看全图

> 敏感信息识别

![image-20250713164757443](./images/09.webp)

查看全图

> 站点截图

![image-20250713164829394](./images/10.webp)

查看全图

> 资产归纳整理

![image-20250713164940913](./images/11.webp)

查看全图

> 风险路径识别

![image-20250713164838437](./images/12.webp)

查看全图

图不传了，部分截图需要打码处理

## 论文参考

> 感谢各位专家提供的论文，本人在阅读后仍有很多不理解的地方，但还是尽力完成了实现，所以才会有很多 bug

- CHEN Qing, LI Han, DU Yuejin, ZHANG Yirong, . Practice and thinking of cyberspace surveying and mapping technology[J]. Information and Communications Technology and Policy, 2021, 47(8): 30-38.
- 周杨,徐青,罗向阳,刘粉林,张龙,胡校飞.网络空间测绘的概念及其技术体系的研究[J].计算机科学,2018,45(5):1-7.
- 王宸东,郭渊博,甄帅辉,杨威超.网络资产探测技术研究[J].计算机科学,2018,45(12):24-31.
- 绿盟科技《网络空间地图测绘理论体系白皮书》<https://www.shujiaowang.cn/uploads/20230702/db8df40f3c9a663ddd9ff1e203489940.pdf>
- [全球网络空间测绘地图研究综述](https://jcs.iie.ac.cn/ch/reader/view_reference.aspx?pcid=5B3AB970F71A803DEACDC0559115BFCF0A068CD97DD29835&cid=8240383F08CE46C8B05036380D75B607&jid=09F0A586465924BAA255CE91FDD7C7DF&aid=E21E6737789C2A772C2343BD4521F616&yid=B6351343F4791CA3&vid=2B25C5E62F83A049&iid=94C357A881DFC066&sid=CA4FD0336C81A37A&eid=B31275AF3241DB2D)[J].微型机与应用
