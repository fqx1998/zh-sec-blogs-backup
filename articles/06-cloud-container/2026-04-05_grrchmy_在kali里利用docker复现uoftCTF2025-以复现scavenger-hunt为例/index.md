---
title: 在kali里利用docker复现uoftCTF2025(以复现scavenger-hunt为例)
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/04/05/zai-kali-li-li-yong-docker-fu-xian-uoftctf2025-yi-fu-xian-scavenger-hunt-wei-li
published_at: '2026-04-05'
archived_at: '2026-12-29'
category: 06-cloud-container
tags: []
summary: 在kali里利用docker复现uoftCTF2025(以复现scavenger…
license: 版权归原作者所有
content_hash: sha256:d81e37f5409b9e21d820240602e4f03f03d82b796541a9757195ff3937f6c942
---

> **原文标题**：在kali里利用docker复现uoftCTF2025(以复现scavenger-hunt为例)
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/04/05/zai-kali-li-li-yong-docker-fu-xian-uoftctf2025-yi-fu-xian-scavenger-hunt-wei-li>
> **发布日期**：2026-04-05 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年4月5日2026年4月5日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

## 在kali里利用docker复现uoftCTF2025(以复现scavenger-hunt为例)

## 第一步：安装docker

### 步骤 1：安装必要工具

在 Kali 终端中执行以下命令：

```bash
# 安装 Git
sudo apt update
sudo apt install git -y

# 安装 Docker 和 Docker Compose
sudo apt install docker.io docker-compose -y
sudo systemctl start docker
sudo systemctl enable docker
# 配置当前用户免 sudo 使用 Docker（需重启终端生效）
sudo usermod -aG docker $USER
```

### 步骤 2：克隆题目源码

```bash
# 克隆仓库
git clone https://github.com/UofTCTF/uoftctf-2025-chals-public.git
cd uoftctf-2025-chals-public/scavenger-hunt
```

### 步骤三：切换国内镜像源

执行：

```
cat /etc/docker/daemon.json
```

如果提示文件不存在，不要紧，我们后面会创建它。

执行：

```
sudo mkdir -p /etc/docker
sudo nano /etc/docker/daemon.json
```

（没有 `nano` 的可以用 `vi` 或 `vim`）

粘贴以下内容（任选一个或多个镜像源）：

```
{
  "registry-mirrors": [
    "https://docker.m.daocloud.io",
    "https://mirror.baidubce.com",
    "https://ccr.ccs.tencentyun.com",
    "https://registry.docker-cn.com",
    "https://hub-mirror.c.163.com"
  ]
}
```

保存退出（nano 用 `Ctrl+O` 回车，`Ctrl+X` 退出）。

**重新加载并重启 Docker 服务**

```
sudo systemctl daemon-reload
sudo systemctl restart docker
```

**测试是否成功**

之后运行：

```
docker info | grep -A 3 "Registry Mirrors"
```

如果输出类似：

```
 Registry Mirrors:
  https://docker.m.daocloud.io/
  https://mirror.baidubce.com/
```

说明配置成功

### 第四步骤：构建镜像

```bash
docker build -t scavenger-hunt:latest .
```

说明：

- `-it` → 进入交互模式（能看到输出、输入命令）。
- `--rm` → 退出后自动删除容器（保持干净）。
- `steakchallenge:latest` → 你刚刚构建好的镜像名

## 第五步

```bash
docker run -it --rm --privileged --network host scavenger-hunt:latest
```

测试（在另一个终端）：

```
nc 127.0.0.1 5000
# 或
curl http://127.0.0.1:5000
```

安全提示：`--network host` + `--privileged` 权限都很高，只在你**信任镜像且为本地调试**时使用。不要在公网上或共享服务器上长期使用。

/* p_a_r_t_f_i_v_e=4pp5_*/

“part7″:”c0d3!!}”

[在kali里利用docker复现uoftCTF2025(以复现scavenger-hunt为例)](https://grrchmy.cn/2026/04/05/zai-kali-li-li-yong-docker-fu-xian-uoftctf2025-yi-fu-xian-scavenger-hunt-wei-li/)
<https://grrchmy.cn/2026/04/05/zai-kali-li-li-yong-docker-fu-xian-uoftctf2025-yi-fu-xian-scavenger-hunt-wei-li/>

作者
:   清屿

发布于
:   2026年4月5日

更新于
:   2026年4月5日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#UofTCTF](https://grrchmy.cn/tag/uoftctf/)
