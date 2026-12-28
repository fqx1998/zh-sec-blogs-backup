---
title: ssr搭建
author: W4ke
blog_name: W4ke
blog_url: http://www.w4ke.cn/
source_url: http://www.w4ke.cn/2022/01/12/ssr%E6%90%AD%E5%BB%BA
published_at: '2022-01-12'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 'ubuntu一键搭建SSRgithub 1链接: https://pan.baidu.com/s/1NIELKMYKzl6FGrf_V0JGOQ?pwd=5svz 提取码: 5svz 复制这段内容后打开百度网盘手机App，操作更方便哦
  github或者百度网盘获取sh脚本下载ssr.sh，执行 12chmod 777...'
license: 版权归原作者所有
content_hash: sha256:8b275348cef600345bd8e1035828f342e530eadbfd7b5ba3b1a633cc764d331c
---

> **原文标题**：ssr搭建
> **作者 / 博客**：W4ke（[W4ke](http://www.w4ke.cn/)）
> **原文链接**：<http://www.w4ke.cn/2022/01/12/ssr%E6%90%AD%E5%BB%BA>
> **发布日期**：2022-01-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# ubuntu一键搭建SSR

[github](https://github.com/1275178869/ssr)

```
链接: https://pan.baidu.com/s/1NIELKMYKzl6FGrf_V0JGOQ?pwd=5svz 提取码: 5svz 复制这段内容后打开百度网盘手机App，操作更方便哦
```

github或者百度网盘获取sh脚本
下载ssr.sh，执行

```
chmod 777 ssr.sh
sudo sh ssr.sh
```

接下来根据提示操作即可。

## 其他操作指令如下

- 查看ssr运行状态/配置
  `sh ssr.sh info`
- 更改密码、端口、混淆参数的最简单方法：重新运行一次安装脚本；
- SSR管理命令：
  启动:`systemctl start shadowsocksR`
  停止:`systemctl stop shadowsocksR`
  重启:`systemctl restart shadowsocksR`
- 卸载SSR
  `sh ssr.sh uninstall`
