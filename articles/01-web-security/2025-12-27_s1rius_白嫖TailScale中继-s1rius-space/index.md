---
title: 白嫖TailScale中继 | s1rius' space
author: s1rius
blog_name: s1rius' space
blog_url: https://blog.s1rius.space/
source_url: https://blog.s1rius.space/2026/05/%E7%99%BD%E5%AB%96TailScale%E4%B8%AD%E7%BB%A7
published_at: '2025-12-27'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- s1rius
- sec
- ctf
- web
- technology
summary: 白嫖TailScale中继
license: 版权归原作者所有
content_hash: sha256:a3087151a7b13123cbdfb66da0f5d30d75223563cc28082994b3a7bdfa847e63
---

> **原文标题**：白嫖TailScale中继 | s1rius' space
> **作者 / 博客**：s1rius（[s1rius' space](https://blog.s1rius.space/)）
> **原文链接**：<https://blog.s1rius.space/2026/05/%E7%99%BD%E5%AB%96TailScale%E4%B8%AD%E7%BB%A7>
> **发布日期**：2025-12-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

S1riusのAI摘要

MiMo-2.6-Flash

这里是S1rius AI，这篇文章介绍了白嫖TailScale中继的方法，通过利用公开的DERP中继服务器替代官方国外节点，降低连接延迟。文章讲解了搜索原理，使用fofa语法查找国内低延迟中继，并通过ping测试筛选。配置时需在Tailscale官网配置文件中添加derpMap，设置编号、端口及忽略SSL证书等参数，最后验证节点连通性，实现低延迟组网。

白嫖TailScale中继

> 好几个月不更新了，先水一篇

## 引言

众所周知，tailscale等几款虚拟组网工具默认存在的中继都在国外，连接延时起飞

而想要低延迟高速必须要自建服务器

> easytier个人感觉不如tailscale好用，et太过去中心化，整体管理较难，适合小范围简单场景，如mc联机等

而个人不愿为此单独购入国内公网服务器的，可以选择白嫖公开中继服务器

## 寻找公开中继服务器教程

### 原理

首先找一下derp搭建教程，直接翻到最后查看搭建好的网页长啥样

有如下两种 可能是不同版本

![image-20260531171325655](./images/01.webp)

![image-20260531184330673](./images/02.webp)

但是而这都有一个共同的特点，都有`DERP` `This is a` `Tailscale`等字符，可以去fofa里根据这个语法搜索国内你所在省符合的这些条件的网站

### 实操

FOFA

```fofa
"DERP" && "This is a" && "Tailscale" && country="CN" && region="Zhejiang"
```

![image-20260531190912143](./images/03.webp)

使用ping测试几个，找几个延迟最低的按照下面的格式写在[官网配置文件](https://login.tailscale.com/admin/acls/file)中，derpMap和grants同层位置

其中

- 编号必须从900开始，避免和官方的冲突
- `OmitDefaultRegions`建议设置为true *官方节点已经比自建慢很多了，这里是否开启 true 取决于你，如果想要极致纯净，只连自建，可以取消注释设为 true；如果想留官方节点，请保持注释状态。*
- `DERPPort`为你找到的那个端口，STUNPort不要动
- `InsecureForTests`建议设置为true *由于很多自建不设置证书，因此需要忽略SSL证书验证，但数据依然是加密的*

JSON

```json
"derpMap": {
		"OmitDefaultRegions": true,

		"Regions": {
			"900": {
				"RegionID":   900,
				"RegionCode": "xxx",
				"Nodes": [{
					"Name":     "900",
					"RegionID": 900,
					"HostName": "derp.xxx.com",
					"DERPPort": 443,
					"STUNPort": 3478,
					"InsecureForTests": true,
				}],
			},
			"901": {
				"RegionID":   901,
				"RegionCode": "xxxx",
				"Nodes": [{
					"Name":     "901",
					"RegionID": 901,
					"HostName": "xx.xx.xx.xx",
					"DERPPort": 12345,
					"STUNPort": 3478,
					"InsecureForTests": true,
				}],
			},
		},
	},
```

![image-20260531193219585](./images/04.webp)

然后保存

在本地执行一下

Shell

```sh
tailscale netcheck
```

![image-20260531193044705](./images/05.webp)

可以看到5个节点都是通的，而且延迟很低

enjoy it :D

[#TailScale](/tags/TailScale/) [#中继](/tags/%E4%B8%AD%E7%BB%A7/) [#fofa](/tags/fofa/)

**文章作者：** [s1rius](https://blog.s1rius.space)

**本文链接：** <https://blog.s1rius.space/2026/05/%E7%99%BD%E5%AB%96TailScale%E4%B8%AD%E7%BB%A7/>

**版权声明：**
本博客所有文章除特别声明外，均采用
 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
许可协议，转载请注明出处！

打赏支持      复制文章链接
