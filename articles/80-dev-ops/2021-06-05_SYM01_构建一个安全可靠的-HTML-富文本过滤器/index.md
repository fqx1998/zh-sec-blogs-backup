---
title: 构建一个安全可靠的 HTML 富文本过滤器
author: SYM01
blog_name: SYM01
blog_url: https://sym01.com/
source_url: https://sym01.com/posts/2021/how-to-make-a-secure-html-filter
published_at: '2021-06-05'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Golang
- HTML
- Filter
summary: 0x00 前言 许久以前接到一个需求，实现一个 HTML 富文本过滤的基础库。这个需求在其它语言实现中有许多久经考验的开源库，比如 NodeJS 有 DOMPurify ，但在 Go 中却异常尴尬，没有一个合适的、久经考验的
  HTML 富文本过滤库。即使运气好找到了一个，也很难保证这个库是安全可靠的。思来想去，还是决定...
license: 版权归原作者所有
content_hash: sha256:3a0d383b4de42ca2a175127919398b1c949456c9bc75ac26d14a838cc4d65312
---

> **原文标题**：构建一个安全可靠的 HTML 富文本过滤器
> **作者 / 博客**：SYM01（[SYM01](https://sym01.com/)）
> **原文链接**：<https://sym01.com/posts/2021/how-to-make-a-secure-html-filter>
> **发布日期**：2021-06-05 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x00 前言

许久以前接到一个需求，实现一个 HTML 富文本过滤的基础库。这个需求在其它语言实现中有许多久经考验的开源库，比如 NodeJS 有 [DOMPurify](https://github.com/cure53/DOMPurify) ，但在 Go 中却异常尴尬，没有一个合适的、久经考验的 HTML 富文本过滤库。即使运气好找到了一个，也很难保证这个库是安全可靠的。思来想去，还是决定自己做一套性能扛得住、安全可靠的 Go 语言实现。

其实[相关代码](https://github.com/SYM01/htmlsanitizer)在 2020 年的时候就已经完成，但一直没有介绍其实现。好在最近开启的 **躺平模式** ，终于可以唠一唠这个东西是怎么实现的了。

## 0x01 原理

咱们的目标是做一套性能扛得住、安全可靠的 Go 语言实现，其核心关键词是`性能`和`安全`：

- 处于`安全`考虑，这里不能轻易地使用第三方的 DOM 解析库（毕竟也不知道靠不靠谱），最为稳妥的办法是做一个 HTML 的最小语义支持，不管输入如何，这个库只支持它认为正常的HTML 语法。
- 要满足`性能`需求，算法复杂度不宜太高，最好是线性扫描

所以最终决定使用 [DFA（确定有限状态自动机）](https://zh.wikipedia.org/wiki/%E7%A1%AE%E5%AE%9A%E6%9C%89%E9%99%90%E7%8A%B6%E6%80%81%E8%87%AA%E5%8A%A8%E6%9C%BA) 从 0 构建一个 HTML 解析器。

> 提到 DFA 有些同学可能会一头雾水，但提到正则表达式大家可能会相对熟悉一点。一个正则表达式，可能是一个 DFA，也有可能是一个 [NFA（非确定有限状态自动机）](https://zh.wikipedia.org/wiki/%E9%9D%9E%E7%A1%AE%E5%AE%9A%E6%9C%89%E9%99%90%E7%8A%B6%E6%80%81%E8%87%AA%E5%8A%A8%E6%9C%BA)。比如
>
> - `a*ab` 这个正则表达式是一个 NFA
> - `a+b` 这个正则表达式则是一个 DFA
>
> 很明显，上面两个正则表达式是等价的，NFA 是可以和 DFA 互转的。

实现具体的 DFA 之前，我们需要先把整个状态机的实现勾勒出来，避免写代码的时候一头雾水。因此，我们按照设想的 “HTML 的最小语义支持”，画了下面这张状态图。

[![HTML 解析过程的 DFA 源文件](./images/01.svg)](./html-filter.svg)

HTML 解析过程的 DFA [源文件](./html-filter.gv)

> 实际上 ETAG_END、TAG_END、NORMAL 是同一种状态，但为了实现方便，这里拆成了三种状态

## 0x02 实现

### 安全标签+安全属性

状态机画出来后，还需要总结出所有的安全标签+安全属性。安全标签这个概念比较好理解，类似与 `<script>` 这种可以造成 XSS 的标签，肯定不属于安全标签。类似的，`onerror` 这类属性，肯定也不属于安全属性。最终我们梳理出了这么一份[安全标签+安全属性列表](https://github.com/SYM01/htmlsanitizer/blob/ba260fbd09d62fb76ca02de647ec9e3aa4e3c545/tags.go#L134-L222)。

在白名单中，我们还将安全属性的定义划分为两种，一种是普通属性（Attr），如 `colspan`, `rowspan` 这种人畜无害的属性；另外一种则是 URL 属性（URLAttr），如 `src`, `href` 这种在特定场景下有危害的场景。

一个实际的例子如下，这种情况下是有 XSS 问题的。

```html
<a href="jav&#x09;ascript:alert('XSS');">Click Me!</a>
```

因此，这类 URL 属性（URLAttr）需要进行特殊处理。 目前的默认的处理机制为，对这些 URL 进行解析，一旦解析失败，或者解析后的 schema 不为 http / https ，则认为存在问题，不予输出。

### 状态机实现

安全标签+安全属性列表、状态机就绪后，实现上就相对粗暴简单了，使用一个 swtich 语句完成状态间的转移即可，如下面的代码片段所示（[完整代码](https://github.com/SYM01/htmlsanitizer/blob/ba260fbd09d62fb76ca02de647ec9e3aa4e3c545/dfa.go#L141-L187)）：

```go
func (w *writer) Write(p []byte) (n int, err error) {
	// reset data
	w.data = p
	w.off = 0

	for err == nil && w.off < len(p) {
		switch w.state {
		case sNORMAL:
			err = w.sNORMAL()
		case sLTSIGN:
			err = w.sLTSIGN()
		case sTAGNAME:
			err = w.sTAGNAME()
		// ...
		case sATTRNAME:
			err = w.sATTRNAME()
		// ...
		case sATTRVAL:
			err = w.sATTRVAL()
		case sVALSPACE:
			err = w.sVALSPACE()
		case sATTRQVAL:
			err = w.sATTRQVAL()
		// ...
		default:
			panic("unknown state")
		}
	}

	n = w.off
	return
}
```

这里有3个状态的处理非常重要，分别为 `w.sTAGNAME()`、 `w.sATTRVAL()` 和 `w.sATTRQVAL()` 。

#### `w.sTAGNAME()`

用于处理标签名，比如 `<a>` 这种。在完成一个标签的识别后，需要校验这个标签名是否为安全标签，否则干掉。

#### `w.sATTRVAL()` 和 `w.sATTRQVAL()`

这两个状态处理函数的作用非常类似，唯一的区别是前者用于处理不带引号的属性值，如`<a href=xxx>`这种。因此将两者放在一起讨论。

之所以说这两个状态处理函数非常重要，是因为属性值可能是一个 URL ，[如上文讨论的 case](#tags-and-attrs)。 因此，这两个状态处理函数**必须**校验当前属性是否为 URL 属性（URLAttr），如是，则必须调用 URL 校验函数，对该 URL 进行校验，校验失败则不输出。

### 可靠性

可靠性是必须要保证的。因此，这个库补充了若干种测试用例，将测试用例覆盖度提升到了 [96+%](https://app.codecov.io/gh/SYM01/htmlsanitizer) 。

## 0x03 总结

目前基于 DFA 实现的 HTML 富文本过滤器已经发布 [v1.0.1](https://github.com/SYM01/htmlsanitizer) 版本，测试用例覆盖度也足够满足生产环境的使用要求，欢迎找茬、打脸、绕过。
