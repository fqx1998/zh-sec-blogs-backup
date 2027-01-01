---
title: 自用工具分享
author: fffffilm
blog_name: fffffilm's learning
blog_url: http://fffffilm.top/
source_url: http://fffffilm.top/2025/03/11/tools
published_at: '2025-03-11'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: enjoy learning
license: 版权归原作者所有
content_hash: sha256:f2db3c5690cd18b07af120b56bdd35ac28f16ef3aae8f14f5cae68889a870626
---

> **原文标题**：自用工具分享
> **作者 / 博客**：fffffilm（[fffffilm's learning](http://fffffilm.top/)）
> **原文链接**：<http://fffffilm.top/2025/03/11/tools>
> **发布日期**：2025-03-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

本文将用于记录平时用到的各种工具，不定期更新。

## SSH工具

### 终端

终端工具我用的是windterm，开源万岁嘛。下载地址：[kingToolbox/WindTerm](https://github.com/kingToolbox/WindTerm/)

大概就是这样的UI

![图片](./images/01.webp)

### shell

#### zsh

安装

```bash
apt-get install zsh
```

设置默认shell

```bash
chsh -s /bin/zsh
```

更换shell之后记得看看环境变量的配置有没有改过来，如果没有记得手动改一下

#### oh-my-zsh

##### 安装

| 地点 | 命令 |
| --- | --- |
| 国外 | `sh -c "$(curl -fsSL https://install.ohmyz.sh/)"` |
| 国内 | `sh -c "$(curl -fsSL https://gitee.com/pocmon/ohmyzsh/raw/master/tools/install.sh)"` |

##### 插件推荐

**内置插件：**

**extract**

可以直接x xxx.zip解压各种压缩包。

**z**

可以直接z xxx进入之前进入过的目录。

**三方插件：**

**zsh-syntax-highlighting**

安装

```bash
git clone https://github.com/zsh-users/zsh-syntax-highlighting ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/plugins/zsh-syntax-highlighting
```

提供命令高亮，并且如果输入命令不存在，会变成红色的。

**zsh-autosuggestions**

安装

```bash
git clone https://github.com/zsh-users/zsh-autosuggestions ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/plugins/zsh-autosuggestions
```

提供命令补全功能

##### 配置

编辑配置文件：`vim ~/.zshrc`

启用插件,当然，这里也可以改为换行做分隔。

```yaml
plugins=(git zsh-autosuggestions zsh-syntax-highlighting z extract)
```

使用全局配置文件，加入下行到.zshrc中

```yaml
source /etc/profile
```

然后保存编辑

```bash
source ~/.zshrc
```

##### 主题选择

放弃starship了，选择直接使用oh-my-zsh的powerlevel10k主题

```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k
```

更改zsh配置文件

```yaml
ZSH_THEME="powerlevel10k/powerlevel10k"
```

然后重新加载zsh就会进行配置界面。这是我的效果

![image-20250824223822562](http://fffffilm.top/image-20250824223822562.png)

## 文件操作工具

### sublime

下载地址：[Sublime Text - Text Editing, Done Right](https://www.sublimetext.com/)

一个文本编辑工具，也可以跑两个简单的代码，不用开pycharm了（bushi

### everything

下载地址：[Everything - voidtools](https://www.voidtools.com/zh-cn/support/everything/)

文件搜索工具，伟大无需多言。

### anytxt

下载地址：[Anytxt官方免费下载链接，支持国产信创系统](https://www.anytxt.net.cn/download.html)

文本搜索工具，妈妈再也不用担心下了几百G的知识库看不过来了。就是第一次使用前需要先建立索引。

现在要扫码才能看文件的内容了，搜索功能没影响，有点难评。

![image-20250325160836085](./images/02.webp)

### geek

下载地址：[Geek Uninstaller - 最好的免费卸载程序](https://geekuninstaller.com/)

一个文件删除工具，使用方法很简单。
