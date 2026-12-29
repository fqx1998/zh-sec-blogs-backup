---
title: Python中直接从字符串读入cookie的方法
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/python%E4%B8%AD%E7%9B%B4%E6%8E%A5%E4%BB%8E%E5%AD%97%E7%AC%A6%E4%B8%B2%E8%AF%BB%E5%85%A5cookie%E7%9A%84%E6%96%B9%E6%B3%95
published_at: '2012-10-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 一般来说在使用cookielib的CookieJar时，如果想手动设置header中的cookie字段，需要使用MozillaCookieJar从cookie文件载入，这显然太不方便了，如果直接对每一个请求set-header又相当于需要完全自己管理cookie，放弃了urllib2提供的HttpCookieProce...
license: 版权归原作者所有
content_hash: sha256:4425b7649f46e116bc910afadc8cb05252306ead31bf651707bb2e63a8d6f874
---

> **原文标题**：Python中直接从字符串读入cookie的方法
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/python%E4%B8%AD%E7%9B%B4%E6%8E%A5%E4%BB%8E%E5%AD%97%E7%AC%A6%E4%B8%B2%E8%AF%BB%E5%85%A5cookie%E7%9A%84%E6%96%B9%E6%B3%95>
> **发布日期**：2012-10-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一般来说在使用cookielib的CookieJar时，如果想手动设置header中的cookie字段，需要使用MozillaCookieJar从cookie文件载入，这显然太不方便了，如果直接对每一个请求set-header又相当于需要完全自己管理cookie，放弃了urllib2提供的HttpCookieProcessor。有没有两全其美的办法？
读了会源码，发现Cookie库提供的SimpleCookie可以从raw string解析，但是它并不能用于CookieJar的set_cookie方法中，因为CookieJar事实上接受的是cookielib.cookie这个类型… 但仍然可以利用SimpleCookie的解析方式，提取出raw string的value pair，调用cookielib.cookie的构造函数传入set_cookie中。

于是一个简单的wrapper如下：

```python
import Cookie
import urllib2
import cookielib
from cookielib import Cookie as libcookie
def parse(rawstr,url):
    url = '.'+'.'.join(url.split('.')[1:])
    c = Cookie.SimpleCookie()
    c.load(rawstr)
    ret = []
    for k in c:
        #get v as Morsel Object
        v = c[k]
        ret.append(libcookie(
                    name=v.key,
                    value = v.value,
                    version=0,
                    port=None,
                    port_specified = False,
                    domain=url,
                    domain_specified=True,
                    domain_initial_dot=True,
                    path='/',
                    path_specified=True,
                    secure=False,
                    expires=None,
                    discard=False,
                    comment=None,
                    comment_url=None,
                    rest={'HttpOnly': None},
                    rfc2109=False,
        ))
    return ret
```

返回一个可用于CookieJar.set_cookie的cookie list

```python
cookie = cookielib.CookieJar()
cs = parse("anonymid=h7iy6p2z-l2catp; _r01_=1;","www.renren.com")
for c in cs:
    cookie.set_cookie(c)
print cookie
cookieProc = urllib2.HTTPCookieProcessor(cookie)
opener = urllib2.build_opener(cookieProc)
urllib2.install_opener(opener)
```

这样就可以从字符串指定cookie并且将其纳入cookiejar的管理之下了。

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/python%e4%b8%ad%e7%9b%b4%e6%8e%a5%e4%bb%8e%e5%ad%97%e7%ac%a6%e4%b8%b2%e8%af%bb%e5%85%a5cookie%e7%9a%84%e6%96%b9%e6%b3%95/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/python%e4%b8%ad%e7%9b%b4%e6%8e%a5%e4%bb%8e%e5%ad%97%e7%ac%a6%e4%b8%b2%e8%af%bb%e5%85%a5cookie%e7%9a%84%e6%96%b9%e6%b3%95/?share=facebook "Click to share on Facebook")
