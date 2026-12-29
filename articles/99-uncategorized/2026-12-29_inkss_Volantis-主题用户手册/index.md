---
title: Volantis 主题用户手册
author: inkss
blog_name: 枋柚梓博客
blog_url: https://inkss.cn/
source_url: https://inkss.cn/page/notes/001-Volantis%E4%B8%BB%E9%A2%98%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.html
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 枋柚梓
- Inkss
- Hexo
- 技术博客
- 智能家居
summary: Volantis 主题用户手册，枋柚梓的个人博客分享，涵盖 Front-matter 字段说明、标签插件用法、表情包代码等内容，详解主题使用方法，帮助用户快速上手 Volantis 主题搭建博客。
license: 版权归原作者所有（原站含 noarchive）
content_hash: sha256:18f43ad9f65482481c6e5371890d056914b9f0907a34e74d76d90063274f2d99
---

> **原文标题**：Volantis 主题用户手册
> **作者 / 博客**：inkss（[枋柚梓博客](https://inkss.cn/)）
> **原文链接**：<https://inkss.cn/page/notes/001-Volantis%E4%B8%BB%E9%A2%98%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C.html>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 一、Front-matter

front-matter

| 字段 | 含义 | 值类型 | 值 | 备注 |
| --- | --- | --- | --- | --- |
| layout | 页面布局模版 | String | post / page / docs / friends | 页面布局类型 |
| title | 页面标题 | String | - |  |
| date | 创建时间 | Date | 文件创建时间 |  |
| updated | 更新日期 | Date | 文件修改时间 |  |
| author | 作者ID | String | - | 对应 _data/author.yaml 中的作者 |
| categories | 分类 | String/Array | - |  |
| tags | 标签 | Array | - |  |
| description | 文章摘要 | String | - | 用于 SEO |
| keywords | 文章关键词 | String | - | 用于 SEO |
| excerpt | 摘要 | String | - | 手动指定摘要 |
| link | 外部文章网址 | String | - | 设置后页面自动跳转 |
| headimg | 文章头图 | url | - | 详情页显示头图，列表页显示头图 |
| headimg_overlay | 列表页头图叠加层 | Bool | false | 需 headimg 存在，标题浮在头图上 |
| headimg_display | 详情页头图显示 | Bool | - | true 强制显示 / false 强制隐藏 / 未设置 默认逻辑 |
| title_display | 详情页标题显示 | Bool | - | true 强制显示 / false 强制隐藏 / 未设置 默认逻辑 |
| background | 背景图 | String | - | 文章页背景图 |
| top_meta | 顶部元信息 | Array/Bool | true / false / [] | false 隐藏 / true 默认 / [items] 自定义 |
| bottom_meta | 底部元信息 | Array/Bool | true / false / [] | false 隐藏 / true 默认 / [items] 自定义 |
| comments | 是否显示评论 | Bool | true |  |
| archive | 是否归档 | Bool | true | 是否出现在归档页，Post 类型 |
| sidebar | 页面侧边栏 | Bool/Array | sidebar.for_page/for_post | 手动指定侧边栏 |
| toc | 是否显示目录 | Bool | true |  |
| mathjax | 是否渲染公式 | Bool | false |  |
| pin | 是否置顶 | Bool | false |  |
| indent | 是否首行缩进 | Bool | false | 自定义修改：缩进 2 字符 |
| icons | 图标 | Array | [] | 显示在归档页 |
| references | 参考资料 | Array | - | {title: xxx, url: xxx} |
| copyright | 文章版权 | Object/Bool | - | type/author/ref |
| hidden | 是否隐藏文章 | Bool | false | 基于插件支持 |
| http451 | 区域化规则 | Bool | false | 不适宜在境内开放的文章 |
| robots | Robots 标签 | String | - | 页面级 robots meta 标签 |
| encrypt | 文章加密 | Bool | false | 需要配合 password 使用 |
| password | 加密密码 | String | - | 文章加密密码 |
| group | 文档分组 | String | - | docs 布局的前后导航分组 |
| order | 文档排序 | Number | - | docs 布局的排序序号 |

新建文章模板

```yml
title: 文章名称
title_display:       # 详情页标题显示：true 强制显示 / false 强制隐藏 / 未设置 默认逻辑
toc: true            # 是否生成目录
indent: true         # 是否首行缩进
comments: true       # 是否允许评论
archive: true        # 是否显示在归档
mathjax: false       # 是否渲染公式
pin: false           # 是否首页置顶
top_meta: false      # 是否显示顶部信息
bottom_meta: false   # 是否显示尾部信息
http451: false       # 是否仅允许境外查阅文章
sidebar: [toc]       # 指定侧边栏
hidden: false        # 是否隐藏文章：列表、归档、RSS 等位置
tag:
  - 标签一
  - 标签二
categories: 分组
keywords: 文章关键词
date: 2021-13-13 00:00
updated: 2021-13-13 00:00
description: 文章摘要
icons: [fas fa-fire red, far fa-star green]
background: https://文章背景图
headimg: https://文章头图
headimg_overlay: false  # 列表页头图叠加层（需 headimg）
headimg_display:        # 详情页头图显示：true 强制显示 / false 强制隐藏 / 未设置 默认逻辑
references:
  - title: 参考资料名称
    url: https://参考资料地址
copyright:
  type: type1           # 当前文章版权声明类型
  author: 本文作者
  ref:
    title: 原文出处 - 标题
    url: https://原文出处 - 链接
```

## 二、标签插件

### 1. 行内标签

text

- 效果
- 源码

带 下划线 的文本；带着重号的文本；带波浪线的文本；带 ~~删除线~~ 的文本

键盘样式的文本：`⌘` + `D`

密码样式的文本：这里没有验证码

密文样式的文本：这里没有验证码

```md
带 {% u 下划线 %} 的文本；带 {% emp 着重号 %} 的文本；带 {% wavy 波浪线 %} 的文本；带 {% del 删除线 %} 的文本

键盘样式的文本：{% kbd ⌘ %} + {% kbd D %}

密码样式的文本：{% psw 这里没有验证码 %}

密文样式的文本：{% bb 真的没有啊喵, 这里没有验证码 %}
```

span

- 效果
- 源码
- 参数

各种颜色的标签，包括：红色、黄色、绿色、青色、蓝色、灰色。

超大号文字：

Volantis

A Wonderful Theme for Hexo

```md
各种颜色的标签，包括：{% span red, 红色 %}、{% span yellow, 黄色 %}、{% span green, 绿色 %}、{% span cyan, 青色 %}、{% span blue, 蓝色 %}、{% span gray, 灰色 %}。

超大号文字：

{% span center logo large, Volantis %}

{% span center small, A Wonderful Theme for Hexo %}

```

| 属性 | 可选值 |
| --- | --- |
| 字体 | `logo`, `code` |
| 颜色 | `red`, `yellow`, `green`, `cyan`, `blue`, `gray` |
| 大小 | `small`, `h4`, `h3`, `h2`, `h1`, `large`, `huge`, `ultra` |
| 对齐方向 | `left`, `center`, `right` |

p

- 效果
- 源码
- 参数
- 额外

Volantis

A Wonderful Theme for Hexo

```md
{% p center logo large, Volantis %}
{% p center small, A Wonderful Theme for Hexo %}
```

“与 span 参数相同”

*Volantis 主题用户手册 自用*

```markdown
<p class="p center logo large"><em>Volantis 主题用户手册 <sup>自用</sup></em></p>
```

### 2. 增强功能

#### 时间线 timeline

timeline

- 效果
- 源码
- 额外

时间线标题（可选）

时间节点（标题）

正文内容

时间节点（标题）

正文内容

```md
{% timeline 时间线标题（可选） %}

{% timenode 时间节点（标题） %}

正文内容

{% endtimenode %}

{% timenode 时间节点（标题） %}

正文内容

{% endtimenode %}

{% endtimeline %}
```

一个自制时间线（标题可选）

- 2021/13/32 巴啦啦小魔仙。
- 2021/13/16 好好学习，天天向上。
- 2021/13/15 风声雨声读书声声声入耳，国事家事天下事事事关心。
- 2021/13/10 楼主以屎，有事烧纸。
- 2021/13/08 那么就可以有星期八了。
- 2021/13/01 是的没错，这里是 13 月。
- 这里是时间线的起点~

```md
{% timelines '一个自制时间线（标题可选）' %}

{% timenodes %} 2021/13/32 巴啦啦小魔仙。{% endtimenodes %}
{% timenodes %} 2021/13/16 好好学习，天天向上。 {% endtimenodes %}
{% timenodes %} 2021/13/15 风声雨声读书声声声入耳，国事家事天下事事事关心。 {% endtimenodes %}
{% timenodes %} 2021/13/10 楼主以屎，有事烧纸。 {% endtimenodes %}
{% timenodes %} 2021/13/08 那么就可以有星期八了。 {% endtimenodes %}
{% timenodes %} 2021/13/01 是的没错，这里是 13 月。 {% endtimenodes %}
{% timenodes %}这里是时间线的起点~{% endtimenodes %}

{% endtimelines %}
```

#### 引用块 note/blocknote

note/blocknote

- 效果

*blocknote* 比 *note* 多出了显示标题的能力

**《寻隐者不遇》**

松下问童子，言师采药去。
只在此山中，云深不知处。

#### 按钮 btn/btns/cell

btn/btns/cell

- 效果
- 源码

[/page/friends/](友链页面)

[友链](/page/friends/)[关于](/page/about/)[归档](/archives/)[标签](/tags/)

```md
{% btn /page/friends/, 友链页面, feather link %}

{% btns rounded grid4 %}
{% cell 友链, /page/friends/, feather link %}
{% cell 关于, /page/about/, feather user %}
{% cell 归档, /archives/, feather archive %}
{% cell 标签, /tags/, feather tag %}
{% endbtns %}
```

## 三、表情包

emoji

| 代码 | 效果 | 代码 | 效果 | 代码 | 效果 |
| --- | --- | --- | --- | --- | --- |
| `{% emoji youling %}` | 幽灵 | `{% emoji bizui %}` | 闭嘴 | `{% emoji baiyan %}` | 白眼 |
| `{% emoji aixin %}` | 爱心 | `{% emoji dajing %}` | 大惊 | `{% emoji ziya %}` | 呲牙 |
| `{% emoji daxiao %}` | 大笑 | `{% emoji esi %}` | 饿死 | `{% emoji fadai %}` | 发呆 |
| `{% emoji fankun %}` | 犯困 | `{% emoji ganga %}` | 尴尬 | `{% emoji fennu %}` | 愤怒 |
| `{% emoji hanyan %}` | 汗颜 | `{% emoji guaiwu %}` | 怪物 | `{% emoji haochi %}` | 好吃 |
| `{% emoji emo %}` | 恶魔 | `{% emoji renzhe %}` | 忍者 | `{% emoji jingya %}` | 惊讶 |
| `{% emoji kaixin %}` | 开心 | `{% emoji lengku %}` | 冷酷 | `{% emoji danao %}` | 大闹 |
| `{% emoji feiwen %}` | 飞吻 | `{% emoji liulei %}` | 流泪 | `{% emoji mengbi %}` | 懵逼 |
| `{% emoji bianbian %}` | 便便 | `{% emoji nanguo %}` | 难过 | `{% emoji shuizhuo %}` | 睡着 |
| `{% emoji xiaochulei %}` | 笑哭 | `{% emoji jingkong %}` | 惊恐 | `{% emoji santiaoxian %}` | 尴尬 |
| `{% emoji tiaopi %}` | 调皮 | `{% emoji ganmao %}` | 感冒 | `{% emoji wuliao %}` | 无聊 |
| `{% emoji fankun1 %}` | 犯困 | `{% emoji xieyan %}` | 斜眼 | `{% emoji xiasi %}` | 吓死 |
| `{% emoji xiaolian %}` | 笑脸 | `{% emoji huaixiao %}` | 坏笑 | `{% emoji shengqi %}` | 生气 |
| `{% emoji liuhan %}` | 流汗 | `{% emoji outu %}` | 呕吐 | `{% emoji keshui %}` | 瞌睡 |
| `{% emoji tianshi %}` | 天使 | `{% emoji xianwen %}` | 献吻 | `{% emoji yiwen %}` | 疑问 |
| `{% emoji shimo %}` | 什么 | `{% emoji dianzan %}` | 点赞 | `{% emoji biti %}` | 鼻涕 |
| `{% emoji fendou %}` | 奋斗 | `{% emoji huqi %}` | 呼气 | `{% emoji kulou %}` | 骷髅 |
| `{% emoji tanchi %}` | 贪吃 | `{% emoji shuixing %}` | 睡醒 | `{% emoji aini %}` | 爱你 |
| `{% emoji aixin1 %}` | 爱心 | `{% emoji zhadan %}` | 炸弹 | `{% emoji xinsui %}` | 心碎 |
| `{% emoji maren %}` | 骂人 | `{% emoji zhutou %}` | 猪头 | `{% emoji qie %}` | 企鹅 |
| `{% emoji shoushang %}` | 受伤 | `{% emoji jingsong %}` | 惊悚 | `{% emoji taoyan %}` | 讨厌 |
| `{% emoji mianwubiaoqing %}` | 面无表情 | `{% emoji bushufu %}` | 不舒服 | `{% emoji ku %}` | 酷 |
| `{% emoji xiaodiaodaya %}` | 笑掉大牙 | `{% emoji yousiliao %}` | 又死了 | `{% emoji yun %}` | 晕 |
| `{% emoji siliao %}` | 去死了 | `{% emoji liubixie %}` | 流鼻血 | `{% emoji xiong %}` | 凶 |
| `{% emoji taoyan1 %}` | 讨厌啦 | `{% emoji en %}` | 恩 | `{% emoji leng %}` | 冷 |
| `{% emoji xingxingyan %}` | 星星眼 | `{% emoji a %}` | 啊 | `{% emoji liukoushui %}` | 流口水 |

节日系列

| 代码 | 效果 | 代码 | 效果 |
| --- | --- | --- | --- |
| `{% emoji jr-chunjie %}` | 春节 | `{% emoji jr-chuxiye %}` | 除夕夜 |
| `{% emoji jr-shengdanjie %}` | 圣诞节 | `{% emoji jr-pinganye %}` | 平安夜 |
| `{% emoji jr-ganenjie %}` | 感恩节 | `{% emoji jr-wanshengjie %}` | 万圣节 |
| `{% emoji jr-shuangshiyi %}` | 双十一 | `{% emoji jr-zhongyangjie %}` | 重阳节 |
| `{% emoji jr-zhongqiujie %}` | 中秋节 | `{% emoji jr-jiaoshijie %}` | 教师节 |
| `{% emoji jr-qixi %}` | 七夕 | `{% emoji jr-fuqinjie %}` | 父亲节 |
| `{% emoji jr-duanwujie %}` | 端午节 | `{% emoji jr-ertongjie %}` | 儿童节 |
| `{% emoji jr-muqinjie %}` | 母亲节 | `{% emoji jr-qingnianjie %}` | 青年节 |
| `{% emoji jr-315 %}` | 315 | `{% emoji jr-funvjie %}` | 妇女节 |
| `{% emoji jr-qingrenjie %}` | 情人节 | `{% emoji jr-labajie %}` | 腊八节 |
| `{% emoji jr-yuanxiaojie %}` | 元宵节 | `{% emoji jr-laodongjie %}` | 劳动节 |
| `{% emoji jr-qingmingjie %}` | 清明节 |  |  |

图片

| 代码 | 效果 | 代码 | 效果 |
| --- | --- | --- | --- |
| `{% emoji family-exam %}` |  | `{% emoji family-clapperboard %}` |  |
| `{% emoji family-feedingBottle %}` |  | `{% emoji family-bicycle %}` |  |
