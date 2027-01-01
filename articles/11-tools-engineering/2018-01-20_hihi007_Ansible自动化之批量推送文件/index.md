---
title: Ansible自动化之批量推送文件
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/f144c146
published_at: '2018-01-20'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags:
- Ansible
- hihi007
- hihi007's Blog
summary: '[Ansible自动化]之批量推送文件 Ansible中文权威指南 AnsibleAnsible-Playbooks中文指南 Ansible-Playbooks 剧本正文 请注意：（以下剧本存在一些变量，请根据实际情况使用或修改，请根据YML格式进行修改）剧本目录详情123456789101112131415161'
license: 版权归原作者所有
content_hash: sha256:9ca9401ccd26dbbf7f620f666073a65c83f30432abf54d17f349e72e96030082
---

> **原文标题**：Ansible自动化之批量推送文件
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/f144c146>
> **发布日期**：2018-01-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2018-01-20Updated2020-04-06Words855Reading7m

## [Ansible自动化]之批量推送文件

---

Ansible中文权威指南 [Ansible](http://www.ansible.com.cn/index.html)
Ansible-Playbooks中文指南 [Ansible-Playbooks](http://www.ansible.com.cn/docs/playbooks.html)

---

### 剧本正文

**请注意：（以下剧本存在一些变量，请根据实际情况使用或修改，请根据YML格式进行修改）**

**剧本目录详情**

```dsconfig
/etc/ansible/
├── ansible.cfg
├── hosts   #我这边没有使用这里存放hosts主机
├── inventory  #这里是存放我hosts主机的目录
│   └── aliyun  #例如：阿里云服务器
│       ├── zabbix  #存放zabbix主机清单的目录
│       └── webapps  #存放web的主机清单目录
│           └── hosts  #webapps主机清单
├── keys  #存放秘钥的目录
│   └── ssh  #存放ssh秘钥的目录
│       ├── centos_id_rsa.pub  #远程管理用户公钥
│       └── centos-key.pem  #远程管理用户秘钥
├── roles  #剧本存放的地方
│   ├── sync  #sync剧本
│   │   ├── files  #需要传输的文件存放目录，如果你要传输一些文件可以放到这
│   │   │   └── music.mp3
│   │   ├── tasks  #任务
│   │   │   ├── main.yml  #
│   │   │   └── sync.yml
│   │   └── templates  #这里存放模板的，例如我要批量推送nginx.conf就把配置好的nginx配置文件改成j2后缀的文件放在这
│   │       └── webapps.j2
│       └── vars
└── sync.yml
```

##### /etc/sync.yml

```dsconfig
- hosts: "{{ hosts }}"
  user: "{{ user }}"
  become: yes
  become_user: root
  become_method: sudo
  roles:
    - sync
```

##### /etc/roles/sync/tasks/sync.yml

```dsconfig
- name: Sync webapps config
  template: src=/etc/ansible/roles/sync/templates/webapps.j2 dest=/etc/nginx/conf.d/webapps.conf owner=root group=root mode=0644 follow=yes
- name: Sync webapps music
  copy: src=/etc/ansible/roles/sync/files/music.mp3 dest=/data/servers/webapps/static/music/music.mp3 owner=nginx group=nginx mode=0644 follow=yes
```

##### /etc/ansible/inventory/aliyun/webapps/hosts

```dsconfig
[frontend]
192.168.1.100 ansible_ssh_port=22 ansible_ssh_user=centos ansible_ssh_private_key_file=/etc/ansible/keys/ssh/centos-key.pem
```

##### webapps.j2

```dsconfig
server {
    listen       80;
    server_name  {{ frontendip }};
    index  index.html index.htm;

    location / {
        root /data/servers/webapps/;
        index  index.html index.htm;
        try_files $uri $uri/ @rewrites;
    }

    location @rewrites {
	#rewrite ^/(.+)$ /$1.html last;
        rewrite ^(.+)$ /index.html last;
    }

    location /api/ {
        proxy_pass  http://{{ backendip }}:8080/;
        client_max_body_size 300m;
        client_body_buffer_size 128k;
        proxy_connect_timeout 6000;
        proxy_read_timeout 6000;
        proxy_send_timeout 6000;
        #这三行 start
        proxy_buffer_size 128k;
        proxy_buffers   4 128k;
        proxy_busy_buffers_size 128k;
        #这三行 end
        proxy_set_header Host $host;
        proxy_set_header X-Real-Ip $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        # proxy_set_header Accept-Encoding "gzip";
    }
}
```

##### 剧本详情讲解

```bash
$ ansible -i /etc/ansible/inventory/aliyun/webapps/hosts frontend -a 'uptime'
$ ansible-playbook /etc/ansible/sync.yml -i /etc/ansible/inventory/aliyun/webapps/hosts --extra-vars "hosts=frontend user=centos frontendip=192.168.1.100 backendip=192.168.1.200"

# 首先第一步毋容置疑就是测试服务器可连接性
# 第二步里面首先指定剧本然后指定hosts主机清单
# 然后利用--extra-vars传送变量到剧本进行完整的执行,我们可以看到剧本里面有好几个变量
# hosts=执行任务主机 user=执行任务的用户 在之后还有2个变量是frontendip和backendip就是nginx配置的前端监听ip和后端ip
# 我们通过--extra-vars传送变量到配置文件,这样子我们就不需要去frontend服务器进行配置了
```

##### 执行结果

```dsconfig
music.mp3传输目标主机的/data/servers/webapps/static/music/music.mp3下面
webapps.j2传输目标主机的/etc/nginx/conf.d/下并改名为webapps.conf
然后通过传输的变量使配置文件内容变为：
server {
    listen       80;
    server_name  192.168.1.100;
    index  index.html index.htm;

    location / {
        root /data/servers/webapps/;
        index  index.html index.htm;
        try_files $uri $uri/ @rewrites;
    }

    location @rewrites {
    #rewrite ^/(.+)$ /$1.html last;
        rewrite ^(.+)$ /index.html last;
    }

    location /api/ {
        proxy_pass  http://192.168.1.200:8080/;
        client_max_body_size 300m;
        client_body_buffer_size 128k;
        proxy_connect_timeout 6000;
        proxy_read_timeout 6000;
        proxy_send_timeout 6000;
        #这三行 start
        proxy_buffer_size 128k;
        proxy_buffers   4 128k;
        proxy_busy_buffers_size 128k;
        #这三行 end
        proxy_set_header Host $host;
        proxy_set_header X-Real-Ip $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        # proxy_set_header Accept-Encoding "gzip";
    }
}
```

More Info: [Ansible](https://www.ansible.com)
