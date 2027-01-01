---
title: Flask-mongoengine 用法小記
author: Virink
blog_name: Index - Virink's Blog
blog_url: https://virink.github.io/
source_url: https://virink.github.io/2017/02/06/flask_mongoengine.html
published_at: '2017-02-06'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Virink
- 技术博客
- CTF
- Writeup
- 代码审计
- AUDIT
- python
- flask
- mongodb
summary: Virink的小站,记录杂文与分享一些技术文章
license: 版权归原作者所有
content_hash: sha256:43c8af3a037fb583df5161d8d252fc2d7acff5bc218c9d8649c37c6d9d021849
---

> **原文标题**：Flask-mongoengine 用法小記
> **作者 / 博客**：Virink（[Index - Virink's Blog](https://virink.github.io/)）
> **原文链接**：<https://virink.github.io/2017/02/06/flask_mongoengine.html>
> **发布日期**：2017-02-06 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 模型設置

```
from mongoengine.errors import ValidationError
from mongoengine.queryset import (DoesNotExist, MultipleObjectsReturned)
import flask_mongoengine

db = app.db

# 自定義定義BaseQuerySet添加_get方法
class BaseQuerySet(flask_mongoengine.BaseQuerySet):
    def _get(self, *args, **kwargs):
        print args, kwargs
        try:
            return self.get(*args, **kwargs)
        except (MultipleObjectsReturned, DoesNotExist, ValidationError):
            return False

# 重寫 Document 父類
class Document(db.Document):
    meta = {'abstract': True,
            'queryset_class': BaseQuerySet}

# Users模型
class Users(Document):
    username = db.StringField(unique=True)
    password = db.StringField()
    email = db.StringField(unique=True)
    info = db.StringField()
    website = db.StringField()
    code = db.StringField(unique=True)
    role = db.IntField(default=0)
    verified = db.BooleanField(default=False)
    ban = db.BooleanField(default=False)
    date = db.DateTimeField(default=datetime.datetime.now())
```

## 增刪改查

### 添加數據

```
user = Users(username=username,password=password [,**data])
user.email = email
# ...
user.save()
```

# or

```
Users(username=username,password=password [,**data]).save()
```

### 修改數據

```
user = Users.objects._get(username=username)
if user:
    user.password = 'new password'
    user.save()
    # or
    user.update() # 這個用法我不懂哇
```

### 刪除數據

```
user = Users.objects._get(username=username,password=password [, **data])
if user:
    user.delete()
```

### 查詢數據

# 列出所有數據

user = Users.objects.all()

# 條件查詢

user = Users.objects._get(username=username [,**data])
if user:
print user.password
