---
title: Web入门-常见信息搜集方法
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/03/17/Web%E5%85%A5%E9%97%A8-%E5%B8%B8%E8%A7%81%E4%BF%A1%E6%81%AF%E6%90%9C%E9%9B%86%E6%96%B9%E6%B3%95
published_at: '2024-03-17'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web
summary: Web入门-常见信息搜集方法基础知识git相关常规.git文件夹泄漏： 1234567git initgit add flag.phpgit commit -m "flag"scrabble http://127.0.0.1/git_testlscat
  flag.php git回滚： 1234567891011cat...
license: 版权归原作者所有
content_hash: sha256:528e9db7fa37845da99b4878d335b8564649974e81a1086fbbb52b27c863d384
---

> **原文标题**：Web入门-常见信息搜集方法
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/03/17/Web%E5%85%A5%E9%97%A8-%E5%B8%B8%E8%A7%81%E4%BF%A1%E6%81%AF%E6%90%9C%E9%9B%86%E6%96%B9%E6%B3%95>
> **发布日期**：2024-03-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 基础知识

### git相关

常规.git文件夹泄漏：

```bash
git init
git add flag.php
git commit -m "flag"

scrabble http://127.0.0.1/git_test
ls
cat flag.php
```

git回滚：

```bash
cat flag.php
echo "flag is old" > flag.php
git add flag.php
git commit -m "old"

scrabble http://127.0.0.1/git_test
ls
cat flag.php
git reset --hard HEAD^
ls
cat flag.php
```

也可通过`git log -stat`查看每个commit修改了哪些文件，再用`git diff HEAD commit-id`比较当前版本和想查看的commit之间的变化。

git分支：

用GitHacker工具，略。

其他git泄漏：.git/config文件夹可能有access_token信息，从而访问该用户其他仓库。

### SVN/HG泄漏

dvcs-ripper工具。

### 备份文件

gedit：例如flag文件的备份文件为flag~

vim：第一次意外退出为.flag.swp，第二次为.flag.swo，第三次为.flag.swn。当含有备份文件时，新建flag文件后恢复`vim -r flag`即可。

### Banner识别

```python
from Wapplyzer import Wapplyzer,WebPage
wappalyzer=Wappalyzer.latest()
webpage=WebPage.new_from_url('http://example.com')
print(wappalyzer.analyze(webpage))
```
