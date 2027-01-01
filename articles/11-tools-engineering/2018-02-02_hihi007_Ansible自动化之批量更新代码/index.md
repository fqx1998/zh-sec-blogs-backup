---
title: Ansible自动化之批量更新代码
author: hihi007
blog_name: hihi007's Blog
blog_url: https://www.gov-cn.cn/
source_url: https://www.gov-cn.cn/posts/300a3329
published_at: '2018-02-02'
archived_at: '2027-01-02'
category: 11-tools-engineering
tags:
- Ansible
- hihi007
- hihi007's Blog
summary: '剧本详情 请根据实际情况进行修改剧本12345678910111213141516--- - hosts: "{{ hosts }}" remote_user: "{{ user }}" gather_facts: true
  become: yes become_user: root become_metho'
license: 版权归原作者所有
content_hash: sha256:880c6efa9dd0f2a2a2523bbf91f9099482371e6325874e67fa5118201c023a2e
---

> **原文标题**：Ansible自动化之批量更新代码
> **作者 / 博客**：hihi007（[hihi007's Blog](https://www.gov-cn.cn/)）
> **原文链接**：<https://www.gov-cn.cn/posts/300a3329>
> **发布日期**：2018-02-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Created2018-02-02Updated2020-04-06Words106Reading1m

#### 剧本详情

> **请根据实际情况进行修改剧本**

```yaml
---
    - hosts: "{{ hosts }}"
      remote_user: "{{ user }}"
      gather_facts: true
      become: yes
      become_user: root
      become_method: sudo

      tasks:
          - name: git pull
            git:
		      repo: 'https://gituser:gitpasswd@github.com/git/git.git'
			  dest: /data/servers/webapps
		      update: yes
		      force: no
		      version: master
```
