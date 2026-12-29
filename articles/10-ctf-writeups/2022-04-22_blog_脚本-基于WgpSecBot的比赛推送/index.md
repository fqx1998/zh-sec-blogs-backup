---
title: 【脚本】基于WgpSecBot的比赛推送
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2022/04/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91%E5%9F%BA%E4%BA%8Ewgpsecbot%E7%9A%84%E6%AF%94%E8%B5%9B%E6%8E%A8%E9%80%81
published_at: '2022-04-22'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 脚本
summary: 前有WgpSec安全团队提供的WgpSecBot 后有CTFhub提供的比赛赛事日历 再加上最近在摆烂开发，博…
license: 版权归原作者所有
content_hash: sha256:a91d64591731db2d4206dc844c3b9573937bf127f37dcc42a4592f7c1709497d
---

> **原文标题**：【脚本】基于WgpSecBot的比赛推送
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2022/04/%E3%80%90%E8%84%9A%E6%9C%AC%E3%80%91%E5%9F%BA%E4%BA%8Ewgpsecbot%E7%9A%84%E6%AF%94%E8%B5%9B%E6%8E%A8%E9%80%81>
> **发布日期**：2022-04-22 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

前有WgpSec安全团队提供的[WgpSecBot](https://bot.wgpsec.org/docs/base/getting-started.html)
后有[CTFhub](https://www.ctfhub.com/)提供的比赛赛事日历
再加上最近在摆烂开发，博客啥也没干，于是
拼接起来，做一个比赛信息推送Bot吧！

![file](./images/01.webp)

下面的token需要参照WgpSecBot里面获取API，自行替换

```python
#encoding=utf8
import json
import time
import urllib
import requests
proxies={
  "http":None,
  "https":None,
}
data='{"offset":0,"limit":5}'
url="https://api.ctfhub.com/User_API/Event/getUpcoming"
response=requests.post(url,data,proxies=proxies)
contest_up=response.json()
result=[]
for x in contest_up['data']['items']:
    result.append("比赛名称：%s"%(x['title'],))
    result.append("比赛时间：%s ~ %s"%(time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(x['start_time'])),time.strftime("%Y-%m-%d %H:%M:%S",time.localtime(x['end_time']))))
    data='{"event_id": %s}'%(x['id'],)
    url="https://api.ctfhub.com/User_API/Event/getInfo"
    response=requests.post(url,data,proxies=proxies)
    contest_detail=response.json()
    result.append("比赛类型：%s-%s"%(contest_detail['data']['class'],contest_detail['data']['form']))
    result.append("比赛网址：%s"%(contest_detail['data']['official_url'],))
    result.append("————————————")
result.append("消息来源：CTFHub")
content={"txt":"\n".join(result)}
token="YOUR_TOKEN";
url="https://api.bot.wgpsec.org/push/%s?%s"%(token,urllib.parse.urlencode(content))
response=requests.get(url,proxies=proxies)
```
