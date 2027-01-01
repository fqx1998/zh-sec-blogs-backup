---
title: '[XSSI]动态JS劫持用户信息'
author: gh0st
blog_name: Chen's Blog
blog_url: https://gh0st.cn/
source_url: https://gh0st.cn/archives/2020-01-08/3
published_at: '2020-01-08'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- 动态JS劫持用户信息
summary: 动态JS劫持用户信息
license: 版权归原作者所有
content_hash: sha256:cc560c903e30a7b1da3be7a5901c97d253661b2d48e8972bd17b9347402e7779
---

> **原文标题**：[XSSI]动态JS劫持用户信息
> **作者 / 博客**：gh0st（[Chen's Blog](https://gh0st.cn/)）
> **原文链接**：<https://gh0st.cn/archives/2020-01-08/3>
> **发布日期**：2020-01-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

January 8, 2020

> **免责声明**
>  本文仅用于技术分享与学习交流，文中涉及的技术、工具及思路仅供安全研究与合法授权测试使用。
>  任何个人或组织不得将本文内容用于非法用途，因滥用本文信息所产生的一切后果由使用者自行承担，笔者不承担任何直接或间接责任。
>  如需转载或引用，请注明出处并保持文章完整性，未经许可不得用于商业用途。

# 动态JS劫持用户信息

**Webpack+JSONP劫持**

作者：key

注：本文已对敏感信息脱敏化，如有雷同纯属巧合。

## 前言

在做测试的时候发现一个请求：

```http
POST /user/getUserInfo HTTP/1.1
Host: xxxxx
Cookie: xxxx

ticket=xxxxx
```

其对应返回的信息包含了我本身用户的敏感信息：手机号、姓名、邮箱…

通过BurpSuite的插件`Logger++`搜索发现该`ticket`值居然出现在了JS文件中：

![-w699](./images/01.webp)

## 确定漏洞

通过测试我发现以上所述请求中的`Cookie`为无效请求头，后端不对齐校验，但对`ticket`校验，也就说明此处的`ticket`代表了获取用户信息的关键参数，换种说法：**当你知道用户的`ticket`参数即可获取该用户信息**。

## 判断JS动静态

当我在`Logger++插件`搜索到`ticket值`存在JS文件内容时，我的第一想法就是这个JS文件为动态类型，其文件内容跟随用户凭证字段的变化而变化。

测试：删除Cookie字段，结果：`ticket`参数值消失，由此可以判断该JS内容为动态类型。

再尝试将测试账户A的Cookie字段内容替换为测试账户B的Cookie字段内容，结果：`ticket`参数值变为测试账户B用户的对应值，由此可以判断该JS文件路径是固定的，并不是动态路径。

## Webpack+JSONP劫持

已知JS文件路径为：`https://website/app.xxxxx.js`

查看其文件内容发现其被Webpack打包过：

![-w143](./images/02.webp)

那么我们想要劫持这个JS文件内容其实就可以使用JSONP的PoC代码（因为这段JS文件内容就是`自定义函数+传入参数`）：

```javascript
<script>
function webpackJsonp(data) {
	alert(data)
}
</script>
<script src="https://website/app.xxxxx.js"></script>
```

但这样得不到我们想要的`ticket`值，简单的看了下JS代码，这段JS代码内容的格式是这样的：

webpackJsonp 函数传入两个参数：第一个参数毫无用处，第二个参数传入的值包含了我们想要的`ticket`值。

那以上代码就可以这样修改：

```javascript
<script>
function webpackJsonp(data, data1) {
	alert(data1)
}
</script>
<script src="https://website/app.xxxxx.js"></script>
```

但我们还是没得到我们想要的信息：

![-w517](./images/03.webp)

因为第二段参数传入的值还需要进行解析，我发现这段值内容就是一段JSON对象，而对象的每个属性都在定义一个函数：

![-w411](./images/04.webp)

寻找`ticket`所在函数位置，发现其在`jbTV: function...`内，知道了所在函数位置，PoC代码只需要这样进行构建：

```javascript
<script>
function webpackJsonp(data, data1) {
	alert(data1['jbTV'])
}
</script>
<script src="https://website/app.xxxxx.js"></script>
```

访问，成功获取：

![-w1239](./images/05.webp)

后面只需要稍微的加个正则就可以了～

## 攻击方式

用户登录状态，访问该漏洞页面，触发即可获取到`ticket`值，将该值带入以上所列请求中即可越权获取用户信息

# 结尾

心细一点，漏洞就在眼前，
