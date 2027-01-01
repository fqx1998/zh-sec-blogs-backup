---
title: Git学习详细记录
author: Kwansh_RL
blog_name: Kwansh_RL's blog
blog_url: https://3a0.top/
source_url: https://3a0.top/p/git%E5%AD%A6%E4%B9%A0%E8%AF%A6%E7%BB%86%E8%AE%B0%E5%BD%95
published_at: '2025-10-07'
archived_at: '2027-01-02'
category: 99-uncategorized
tags:
- Cyberspace Security
- CTF
- Web Security
- AI Security
- Penetration Testing
- Engineering
- 工具
summary: 之前对于git的使用一知半解，国庆假期没啥事，加深一下理解与使用
license: 版权归原作者所有
content_hash: sha256:ea8a3853725c47241eab9686ebaabd7e22a92e243e4c9ff4f7189feb2e31b82e
---

> **原文标题**：Git学习详细记录
> **作者 / 博客**：Kwansh_RL（[Kwansh_RL's blog](https://3a0.top/)）
> **原文链接**：<https://3a0.top/p/git%E5%AD%A6%E4%B9%A0%E8%AF%A6%E7%BB%86%E8%AE%B0%E5%BD%95>
> **发布日期**：2025-10-07 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### Git的必要配置

```bash
shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge
$ git config -l
diff.astextplain.textconv=astextplain
filter.lfs.clean=git-lfs clean -- %f
filter.lfs.smudge=git-lfs smudge -- %f
filter.lfs.process=git-lfs filter-process
filter.lfs.required=true
http.sslbackend=schannel
core.autocrlf=true
core.fscache=true
core.symlinks=false
pull.rebase=false
credential.helper=manager
credential.https://dev.azure.com.usehttppath=true
init.defaultbranch=master
user.email=eminemgcxwlp@gmail.com
user.name=GCXWLP

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge
$ git config --system --list
diff.astextplain.textconv=astextplain
filter.lfs.clean=git-lfs clean -- %f
filter.lfs.smudge=git-lfs smudge -- %f
filter.lfs.process=git-lfs filter-process
filter.lfs.required=true
http.sslbackend=schannel
core.autocrlf=true
core.fscache=true
core.symlinks=false
pull.rebase=false
credential.helper=manager
credential.https://dev.azure.com.usehttppath=true
init.defaultbranch=master

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge
$ git config --global --list
user.email=eminemgcxwlp@gmail.com
user.name=GCXWLP
```

### Git的工作原理

![alt text](./images/01.webp)

### 基础流程

```bash
shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest
$ git init
Initialized empty Git repository in D:/Edge/gittest/.git/

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ ls

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ touch whatcanisay.md

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ vim whatcanisay.md

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        whatcanisay.md

nothing added to commit but untracked files present (use "git add" to track)

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ git add .

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ git status
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   whatcanisay.md

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ git commit -m "牢大，坐跑车上学就是爽"
[master (root-commit) 8c62890] 牢大，坐跑车上学就是爽
 1 file changed, 1 insertion(+)
 create mode 100644 whatcanisay.md

shuaige@DESKTOP-54PIQAR MINGW64 /d/Edge/gittest (master)
$ git status
On branch master
nothing to commit, working tree clean
```

### .gitignore

有些时候我们不想把某些文件纳入版本控制中，比如数据库文件、临时文件、设计文件等。
在主目录下建立 `.gitignore` 文件，此文件有如下规则：

---

#### 基本规则

1. **忽略空行或以 `#` 开头的行**

   - 空行或注释行将被忽略。
2. **支持 Linux 通配符**

   - `*` ：匹配任意多个字符
   - `?` ：匹配单个字符
   - `[abc]` ：匹配方括号内的任意一个字符
   - `{string1,string2,...}` ：匹配可选的字符串之一
3. **以感叹号（`!`）开头的模式表示例外**

   - 表示不忽略该文件或目录（即使之前匹配了忽略规则）。
4. **以 `/` 开头表示只忽略项目根目录下的文件或目录**

   - 子目录中的同名文件不会被忽略。
5. **以 `/` 结尾表示忽略目录**

   - 默认情况下，会忽略该目录及其子目录中的所有文件。

---

```bash
# 为注释
*.txt         # 忽略所有以 .txt 结尾的文件
!lib.txt      # 但 lib.txt 不被忽略
/temp         # 仅忽略项目根目录下的 temp 文件夹，不包括其他目录下的 temp
build/        # 忽略 build/ 目录中的所有文件
doc/*.txt     # 忽略 doc/ 目录下的 .txt 文件，但不包括 doc/server/arch.txt
```

### git分支相关

```bash
# 查看分支
# 列出所有本地分支
git branch

# 列出所有远程分支
git branch -r

# 创建分支
# 新建一个分支，但依然停留在当前分支
git branch [branch-name]

# 新建一个分支，并切换到该分支
git checkout -b [branch]

# 合并分支
# 合并指定分支到当前分支
git merge [branch]

# 删除分支
# 删除本地分支
git branch -d [branch-name]

# 删除远程分支
git push origin --delete [branch-name]
git branch -dr [remote/branch]
```
