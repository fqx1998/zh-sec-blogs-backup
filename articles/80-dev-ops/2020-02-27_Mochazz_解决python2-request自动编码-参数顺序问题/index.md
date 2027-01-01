---
title: 解决python2-request自动编码、参数顺序问题
author: Mochazz
blog_name: 七月火 | Mochazz's blog
blog_url: https://mochazz.github.io/
source_url: https://mochazz.github.io/2020/02/27/%E8%A7%A3%E5%86%B3python2-request%E8%87%AA%E5%8A%A8%E7%BC%96%E7%A0%81%E3%80%81%E5%8F%82%E6%95%B0%E9%A1%BA%E5%BA%8F%E9%97%AE%E9%A2%98
published_at: '2020-02-27'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- python
summary: 解决python2-request自动编码、参数顺序问题
license: 版权归原作者所有
content_hash: sha256:eeff644d4dadf25873210c49356fa3694d7003fefa9d74cf40e9924cac984954
---

> **原文标题**：解决python2-request自动编码、参数顺序问题
> **作者 / 博客**：Mochazz（[七月火 | Mochazz's blog](https://mochazz.github.io/)）
> **原文链接**：<https://mochazz.github.io/2020/02/27/%E8%A7%A3%E5%86%B3python2-request%E8%87%AA%E5%8A%A8%E7%BC%96%E7%A0%81%E3%80%81%E5%8F%82%E6%95%B0%E9%A1%BA%E5%BA%8F%E9%97%AE%E9%A2%98>
> **发布日期**：2020-02-27 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 自动编码问题

有时候我们希望发出如下数据包：

```http
GET /?c=<?=phpinfo();?> HTTP/1.1
Host: 127.0.0.1
Connection: close
Accept-Encoding: gzip, deflate
Accept: */*
User-Agent: python-requests/2.22.0
```

通常程序会这么写：

```python
import requests
url = 'http://127.0.0.1/?c=<?=phpinfo();?>'
resp = requests.get(url=url, verify=False)
```

但是使用这种写法，python会将URL中的特殊字符自动编码，例如上面代码发出的数据包实际如下：

```http
GET /?c=%3C?=phpinfo();?%3E HTTP/1.1
Host: 127.0.0.1
Connection: close
Accept-Encoding: gzip, deflate
Accept: */*
User-Agent: python-requests/2.22.0
```

想解决自动编码问题，可使用如下代码：

```python
import requests
from urllib import unquote

class NoQuotedCommasSession(requests.Session):
    def send(self, *a, **kw):
        a[0].url = unquote(a[0].url) # a[0] is prepared request
        return requests.Session.send(self, *a, **kw)

url = 'http://127.0.0.1/?c=<?=phpinfo();?>'
s = NoQuotedCommasSession()
s.get(url=url, verify=False)
```

## 参数顺序问题

有时候我们希望发出如下数据包：

```
POST / HTTP/1.1
Host: 127.0.0.1
Connection: close
Accept-Encoding: gzip, deflate
Accept: */*
User-Agent: python-requests/2.22.0
Content-Length: 38
Content-Type: application/x-www-form-urlencoded

param1=fool1&param2=fool2&param3=fool3
```

且参数顺序必须和上面一致时，我们就可以传一个有序字典给request的data参数，具体代码如下：

```python
import requests
import collections

url = 'http://127.0.0.1'
data = collections.OrderedDict()
data['param1'] = 'fool1'
data['param2'] = 'fool2'
data['param3'] = 'fool3'

resp = requests.post(url=url, data=data, verify=False)
```
