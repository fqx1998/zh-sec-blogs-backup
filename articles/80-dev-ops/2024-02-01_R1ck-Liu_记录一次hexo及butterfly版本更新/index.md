---
title: 记录一次hexo及butterfly版本更新
author: R1ck Liu
blog_name: R1ck's Portal
blog_url: https://rickliu.com/
source_url: https://rickliu.com/posts/4a2dc63ff98e
published_at: '2024-02-01'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Butterfly
- Hexo
- Node.js
- 博客搭建
- 版本升级
summary: Hexo 与 Butterfly 版本升级记录，整理环境准备、Node.js 更新、主题迁移、插件兼容和配置调整过程。
license: 版权归原作者所有
content_hash: sha256:f7b851bfe47a6f9f540e4440f16c94fb06d14bec377438d20950ca7b21593829
---

> **原文标题**：记录一次hexo及butterfly版本更新
> **作者 / 博客**：R1ck Liu（[R1ck's Portal](https://rickliu.com/)）
> **原文链接**：<https://rickliu.com/posts/4a2dc63ff98e>
> **发布日期**：2024-02-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

最近放假闲来无事，想着更新一下博客使用的hexo和butterfly版本

不改不知道，先前在原版主题上做的一些魔改已经让更新版本不再是替换文件那么简单了

所以在本文中我打算记录一下这次版本更新的一些经验，并记录一下我做的一些魔改，方便下次版本更新时查阅

## 准备新版框架

### 安装新版nodejs

升级nodejs的无脑方法即**卸载重装**，因为这台电脑的环境中没有装太多nodejs的包，所以卸载起来没有太大心理压力

nodejs重装步骤

1. Win菜单中搜索`Uninstall Node.js`卸载程序，**运行卸载程序**。

   ![](./images/01.webp)
2. 删除`C:\Users\用户名\AppData\Local\`目录下的`npm-cache`
3. 在[nodejs官网](https://nodejs.cn/download/)下载最新版安装包

   ![](./images/02.webp)
4. 双击下载的msi文件，安装新版nodejs

   ![](./images/03.png)

   这一步不需要勾选安装必要工具
5. 查看是否已自动配置环境变量

   ![](./images/04.webp)
6. 更改缓存及安装包的存放位置

   在安装目录下新建两个文件夹`node_global`和`node_cache`

   在**管理员身份下**打开cmd命令窗口，输入下面两条指令

   ```shell
   npm config set prefix "D:\nodejs\node_global"
   npm config set cache "D:\nodejs\node_cache"
   ```

   ![](./images/05.webp)
7. **新建环境变量**

   在`node_global`目录下新建`node_modules`文件夹

   在`系统变量`中新建下面这条

   变量名：`NODE_PATH`

   变量值：`D:\nodejs\node_global\node_modules`

   编辑`用户变量`中的`Path`，将默认的 C 盘下 `AppData\Roaming\npm` 修改成 `node_global`的路径

   在`系统变量`的`Path`中新增`%NODE_PATH%`

   ![](./images/06.webp)
8. 执行`node -v`查看版本

   ![](./images/07.png)

### 安装新版hexo

在我们存放更新后博客文件的目录下，鼠标右键打开 Git Bush Here，输入npm命令安装Hexo：

```bash
npm install -g hexo-cli
```

![](./images/08.png)

安装完后，我们可以在`nodejs\node_global\node_modules`目录下找到安装的`hexo-cli`

![](./images/09.png)

执行`hexo init`命令初始化博客

我们执行经典的hexo三件套来测试当前框架是否可用

```bash
hexo cl
hexo g
hexo s
```

网页显示正常，说明安装的hexo包可用

![](./images/10.webp)

### 安装新版butterfly

进入themes目录，克隆butterfly主题的仓库下的稳定版本

```bash
git clone -b master https://github.com/jerryc127/hexo-theme-butterfly.git themes/butterfly
```

将butterfly主题的`_config.yml`文件复制到博客根目录，改名为`_config.butterfly.yml`

在根目录的`_config.yml`配置文件中将主题切换为butterfly

```yaml
# Extensions
## Plugins: https://hexo.io/plugins/
## Themes: https://hexo.io/themes/
theme: butterfly
```

重新执行hexo三件套，验证网站是否切换到butterfly主题

![](./images/11.png)

可以看到此时执行hexo指令时会显示当前butterfly版本`4.12.0`

安装`pug`和`stylus`渲染器

```bash
npm install hexo-renderer-pug hexo-renderer-stylus --save
```

![](./images/12.webp)

安装成功！

## 修改ymal配置文件

vscode自带的文件对比功能非常直观，所以我们可以利用它来修改更新后的博客配置文件

![](./images/13.webp)

右键新`_config.yml`文件，点击**选择已进行比较**

右键原`_config.yml`文件，点击**与已选项目进行比较**

![](./images/14.webp)

这样我们就能直观的看到原来的配置文件修改了哪些地方，而哪些地方是新版本增加的功能

同样的，我们还需要用这种方法比较`_config.butterfly.yml`配置文件

## 安装依赖包

1. 安装`share.js`分享功能

   ```bash
   npm install social-share.js
   ```
2. 安装`Aplayer`音乐插件

   ```bash
   npm install --save hexo-tag-aplayer
   npm install aplayer --save
   ```
3. 安装图片管理插件

   ```bash
   npm install hexo-asset-img --save
   ```
4. 安装live2d插件

   ```bash
   npm install --save hexo-helper-live2d
   ```

   复制原博客的`live2d_models`文件夹到新博客的根目录下
5. 修改默认的 markdown 渲染引擎來实现 MathJax 的效果

   ```bash
   npm uninstall hexo-renderer-marked --save
   npm install hexo-renderer-kramed --save
   ```
6. 安装本地搜索插件

   ```bash
   npm install --save hexo-generator-search
   ```
7. 安装git部署插件

   ```bash
   npm install hexo-deployer-git --save
   ```
8. 安装字数统计插件

   ```bash
   npm install hexo-wordcount --save
   ```

## 复制源文件

将原博客`source`目录下的文件复制到新目录的相同位置

将原博客`themes/butterfly/source/img`下的图标等图片复制到新目录中

将原博客`themes/butterfly/source/js`下的魔改文件复制到新目录中

将原博客`themes/butterfly/source/css`下的`_custom`文件夹复制到新目录中

修改`themes/butterfly/source/css/index.styl`

添加下面的代码

```stylus
@import '_custom/**/*.css'
```

## 重新魔改

### 直达底部按钮

`butterfly/layout/includes/rightside.pug`文件

代码末尾添加

```
button#go-down(type="button" title="直达底部" onclick="btf.scrollToDest(document.body.scrollHeight, 500)")
  i.fas.fa-arrow-down
```

### 顶部波浪

`butterfly/layout/includes/header/index.pug`文件

代码的37行后添加如下代码

```
section.main-hero-waves-area.waves-area
  svg.waves-svg(xmlns='http://www.w3.org/2000/svg', xlink='http://www.w3.org/1999/xlink', viewBox='0 24 150 28', preserveAspectRatio='none', shape-rendering='auto')
    defs
      path#gentle-wave(d='M -160 44 c 30 0 58 -18 88 -18 s 58 18 88 18 s 58 -18 88 -18 s 58 18 88 18 v 44 h -352 Z')
    g.parallax
        use(href='#gentle-wave', x='48', y='0')
        use(href='#gentle-wave', x='48', y='3')
        use(href='#gentle-wave', x='48', y='5')
        use(href='#gentle-wave', x='48', y='7')
```

![](./images/15.webp)

### 外挂标签

#### checkbox

将原博客`themes/butterfly/scripts/tag`目录下的`checkbox.js`文件复制到新目录的相同位置

将原博客`themes/butterfly/source/css/tags`目录下的`checkbox.styl`文件复制到新目录的相同位置

标签语法配置参数样式预览示例源码

```markdown
{% checkbox 样式参数（可选）, 文本（支持简单md） %}
```

1. 样式: plus, minus, times
2. 颜色: red,yellow,green,cyan,blue,gray
3. 选中状态: checked

纯文本测试

支持简单的 [markdown](https://guides.github.com/features/mastering-markdown/) 语法

支持自定义颜色

绿色 + 默认选中

黄色 + 默认选中

青色 + 默认选中

蓝色 + 默认选中

增加

减少

叉

```markdown
{% checkbox 纯文本测试 %}
{% checkbox checked, 支持简单的 [markdown](https://guides.github.com/features/mastering-markdown/) 语法 %}
{% checkbox red, 支持自定义颜色 %}
{% checkbox green checked, 绿色 + 默认选中 %}
{% checkbox yellow checked, 黄色 + 默认选中 %}
{% checkbox cyan checked, 青色 + 默认选中 %}
{% checkbox blue checked, 蓝色 + 默认选中 %}
{% checkbox plus green checked, 增加 %}
{% checkbox minus yellow checked, 减少 %}
{% checkbox times red checked, 叉 %}
```

#### 气泡注释

将原博客`themes/butterfly/scripts/tag`目录下的`bubble.js`文件复制到新目录的相同位置

将原博客`themes/butterfly/source/css/tags`目录下的`bubble.styl`文件复制到新目录的相同位置

标签语法配置参数示例源码

```markdown
{% bubble [content] , [notation] ,[background-color] %}
```

`content`: 注释词汇
`notation`: 悬停显示的注解内容
`background-color`: 可选，气泡背景色。默认为“#71a4e3”

```markdown
自注意力机制（Self-Attention Mechanism）是一种在处理{% bubble 序列数据, "由一系列按特定顺序排列的元素组成的数据，如文本、时间序列等。","#ec5830" %}时尤为重要的技术。它通过计算序列中每个元素与其他所有元素之间的相关性，来捕捉{% bubble 全局依赖关系, "序列中任意两个元素之间的依赖关系，而不仅限于相邻元素。","#1db675" %}。这种机制最早在Transformer模型中引入，并在自然语言处理（NLP）任务中表现出色。具体而言，自注意力机制通过计算{% bubble 查询（Query）、键（Key）和值（Value）, "用于计算注意力权重的三个向量，分别表示输入序列中每个元素的特征。","#de4489" %}之间的点积，来生成注意力权重（Attention Weights），并据此对输入序列进行加权求和，从而得到输出表示。这种机制的一个显著优点是可以并行计算，极大地提升了处理长序列的效率。
```

**示例**如下：

自注意力机制（Self-Attention Mechanism）是一种在处理序列数据 由一系列按特定顺序排列的元素组成的数据，如文本、时间序列等。时尤为重要的技术。它通过计算序列中每个元素与其他所有元素之间的相关性，来捕捉全局依赖关系 序列中任意两个元素之间的依赖关系，而不仅限于相邻元素。。这种机制最早在Transformer模型中引入，并在自然语言处理（NLP）任务中表现出色。具体而言，自注意力机制通过计算查询（Query）、键（Key）和值（Value） 用于计算注意力权重的三个向量，分别表示输入序列中每个元素的特征。之间的点积，来生成注意力权重（Attention Weights），并据此对输入序列进行加权求和，从而得到输出表示。这种机制的一个显著优点是可以并行计算，极大地提升了处理长序列的效率。

### 关于页面

将原博客`themes/butterfly/layout/includes/page`目录下的`about.pug`文件复制到新目录的相同位置

修改`themes/butterfly/layout`目录下的`page.pug`文件，在合适位置添加如下代码

```bash
when 'about'
	include includes/page/about.pug
```

### 装备页面

将原博客`themes/butterfly/layout/includes/page`目录下的`equipment.pug`文件复制到新目录的相同位置

修改`themes/butterfly/layout`目录下的`page.pug`文件，在合适位置添加如下代码

```bash
when 'equipment'
	include includes/page/equipment.pug
```

### 自定义页面宽度

具体可以参考之前写的下面这篇文章

[![butterfly主题修改单页的背景及宽度](https://r1ck-blog.oss-cn-shenzhen.aliyuncs.com/2023-8-5-cover.png)

butterfly主题修改单页的背景及宽度

在_config.yml中新增pages_width项](https://rickliu.com/posts/17fd4e606351/ "butterfly主题修改单页的背景及宽度")
