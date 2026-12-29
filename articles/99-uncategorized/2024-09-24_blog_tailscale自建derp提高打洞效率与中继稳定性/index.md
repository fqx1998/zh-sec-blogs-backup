---
title: tailscale自建derp提高打洞效率与中继稳定性
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2024/09/tailscale%E8%87%AA%E5%BB%BAderp%E6%8F%90%E9%AB%98%E6%89%93%E6%B4%9E%E6%95%88%E7%8E%87%E4%B8%8E%E4%B8%AD%E7%BB%A7%E7%A8%B3%E5%AE%9A%E6%80%A7
published_at: '2024-09-24'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
- Windows
- 工具
- 渗透
- 脚本
summary: tailscale是一款基于Wireguard的开源组网软件，可以通过服务器实现中继或打洞 打洞成功后可以直接…
license: 版权归原作者所有
content_hash: sha256:99f08db8545dad60a278402f39a8b99726ff2af7314289eecc6fceb4675b3f8c
---

> **原文标题**：tailscale自建derp提高打洞效率与中继稳定性
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2024/09/tailscale%E8%87%AA%E5%BB%BAderp%E6%8F%90%E9%AB%98%E6%89%93%E6%B4%9E%E6%95%88%E7%8E%87%E4%B8%8E%E4%B8%AD%E7%BB%A7%E7%A8%B3%E5%AE%9A%E6%80%A7>
> **发布日期**：2024-09-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

tailscale是一款基于Wireguard的开源组网软件，可以通过服务器实现中继或打洞
打洞成功后可以直接走P2P，避免浪费服务器带宽
但是在某些情况下，使用官方服务器打洞成功率较低，而且在恶劣网络情况下，官方服务器的中继效果较差，所以我自己部署了多个derp，以实现高可用的打洞和中继服务。
[![](./images/01.webp)](/wp-content/uploads/2024/09/wp_editor_md_00cc02baee5ea1d0b2eaecccaec26351.jpg)
[官方对DerpServer的介绍](https://tailscale.com/kb/1232/derp-servers)
[如何自定义自己的Derp](https://tailscale.com/kb/1118/custom-derp-servers)
但是在这里我使用docker方便快速部署，因为机器有点多，懒得一个去装XD

## Derp部署

```yaml
version: '3.7'
services:
  derper:
    image: fredliang/derper
    ports:
      - "60080:80"
      - "60443:443"
      - "3478:3478/udp"
      # 这个端口你也可以自己修改
    environment:
      - DERP_DOMAIN=<YOUR_DOMAIN>
      - DERP_CERT_MODE=manual
      - DERP_VERIFY_CLIENTS=true
      #- DERP_STUN_PORT=3478
      # 端口要和该环境变量保持一致
    volumes:
      - /var/run/tailscale/tailscaled.sock:/var/run/tailscale/tailscaled.sock
      - ./fullchain.pem:/app/certs/<YOUR_DOMAIN>.crt
      - ./privkey.pem:/app/certs/<YOUR_DOMAIN>.key
```

`- DERP_VERIFY_CLIENTS=true`这个选项为true的时候需要本机安装tailscale并登陆，然后挂载`/var/run/tailscale/tailscaled.sock:/var/run/tailscale/tailscaled.sock`，可以进行鉴权，不让其他用户使用（分享可以用share link）

个人建议使用泛域名证书+非80/443端口，可以有效避免域名备案问题。如果你可以使用80端口，你可以将80端口直接映射出来，并且`- DERP_CERT_MODE=letsencrypt`，可以使用ACME自动创建SSL证书

## ACL设置

在tailscale控制台里修改derpMaps设置
[![](./images/02.webp)](/wp-content/uploads/2024/09/wp_editor_md_6967ce6c125e646fe5242d711f96dd7a.jpg)

```json
{
    "derpMap": {
        //"OmitDefaultRegions": true,//禁用官方默认服务器
        "Regions": {
            "900": {
                "RegionID":   900,
                "RegionCode": "HK",
                "RegionName": "Hong Kong",
                "Nodes": [
                    {
                        "Name":     "XXX",
                        "RegionID": 900,
                        "DERPPort": 60443,
                        "HostName": "YOUR_DOMAIN",
                    },
                ],
            },
            "901": {
                "RegionID":   901,
                "RegionCode": "SZ",
                "RegionName": "Shen Zhen",
                "Nodes": [
                    {
                        "Name":     "XXX",
                        "RegionID": 901,
                        "DERPPort": 60443,
                        "HostName": "YOUR_DOMAIN",
                    },
                ],
            },
            //下面的是官方服务器，设置为NULL可以单独禁用
            "1":  null,
            "2":  null,
            "3":  null,
            "4":  null,
            "5":  null,
            "6":  null,
            "7":  null,
            "8":  null,
            "9":  null,
            "10": null,
            "11": null,
            "12": null,
            "13": null,
            "14": null,
            "15": null,
            "16": null,
            "17": null,
            "18": null,
            "19": null,
            //"20": null,//只保留HKG的官方服务器
            "21": null,
            "22": null,
            "23": null,
            "24": null,
            "25": null,
        },
    },
    "acls": [
        {"action": "accept", "src": ["*"], "dst": ["*:*"]},
    ],
}
```
