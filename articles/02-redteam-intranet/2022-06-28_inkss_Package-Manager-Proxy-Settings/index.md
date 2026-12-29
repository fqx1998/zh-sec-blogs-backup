---
title: Package Manager Proxy Settings
author: inkss
blog_name: inkss
blog_url: https://inkss.cn/
source_url: https://intl.inkss.cn/post/35854240
published_at: '2022-06-28'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- Proxy
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: 本文详细介绍了 pip、git、cargo、apt、curl 等多种包管理器的代理设置方法，包括具体配置步骤和参考来源，助你解决包管理器的网络访问问题。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:34c70321be7e04086297761fa66778dda7f898f6d6efc2f9ef2f3ee7320f3736
---

> **原文标题**：Package Manager Proxy Settings
> **作者 / 博客**：inkss（[inkss](https://inkss.cn/)）
> **原文链接**：<https://intl.inkss.cn/post/35854240>
> **发布日期**：2022-06-28 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

如果你的包管理器想直接使用优秀的镜像仓库，请参考这个：[Thanks-Mirror](https://github.com/eryajf/Thanks-Mirror)

## pip

~/.config/pip/pip.conf

```
[global]
proxy=http://localhost:1087
```

注意不支持 socks5。

## git

### clone with ssh

在 文件 `~/.ssh/config` 后添加下面两行：

```bash
Host github.com
# Mac下
ProxyCommand nc -X 5 -x 127.0.0.1:1080 %h %p
# Linux下
ProxyCommand nc --proxy-type socks5 --proxy 127.0.0.1:1080 %h %p
```

注意 Linux 和 Mac 下 ncat/netcat 区别，详见：
[What are the differences between ncat, nc and netcat?](/link.html?target=https://unix.stackexchange.com/questions/368155/what-are-the-differences-between-ncat-nc-and-netcat)

### clone with http

```bash
git config --global http.proxy http://127.0.0.1:1087
```

建议使用 http，因为 socks5 在使用 git-lfs 时会报错。

### Reference

[laispace/git 设置和取消代理](https://gist.github.com/laispace/666dd7b27e9116faece6)

## cargo

Cargo 会依次检查以下位置：

1. 环境变量 `CARGO_HTTP_PROXY`

```bash
export CARGO_HTTP_PROXY=http://127.0.0.1:1080
```

2. [任意 `config.toml`](/link.html?target=https://doc.rust-lang.org/cargo/reference/config.html#hierarchical-structure) 中的 `http.proxy`

```toml
[http]
proxy = "127.0.0.1:1080"
```

3. 环境变量 `HTTPS_PROXY` & `https_proxy` & `http_proxy`

```bash
export https_proxy=http://127.0.0.1:1080
export http_proxy=http://127.0.0.1:1080
```

`http_proxy` 一般来讲没必要，除非使用基于 HTTP 的 Crate Repository。

Cargo 使用 libcurl，故可接受任何符合 [libcurl format](/link.html?target=https://everything.curl.dev/usingcurl/proxies) 的地址与协议。

( `127.0.0.1:1080` , `http://127.0.0.1:1080`, `socks5://127.0.0.1:1080` ）均可

### Reference

[The Cargo Book - httpproxy](/link.html?target=https://doc.rust-lang.org/cargo/reference/config.html#httpproxy)

## apt

在 `/etc/apt/apt.conf.d/` 目录下新增 `proxy.conf` 文件，加入：

```
Acquire::http::Proxy "http://127.0.0.1:8080/";
Acquire::https::Proxy "http://127.0.0.1:8080/";
```

如果希望使用 Socks5 代理，则加入：

```
Acquire::http::Proxy "socks5h://127.0.0.1:8080/";
Acquire::https::Proxy "socks5h://127.0.0.1:8080/";
```

### Reference

- [apt.conf "Acquire::http:Proxy “proxyserver:port” seems not to be used](/link.html?target=https://askubuntu.com/a/349765/883355)
- [socks5 vs socks5h](https://github.com/lanlin/notes/issues/109)

## curl

添加至 `~/.curlrc`。

```bash
socks5 = "127.0.0.1:1080"
```

## gradle

添加至 `~/.gradle/gradle.properties`。

```properties
systemProp.http.proxyHost=127.0.0.1
systemProp.http.proxyPort=1087
systemProp.https.proxyHost=127.0.0.1
systemProp.https.proxyPort=1087
```

### Reference

[Gradle proxy configuration](/link.html?target=https://stackoverflow.com/questions/5991194/gradle-proxy-configuration)

## Maven

添加至 `%Maven 安装目录%/conf/settings.xml`。

```xml
<proxies>
  <proxy>
    <id>proxy</id>
    <active>true</active>
    <protocol>http</protocol>
    <host>127.0.0.1</host>
    <port>1087</port>
  </proxy>
</proxies>
```

### Reference

[Guide-proxies](/link.html?target=https://maven.apache.org/guides/mini/guide-proxies.html)

## go

```bash
HTTP_PROXY=socks5://localhost:1080 go get
```

测试了下 HTTPS_PROXY和 ALL_PROXY 都不起作用，或可使用：[goproxy.io](/link.html?target=https://goproxy.io/)

## npm

```bash
npm config set proxy http://127.0.0.1:1087
npm config set https-proxy http://127.0.0.1:1087
```

用 socks5 就报错。
推荐使用 yarn，npm 是真的慢。

### reference

- [Is there a way to make npm install (the command) to work behind proxy?](/link.html?target=https://stackoverflow.com/questions/7559648/is-there-a-way-to-make-npm-install-the-command-to-work-behind-proxy)
- [NPM Binary 镜像配置](/link.html?target=https://antfu.me/posts/npm-binary-mirrors)

## rustup

```bash
export https_proxy=http://127.0.0.1:1080
```

## yarn

```bash
yarn config set proxy http://127.0.0.1:1087
yarn config set https-proxy http://127.0.0.1:1087
```

不支持 socks5。

### Reference

[yarn需要像npm一样配置代理么？](https://github.com/yarnpkg/yarn/issues/3418)

## yarn2

[Yarn 2+ - Official](/link.html?target=https://yarnpkg.com/)

```bash
yarn config set httpProxy http://127.0.0.1:1087
yarn config set httpsProxy http://127.0.0.1:1087
```

**不支持全局设置**，支持 socks5。

提示: 这个命令会修改项目目录下的 `.yarnrc.yml` 文件, 请留意不要把带有如

```yml
httpsProxy: "socks5://127.0.0.1:1080"
```

的代码提交到仓库, 以免造成麻烦。

建议使用 npm 镜像而不是配置使用代理

```bash
yarn config set npmRegistryServer https://127.0.0.1:1087
```

注意: 此方法不适用于下载 yarn 官方插件!

yarn 的官方插件默认会从 GitHub([raw.githubusercontent.com](/link.html?target=http://raw.githubusercontent.com)) 上下载，您可能依旧需要配置代理。

### Reference

- [yarn doc - httpProxy](/link.html?target=https://yarnpkg.com/configuration/yarnrc#httpProxy)
- [yarn doc - httpsProxy](/link.html?target=https://yarnpkg.com/configuration/yarnrc#httpsProxy)

## gem

添加至 `~/.gemrc`。

```
---
# See 'gem help env' for additional options.
http_proxy: http://localhost:1087
```

## brew

设置环境变量：

```
ALL_PROXY=socks5://localhost:1080
```

## wget

添加至 `~/.wgetrc`。

```
use_proxy=yes
http_proxy=127.0.0.1:1087
https_proxy=127.0.0.1:1087
```

### Reference

[How to set proxy for wget?](/link.html?target=https://stackoverflow.com/questions/11211705/how-to-set-proxy-for-wget)

## snap

```bash
sudo snap set system proxy.http="http://127.0.0.1:1087"
sudo snap set system proxy.https="http://127.0.0.1:1087"
```

### Reference

[How to install snap packages behind web proxy](/link.html?target=https://askubuntu.com/questions/764610/how-to-install-snap-packages-behind-web-proxy-on-ubuntu-16-04#answer-1146047)

## docker

```bash
$ sudo mkdir -p /etc/systemd/system/docker.service.d
$ sudo vim /etc/systemd/system/docker.service.d/proxy.conf

[Service]
Environment="ALL_PROXY=socks5://localhost:1080"

$ sudo systemctl daemon-reload
$ sudo systemctl restart docker
```

必须是 socks5，http 不生效

## electron

设置环境变量：

```bash
ELECTRON_GET_USE_PROXY=true
GLOBAL_AGENT_HTTPS_PROXY=http://localhost:1080
```

### References

- [Advanced Installation Instructions](/link.html?target=https://www.electronjs.org/docs/latest/tutorial/installation#proxies)
- [global-agent](https://github.com/gajus/global-agent/blob/v2.1.5/README.md#environment-variables)

## wsl2

WSL2 环境下可以通过设置 `~/.vscode-server/server-env-setup` 脚本文件，设置开发环境的环境变量，使用代理。

WSL2 内环境访问 Win 下的代理程序端口代理(例子代码中 http 代理端口监听 17070)，因为子网地址每次启动都不一样，需要动态处理。

新建 `~/.vscode-server/server-env-setup` 文件，该文件会在 VSCode 启动 WSL 环境后被 `source`。

```
WSL_HOST=$(sed -n '/^nameserver/p' /etc/resolv.conf | cut -d' ' -f2)
export http_proxy=http://${WSL_HOST}:17070
export https_proxy=$http_proxy
export all_proxy=$http_proxy
```

### References

[Developing in WSL](/link.html?target=https://code.visualstudio.com/docs/remote/wsl)

## ssh

VSCode SSH 后的环境不会使用本地界面 VSCode 内的代理设置，如果 SSH 主机没有默认网络链接或在墙内，会导致问题。

### SSH 主机无网络

需要手动下载 vscode 的 server 端传输部署，详情见链接：

- [How can I install vscode-server in linux offline [duplicate]](/link.html?target=https://stackoverflow.com/questions/56671520/how-can-i-install-vscode-server-in-linux-offline)
- [download-vs-code-server.sh](https://gist.github.com/b01/0a16b6645ab7921b0910603dfb85e4fb)

### SSH 主机在墙内

虽然文档未提及，但是可以使用 WSL 模式的方案。

SSH 主机有代理程序监听在 17070 端口：

新建 `~/.vscode-server/server-env-setup` 文件，该文件会在 VSCode 启动 WSL 环境后被 `source`。

```
export http_proxy=http://127.0.0.1:17070
export https_proxy=$http_proxy
export all_proxy=$http_proxy
```

### References

[Remote Development using SSH](/link.html?target=https://code.visualstudio.com/docs/remote/ssh)

## scoop

```bash
scoop config proxy 127.0.0.1:1080
```

### Reference

[Using Scoop behind a proxy](https://github.com/ScoopInstaller/Scoop/wiki/Using-Scoop-behind-a-proxy#configuring-scoop-to-use-your-proxy)
