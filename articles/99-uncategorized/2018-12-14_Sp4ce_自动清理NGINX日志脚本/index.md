---
title: 自动清理NGINX日志脚本
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/a0c3.html
published_at: '2018-12-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
summary: 再次印证了免费的就是最贵的这句话网上脚本或多或少都有错 改完后能运行了
license: 版权归原作者所有
content_hash: sha256:7fda939022c540f5166c63fd3773236e8e08e28c02ee13182939aef212ff1fdb
---

> **原文标题**：自动清理NGINX日志脚本
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/a0c3.html>
> **发布日期**：2018-12-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

再次印证了免费的就是最贵的这句话
网上脚本或多或少都有错 改完后能运行了

直接上脚本

```shell
#!/bin/bash
#nginx access log segmentation shell script

#日志目录
log_dir="/home/wwwlogs/"
cd $log_dir
time=`date +%Y%m%d --date="-1 day"`
nginxDir="/usr/bin/nginx"

#日志保存天数
save_days=5

#日志文件名所处'/'分割的位置
#可执行
#ls 日志目录/*.log | xargs -n 1 | cut -f 1 -d "." | cut -f 数字 -d "/"
#进行查看 直到能正确显示日志文件名为止
num=4;

#此处待优化（取得文件不带后缀的文件名）
website=`ls $log_dir*.log | xargs -n 1 | cut -f 1 -d "." | cut -f $num -d "/"`

#日志目录下所有的日志文件为文件夹，循环新建对应的时间文件
for i in $website
do

#判断目录是否存在
if [ ! -d $log_dir$i ];
then
	mkdir "$i"
fi

#移动原日志到新文件夹
mv $log_dir$i.log $log_dir$i/$i-$time.log
true>$log_dir$i.log
done

#删除设置天数前的数据
find $log_dir -mtime +$save_days -exec rm -rf {} \;

#平滑启动nginx
nginxDir -s reload
```

赋予执行权限`chmod +x cut_nginx_log.sh`

然后在`crontab`里面加个任务
`0 0 * * * /bin/bash /path/to/your/cut_nginx_log.sh`

每天0点0分执行切割日志
