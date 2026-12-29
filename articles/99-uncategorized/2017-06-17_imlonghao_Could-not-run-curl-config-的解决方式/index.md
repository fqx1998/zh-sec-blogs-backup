---
title: Could not run curl-config 的解决方式
author: imlonghao
blog_name: imlonghao
blog_url: https://imlonghao.com/
source_url: https://imlonghao.com/19.html
published_at: '2017-06-17'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 在安装 pyspider 的时候我就遇到了这个问题，pyspider 依赖 pycurl 这个库，而 pycurl 要求系统中存在相对应的库。
license: 版权归原作者所有
content_hash: sha256:c29cc18bebff2c5813efc4f5cff807f1b453fd8dd448d4719ec458518ee84553
---

> **原文标题**：Could not run curl-config 的解决方式
> **作者 / 博客**：imlonghao（[imlonghao](https://imlonghao.com/)）
> **原文链接**：<https://imlonghao.com/19.html>
> **发布日期**：2017-06-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

```
Downloading/unpacking pycurl (from pyspider)
  Downloading pycurl-7.19.5.1.tar.gz (142kB): 142kB downloaded
  Running setup.py (path:/tmp/pip-build-DuBGJ5/pycurl/setup.py) egg_info for package pycurl
    Traceback (most recent call last):
      File "<string>", line 17, in <module>
      File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 634, in <module>
        ext = get_extension(split_extension_source=split_extension_source)
      File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 392, in get_extension
        ext_config = ExtensionConfiguration()
      File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 65, in __init__
        self.configure()
      File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 100, in configure_unix
        raise ConfigurationError(msg)
    __main__.ConfigurationError: Could not run curl-config: [Errno 2] No such file or directory
    Complete output from command python setup.py egg_info:
    Traceback (most recent call last):

  File "<string>", line 17, in <module>

  File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 634, in <module>

    ext = get_extension(split_extension_source=split_extension_source)

  File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 392, in get_extension

    ext_config = ExtensionConfiguration()

  File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 65, in __init__

    self.configure()

  File "/tmp/pip-build-DuBGJ5/pycurl/setup.py", line 100, in configure_unix

    raise ConfigurationError(msg)

__main__.ConfigurationError: Could not run curl-config: [Errno 2] No such file or directory

----------------------------------------
Cleaning up...
Command python setup.py egg_info failed with error code 1 in /tmp/pip-build-DuBGJ5/pycurl
Storing debug log for failure in /root/.pip/pip.log
```

在安装 `pyspider` 的时候我就遇到了这个问题， `pyspider` 依赖 `pycurl` 这个库，而 `pycurl` 要求系统中存在相对应的库。

经过我的测试， `curl` 是正确安装了的，但是却依然提示了找不到 `curl-config` 的问题

解决方案：

```
apt-get install libcurl4-gnutls-dev
```

运行安装后即可正常安装 `pycurl` 。
