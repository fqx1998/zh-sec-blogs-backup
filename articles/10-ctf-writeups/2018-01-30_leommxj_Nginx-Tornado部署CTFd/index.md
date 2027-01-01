---
title: Nginx+Tornado部署CTFd
author: leommxj
blog_name: Stop Here
blog_url: https://www.leommxj.com/
source_url: http://www.leommxj.com/2018/01/30/CTFd-deployment-using-Nginx-Tornado
published_at: '2018-01-30'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- 运维
- CTFd
summary: 假期要做点简单的培训需要一个平台放题,在考虑再三后还是选择了CTFd .部署没有采用官方推荐的gunicorn而用了tornado,为了利用多核性能前面加了Nginx做反向代理,其后运行四个Tornado实例。
license: 版权归原作者所有
content_hash: sha256:29c44fd988013a0f06ad99f3aaebf52cedb60a87eead198f91cffa11080c72c4
---

> **原文标题**：Nginx+Tornado部署CTFd
> **作者 / 博客**：leommxj（[Stop Here](https://www.leommxj.com/)）
> **原文链接**：<http://www.leommxj.com/2018/01/30/CTFd-deployment-using-Nginx-Tornado>
> **发布日期**：2018-01-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

假期要做点简单的培训需要一个平台放题,在考虑再三后还是选择了[CTFd](https://github.com/CTFd/CTFd) .部署没有采用官方推荐的[gunicorn](http://gunicorn.org/)而用了[tornado](http://www.tornadoweb.org/),为了利用多核性能前面加了Nginx做反向代理,其后运行四个Tornado实例。

系统: Centos7.3

# 安装前准备工作

- 因为要用到非正常端口还懒所以先关闭SELinux
   `setenforce 0`
  编辑`/etc/sysconfig/selinux`修改`SELINUX=disabled`
- 安装必要软件
  `sudo yum install epel-release`
   `sudo yum install python python-pip`

# 安装CTFd及所需组件

- 首先clone CTFd到本地
   `git clone https://github.com/CTFd/CTFd.git`
- 安装所需python库
  切换到CTFd目录下 `sudo pip install -r requirements.txt`

# 安装并配置Tornado

- 安装 `sudo pip install tornado`

## 修改CTFd启动脚本

修改`serve.py`内容为:

```python
from CTFd import create_app
from tornado.wsgi import WSGIContainer
import tornado.httpserver
import tornado.ioloop
import tornado.web
import tornado.wsgi

from tornado.options import options, define, parse_command_line
define("port", default=8000, help="run on the given port", type=int) #传入端口参数,方便后续supervisor管理

app = create_app()
server = tornado.httpserver.HTTPServer(WSGIContainer(app))
tornado.options.parse_command_line()
server.listen(options.port)
tornado.ioloop.IOLoop.instance().start()
```

`python serve.py`启动,可以本机wget一下8000端口看是否成功访问,这里由于还没添加防火墙规则外界无法访问.

## 利用supervisor控制Tornado进程

- 安装supervisor `sudo pip install supervisor`
- 用 `echo_supervisord_conf`创建默认配置文件
  `sudo sh -c "echo_supervisor_conf > /etc/supervisord.conf"`
  由于有重定向这里不能直接使用`sudo echo_supervisor_conf > /etc/supervisord.conf`,因为sudo会只执行了重定向前面的命令，而需要利用`sh -c "command"`来执行。每次都要打错一边T。T
- 向配置文件中添加进程组

  ```
  [program:ctfd]
  command=python /home/leommxj/CTFd/serve.py --port=80%(process_num)02d
  directory=/home/leommxj/CTFd
  process_name = %(program_name)s%(process_num)d
  autorestart=true
  redirect_stderr=true
  stdout_logfile=/home/leommxj/CTFd/log/tornado.log
  stdout_logfile_maxbytes=500MB
  stdout_logfile_backups=50
  stderr_logfile=/home/leommxj/CTFd/log/tornado.log
  loglevel=info
  numprocs = 4
  numprocs_start = 1
  ```

  通过传入port参数控制端口号，这里生成四个进程分别用 8001-8004四个端口
- 启动supervisord `supervisord`
  查看进程状况 `supervisorctl status`
  运行正常如下

  ```
  ctfd:ctfd1                       RUNNING   pid 12451, uptime 1:27:34
  ctfd:ctfd2                       RUNNING   pid 12452, uptime 1:27:34
  ctfd:ctfd3                       RUNNING   pid 12453, uptime 1:27:34
  ctfd:ctfd4                       RUNNING   pid 12454, uptime 1:27:34
  ```

# 安装并配置Nginx反向代理

- 安装 `sudo yum install nginx`
- 编辑`\etc\nginx\nginx.conf`删除其中原有的80端口服务
- 新建`\etc\nginx\conf.d\ctfd.conf`配置反向代理

  ```
  upstream tornado{
  	server 127.0.0.1:8001;
  	server 127.0.0.1:8002;
  	server 127.0.0.1:8003;
  	server 127.0.0.1:8004;
  }

  server{
  	listen 666;
  	location /{
  		proxy_pass_header Server;
  		proxy_set_header Host $http_host;
  		proxy_redirect off;
  		proxy_set_header X-Real_IP $remote_addr;
  		proxy_pass http://tornado;
  	}
  }
  ```
- 防火墙添加规则开放端口,centos7默认使用firewall-cmd而不是iptables了,尝试一下新东西.
   `firewall-cmd --permanent --add-port=666/tcp`

配置完毕,不太懂ctfd静态文件位置没有配置nginx直接处理静态文件,有时间加上.
