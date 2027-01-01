---
title: Ansible自动化之批量创建用户
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/b079133c
published_at: '2017-10-29'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags:
- Ansible
- hihi007
- hihi007's Blog
summary: '[Ansible自动化]之批量创建用户 Ansible中文权威指南 AnsibleAnsible-Playbooks中文指南 Ansible-Playbooks 剧本正文 请注意：（以下剧本存在一些变量，请根据实际情况使用或修改，请根据YML格式进行修改）'
license: 版权归原作者所有
content_hash: sha256:26df75f6ecb8c42bcbc7925a065d90c739b3f81a2832d0138d75cffb4685c4c9
---

> **原文标题**：Ansible自动化之批量创建用户
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/b079133c>
> **发布日期**：2017-10-29 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2017-10-29Updated2020-04-06Words490Reading4m

## [Ansible自动化]之批量创建用户

---

Ansible中文权威指南 [Ansible](http://www.ansible.com.cn/index.html)
Ansible-Playbooks中文指南 [Ansible-Playbooks](http://www.ansible.com.cn/docs/playbooks.html)

---

### 剧本正文

**请注意：（以下剧本存在一些变量，请根据实际情况使用或修改，请根据YML格式进行修改）**

```
---
- name: Initialize the security of Changan Linux system
  hosts: "{{ hosts }}"
  remote_user: "{{ user }}"
  sudo: yes
  vars:
      user1: user1
      user2: user2
  tasks:

    - name: Create user {{ user1 }}
      user:
        name: "{{ user1 }}"
        shell: /bin/bash
        createhome: yes
        home: /home/{{ user1 }}
        state: present

    - name: Create user {{ user2 }}
      user:
        name: "{{ user2 }}"
        shell: /bin/bash
        createhome: yes
        home: /home/{{  }}
        state: present

    - name: Set authorized key taken {{ user1 }}
      authorized_key:
        user: "{{ user1 }}"
        state: present
        key: "{{ lookup('file', '/etc/ansible/keys/ssh/user1_id_rsa.pub') }}"

    - name: Set authorized key taken {{ user2 }}
      authorized_key:
        user: "{{ user2 }}"
        state: present
        key: "{{ lookup('file', '/etc/ansible/keys/ssh/user2_id_rsa.pub') }}"

    - name: Allow {{ user1 }} to have passwordless sudo
      lineinfile:
        dest: /etc/sudoers
        state: present
        line: "{{ user1 }}  ALL=(ALL)  NOPASSWD: ALL"

    - name: Allow {{ user2 }} to have passwordless sudo
      lineinfile:
        dest: /etc/sudoers
        state: present
        line: "{{ user2 }}  ALL=(ALL)  NOPASSWD: ALL"
```

### 剧本详情讲解

```
---
- name: Initialize the security of Changan Linux system
  hosts: "{{ hosts }}"  #执行任务的目标主机
  remote_user: "{{ user }}"  #在目标主机上执行任务的用户
  sudo: yes  #使用sudo执行命令
  vars:  #剧本定义变量
      user1: user1
      user2: user2
  tasks:  #任务列表

    - name: Create user {{ user1 }}  #创建用户
      user:
        name: "{{ user1 }}"  #用户名
        shell: /bin/bash  #系统环境
        createhome: yes  #是否创建home下目录
        home: /home/{{ user1 }}  #宿主目录
        state: present

    - name: Create user {{ user2 }}
      user:
        name: "{{ user2 }}"
        shell: /bin/bash
        createhome: yes
        home: /home/{{  }}
        state: present

    - name: Set authorized key taken {{ user1 }}  #传输SSH公钥（用于SSH秘钥连接）
      authorized_key:
        user: "{{ user1 }}"  #用户名
        state: present
        key: "{{ lookup('file', '/etc/ansible/keys/ssh/user1_id_rsa.pub') }}"  #公钥地址

    - name: Set authorized key taken {{ user2 }}
      authorized_key:
        user: "{{ user2 }}"
        state: present
        key: "{{ lookup('file', '/etc/ansible/keys/ssh/user2_id_rsa.pub') }}"

    - name: Allow {{ user1 }} to have passwordless sudo  #赋予sudo权限
      lineinfile:
        dest: /etc/sudoers
        state: present
        line: "{{ user1 }}  ALL=(ALL)  NOPASSWD: ALL"  #赋予所以权限，使用sudo不需要密码

    - name: Allow {{ user2 }} to have passwordless sudo
      lineinfile:
        dest: /etc/sudoers
        state: present
        line: "{{ user2 }}  ALL=(ALL)  NOPASSWD: ALL"
```

More Info: [Ansible](https://www.ansible.com)
