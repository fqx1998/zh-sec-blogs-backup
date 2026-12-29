---
title: Nginx 部署 Web.py
author: Chu
blog_name: Chu's BLoG
blog_url: https://sh3ll.me/
source_url: https://sh3ll.me/posts/web-py-on-nginx
published_at: '2014-07-20'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Chu
- 网络安全
- 编程开发
summary: Chu 的博客
license: 版权归原作者所有
content_hash: sha256:04600c08c474f6c772b519311e6709e7ba948032091ff8e509eaec284390a3d0
---

> **原文标题**：Nginx 部署 Web.py
> **作者 / 博客**：Chu（[Chu's BLoG](https://sh3ll.me/)）
> **原文链接**：<https://sh3ll.me/posts/web-py-on-nginx>
> **发布日期**：2014-07-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布时间: 2014-07-20 21:09
更新时间: 2014-07-20 21:09

## 需要的包

- spawn-fcgi
- flup

## Nginx 配置文件

```
server
    {
        listen 80;
        server_name t.sh3ll.me;
        root /home/wwwroot/web.py;

        location /
        {
                include fastcgi_params;
                fastcgi_param SCRIPT_FILENAME $fastcgi_script_name;
                fastcgi_param PATH_INFO $fastcgi_script_name;
                    fastcgi_pass unix:/tmp/pyweb.sock;
                    fastcgi_param SERVER_ADDR $server_addr;
                    fastcgi_param SERVER_PORT $server_port;
                    fastcgi_param SERVER_NAME $server_name;
        }

        location /static/
        {
                if (-f $request_filename)
            {
                    rewrite ^/static/(.*)$  /static/$1 break;
                expires 10d;
            }
        }

        access_log  /home/wwwlogs/web.py.log  access;
    }
```

## Spawn-fcgi

```shell
root@localhost:~# cat startSpawn
#!/bin/bash
spawn-fcgi -d /home/wwwroot/web.py/ -f /home/wwwroot/web.py/main.py  -s /tmp/pyweb.sock -u www -g www

root@localhost:~# cat stopSpawn
#!/bin/bash
kill `pgrep -f "python /home/wwwroot/web.py/main.py"`
```

## Hello, world!

```python
#!/usr/bin/env python
# -*- coding: utf-8 -*-
import web

urls = ("/.*", "hello")
app = web.application(urls, globals())

class hello:
    def GET(self):
        return 'Hello, world!'

if __name__ == "__main__":
    web.wsgi.runwsgi = lambda func, addr=None: web.wsgi.runfcgi(func, addr) #此行必须有
    app.run()
```

```shell
root@localhost:~# ./lnmp start
=========================================================================
Manager for LNMP V1.1  ,  Written by Licess
=========================================================================
LNMP is a tool to auto-compile & install Nginx+MySQL+PHP on Linux
This script is a tool to Manage status of lnmp
For more information please visit http://www.lnmp.org

Usage: /root/lnmp {start|stop|reload|restart|kill|status}
=========================================================================
Starting LNMP...
Starting nginx...  done
Starting php-fpm  done
Starting MySQL
.. *
root@localhost:~# ./startSpawn
spawn-fcgi: child spawned successfully: PID: 3370
```
