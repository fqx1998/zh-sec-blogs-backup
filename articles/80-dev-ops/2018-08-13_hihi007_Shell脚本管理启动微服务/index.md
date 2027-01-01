---
title: Shell脚本管理启动微服务
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/468a23e
published_at: '2018-08-13'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Shell
- hihi007
- hihi007's Blog
summary: 我们都知道有些微服务我们得放后台启动，虽然前者介绍了Supervisord，但是我还是要跟大家讲一讲用Shell去管理微服务，我们一起来看看吧 脚本内容 脚本整体比较简单，我这里就不陈述了，然后实际可用根据自身情况来去衡量，对脚本如有什么建议，可以联系到我，共同讨论
license: 版权归原作者所有
content_hash: sha256:5b037688defb4cdffba615d227b75255ef9813a41000f5b6347ba87d489a4f37
---

> **原文标题**：Shell脚本管理启动微服务
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/468a23e>
> **发布日期**：2018-08-13 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2018-08-13Updated2020-04-06Words363Reading3m

> **我们都知道有些微服务我们得放后台启动，虽然前者介绍了Supervisord，但是我还是要跟大家讲一讲用Shell去管理微服务，我们一起来看看吧**

#### 脚本内容

> **脚本整体比较简单，我这里就不陈述了，然后实际可用根据自身情况来去衡量，对脚本如有什么建议，可以联系到我，共同讨论**

```bash
#!/bin/bash
# Descrip : PushClient Service Management Process Script.
# Date    : 2018-08-09 15:29:33
# Author  : beytagh.stark (beytagh.stark@gmail.com)
# Link    : https://www.gov-cn.cn/
# Version : Ver 1.0

PATH=/sbin:/bin:/usr/sbin:/usr/bin

# PushClient launch environment variable
PushHome="/data/servers/PushHome/"
PushClient="/data/servers/PushHome/PushClient.exe"
MonoExec="/usr/bin/mono"
PushName=PushClient.exe
NohupExec="/usr/bin/nohup"

start() {
    echo "Starting PushClient Service."
    $NohupExec $MonoExec $PushClient > /dev/null 2>&1 &
    retval=$?
    if [ $retval -eq 0 ]; then
        echo "Start PushClient Service Success."
    else
        echo "Start PushClient Service Fail."
        pkill -f $PushName
    fi
}

stop() {
    retval=`ps -ef |grep "$PushName" |grep -v "grep" |wc -l`
    if [ $retval -eq 0 ]; then
        echo "PushClient Service Not Running."
    else
        echo "Stopping PushClient Service."
        pkill -f $PushName
        retval=$?
        if [ $retval -eq 0 ]; then
            echo "Stop PushClient Service Success."
        else
            echo "Stop PushClient Service Fail."
        fi
    fi
}

restart() {
    echo "Restarting PushClient Service."
    stop
    start
}

status() {
    retval=`ps -ef |grep "$PushName" |grep -v "grep" |wc -l`
    if [ $retval -eq 0 ]; then
        echo "PushClient Service is Running."
    else
        echo "PushClient Service not Running."
    fi
}

case "$1" in
    start)
        start
        ;;
    stop)
        stop
        ;;
    restart)
        stop
        start
        ;;
    status)
        status
        ;;
    *)
        echo $"Usage: $0 {start|stop|restart|status}"
        ;;
esac
```
