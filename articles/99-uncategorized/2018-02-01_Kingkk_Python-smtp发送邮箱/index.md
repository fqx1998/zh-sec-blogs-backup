---
title: Python-smtp发送邮箱
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/python-smtp%E5%8F%91%E9%80%81%E9%82%AE%E7%AE%B1
published_at: '2018-02-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 主要就记录下最常用的发送邮件的方式吧，复杂的，有需要的话再去学。一切从简…一切从简…… 主要有两种smtp形式，一种是没有ssl加密的（如新浪、163等），还有就是有ssl加密的（如腾讯、谷歌等） 要使用smtp的话要在设置里开启smtp服务，具体不会可以自行百度，然后就以新浪和腾讯的邮箱为例
  新浪邮箱 import...
license: 版权归原作者所有
content_hash: sha256:38a35971e443c87faae3eb04ceb7ed146bd223b927dd8b96c07ae3f25397e78c
---

> **原文标题**：Python-smtp发送邮箱
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/python-smtp%E5%8F%91%E9%80%81%E9%82%AE%E7%AE%B1>
> **发布日期**：2018-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 前言

主要就记录下最常用的发送邮件的方式吧，复杂的，有需要的话再去学。一切从简…一切从简……

### 正文

主要有两种smtp形式，一种是没有ssl加密的（如新浪、163等），还有就是有ssl加密的（如腾讯、谷歌等） 要使用smtp的话要在设置里开启smtp服务，具体不会可以自行百度，然后就以新浪和腾讯的邮箱为例 **新浪邮箱**

#encoding=utf8
import smtplib
from email.mime.text import MIMEText

msg_from [='*****@sina.cn](mailto:='*****@sina.cn)‘ #新浪邮箱
passwd =’******‘ #新浪密码
msg_to = ‘****@**.**’ #收件人邮箱

subject = “*********“ #主题
content = “**********“ #正文

msg = MIMEText(content, ‘plain’, ‘utf-8’) #用MINMEText格式化文本
msg[‘Subject’] = subject
msg[‘From’] = msg_from
msg[‘To’] = msg_to

s = smtplib.SMTP(“smtp.sina.cn”, 25) #邮件服务器及端口号
s.login(msg_from, passwd)
s.sendmail(msg_from, [msg_to], msg.as_string())

s.quit()

**腾讯邮箱**

#encoding=utf8
import smtplib
from email.mime.text import MIMEText

msg_from = ['*********@qq.com](mailto:'*********@qq.com)‘ #腾讯邮箱
passwd = ‘**********‘ #腾讯邮箱的授权码
msg_to = ‘***@**.**’ #收件人邮箱

subject = “*********“ #主题
content = “*********“ #正文
msg = MIMEText(content, ‘plain’, ‘utf-8’) #用MINMEText格式化文本
msg[‘Subject’] = subject
msg[‘From’] = msg_from
msg[‘To’] = msg_to

s = smtplib.SMTP_SSL(“smtp.qq.com”, 465) #邮件服务器及端口号
s.login(msg_from, passwd)
s.sendmail(msg_from, [msg_to], msg.as_string())

s.quit()

```
emmm，发送html，发送附件其实也就改下格式，然后格式化下文本，但其实可能用的不多，以后用到再去看看吧
```

---

- [← Previous Post](/2018/02/python携程/ "Python-携程")
- [Next Post →](/2018/02/python多进程与多线程/ "Python-多进程与多线程")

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
