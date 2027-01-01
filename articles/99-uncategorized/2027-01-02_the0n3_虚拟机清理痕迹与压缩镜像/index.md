---
title: 虚拟机清理痕迹与压缩镜像
author: the0n3
blog_name: the0n3
blog_url: https://the0n3.top/
source_url: https://the0n3.top/posts/vm-trace-cleanup-and-image-compression
published_at: '2027-01-02'
archived_at: '2027-01-02'
category: 99-uncategorized
tags: []
summary: 1. 清理 Shell 历史 history -c history -w unset HISTFILE rm -f /root/.bash_history ln -sf /dev/null /root/.bash_history
  2. 清理 SSH 痕迹 rm -f /root/.ssh/known_hosts rm...
license: 版权归原作者所有
content_hash: sha256:c45707b2372ff29519952d461f272bb5e36ced6560dd7316aefd896020c01ad1
---

> **原文标题**：虚拟机清理痕迹与压缩镜像
> **作者 / 博客**：the0n3（[the0n3](https://the0n3.top/)）
> **原文链接**：<https://the0n3.top/posts/vm-trace-cleanup-and-image-compression>
> **发布日期**：2027-01-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发布于: 2026-08-10 12:49
· 更新于: 2026-09-22 18:15

## 1. 清理 Shell 历史

```bash
history -c
history -w
unset HISTFILE
rm -f /root/.bash_history
ln -sf /dev/null /root/.bash_history
```

## 2. 清理 SSH 痕迹

```bash
rm -f /root/.ssh/known_hosts
rm -f /home/*/.ssh/known_hosts
```

## 3. 清理系统与日志痕迹

```bash
# 临时文件
rm -rf /tmp/*

# 编辑器记录
rm -f /root/.lesshst /root/.viminfo

# apt 缓存
apt clean

# systemd 日志
journalctl --rotate
journalctl --vacuum-size=10M

# 应用日志
find /var/log -type f -name "*.log" -exec truncate -s 0 {} \;

# 登录记录
truncate -s 0 /var/log/wtmp /var/log/btmp /var/log/lastlog
```

## 4. 零填充空闲空间

```bash
# 用零填充空闲空间，便于压缩
dd if=/dev/zero of=/zero bs=1M || true; rm -f /zero
```

推荐阅读
