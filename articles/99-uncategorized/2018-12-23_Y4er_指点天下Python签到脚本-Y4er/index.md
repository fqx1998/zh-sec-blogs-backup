---
title: 指点天下Python签到脚本 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/fuck-qiandao
published_at: '2018-12-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- code
summary: 学校每天晚上让用一个垃圾app签到就寝，没办法，写了个脚本来解放双手。
license: 版权归原作者所有
content_hash: sha256:e87357f798643adab65e9d4766ffdda3b14715d2519fb82dd89ac6f149afb1fc
---

> **原文标题**：指点天下Python签到脚本 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/fuck-qiandao>
> **发布日期**：2018-12-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码片段](/categories/%E4%BB%A3%E7%A0%81%E7%89%87%E6%AE%B5/)

# 指点天下Python签到脚本

学校每天晚上让用一个垃圾app签到就寝，没办法，写了个脚本来解放双手。

Y4er2018年12月23日3 分钟阅读

[#code](/tags/code/)

文章目录

[思路](#思路)[代码](#代码)

学校每天晚上让用一个垃圾app签到就寝，没办法，写了个脚本来解放双手。

### 思路

抓手机app的签到包

### 代码

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# author:Y4er

import requests
import json
import hashlib

def getToken(phone,password):
	url = 'http://app.zhidiantianxia.cn/api/Login/pwd'
	headers = {
	'Host': 'app.zhidiantianxia.cn',
	'Content-Type': 'application/x-www-form-urlencoded',
	'User-Agent': 'okhttp/3.10.0'
	}
	params = {
		'phone': phone,
		'password': password,
		'mobileSystem': '8.1.0',
		'appVersion': '1.1.4',
		'mobileVersion': 'MI 6X',
		'deviceToken': '1507bfd3f7ec78ab60e'
	}
	token = requests.post(url,params=params,headers=headers).json()['data']
	return token

def qianDao(phone,token):
	url = 'http://zzrvtc.zhidiantianxia.cn/applets/signin/sign'
	headers = {
		'axy-phone': phone,
		'axy-token': token,
		'Content-Type': 'application/json',
		'user-agent': 'MI 6X(Android/8.1.0) (com.axy.zhidian/1.1.4) Weex/0.18.0 1080x2030',
		'Host': 'zzrvtc.zhidiantianxia.cn'
	}
	payload = {"lat":"34.794349","lng":"113.887287","signInId":1562}
	res = requests.post(url,headers=headers,data=json.dumps(payload)).json()['msg']
	print("手机号:{0} 签到结果:{1}".format(phone,res))

def getPhoneAndPass():
	results = []
	with open('password.txt','r',encoding='utf-8') as f:
		for line in f.readlines():
			line = line.strip('\n')
			phone = line.split('|')[0]
			password = line.split('|')[1]
			m = hashlib.md5()
			m.update(b"axy_" + bytes(password,encoding = "utf8"))
			password = m.hexdigest()
			results.append([phone,password])
		f.close()
	return results

if __name__ == '__main__':

	results = getPhoneAndPass()
	for phone,password in results:
		token = getToken(phone, password)
		qianDao(phone,token)
```

因为前天搞得签到需要自行获取`signInId`，这次更新了下，直接代码获取

```
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# author:Y4er

import requests
import json
import hashlib
import smtplib
from email.mime.text import MIMEText
from email.header import Header

def mailTome():
	# 第三方 SMTP 服务
	mail_host="smtp.ym.163.com"  #设置服务器
	mail_user="smtp@user.com"    #用户名
	mail_pass="smtppassword"   #口令
	sender = 'service@chabug.org'
	receivers = ['your@qq.com']  # 接收邮件，可设置为你的QQ邮箱或者其他邮箱
	message = MIMEText('指点天下签到完毕,请自行查看结果', 'plain', 'utf-8')
	message['From'] = Header("smtp@user.com", 'utf-8')
	message['To'] =  Header("指点天下签到完毕,请自行查看结果", 'utf-8')
	subject = '指点天下签到完毕,请自行查看结果'
	message['Subject'] = Header(subject, 'utf-8')
	try:
	    smtpObj = smtplib.SMTP()
	    smtpObj.connect(mail_host, 25)    # 25 为 SMTP 端口号
	    smtpObj.login(mail_user,mail_pass)
	    smtpObj.sendmail(sender, receivers, message.as_string())
	    print ("邮件发送成功")
	except smtplib.SMTPException:
	    print ("Error: 无法发送邮件")

def getToken(phone,password):
	url = 'http://app.zhidiantianxia.cn/api/Login/pwd'
	headers = {
	'Host': 'app.zhidiantianxia.cn',
	'Content-Type': 'application/x-www-form-urlencoded',
	'User-Agent': 'okhttp/3.10.0'
	}
	params = {
		'phone': phone,
		'password': password,
		'mobileSystem': '8.1.0',
		'appVersion': '1.1.4',
		'mobileVersion': 'MI 6X',
		'deviceToken': '1507bfd3f7ec78ab60e'
	}
	token = requests.post(url,params=params,headers=headers).json()['data']
	return token

def getsignInId(phone,token):
	url = 'http://zzrvtc.zhidiantianxia.cn/applets/signin/my'
	headers = {
		'axy-phone': phone,
		'axy-token': token,
		'user-agent': 'MI 6X(Android/8.1.0) (com.axy.zhidian/1.1.4) Weex/0.18.0 1080x2030',
		'Host': 'zzrvtc.zhidiantianxia.cn'
	}
	params = {
		'page': '0',
		'size': '10'
	}
	signInId = requests.get(url,headers=headers,params=params).json()['data']['content'][0]['id']
	return signInId

def qianDao(phone,token):
	url = 'http://zzrvtc.zhidiantianxia.cn/applets/signin/sign'
	headers = {
		'axy-phone': phone,
		'axy-token': token,
		'Content-Type': 'application/json',
		'user-agent': 'MI 6X(Android/8.1.0) (com.axy.zhidian/1.1.4) Weex/0.18.0 1080x2030',
		'Host': 'zzrvtc.zhidiantianxia.cn'
	}
	payload = {"lat":"34.794349","lng":"113.887287","signInId":getsignInId(phone,token)}
	res = requests.post(url,headers=headers,data=json.dumps(payload)).json()['msg']
	print("手机号:{0} 签到结果:{1}".format(phone,res))

def getPhoneAndPass():
	results = []
	with open('password.txt','r',encoding='utf-8') as f:
		for line in f.readlines():
			line = line.strip('\n')
			phone = line.split('|')[0]
			password = line.split('|')[1]
			m = hashlib.md5()
			m.update(b"axy_" + bytes(password,encoding = "utf8"))
			password = m.hexdigest()
			results.append([phone,password])
		f.close()
	return results

if __name__ == '__main__':
	results = getPhoneAndPass()
	for phone,password in results:
		token = getToken(phone, password)
		qianDao(phone,token)
	mailTome()
```

[← 上一篇**Niushop最新版 Getshell**](/posts/niushop-getshell/)

[下一篇 →**Phpmyadmin4.8.0~4.8.3任意文件包含**](/posts/phpmyadmin-any-file-include/)

Continue reading

## 相关文章

[代码片段](/categories/%E4%BB%A3%E7%A0%81%E7%89%87%E6%AE%B5/)2019年1月13日7 分钟阅读

## [Python模块学习之Logging日志模块](/posts/python-logging/)

最近一直想自己的批量框架，参考了POC-T框架和sqlmap的框架结构，发现logging模块被大量用来处理控制台输出以及日志记录，鉴于我自己也要写框架，那么本文就记录下我的logging模块学习记录。

[#python](/tags/python/)[#logging](/tags/logging/)

[→](/posts/python-logging/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2019年9月28日4 分钟阅读

## [Metinfo7 后台注入及一些tips](/posts/metinfo7-sql-tips/)

跟汤姆表哥再搞创宇的年度任务🤒，昨天发了metinfo6.2.0的组合拳，今天看了看官网有最新版的7.0，就下下来看了看，发现两枚注入，而且昨天的组合拳虽然增加了后缀校验，绕不过去了，呜呜呜。

[#code](/tags/code/)

[→](/posts/metinfo7-sql-tips/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2019年8月22日4 分钟阅读

## [Laravel v5.8.x Pop Chain](/posts/laravel58-pop-chain/)

在@mochazz师傅的博客里看到了Laravel的反序列化pop链，记录一下。

[#code](/tags/code/)[#反序列化](/tags/%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96/)

[→](/posts/laravel58-pop-chain/)
