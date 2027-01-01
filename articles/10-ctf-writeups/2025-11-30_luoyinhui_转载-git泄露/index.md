---
title: 【转载】git泄露
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/3448eeda
published_at: '2025-11-30'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 学生
- 记录
- Python
- C
- ctf
summary: 一、git常用命令 git status： 显示当前工作目录的状态，列出哪些文件有变更，哪些文件已经暂存，哪些文件没有被跟踪。 git log： 查看当前Git仓库的提交历史。Git会显示每次提交的哈希值、作者信息、提交日期和提交信息。
  git diff： 显示工作目录与暂存区之间的差异，或者暂存区与最后一次提交之间的...
license: 版权归原作者所有
content_hash: sha256:3c4c44f778d5b898f4154f487c45450cc9b8ca97f3ba5fc26005af45bc0b304f
---

> **原文标题**：【转载】git泄露
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/3448eeda>
> **发布日期**：2025-11-30 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、git常用命令

#### **git status**：

显示当前工作目录的状态，列出哪些文件有变更，哪些文件已经暂存，哪些文件没有被跟踪。

#### **git log**：

查看当前Git仓库的提交历史。Git会显示每次提交的哈希值、作者信息、提交日期和提交信息。

#### **git diff**：

显示工作目录与暂存区之间的差异，或者暂存区与最后一次提交之间的差异。它是用来查看文件改动的详细内容。

#### **git remote -v**：

显示当前项目的远程仓库信息，包括远程仓库的名称（通常为origin）和URL地址。

#### **git pull**：

从远程仓库拉取最新的更改并自动合并到本地当前分支。如果没有冲突，Git会自动合并。

#### **git push**：

将本地分支的提交推送到远程仓库。确保本地分支与远程分支一致后，执行推送操作。

#### **git add && git commit：**

添加文件和提交文件

```bash
git add .
git commit -m "更新描述"
git push
```

## 二、git泄露在CTF中的应用

### 1、git泄露类型

#### 常规 Git 泄露

原理：在执行 `git init` 初始化目录时，会在当前目录下自动创建一个 .git 目录，用来记录代码的变更记录等。如果在发布代码的时候，没有把 .git 这个目录删除，就直接发布到了服务器上，攻击者就可以通过它来恢复源代码。

#### Git 回滚

原理：git 作为一个版本控制工具，会记录每次提交（commit）的修改，所以当题目存在泄露时，flag（敏感）文件可能在修改中被删除或被覆盖了，这时我们可以利用 git 的 git reset 恢复到以前的版本。

检测与利用：

- 先利用 scrabble 工具获取源码
  - 再通过`git reset --hard HEAD^`命令跳到上一个版本，（`HEAD^`是指上一个版本名），即可获取到源码。
- 除了使用`git reset`，更简单的方式是通过`git log -stat`命令查看每个 commit 修改了哪些文件
  - 再用`git diff commit-id1 commit-id2`比较在当前版本与想査看的 commit 之间的变化。

#### Git 分支

原理：在每次提交时，git 都会自动把它们串成一条时间线，这条时间线就是一个分支。而 git 允许使用多个分支，从而让用户可以把工作从开发主线上分离出来，以免影响开发主线。如果没有新建分支，那么只有一条时间线，即只有一个分支，git 中默认为 master 分支。因此，我们要找的 fag 或敏感文件可能不会藏在当前分支中，这时使用“git log”命令只能找到在当前分支上的修改，并不能看到我们想要的信息，因此需要切换分支来找到想要的文件。现在大多数现成的 git 泄露工具都不支持分支，如果需要还原其他分支的代码，往往要手工进行文件的提取。

