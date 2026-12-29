---
title: 配置 MitMProxy
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2024/04/mitmproxy-setup
published_at: '2024-04-11'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- web
- Fun
summary: 'mitmproxy文档 1 brew install mitmproxy 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 # baidu_mitm.py # Demo # 导入 mitmproxy
  的 http 模块 from mitmproxy import http # 请...'
license: 版权归原作者所有
content_hash: sha256:386e5eb4517d372f659219757c932381c59667abdac8ad339e7f52ecb2df986d
---

> **原文标题**：配置 MitMProxy
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2024/04/mitmproxy-setup>
> **发布日期**：2024-04-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

April 11, 2024

[#web](/tags/web/)
[#Fun](/tags/Fun/)

4 min read

[mitmproxy文档](https://docs.mitmproxy.org/stable/)

```shell
brew install mitmproxy
```

```
# baidu_mitm.py
# Demo
# 导入 mitmproxy 的 http 模块
from mitmproxy import http

# 请求处理函数
def request(flow: http.HTTPFlow) -> None:
    # 检查请求的主机是否为 'baidu.com'
    if "baidu.com" in flow.request.pretty_host:
        # 打印请求的 URL
        print(f"Request URL: {flow.request.url}")

# 响应处理函数
def response(flow: http.HTTPFlow) -> None:
    # 检查请求的主机是否为 'baidu.com'
    if "baidu.com" in flow.request.pretty_host:
        # 打印响应的状态码
        print(f"Response Status: {flow.response.status_code}")
```

浏览器配置忽略证书错误并设置代理为 `127.0.0.1:8080`

```shell
mitmproxy -s baidu_mitm.py
```

不想设置忽略证书错误，或需要劫持 TLS 流，则需在以上步骤后（或执行 `mitmproxy --mode local` 开启全局监听）继续访问 [mitm.it](http://mitm.it/)
来按照网站提示配置证书

*火狐

> Set `security.enterprise_roots.enabled` to `true`

---

同时可以顺手安装这个美团基于 mitmproxy 二次开发的[测试平台](https://github.com/Meituan-Dianping/lyrebird), UI 也挺漂亮

[#web](/tags/web/)
[#Fun](/tags/Fun/)

### Similar articles:

- [[CVE-2014-3529] Excel XXE](/2023/11/xxe/)
- [[WebSec 信息泄露] php eval 与 vim 的临时交换文件](/2023/08/php-eval/)
- [buuCTF WEB方向刷题(熟悉 Yakit)](/2023/07/buuctf-web/)
- [SGMW(上汽五菱) CTF](/2023/06/sgmw-ctf/)
- [在 VS Code 中优化 C++ 开发环境](/2024/03/cpp-vscode/)
