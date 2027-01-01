---
title: 一个可以抓取比赛时间和网址的脚本（持续更新中）原理就是简单抓取一个ctfhub的api上的东西 – View of Thai
author: viewofthai
blog_name: View of Thai – ththaiai的小站
blog_url: https://www.viewofthai.link/
source_url: https://www.viewofthai.link/2022/04/13/%E4%B8%80%E4%B8%AA%E5%8F%AF%E4%BB%A5%E6%8A%93%E5%8F%96%E6%AF%94%E8%B5%9B%E6%97%B6%E9%97%B4%E5%92%8C%E7%BD%91%E5%9D%80%E7%9A%84%E8%84%9A%E6%9C%AC%EF%BC%88%E6%8C%81%E7%BB%AD%E6%9B%B4%E6%96%B0%E4%B8%AD
published_at: '2022-04-13'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 代码示例 需要完善的点：api可以加上ctftime的，时间可以通过进一步访问url来进行双重确认，时间没有筛…
license: 版权归原作者所有
content_hash: sha256:83a5d763a99f9a1d8133fd9228da556625a99b4117cef88ceaf2688f35b0041e
---

> **原文标题**：一个可以抓取比赛时间和网址的脚本（持续更新中）原理就是简单抓取一个ctfhub的api上的东西 – View of Thai
> **作者 / 博客**：viewofthai（[View of Thai – ththaiai的小站](https://www.viewofthai.link/)）
> **原文链接**：<https://www.viewofthai.link/2022/04/13/%E4%B8%80%E4%B8%AA%E5%8F%AF%E4%BB%A5%E6%8A%93%E5%8F%96%E6%AF%94%E8%B5%9B%E6%97%B6%E9%97%B4%E5%92%8C%E7%BD%91%E5%9D%80%E7%9A%84%E8%84%9A%E6%9C%AC%EF%BC%88%E6%8C%81%E7%BB%AD%E6%9B%B4%E6%96%B0%E4%B8%AD>
> **发布日期**：2022-04-13 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

代码示例

```
from fake_useragent import UserAgent
import requests
import re

url='https://www.ctfhub.com/#/calendar'

# rsp = requests.get(url);
# print(rsp.text)

url='https://api.ctfhub.com/User_API/Event/getAllICS'

# 比赛时间
# DTSTART:20220415T160000Z
# DTEND:20220417T160000Z

# url
# URL:https://dctf.dragonsec.si/
# DESCRIPTION:线上 | Jeopardy[解题] | https://dctf.dragonsec.si/

pattern0 = r'SUMMARY:(.*)'
pattern1 = r'DTSTART:(.*)'
pattern2 = r'DTEND:(.*)'
pattern3 = r'URL:(.*)'

def deal_time(a):
    pattern0 = r'.{4}'
    pattern1 = r'2022(.{2})'
    pattern2 = r'2022.{2}(.{2})'
    year = re.findall(pattern0,a)
    month = re.findall(pattern1,a)
    day = re.findall(pattern2,a)
    print(year[0]+'年'+month[0]+'月'+day[0]+'日')

resp = requests.get(url);
a = re.findall(pattern0,resp.text)
b = re.findall(pattern1,resp.text)
c = re.findall(pattern2,resp.text)
d = re.findall(pattern3,resp.text)
print("[长野原机器人的比赛推送]")
i=0
while i< len(a):
    print("比赛名称：")

    print(a[i])
    print("比赛时间：")

    deal_time(b[i])
    print('~')

    deal_time(c[i])
    print("比赛url：")

    print(d[i])
    i=i+1
    # deal_time(b[0])

print("消息来源：ctfhub")
```

![在这里插入图片描述](https://img-blog.csdnimg.cn/6b0a8a5808224b2aac0f5c37189eb5de.png?x-oss-process=image/watermark,type_d3F5LXplbmhlaQ,shadow_50,text_Q1NETiBAdGh0aGFpYWk=,size_20,color_FFFFFF,t_70,g_se,x_16#pic_center)

需要完善的点：api可以加上ctftime的，时间可以通过进一步访问url来进行双重确认，时间没有筛选，最好和qq,微信机器人等结合
