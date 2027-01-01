---
title: NGINX配置文件配置信息
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/754220bd
published_at: '2017-10-19'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- Nginx
- hihi007
- hihi007's Blog
summary: NGINX配置文件官方示例 NGINXNGINX官方文档 NGINX NGINX配置文件配置信息 详细内容 请注意：（上面内容为简化版，下面内容是详细配置信息，有些是上面没有的，如果你需要可以手动添加）
license: 版权归原作者所有
content_hash: sha256:695375dc4ffbb34b4e195ba2a1a30460d7f9efa3df6a63326b8e54a81537e0b9
---

> **原文标题**：NGINX配置文件配置信息
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/754220bd>
> **发布日期**：2017-10-19 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2017-10-19Updated2020-04-06Words5.6kReading37m

NGINX配置文件官方示例 [NGINX](https://www.nginx.com/resources/wiki/start/topics/examples/full/)
NGINX官方文档 [NGINX](https://www.nginx.com/en/docs/)

---

## NGINX配置文件配置信息

### 详细内容

**请注意：（上面内容为简化版，下面内容是详细配置信息，有些是上面没有的，如果你需要可以手动添加）**

```
#   * For more information on configuration, see:
#   * Official English Documentation: http://nginx.org/en/docs/
#   * Official Russian Documentation: http://nginx.org/ru/docs/

user nginx;
worker_processes auto;
error_log /var/log/nginx/error.log;
pid /var/run/nginx.pid;

# Load dynamic modules. See /usr/share/nginx/README.dynamic.
include /usr/share/nginx/modules/*.conf;

worker_rlimit_nofile 65535;

events {
    use epoll;
    multi_accept on;
    worker_connections 65480;
}

http {
    log_format  main  '$remote_addr - $remote_user [$time_local] "$request" '
                      '$status $body_bytes_sent "$http_referer" '
                      '"$http_user_agent" "$http_x_forwarded_for"';

    access_log  /var/log/nginx/access.log  main;

    server_tokens	off;
    sendfile            on;
    tcp_nopush          on;
    tcp_nodelay         on;
    keepalive_timeout   65;
    types_hash_max_size 2048;

    limit_req_zone $binary_remote_addr zone=addr:10m rate=50r/s;
    #limit_conn addr 100;
    gzip  on;
    gzip_disable “MSIE [1-6].(?!.*SV1)”;
    gzip_http_version 1.1;
    gzip_vary on;
    gzip_proxied any;
    gzip_min_length 1k;
    gzip_buffers 4 16k;
    gzip_comp_level 6;
    gzip_types text/plain text/css text/xml text/javascript application/json application/x-javascript application/xml application/xml+rss application/javascript;

    include             /etc/nginx/mime.types;
    default_type        application/octet-stream;

    # Load modular configuration files from the /etc/nginx/conf.d directory.
    # See http://nginx.org/en/docs/ngx_core_module.html#include
    # for more information.
    include /etc/nginx/conf.d/*.conf;
}
```

### 主配置配置文件讲解

```
#   * For more information on configuration, see:
#   * Official English Documentation: http://nginx.org/en/docs/
#   * Official Russian Documentation: http://nginx.org/ru/docs/

user nginx;  #定义NGINX运行用户
worker_processes auto;  #启动进程，通常设置为和CPU数量相等或auto为自动
worker_cpu_affinity 0001 0010 0100 1000; #为每个进程分配CPU，例子中将8个进程分配到8个CPU，当然可以写多个，或者将一个进程分配到多个CPU
error_log /var/log/nginx/error.log; #全局错误日志，日志定义等级{debug|info|notice|warn|error|crit}
pid /var/run/nginx.pid;  #PID文件

# Load dynamic modules. See /usr/share/nginx/README.dynamic.
include /usr/share/nginx/modules/*.conf;

worker_rlimit_nofile 65535;  #NGINX进程打开最多文件描述符数目，理论值应该是最多打开文件数(ulimit -n)与NGINX进程数相处，但是NGINX分配请求不是那么均匀，所以最好与(ulimit -n)的值保持一致

#工作模式及连接上限
events {
    use epoll; #异步读写模型，是多路复用I/O中的一种方式，仅用于Linux2.6以上内核，可以大大提高NGINX的性能
    multi_accept on; #告诉NGINX尽可能的接受更多请求
    worker_connections 65480;  #单个后台Worker process进程的最大并发连接数（最大连接数=连接数*进程数）
}

#设定HTTP服务器，利用它的反向代理功能提供负载均衡支持
http {
    log_format  main  '$remote_addr - $remote_user [$time_local] "$request" '
                      '$status $body_bytes_sent "$http_referer" '
                      '"$http_user_agent" "$http_x_forwarded_for"';

    access_log  /var/log/nginx/access.log  main;  #设定日志格式

    server_tokens	off;  #隐藏返回NGINX版本信息
	autoindex          off;  #开启目录列表访问，适合下载服务器，默认关闭
    sendfile            on;  #sendfile指令指定Nginx是否调用sendfile函数（zero copy方式）来输出文件，对于普通应用必须设定为on，如果用来进行下载等应用磁盘I/O重负载应用，可设置为off，以平衡磁盘与网络I/O处理速度，降低系统的uptime

    tcp_nopush          on;  #防止网络阻塞
    tcp_nodelay         on;  #提高数据的实时响应性
    keepalive_timeout   65;  #keepalive超时时间，客户端到服务器端的连接持续有效时间，当出现对服务器的后继请求时，keepalive-timeout功能可以避免建立或重新建立连接
    types_hash_max_size 2048;

    #以"$binary_remote_addr"为辨识获取钥匙，定义addr为限值域，10m为钥匙桶大小（10兆），50r/s为1次每秒
    limit_req_zone $binary_remote_addr zone=addr:10m rate=50r/s;
    #limit_conn addr 100;
    gzip  on;  #开启gzip压缩
    gzip_disable “MSIE [1-6].(?!.*SV1)”;  #关闭微软IE浏览器GZIP压缩，因为IE6对GZIP不友好
    gzip_http_version 1.1;  #压缩版本
    gzip_vary on;  #启用答应头"Vary: Accept-Encoding"
    gzip_proxied any;  #NGINX作为反向代理时启用，off(关闭所有代理结果的数据的压缩),expired(启用压缩,如果header头中包括"Expires"头信息),no-cache(启用压缩,header头中包含"Cache-Control:no-cache"),no-store(启用压缩,header头中包含"Cache-Control:no-store"),private(启用压缩,header头中包含"Cache-Control:private"),no_last_modefied(启用压缩,header头中不包含"Last-Modified"),no_etag(启用压缩,如果header头中不包含"Etag"头信息),auth(启用压缩,如果header头中包含"Authorization"头信息)
    gzip_min_length 1k;  #最小压缩
    gzip_buffers 4 16k;  #以16k为单位，按照原始数据大小以16k为单位的4倍申请内存
    gzip_comp_level 6;  #压缩级别大小，最大为9，值越小，压缩比例越小，CPU处理更快，值越大，消耗CPU越高
    gzip_types text/plain text/css text/xml text/javascript application/json application/x-javascript application/xml application/xml+rss application/javascript;  #匹配压缩类型

    client_max_body_size 10MB;  #允许客户请求的最大单文件字节数
    client_body_buffer_size 128KB;  #缓冲区代理缓存用户端请求的最大字节数
    proxy_connect_timeout 90;  #NGINX跟后端服务器连接超时时间（代理连接超时）
    proxy_send_timeout 90;  #后端服务器数据回传时间（代理发送超时）
    proxy_read_timeout 90;  #连接成功后，后端服务器响应时间（代理接收超时）
    proxy_buffer_size 4KB;  #设置代理服务器（NGINX）保存用户头信息的缓冲区大小
    proxy_buffers 4 32KB;  #proxy_buffers缓冲区，页面平均在32KB以下的话，这样设置
    proxy_busy_buffers_size 64KB;  #高负荷下缓存大小（proxy_buffers*2）
    large_client_header_buffers 4 4KB;  #设定请求缓存
    client_header_buffer_size 4KB;  #客户端请求头部的缓冲区大小，这个可以根据系统分页大小来设置，一般一个请求的头部大小不会超过1KB，不过由于一般系统分页都要大于1KB，所以这里设置为分页大小，分页大小可以用命令getconf PAGESIZE取得
    open_file_cach_max =1024 inactive=20s;  #这个将为打开文件指定缓存，默认是没有启用的，max指定缓存数量，建议和打开文件数一致，inactive是指经过多长时间文件没被请求后删除缓存
    open_file_cache_valid 30s;  #这个是指多长时间检查一次缓存的有效信息
    open_file_cache_min_user 1;  #open_file_cache指令中的inactive参数时间的最少使用次数，如果超过这个次数，文件描述符一直是在缓存中打开的， 如下例，如果有一个文件在inactive
    types_hash_max_size 2048;  #types_hash_max_size 影响散列表的冲突率。types_hash_max_size越大，就会消耗更多的内存，但散列key的冲突率会降低，检索速度就更快。types_hash_max_size越小，消耗的内存就越小，但散列key的冲突率可能上升

    include             /etc/nginx/mime.types;  #设置MIME类型，类型由mime.type文件定义
    default_type        application/octet-stream;  #避免浏览器自动播放文件，这个类型会让浏览器认为响应是普通的文件流，并提示用户下载文件

    # Load modular configuration files from the /etc/nginx/conf.d directory.
    # See http://nginx.org/en/docs/ngx_core_module.html#include
    # for more information.
    include /etc/nginx/conf.d/*.conf;  #包含其他配置文件，如自定义的虚拟主机
}
```

### NGINX均衡负载及虚拟主机配置文件讲解

```
#以下为NGINX应用分布式负载均衡群及配置，NGINX实现负载均衡需要基于ypstream模块，同时需要设置location proxy_pass转发指令实现，根据后端实际情况修改即可，beytagh_www为负载均衡模块的名称，可以任意指定，但是必须跟vhost.conf、nginx.conf虚拟主机的proxy_pass段保持一致，否则不能将请求转发至后端的服务器，weight表示配置权重，在fail_timeout内检查max_fails次数，失败则剔除均衡，配置如下：
upstream beytagh_www {
    server 127.0.0.1:8080 weight=1 max_fails=2 fail_timeout=30s;
    server 127.0.0.1:8081 weight=1 max_fails=2 fail_timeout=30s;
}
#虚拟主机配置
server {
  listen       80;  #侦听端口
  server_name  www.gov-cn.cn;  #定义使用www.gov-cn.cn访问
  access_log logs/access.log main;  #设定本虚拟主机的访问日志
  root /data/webapps/www;  #定义服务器的默认网站根目录位置
  index index.php index.html index.htm;  #定义首页索引文件的名称

location ~/ {
    root /data/webapps/www;  #定义服务器的默认网站根目录位置
    index index.php index.html index.htm;  #定义首页索引文件的名称
    #以下是一些反向代理的配置
    proxy_next_upstream http_502 http_504 error timeout invalid_header;  #如果后端服务器返回502、504、执行超市等错误，自动将请求转发到upstream负载均衡池中的另一台服务器，实现故障转移
    proxy_redirect off;  #后端的web服务器可以通过X-Forwarded-For获取用户的真实IP
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_pass http:/beytagh_www;
}
#定义错误提示页面
error_page 500 502 503 504 /50x.html；
location = /50x.html {
    root html;
}
#配置NGINX动静分离，定义的静态页面直接从NGINX发布目录读取
location ~.*\.(html|htm|gif|jpg|jpeg|bmp|png|ico|txt|js|css)$ {
    root /data/webapps/www;
    expires 3d;  #expires定义用户浏览器缓存的时间为3天，如果静态页面不常更新，可以设置更长，这样可以节省带宽和缓解服务器的压力，在浏览器保存该类型文件的天数
}
#PHP脚本请求全部转发到FastCGI处理，使用FastCGI默认配置
location ~\.php$ {
    root /data/webapps/www;
    FastCGI_pass 127.0.0.1:9000;
    FastCGI_index index.php;
    FastCGI_param SCRIPT_FILENAME /data/webapps/www$FastCGI_script_name;  #如果server段没有配置主目录则使用这行代码
    fastcgi_param  SCRIPT_FILENAME  $document_root$fastcgi_script_name;  #如果server段设置了主目录则可以使用代码
    include        fastcgi_params;
}
#定义查看NGINX状态的地址
location /NginxStatus {
    stub_status on;
}
}
#注：通过expires参数设置，可以在浏览器缓存静态文件，从而减少用户与服务器之间的请求和流量，具体expires定义是给一个资源设定一个过期时间，浏览器无需去服务端下载资源，直接通过浏览器自身确认是否过期即可，所以不会产生额外的流量。
#如果静态文件不常更新，expires可以设定为30d，表示在这30天内再次访问该静态文件，浏览器会发送一个http请求，会对比服务器该文件最后更新时间是否有变化，如果没有变化，则不会从服务器抓取，返回HTTP状态码304，如果有修改，则直接从服务器重新下载，返回状态码200
```

### NGINX实用规则

```
1.概述
大家都知道NGINX有很多功能模块，比如反向代理、缓存等，这篇总结了下我们这些年实际环境中那些有用的NGINX规则和模块，大部分适用法的概括和介绍，具体细节在实际配置时再自行Goole吧。

2.内置语法
先介绍NGINX默认已支持的内置功能，靠这些基本就能满足大部分的web服务需求。

2.1 proxy代理
proxy常用于两类应用场景，一类是中转，如异地科学的上网方式，另外一类是到后端服务的负载均衡方案。
用反向代理时候，需要特别注意里面的域名默认是在NGINX启动时候就解析了，除非reload否则一直用的是当初解析的域名，也就是说不能动态解析，但这个问题是可以通过别的模块或者用内置字典变量方式来解决。
resolver 114.114.114.114;
server {
    location / {
        set $servers github.com;
        proxy_pass http://$servers;
    }
}

2.1.1 中转
针对某个域名进行中转：
server {
listen 172.16.10.1:80;
    server_name pypi.python.org;
    location ~ /simple {
        proxy_set_header Host $http_host;
        proxy_redirect off;
        proxy_pass http://pypi.python.org;
    }
}
注意如果是前后端域名不一样的话需要处理proxy_redirect的301跳转之类的显示，否则在跳转时候会跳转到proxy_pass的域名。
另外可以直接代理所有80端口的http流量：
server {
    listen 80;
    server_name _;
    resolver 114.114.114.114;
    set $URL $host;
    location / {
        proxy_pass http://$URL;
    }
}
如果是想代理https的站点也不是不可能，只是需要自行处理CA证书导入即可，而且经过https中转的流量对nginx是透明的，也就是有证书的时候做窃听和劫持的情况。

2.1.2 负载均衡
这是代理的另外一个常见用法，通过upstream到多个后端，可以通过weight来调节权重或者backup关键词来指定备份用的后端，通常默认就可以 了，或者可以指定类似ip_hash这样的方式来均衡，配置很简单，先在http区域添加upstream定义：
upstream backend {
    ip_hash;
    server backend1.example.com weight=5;
    server backend2.example.com weight=5;;
}
然后在server里面添加proxy_pass：
location / {
    proxy_pass http://backend;
    proxy_http_version 1.1;
    proxy_set_header Connection "";
}
做负载均衡的时候可以智能识别后端服务器状态，虽然可以智能地proxy_next_upstream到另外的后端，但还是会定期损失一些正常的“尝试性”的连接，比如过了max_fails 次尝试之后，休息fail_timeout时间，过了这个时间之后又会去尝试，这个时候可以使用第三方的upstream_check模块来在后台定期地自动探索，类似这样：
check interval=3000 rise=2 fall=5 timeout=2000 type=http;
这样替代用户正常的连接来进行尝试的方式进一步保障了高可用的特性。
还有就是在做前端代理的时候也是这样的方式，直接proxy_pass到后端即可，比如CDN的场景。

2.2 防盗链
普通的防盗链是通过referer来做，比如：
location ~* \.(gif|jpg|png|bmp)$ {
    valid_referers none blocked *.example.com server_names ~\.google\. ~\.baidu\.;
    if ($invalid_referer) {
        return 403;
    }
}
再精细一点的就是URL加密，针对一些用户IP之类的变量生成一个加密URL通常是针对文件下载时候用到，可以通过openresty来写lua脚本或者是accesskey之类的模块来实现。

2.3 变量
NGINX里面支持正则匹配和变量配置，默认的变量比如remote_addr、request_filename、query_string、server_name之类的，这些组合在一起可以做很多规则，或者还有日志里面status、http_cookie等。
还有在进行多域名配置时候可以用通配符，比如：
server_name ~^(www\.)?(.+)$;
root /data/web/$2;
这样就实现了自动进行域名的目录指派。
变量方面，比如配置变量a=1：
set $a 1;
下面这个案例配合if判断来做有更大的用处。

2.4 if判断
nginx里面支持一些简单的if判断，但是没有多重逻辑的语法，多个判断条件用起来需要结合变量的方式来实现，比如允许ip地址为10.10.61段和和192.168.100段的用户访问，其余的拒绝，返回405状态码：
set $err 0;
    if ( $remote_addr ~ 10.10.61.){
        set $err 0;
    }
    if ( $remote_addr ~ 192.168.100.){
        set $err 0;
    }
    if ( $err = 1){
        return 405;
    }
这样通过一个err变量比较巧妙实现了需求。

2.5 error_page
有用到后端proxy的地方需要加上这句话才可以传到状态码到NGINX：
fastcgi_intercept_errors on;
具体配置一般是配置到具体的错误URL页面，比如：
#返回具体状态码
error_page 404 403 /4xx.html
#返回200状态码
error_page 404 403 =200  /error.html
或者采用callback的方式统一做处理：
error_page 404 403 = @fallback;
location @fallback {
    proxy_pass http://backend;
    access_log /data/logs/404_error.log access;
}
这样在重定向时不会改变URL，然后把404页面直接返回。

2.6 rewrite
rewrite做一些301、302之类的跳转，同时也可以在CDN前端做“去问号”缓存的效果。
location /db.txt {
    rewrite (.*) $1? break;
    include proxy.conf;
}
另外最常见的跳转写法：
rewrite ^/game/(.*) /$1;
把/game/test跳转为/test的效果，注意这样是没有状态码的，如果访问正常就直接返回200状态码。
可以在后面加个permanent参数，就变为了301 Moved Permanently，或者添加redirect改为302跳转。
同理，还可以进行多个正则匹配进行URL重组，比如：
rewrite ^/download/(.*)/lastest/(.*)$ /file/$1?ver=$2 break;

2.7 日志字段
想针对每个连接进行日志留档，可以在NGINX日志那里配置好字段，比如记录cookie之类的数据。
在log_format字段里面加入$http_cookie变量即可。
另外post的数据可以永久保留在文件里面，比如用来做http的日志备份，包括get和post的原始数据，把这个值开启即可：
client_body_in_file_only  on;
然后post的数据就会保存在nginx/client_body_temp文件夹里面。

2.8 internal 关键字
这个关键词很少见，但有时候是很有用的，比如在有很多规则时候，突然需要针对某个目录转为NGINX内部处理。
location ^~ /upload/down/ {
alias /data/web/dts/dtsfile/down/;
internal;

2.9 try_files
字面意思是尝试，后面可以接多个目录或者文件，比如kohana框架：
try_files $uri /index.php?$query_string;
先看是否有URL这个文件，没有的话再调用index.php来处理，或者支持状态码处理：
try_files /foo /bar/ =404;
没有这两个文件的话返回404状态。

2.10 auth 认证
可以做简单的用户登录认证方式，其中的passwd_file得通过apache的htpasswd命令来生成。
auth_basic "Restricted";
auth_basic_user_file passwd_file;
认证通过之后每次访问会在头部添加Authorization字段包含用户名密码的base64加密密文给服务端。

2.11 Gzip
普通的线上web站点gzip压缩是必须要开的，压缩一些文本类型的文件再返回给用户。
注意必须手动指定全需要压缩的类型，比如css、js之类的，线上配置如下：
gzip on;
gzip_min_length  2048;
gzip_buffers     4 16k;
gzip_vary   on;
gzip_http_version 1.1;
gzip_types  text/plain  text/css text/xml application/xml application/javascript application/x-javascript ;

2.12 mime 配置
很久以前基本是忽略这个配置，但手游流行之后就发现异常了，需要让手机浏览器知道返回的apk后缀是什么类型，否则类似IE浏览器会以zip后缀返回，需要加上：
application/vnd.android.package-archive apk;
application/iphone pxl ipa;

2.13 限速
限速包括限制请求的并发数和请求的下载速度。
简单的限制某个线程的下载速度就直接加上一句话就可以了：
limit_rate 1024k;
要限制某个IP的并发数之类的就需要用ngx_http_limit_req_module和ngx_http_limit_conn_module模块了，不过是默认就编译好的。
比如使用一个 10M 大小的状态缓存区，针对每个IP每秒只接受20次的请求：
limit_req_zone $binary_remote_addr zone=NAME:10m rate=20r/s;

2.14 location 匹配
location匹配有多种方式，常见的比如
location  = /
location  /
location ^~ /test{
是有优先级的，直接 ”=” 的优先级是最高的，一般就用”~”这个符号来匹配php就好了，不过是区分了大小写的：
location ~ .*\.php$

2.15 文件缓存
返回给用户的文件一般都配置了过期时间，让浏览器缓存起来。
比如缓存14天：
expires 14d;
针对某些特殊的文件就需要location匹配之后进行禁止缓存配置：
add_header Cache-Control no-cache;
add_header Cache-Control no-store;
expires off;

2.16 缓存文件
NGINX可以作为ATS这样的缓存服务器来缓存文件，配置也比较简单，不过我们很少用，除非一些特殊的场合，参考配置：
#先在全局下面定义好缓存存放的目录
proxy_cache_path  /data/cache/ levels=1:2 keys_zone=cache_one:10m inactive=7d max_size=10g;
proxy_temp_path   /data/cache/proxy_temp_path;
proxy_cache_key   $host$uri$is_args$args;
#然后在server里面的location匹配好目的文件，加入下一段即可
proxy_cache cache_one;
proxy_cache_valid 200 304 24h;
proxy_cache_valid any 10m;
proxy_pass https://$host;
proxy_cache_key $host$uri$is_args$args;
add_header  Nginx-Cache "$upstream_cache_status"; 3. 内置模块

3.内置模块
NGINX含有大量的模块可以支持多种复杂的需求，比如源码目录src/http/modules里面就有很多c模块的代码，或者直接通过./configure –help|grep module来查看有哪些内置模块，编译时候直接加上就可以了。
除了NGINX内置的模块，网络上还有很多第三方的模块，可以通过编译时候加参数–add-module=PATH指定模块源码来编译。
下面介绍一些我们线上用过而且比较赞的内置模块。

3.1 stream
端口转发的模块，从NGINX 1.9版本才开始支持，包含tcp和udp的支持，和IPTABLES相比这个虽然是应用层，会监听端口，但是配置起来很方便，比IPTABLES灵活，在tcp模块下面添加类似vhost的server就可以了，方便自动化管理，参考配置：
server {
    listen PORT;
    proxy_pass IP:PORT;
    access_log /data/logs/tcp/PORT.log;
}

3.2 http_realip_module
NGINX反向代理之后，如何让后端web直接获取到的IP不是反向代理的iP，而是直接获取到用户的真实IP呢，就需要这个模块了，不需要代码那里再做类似X-Real-IP的变量特殊判断。

3.3 http_slice_module
在做CDN时候可以用到，让一个大文件分片，分成多个小文件通过206断点续传到后端，然后再组合起来，避免大文件直接回源导致多副本和多次回源的问题。

3.4 http_secure_link_module
前面说到的防盗链可以用这个来做，但是这个一般是针对那种文件下载时候用到的，比如从网页下载时候，服务端生成一个加密URL给用户，然后这个URL有过期时间之类的，避免此URL被多次分享出去，不过普通的素材加载还是用普通的防盗链即可。

3.5 http_sub_module
替换响应给用户的内容，相对于sed之后再返回，比如可以在需要临时全局修改网站背景或者title时候可以一次性处理好。

4.扩展项目
简单介绍下大名鼎鼎的两个基于NGINX的扩展项目，也是我们线上有很多地方用到的。

4.1 openresty
集成lua脚本，几乎可以完成任何普通web相关的需求。
比如URL加密进行防劫持和防盗链，服务端动态生成一串aes加密的URL给CDN，CDN的openresty解密之后用普通的URL转发到后端，然后再返回给用户正确的内容。

4.2 tengine
淘宝的NGINX修改版，实现了很多nginx的收费功能或者是特殊功能，比如动态加载、concat合并请求，动态解析等。
我们python开发的后台基本都是用的这个版本，主要是利用了concat的合并素材的功能。
```

More Info: [NGINX](https://nginx.org/)