检测与利用：这里就需要用到 GitHack 工具了。GitHack 是一个 .git 泄露利用脚本，通过泄露的 .git 文件夹下的文件，还原重建工程源代码。虚拟机安装的 GitHack 需要用到 Python2 的版本，而且需要先进入 GitHack 目录下，否则找不到 [GitHack.py](http://GitHack.py) 文件。命令为 python2 [GitHack.py](http://GitHack.py) -u url（此时的 url 末尾不要忘记 /.git），扫描完成后会在 GitHack 文件夹下生成一个 dist 文件夹。进入文件夹后执行“git log -all”或“ git branch -v”命令，只能看到 master 分支的信息。如果执行“git reflog”命令，可以看到一些 checkout 的记录，在 checkout 记录中我们可能会发现其他分支，此时工具是无法还原其他分支的信息的，需要先手动下载其他分支的 head 信息保存到 .git/refs/heads/secret 中（执行命令 wget http://127.0.0.1:8000/.git/refs/heads/secret）。回复 head 信息后就可以在用一次 githacak，此时分支的信息就被还原了。

#### Git 日志

- 访问 .git/logs/HEAD 或 .git/logs/refs/heads/master 来查看日志内容，从中寻找可能的敏感信息。

#### Git 配置文件

原理：.git/config 文件中包含了仓库的配置信息，如远程仓库地址、用户信息等。如果该文件被泄露，攻击者可以获取到这些配置信息，进而可能利用这些信息进一步入侵远程仓库或进行社工攻击。

- 访问 /.git/config 文件来查看配置信息。

#### Git 索引文件

原理：.git/index 文件是暂存区，记录了哪些文件被添加到了暂存区以及它们的状态。如果该文件被泄露，攻击者可以通过分析索引文件来了解哪些文件可能包含敏感信息，以及它们的版本状态。

- 分析 .git/index 文件来获取相关信息。

#### Git 钩子脚本

原理：.git/hooks 目录中存放了一些钩子脚本，这些脚本可以在特定的 git 操作时被触发执行。如果这些脚本被泄露，攻击者可以分析脚本内容，了解项目在特定操作时的执行逻辑，可能发现其中存在的安全隐患或敏感信息。

- 访问 .git/hooks 目录来查看钩子脚本内容。

#### Git 对象

原理：Git 通过对象来存储数据，包括提交对象、树对象和 Blob 对象等。如果这些对象被泄露，攻击者可以通过分析对象内容来获取项目的代码、配置文件等敏感信息。

检测与利用：可以通过访问 .git/objects 目录来查看对象内容，每个对象的哈希值的头两位会变为文件夹，剩下的变为文件名，保存在这里。需要知道目标文件的哈希值，才能在 objects 下找到目标文件，下载后可以用 python 的 zlib 库解码。

### 2、实际运用

#### 1.以CTFHUB的web-git泄露-log为例

首先使用dirsearch进行网站扫描，命令如下：

```
dirsearch.py -u URL -e*
```

扫描结果中.git/HEAD目录响应状态为200，可以推断存在git泄露的可能

![](https://i-blog.csdnimg.cn/direct/bd35505961c046dc8d717b329b051ea2.png)

然后使用githack来恢复源代码：

```
python2 GitHack.py http://challenge-3af067339f2e185f.sandbox.ctfhub.com:10800/.git
```

这里推荐使用kali下载githack，因为windows实在太麻烦了，下载链接[GitHack在kali Linux环境下的下载与安装_kali安装githack-CSDN博客](https://blog.csdn.net/qq_45728555/article/details/125019304 "GitHack在kali Linux环境下的下载与安装_kali安装githack-CSDN博客")

然后会在githack的dist目录下生成一个所获取的网站源码

![](https://i-blog.csdnimg.cn/direct/5885b8cb2c3d476198299b245d89b0a8.png)

![](https://i-blog.csdnimg.cn/direct/d0c277b6d84b4fbcb7b78dd0e8ac34fe.png)

然后进入获取的文件夹在里面运行终端

使用git log 查看提交历史，

可以看到在版本hash为62a06bc17a444943221427e24b873a868769f636时加入了flag，

在版本hash为8680523ff38c06e3407f519a6ffddc79d4b34a93时删除了flag

![](https://i-blog.csdnimg.cn/direct/d4af1c943d06472b988300e8684cc248.png)

现在有三种方法：

1.直接使用git show查看最近一次提交（仅适用于修改数据量较小时使用）

![](https://i-blog.csdnimg.cn/direct/5c00390e55b447cda200fad09046917d.png)

可以看到删除了flag。

（在遇见最后一次操作不是删除flag时，使用git show <添加flag时的版本hash>即可查看修改）

2.使用git diff比较不同版本的差异（推荐）

语法为`git diff <commit1> <commit2>`

```
git diff 62a06bc17a444943221427e24b873a868769f636 8680523ff38c06e3407f519a6ffddc79d4b34a93
```

![](https://i-blog.csdnimg.cn/direct/b8b0337de8ae491ab7e4999a4a408bd9.png)

3.使用git回滚，将版本回退至删除flag之前的版本

语法：

```
git reset --hard <commit>
```

![](https://i-blog.csdnimg.cn/direct/6bd0f5c5fd9d4425908c0bbf4ec0eca5.png)

这时版本会回到刚刚增加flag的版本，打开获取网站的文件夹会发现新增了一个文本文件，打开就是flag

![](https://i-blog.csdnimg.cn/direct/6ae4c444f9e945d6b9a818406f995aec.png)

![](https://i-blog.csdnimg.cn/direct/2ebfa30a66094b90970fdb4689996842.png)

#### 2.以CTFHUB的web-git泄露-stash为例

正常拉取网站资源，完成后使用上题的方法1，结果如下：

![](https://i-blog.csdnimg.cn/direct/b1cac39673754f99aac01083bfeefde9.png)

方法2，结果如下：

![](https://i-blog.csdnimg.cn/direct/da42e85dc1ce43aa96857588f11bfce2.png)

这道题使用上道题的方式1、2均不行，因为这道题的环境并没有增加flag信息进文件，而是把flag信息放入了暂存的工作区，并没有进行保存操作。

这时不得不提到git stash功能，这个功能可以在开发过程中进行中断，在中断完毕后再进行之前的开发工作。

例：

假设我们正在开发一个名为 feature-a 的新功能，并在 dev 分支上进行开发工作。然而，突然间，我们接到了一个紧急的 bug 修复任务，并且需要切换到 hotfix 分支上进行工作。

此时，我们不能提交我们在 feature-a 分支上的更改，因为它们还没有被完全实现和测试。

在这种情况下，我们可以使用 git stash 命令来保存我们在 feature-a 分支上的更改。

执行以下命令：

git stash：保存当前工作目录的更改。

git checkout hotfix：切换到 hotfix 分支。

进行紧急的 bug 修复工作。

完成后，切换回 feature-a 分支：git checkout feature-a。

恢复之前保存的更改：git stash pop

现在这道题思路已经很明了，使用git stash pop或git回滚来恢复未保存的操作即可

```
git stash pop
```

或

```
git reset --hard <添加flag信息时的版本hash>
```

注：如果版本过多使用git回滚不好判断在哪个版本把flag放入暂存工作区。（题中的add flag为误导信息，实际添加的修改为“where is flag”）

#### 3.以CTFHUB的web-git泄露-index为例

这个是最简单也是最常见的类型，使用dirsearch命令扫描发现存在git泄露后直接爬取

```
python2 GitHack.py http://challenge-3af067339f2e185f.sandbox.ctfhub.com:10800/.git
```

可以看到直接就出现了

![](https://i-blog.csdnimg.cn/direct/a392aa7451d9473483d0c44131937fb0.png)

---

## 三、总结

git泄露在ctf中的应用绝大部分是和代码审计一起出的，往往是ctfweb题中的第一步，所以至关重要。

————————————————
版权声明：本文为CSDN博主「梦想是红队的咸鱼」的原创文章，遵循CC 4.0 BY-SA版权协议，转载请附上原文出处链接及本声明。
原文链接：<https://blog.csdn.net/m0_67170526/article/details/145101563>
