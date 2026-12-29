---
title: Python-requests库
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/python-requests%E5%BA%93
published_at: '2018-02-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: requests库真的特别好用，一开始进行网络编程的时候就使用的requests，封装的特别好，编程风格也很优雅 只是之前一直都是零零散散的学习一些基本操作，今天看了一遍官方文档，做一些总结，希望能更好的运用这个库 - requests.get()
  - requests.post() - requests.head()...
license: 版权归原作者所有
content_hash: sha256:846b91954a26eae52bf434b8a9092f3099c59d78730bd896f06719443f91ba41
---

> **原文标题**：Python-requests库
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/python-requests%E5%BA%93>
> **发布日期**：2018-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 前言

requests库真的特别好用，一开始进行网络编程的时候就使用的requests，封装的特别好，编程风格也很优雅 只是之前一直都是零零散散的学习一些基本操作，今天看了一遍官方文档，做一些总结，希望能更好的运用这个库

### 正文

##### 请求方式

- **requests.get()**
- **requests.post()**
- **requests.head()**
- **requests.options()**
- **requests.put()**
- **requests.delete()**
- **requests.patch()**

几乎涵盖了http协议的请求方式，但其实用的最多就还是get、post

##### response状态

- **r.text 解码后的文本**
- **r.content gzip之类的解码后的二进制响应数据**
- **r.url 请求的网址**
- **r.status_code 状态码**
- **r.encoding 指定编码**
- **r.headers 响应头，返回一个字典**
- **r.cookies cookie，返回一个RequestsCookieJar，类似字典**
- **r.history 重定向的记录，返回一个从老到最近的response列表**
- **r.request 请求的包，即自己发送给服务器的数据包，有headers等属性**

##### 请求参数

- **params = {‘key1’: ‘value1’, ‘key2’: ‘value2’} get方式的请求参数** **params = {‘key1’: ‘value1’, ‘key2’: [‘value2’, ‘value3’]}**
- **data = {‘key1’: ‘value1’, ‘key2’: ‘value2’} post表单的参数** **data = {‘key’:[‘value1’,’value2’]}**
- **json = {‘some’: ‘data’} 自动编码json**
- **files = {‘file’: open(‘report.xls’, ‘rb’)} 添加上传文件（需以二进制打开）**
- **stream=True 以流的方式打开**
- **timeout=1 等待响应的最长时间（单位sec）**
- **headers = {‘user-agent’: ‘my-app/0.0.1’} 添加头部**
- **cookies = {‘cookies_are’: ‘working’} 添加cookie**
- **proxies = { 添加代理** **“http”: “<http://127.0.0.1:8080">,** **“https”: “http://**127.0.0.1**:1080”,** **}**

### 一些常用操作

##### requests.session()

用以keep-alive保持连接，并保持会话cookie

s = requests.Session()
s.get(‘<http://www.baidu.com'>)

关闭连接

s.close()

#更优雅的方式,上下文管理器
with requests.Session() as s:
 s.get(‘<http://www.baidu.com'>)

tip:正确写法应该是requests.Session()，但是通用

##### 下载图片等资源

r = requests.get(url, stream=True)
with open(filename, ‘wb’) as f:
 for chunk in r.iter_content(1024): #文件不大时可以直接for chunk in r:
 f.write(chunk)

---

- [← Previous Post](/2018/02/第一次远程桌面的日站过程/ "第一次远程桌面的日站过程")
- [Next Post →](/2018/02/python携程/ "Python-携程")

##### [FEATURED TAGS](/tags/)

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
