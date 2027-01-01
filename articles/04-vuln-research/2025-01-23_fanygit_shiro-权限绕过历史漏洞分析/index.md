---
title: shiro 权限绕过历史漏洞分析
author: fanygit
blog_name: Fan的小酒馆
blog_url: https://fanygit.github.io/
source_url: https://fanygit.github.io/2025/01/23/shiro%20%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E5%8E%86%E5%8F%B2%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90
published_at: '2025-01-23'
archived_at: '2027-01-02'
category: 04-vuln-research
tags:
- java代码审计
summary: 环境https://github.com/fanygit/SpringbootShiroDemo CVE-2016-6802影响版本 <= 1.3.1 漏洞利用的前提是需要配置server.servlet.context-path
  ShiroConfig配置 application.properties 1server...
license: 版权归原作者所有
content_hash: sha256:dffcb87a846e7dfccd1f50a39a0b760b23b7f2d97c1c85715e6a188751d9f2f4
---

> **原文标题**：shiro 权限绕过历史漏洞分析
> **作者 / 博客**：fanygit（[Fan的小酒馆](https://fanygit.github.io/)）
> **原文链接**：<https://fanygit.github.io/2025/01/23/shiro%20%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87%E5%8E%86%E5%8F%B2%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90>
> **发布日期**：2025-01-23 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 环境

<https://github.com/fanygit/SpringbootShiroDemo>

## CVE-2016-6802

影响版本 <= 1.3.1

漏洞利用的前提是需要配置`server.servlet.context-path`

ShiroConfig配置

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736759775537-1fa307c1-7bad-44f3-ac27-4e2698c9b926.png)

application.properties

```java
server.servlet.context-path=/fany
```

### 漏洞复现

正常访问，会重定向到登录页面

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736759994132-c2dc99ba-0f8d-4ca3-9b62-da29747af37d.png)

可使用`/a/../fany/admin/info`、`/./fany/admin/info` 、`/;/fany/admin/info`绕过

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736760049631-42cf3e21-42fe-4e6f-ae03-792e0e24547b.png)

### 漏洞分析

断点打在`org.apache.shiro.web.filter.mgt.PathMatchingFilterChainResolver#getChain`方法中，首先是获取过滤器链管理对象`FilterChainManager`，然后调用`this.getPathWithinApplication(request)`获取请求的URI

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736760370997-b1002cf2-3f1c-493d-b2c5-86be1813c519.png)

跟入后，在`org.apache.shiro.web.util.WebUtils#getPathWithinApplication`方法中，首先会调用`getContextPath`方法拿到`contextPath`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736760544680-bfa8bc02-7578-425c-a966-d29badbc2aae.png)

在`getContextPath`方法中，通过`getAttribute`获取默认为`null`，会通过`request.getContextPath()`获取

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736760663771-7331f2be-6712-4060-8375-a7f5b4eebcaf.png)

最终会进入到`org.apache.catalina.connector.Request#getContextPath` 中

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736760829502-e7797f5b-b84a-462d-aa37-39ca21b70d29.png)

接下来分段进行分析，这段代码的作用是去掉uri中开头多余的`/`，假设请求uri为`//api` 那么最终截取的就是`/api`, uri为`//api//info`，则是 `/api//info`

```java
if (!this.getContext().getAllowMultipleLeadingForwardSlashInPath()) {
    do {
        ++pos;
    } while(pos < uri.length() && uri.charAt(pos) == '/');

    --pos;
    uri = uri.substring(pos);
}
```

`lastSlash`默认为`0`，只有配置了`server.servlet.context-path`，`lastSlash`才会赋值，根据`/`的数量来赋值，这里配置了`/fany`，值就是是`1`，所以只会循环一次；这一块代码的作用是找到uri中第一个`/` 并返回下标 。

```java
char[] uriChars;
for(uriChars = uri.toCharArray(); lastSlash > 0; --lastSlash) {
    pos = this.nextSlash(uriChars, pos + 1);
    if (pos == -1) {
        break;
    }
}

private int nextSlash(char[] uri, int startPos) {
        int len = uri.length;

        for(int pos = startPos; pos < len; ++pos) {
            if (uri[pos] == '/') {
                return pos;
            }

            if (this.connector.getEncodedSolidusHandlingInternal() == EncodedSolidusHandling.DECODE && uri[pos] == '%' && pos + 2 < len && uri[pos + 1] == '2' && (uri[pos + 2] == 'f' || uri[pos + 2] == 'F')) {
                return pos;
            }
        }

        return -1;
    }
```

- this.removePathParameters(candidate) 是移除参数路径 `/path/to/resource;param=value` 变成 `/path/to/resource`
- UDecoder.URLDecode(candidate, this.connector.getURICharset()) url解码
- RequestUtil.normalize(candidate) 路径标准化
  - `//` → 替换为 `/`
  - `/./` → 移除
  - `/../` → 找到前一段路径并移除整个 `上一段路径 + /../`

```java
String candidate;
if (pos == -1) {
    candidate = uri;
} else {
    candidate = uri.substring(0, pos);
}

candidate = this.removePathParameters(candidate);
candidate = UDecoder.URLDecode(candidate, this.connector.getURICharset());
candidate = RequestUtil.normalize(candidate);
```

`canonicalContextPath` 通过 `this.getServletContext().getContextPath()`获取，值为配置的`ContextPath`。

这段代码是将被清洗过后的`全路径URI`与`ContextPath`进行匹配，匹配成功则将`match`置为true。没成功前则会以`/xx`为 一节进行增量匹配，如全路径`/aaa/bbb/ccc`，首先会拿`ContextPath`与`/aaa`匹配，没成功，会截取`/aaa/bbb`，在进行清洗，再次匹配，未成功则会截取`/aaa/bbb/ccc`，清洗，匹配，如此往复。

```java
boolean match;
for(match = canonicalContextPath.equals(candidate); !match && pos != -1; match = canonicalContextPath.equals(candidate)) {
    pos = this.nextSlash(uriChars, pos + 1);
    if (pos == -1) {
        candidate = uri;
    } else {
        candidate = uri.substring(0, pos);
    }

    candidate = this.removePathParameters(candidate);
    candidate = UDecoder.URLDecode(candidate, this.connector.getURICharset());
    candidate = RequestUtil.normalize(candidate);
}
```

最后，match 为 true，则截取`全路径URI` 到最后跟`canonicalContextPath`的值返回。

```java
 if (match) {
    return pos == -1 ? uri : uri.substring(0, pos);
} else {
    throw new IllegalStateException(sm.getString("coyoteRequest.getContextPath.ise", new Object[]{canonicalContextPath, uri}));
}
```

总结一下，`getContextPath`方法的作用是从`this.getRequestURI()`中截取`this.getServletContext().getContextPath()`获得的值，感觉怪怪的，为什么不直接获取呢，来看看chatgpt回答。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736775614964-d5d24e0e-aa4c-49ba-be3a-1338eb14e882.png)

看着有几分道理。

整个流程首先是`this.getRequestURI()`拿到全路径，去除`/`前多余的内容，截取第一段`/xxx`，通过`移除路径参数`、`URL解码`、`路径归一化`清洗，然后与`ContextPath`比较，相同则截取完整的未被清洗的`全路径`进行返回。

接下来回到`getPathWithinApplication`方法中，是通过`getContextPath`拿到路径，然后通过`getRequestUri`拿到被清洗过的路径

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736776017695-a565b67a-2f69-4170-948d-48fbaa6b7903.png)

`getRequestUri` 清洗后进行返回，传入`/aaa/bbb/ccc/../../../fany/admin/info`会变成`/fany/admin/info`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736776372884-f2a45fea-23c9-425b-a3c4-6c39f97b1789.png)

通过以上对`getContextPath`方法的分析，假设我们请求的路径是`/aaa/bbb/ccc/../../../fany/admin/info`，经过一系列处理后，那么最终返回的还是`/aaa/bbb/ccc/../../../fany/admin/info`路径。通过`StringUtils.startsWithIgnoreCase(requestUri, contextPath)`判断`requestUri`的前缀是否为`contextPath`，一致则会从`requestUri`截取对应的`getContextPath`长度进行返回，不一致则会返回清洗后的全路径。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736776250164-aa4582a6-d2b9-4c69-ae10-d543902970da.png)

这里很明显不会一致，所以只会返回清洗后的全路径`/fany/admin/info`。

返回到`org.apache.shiro.web.filter.mgt.PathMatchingFilterChainResolver#getChain`方法中，这里会根据路径去匹配shiro中配置的规则。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736776650224-0a12aec1-f6a5-4c06-9429-2a6463889879.png)

这里很显然，`/fany/admin/info`不会被`/admin/**`匹配到，只会被`/**`匹配，而对应的是`anon`,代表不拦截，所以就绕过校验。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736776560024-bd511486-ec18-4afb-9490-cd0716e80ccf.png)

### 修复方式

在`shiro-web-1.3.2.jar`下`org.apache.shiro.web.util.WebUtils#getContextPath`中，直接对返回的路径做了一次路径归一化处理。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736777132409-5b289fa2-f7b6-4f12-8c43-cbc51acbdc14.png)

## CVE-2020-1957

### 环境

<https://github.com/l3yx/springboot-shiro>

### 漏洞版本

- Apache Shiro <= 1.5.1
- 无需配置`server.servlet.context-path`
- spring-boot <=2.3.0（注意：当 Spring Boot >2.3.0 时，这种方法能绕过shiro权限校验，但是会找不到对应的路由。 ）

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736906506325-7508636e-f683-496a-932f-33007d598d81.png)

### 漏洞分析

断点打在`org.apache.shiro.web.filter.mgt.PathMatchingFilterChainResolver#getChain`中

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736906606319-468c9129-016d-4ff7-b2ab-31ca357640f1.png)

跟入到`org.apache.shiro.web.util.WebUtils#getPathWithinApplication`方法中，因为未配置`server.servlet.context-path`，`getContextPath(request)`获取的值为空。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736908302016-89ce8731-6a9a-4a20-a73f-23d65ef5be0c.png)

跟入`getRequestUri`，调用`request.getRequestURI()`获取全路径

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736908411497-cf67ff36-48a3-4e8c-97a0-203b668cc8ec.png)

然后调用`decodeAndCleanUriString`截取`;`前的url，请求的路径为`/demo/..;/admin/page`截取后变成`/demo/..`。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736908753352-a29e3a33-b4ed-47f8-b1ec-c1c54e2aaaa8.png)

在调用`normalize`路径标准化，截取后的url为`/demo/..`这里并不会做任何处理，原样返回。

- normalize 路径标准化
  - `//` → 替换为 `/`
  - `/./` → 移除
  - `/../` → 找到前一段路径并移除整个 `上一段路径 + /../`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736908869549-28d9d57f-1ffb-406d-873a-7c9e3864c1cc.png)

回到`getPathWithinApplication`方法总，`getContextPath(request)` 拿到的是`""`，`getRequestUri(request)`拿到的是`/demo/..`，因为是截取`requestUri`的`contextPath`的长度进行返回，这里`contextPath`长度为0，所以会原样返回`/demo/..`，

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736908971291-9fd4119d-6cae-4159-b701-97954cfb6433.png)

shiro 路径配置

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736909435679-df95722e-1a73-4092-9f06-a98762daeb09.png)

`/demo/..` 不会匹配上任何过滤器，相当于没有拦截器。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736909414564-ae22450e-c3c6-44b5-8a9b-edd3c349b901.png)

#####
当`spring-boot <=2.3.0`时，`alwaysUseFullPath`为`false`

在`org.springframework.web.util.UrlPathHelper`的`getLookupPathForRequest`中

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736909615389-4ebd67ed-50a5-4a63-a232-67cb487a41ff.png)

会调用`this.getPathWithinServletMapping(request)`，获取`servletPath`进行返回 ，如果`spring-boot >2.3.0` 则会找不到路由。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736910410531-fd5dbdde-a7c5-482a-a71d-fa2f3a6456b4.png)

### 修复方式

在`org.apache.shiro.web.util.WebUtils#getRequestUri`中，更换了获取全路径的方式

```java
uri = valueOrEmpty(request.getContextPath()) + "/" + valueOrEmpty(request.getServletPath()) + valueOrEmpty(request.getPathInfo());
```

这里是基于`request.getServletPath()`获取的路径进行处理

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737009530635-74c05342-6539-40c7-b527-efba4a7903db.png)

## CVE-2020-11989

### 漏洞版本

Apache Shiro <= 1.5.2

需要配置`server.servlet.context-path`

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736779625776-d7714287-2fc0-4ab5-ae47-8e22efb9f724.png)

### 漏洞分析

如果对`CVE-2016-6802`漏洞理解透彻后，再来理解这个漏洞，会容易很多。

在`org.apache.shiro.web.util.WebUtils#getContextPath`方法中，对返回的`request.getContextPath()`的路径调用`normalize(decodeRequestString(request, contextPath))`进行处理，

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736777942294-4215814d-4fcf-414d-84d5-0bc67383912d.png)

首先是url解码

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736778019239-7a913ae3-4c7d-4d82-a145-0547cda7ee53.png)

然后路径归一化处理

```java
public static String normalize(String path) {
        return normalize(path, true);
    }

    private static String normalize(String path, boolean replaceBackSlash) {
        if (path == null) {
            return null;
        } else {
            String normalized = path;
            if (replaceBackSlash && normalized.indexOf(92) >= 0) {
                normalized = normalized.replace('\\', '/');
            }

            if (normalized.equals("/.")) {
                return "/";
            } else {
                if (!normalized.startsWith("/")) {
                    normalized = "/" + normalized;
                }

                while(true) {
                    int index = normalized.indexOf("//");
                    if (index < 0) {
                        while(true) {
                            index = normalized.indexOf("/./");
                            if (index < 0) {
                                while(true) {
                                    index = normalized.indexOf("/../");
                                    if (index < 0) {
                                        return normalized;
                                    }

                                    if (index == 0) {
                                        return null;
                                    }

                                    int index2 = normalized.lastIndexOf(47, index - 1);
                                    normalized = normalized.substring(0, index2) + normalized.substring(index + 3);
                                }
                            }

                            normalized = normalized.substring(0, index) + normalized.substring(index + 2);
                        }
                    }

                    normalized = normalized.substring(0, index) + normalized.substring(index + 1);
                }
            }
        }
    }
```

细心的小伙伴，可能会发现，在`org.apache.catalina.connector.Request#getContextPath`中，在url解码和路径归一化前还调用了`removePathParameters`移除路径中的参数，

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736778164576-3b3782b2-6a02-4b6c-a91e-8b871a16606f.png)

`/path/to/resource;param=value` 变成 `/path/to/resource`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736778221329-bcc92948-c32c-4998-9849-345c34833a0e.png)

这里注意的是`getContextPath`返回的路径是直接截取全路径,并不是被处理过后的路径。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736778442576-3771fa34-f3ac-48d8-96ad-73fec782362a.png)

也就是对返回路径的处理中存在一个去除参数的差异，如果路径中存在`;` 那么还是会保留，假设请求路径为`/;/fany/admin/info`，那么这里返回的还是`/;/fany/admin/info`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736778481489-909d8274-9da8-4bc6-abc7-bdeacf9d91d2.png)

`getRequestUri(request)`获取路径，通过`request.getContextPath()`、`request.getServletPath()`、`request.getPathInfo()`拼接拿到`uri`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737010497530-94169384-30e2-4e95-843c-d070818e195e.png)

然后调用`org.apache.shiro.web.util.WebUtils#decodeAndCleanUriString`

这个方法会截取分号之前的字符串进行返回，如`/aaa;/xxx` 中，返回`/aaa`，`/;/fany/admin/info` 返回`/`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736778805665-7e85b69f-083c-4b83-8a1c-5577e5e713d2.png)

经过`StringUtils.startsWithIgnoreCase(requestUri, contextPath)`验证，验证`requestUri=/`中的前缀是否为`contextPath=/;/fany`，很明显，肯定不满足。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736779096057-239a9a03-00cf-4264-ab6b-3eb55b7f22ac.png)

这里会返回`requestUri`的值`/`

还是回到shiro配置中，`/`只会被`/**`匹配，而对应的是`anon`, 代表不拦截，所以就绕过校验。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1736779420294-72949fcd-1abe-4df6-b02d-c617e9694ccf.png)

### 修复方式

shiro-web-1.5.3.jar中

在`org.apache.shiro.web.util.WebUtils#getPathWithinApplication`方法中，删除了其他处理路径的方式，直接通过`getServletPath`获取路径。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737010846727-c85a244d-32b5-4491-93b1-87b5a95cd0df.png)

## CVE-2020-13933

### 漏洞版本

- Apache Shiro <= 1.5.1

ShiroConfig配置

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737012423748-02c50be5-2fbd-4579-8be6-b94714d2d0de.png)

特定的接口

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737012453993-93ae1252-bcf5-4984-975e-3a88a12e0ee6.png)

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737012493205-0781a233-eba4-4dee-b09d-62192165cf52.png)

###

在`org.apache.shiro.web.util.WebUtils#getPathWithinApplication`方法中

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737012549486-a91509eb-553a-4047-9d28-76c5d81dbf8c.png)

请求url为`/admin/%3baaaa`，getServletPath(request) 获取到的为`/admin/;aaaa`，浏览器会进行一次url解码

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737012576650-739eb6b8-c7f9-482b-9869-8d4aad66682b.png)

接下来会调用`removeSemicolon`方法进行处理，截取`;`前的字符串，`/admin/;aaaa`变成`/admin/`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737012745406-2657dd4c-cde8-4f8a-858c-88cc6e7f92c8.png)

最后调用`normalize`，路径标准化处理，最终不会做任何处理，还是返回`/admin/`

- `//` → 替换为 `/`
- `/./` → 移除
- `/../` → 找到前一段路径并移除整个 `上一段路径 + /../`

回到`org.apache.shiro.web.filter.mgt.PathMatchingFilterChainResolver#getChain`，会截取末尾的`/`变成`/admin`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737013739303-cde6c306-b7a6-401a-a2f8-0309ed1d9f06.png)

然后会根据路径匹配对应规则，走对应的过滤器，这里规则为`/admin/*`，被处理后的路径为`/admin`，从而绕过校验。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737013935175-a5d78fc0-e017-4058-b502-6d9f82061d6a.png)

### 修复方式

获取路径上并未做任何改动，修复方式则是在全局过滤器中默认添加了`invalidRequest`这个过滤器。

在`org.apache.shiro.web.filter.InvalidRequestFilter#isAccessAllowed`中，调用了`this.containsSemicolon(uri)`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737015961387-75c843b7-2c6c-4fc7-9c63-846eef4c3145.png)

`containsSemicolon`方法用于检测路径中有`;`、`%3b`、`%3B`这几个字符串

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737016007198-f2bb7a73-259a-4278-a081-b81d4d9dcbb1.png)

`containsBackslash`方法用于检测路径中有`\`、`%5c`、`%5C`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737016220310-08203f4f-0702-41a5-84d8-65c631d17876.png)

`containsNonAsciiCharacters`检测检查给定的字符串是否仅包含可打印的 ASCII 字符

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737016242599-14969f3e-6cb3-4fb8-a89c-badb56b30764.png)

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737016251602-c69ab9bd-04e3-4a54-923b-dbf889ceec4c.png)

## CVE-2020-17510

### 漏洞版本

Shiro <= 1.6.0

Spring Boot >2.3.0.RELEASE

### 配置

ShiroConfig

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737684691276-28811a52-787d-43ca-9c99-6602752d2510.png)

特定路由

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737684752942-23f0eafa-798a-417f-aa80-6ba6f094e037.png)

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737684499189-08ff3821-3fe9-4d7b-a71f-b905ae69b00b.png)

### 漏洞分析

断点打在 `org.apache.shiro.web.filter.mgt.PathMatchingFilterChainResolver#getChain`中

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686425144-b3b65d99-2f5e-48ef-9f05-6dc7c8d2d2dd.png)

跟入到`org.apache.shiro.web.util.WebUtils#getPathWithinApplication`中，这里通过`getServletPath(request)`获取请求的路径`/admin/`(这里是被tomcat标准化后的)，`getPathInfo(request)`不会获取到任何信息，接下来会依次调用`removeSemicolon`、`normalize`进行处理。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686505236-a29ed241-b338-4223-acde-fdb446c9d6a7.png)

`removeSemicolon`截取`;`之前的字符串，ServletPath为 `/admin/`，并不会做任何处理

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686644854-ab2d947c-0bae-4dc8-b194-17e3b2bc59b8.png)

`normalize`路径标准化，还是不会做任何处理，还是返回`/admin/`

- `//` → 替换为 `/`
- `/./` → 移除
- `/../` → 找到前一段路径并移除整个 `上一段路径 + /../`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686775165-791ea54b-15cb-4997-a30f-069aacccbc5a.png)

最终调用`this.getPathWithinApplication(request)`处理后的结果为`/admin/`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686827946-55886086-e2f0-4fd8-a6ad-2453823a493c.png)

调用`requestURI.substring(0, requestURI.length() - 1)` 会移除末尾的`/`，得到`/admin`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686875990-f033bc6a-ed9e-4a8c-97fb-b383ce51167a.png)

接下来会通过`/admin`依次匹配`ShiroConfig`中配置的拦截路径。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737686956325-7d338daa-d483-4ced-bd31-603d6083f684.png)

`/admin/*` 只能匹配 `/admin/xxx`，并不能匹配`/admin`，所以这里会返回`false`。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737687014777-75d6ede2-7bec-4bff-bd69-4f06d609f10a.png)

因为此前修复`CVE-2020-11989`，增加默认的Filter`InvalidRequestFilter`，只会检测路径中有`;`、`%3b`、`%3B`、`\`、`%5c`、`%5C`等字符串，并没有检查`%2e`和`.`，所以这里依旧能够通过。

绕过过了Shiro认证，接下来进入到Spring中

在`org.springframework.web.servlet.DispatcherServlet#doDispatch`为入口，跟入到`org.springframework.web.servlet.handler.AbstractHandlerMapping#initLookupPath`中

```java
initLookupPath:572, AbstractHandlerMapping (org.springframework.web.servlet.handler)
getHandlerInternal:380, AbstractHandlerMethodMapping (org.springframework.web.servlet.handler)
getHandlerInternal:125, RequestMappingInfoHandlerMapping (org.springframework.web.servlet.mvc.method)
getHandlerInternal:67, RequestMappingInfoHandlerMapping (org.springframework.web.servlet.mvc.method)
getHandler:498, AbstractHandlerMapping (org.springframework.web.servlet.handler)
getHandler:1265, DispatcherServlet (org.springframework.web.servlet)
doDispatch:1047, DispatcherServlet (org.springframework.web.servlet)
doService:964, DispatcherServlet (org.springframework.web.servlet)
```

`Spring Boot >2.3.0.RELEASE` 时，`this.usesPathPatterns()`默认为`true`，通过`ServletRequestPathUtils.getParsedRequestPath(request)`获取请的路径，调用`UrlPathHelper.defaultInstance.removeSemicolonContent(lookupPath)`进行处理，并未发生改变，最终返回`/admin/%2e`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737688058757-9a0aa48a-b9eb-46d7-9b48-8de0a44cc588.png)

`org.springframework.web.servlet.mvc.condition.PathPatternsRequestCondition#getMatchingPatterns`将路径`/admin/%2e`与`mappings`进行匹配，最终会匹配到`/admin/{id}`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737688952495-18985053-50fa-4db6-b1d5-ff499dee5dd4.png)

#### 为什么只能在`Spring Boot >2.3.0.RELEASE` 下利用？

Springboot `2.3.0.RELEASE`下

在`org.springframework.web.servlet.handler.AbstractHandlerMethodMapping#getHandlerInternal`中，通过`this.getUrlPathHelper().getLookupPathForRequest(request)`处理路径

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737709995564-7d260254-de04-4713-bdb4-3f28aa32ff0f.png)

在`getLookupPathForRequest`方法中，`<=2.3.0.RELEASE`，`this.alwaysUseFullPath`为`false`，调用`this.getPathWithinServletMapping(request)`处理路径

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737710342191-a6a82c51-3901-407d-a419-1278cb24ffb4.png)

getPathWithinServletMapping

```java
public String getPathWithinServletMapping(HttpServletRequest request) {
        String pathWithinApp = this.getPathWithinApplication(request);
        String servletPath = this.getServletPath(request);
        String sanitizedPathWithinApp = this.getSanitizedPath(pathWithinApp);
        String path;
        if (servletPath.contains(sanitizedPathWithinApp)) {
            path = this.getRemainingPath(sanitizedPathWithinApp, servletPath, false);
        } else {
            path = this.getRemainingPath(pathWithinApp, servletPath, false);
        }

        if (path != null) {
            return path;
        } else {
            String pathInfo = request.getPathInfo();
            if (pathInfo != null) {
                return pathInfo;
            } else {
                if (!this.urlDecode) {
                    path = this.getRemainingPath(this.decodeInternal(request, pathWithinApp), servletPath, false);
                    if (path != null) {
                        return pathWithinApp;
                    }
                }

                return servletPath;
            }
        }
    }
```

进入到，`getContextPath`获取配置的`ContextPath`，`this.getRequestUri(request)`获取全路径`uri`。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737712402436-11a2f794-1cec-4f2a-b8d4-f91e8ebcd9b8.png)

`org.springframework.web.util.UrlPathHelper#getRemainingPath`方法解析

```java
private String getRemainingPath(String requestUri, String mapping, boolean ignoreCase) {
    int index1 = 0;
    int index2 = 0;

    while(true) {
        // 同时遍历 requestUri 和 mapping
        if (index1 < requestUri.length() && index2 < mapping.length()) {
            // 拿到requestUri字符
            char c1 = requestUri.charAt(index1);
            // 拿到mapping 字符
            char c2 = mapping.charAt(index2);

            // requestUri 如果匹配到;  // 查找从当前位置开始的下一个 '/'，跳过路径参数
            if (c1 == ';') {
                index1 = requestUri.indexOf(47, index1);
                // 如果找不到 '/'，表示路径格式异常，返回 null
                if (index1 == -1) {
                    return null;
                }
                // // 更新 c1 为下一个 '/' 的字符
                c1 = requestUri.charAt(index1);
            }

            // 判断当前字符是否匹配 忽略大小写
            if (c1 == c2 || ignoreCase && Character.toLowerCase(c1) == Character.toLowerCase(c2)) {
                ++index1;
                ++index2;
                continue;
            }
            // 如果字符不匹配，则直接返回 null
            return null;
        }
        // 如果 mapping 未完全匹配完，则返回 null
        if (index2 != mapping.length()) {
            return null;
        }

        // 如果 requestUri 遍历完了，并且 mapping 正好匹配完，返回空字符串
        if (index1 == requestUri.length()) {
            return "";
        }

        // 如果剩余部分以 ';' 开头，继续跳过路径参数
        if (requestUri.charAt(index1) == ';') {
            index1 = requestUri.indexOf(47, index1);
        }
        // 如果还有剩余路径，返回从当前索引到末尾的部分
        return index1 != -1 ? requestUri.substring(index1) : "";
    }
}
```

`getRemainingPath`方法的作用是将`requestUri`与`contextPath`进行匹配，并截取出`contextPath`后的字符串。首先同时遍历`requestUri`、 `contextPath`两个变量字符串，会跳过`requestUri`中`;`到`/`的字符，`ignoreCase` 为`true`，忽略大小写进行匹配，如此循环，如超出`contextPath`中长度，则停止，并截取`requestUri`当前遍历到的下标剩余字符串，如`contextPath=`、`requestUri=/admin/.`，则截取`/admin/.`。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737712496120-c62cc40f-c040-4d97-9559-55a0ad17a2ad.png)

回到`getPathWithinServletMapping`中，`this.getSanitizedPath(pathWithinApp)`移除双斜杠`//`，然后会再次调用`getRemainingPath`进行处理，最后处理后，只剩下一个`.`。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737712343828-61f4c3ff-8122-4e81-84c6-0f4066dd12fb.png)

通过`.` 自然无法找到对应的`HandlerMethod`对象。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737712944393-f3f985dd-052a-4fb1-94ee-525d372c3134.png)

然而`Spring Boot >2.3.0.RELEASE`时，`this.alwaysUseFullPath=true`时，仅仅只调用`getPathWithinApplication`处理

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737713116539-6828f551-63c9-42d7-a902-9d5e43765687.png)

`返回`/admin/.`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737713182275-dc9161db-d345-405b-abb0-26cd68e672b4.png)

找到对应的`HandlerMethod`对象

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737713209706-90939381-a987-4d25-bc15-a22b1707b801.png)

### 漏洞修复

新增类`ShiroUrlPathHelper`继承至`UrlPathHelper`，重写了`getPathWithinApplication`和`getPathWithinServletMapping`，通过配置，Spring处理路径时，会调用如下两个方法拿到路径。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737702590107-ce18afa4-0cbc-419d-838c-ebde2d0ce110.png)

也就是还需要相关配置，才能生效，修复的原理是替换原本的Spring处理路径的方式为Shiro处理的方式。

## CVE-2020-17523

### 漏洞版本

Shiro <= 1.7.0

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737702882947-a3df507c-0d3c-4084-89ec-8d96aafc6f15.png)

### 漏洞分析

这个漏洞的根因是在调用`this.pathMatches(pathPattern, requestURI)`匹配路径时，会将`requestURI`、`pathPattern`进行处理，去除首尾空字符串造成的。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737704460970-03ae3879-74be-4b02-8c58-6155265f1649.png)

跟入后，在`org.apache.shiro.util.AntPathMatcher#doMatch`，会调用`StringUtils.tokenizeToStringArray(pattern, this.pathSeparator)`处理路径

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737704723174-83a66972-b0bb-41ac-8892-8b40847ff3e0.png)

`tokenizeToStringArray`方法在处理路径时，会删除空字符串

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737704925306-b4446770-501d-46e5-aba7-97d77fc70331.png)

这里处理的路径为`/admin/`，处理后会变成`admin`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737704991327-d49c4570-9d34-4424-ba33-f0edc1c73271.png)

返回false

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737705113763-dd0f404a-3c7e-4b52-a175-f045d193ba2e.png)

在`org.springframework.web.servlet.handler.AbstractHandlerMapping#initLookupPath`中，会返回`/admin/%20`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737705234928-7f23abf0-72ac-4dce-bd3c-c1615c216f5f.png)

`/admin/{id}`成功匹配到`/admin/%20`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737705312045-825d6c1d-2ebd-4004-aa01-3aac9bfc5216.png)

### 漏洞修复

`org.apache.shiro.util.AntPathMatcher#doMatch`中 `trimTokens` 被默认指定为`false`

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737706114984-d1824751-0752-4a0f-b3d5-825e3e94149d.png)

这里就不会去除空白字符

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737706165951-65c6b73f-6e14-4cad-a340-5e0f3d37d356.png)

## CVE-2021-41303

### 漏洞版本

Shiro == 1.7.1

特定场景

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737772628063-b45d193c-db2e-4ca8-855e-bf7a388d2a92.png)

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737772678171-ebc74057-85be-4ec9-ae16-a1320073f8fb.png)

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737772693289-0baa6464-8522-490d-90c9-1faa9b312e6b.png)

### 漏洞分析

这个漏洞是`1.7.0`更新到`1.7.1`时，修改`org.apache.shiro.web.filter.mgt.PathMatchingFilterChainResolver#getChain`匹配路径逻辑所造成的绕过，并且需要特定配置，攻击面可能不大。

`1.7.1`之前的方法(这个方法是根据请求的路径关联对应的过滤器链)

```java
public FilterChain getChain(ServletRequest request, ServletResponse response, FilterChain originalChain) {
    FilterChainManager filterChainManager = this.getFilterChainManager();
    if (!filterChainManager.hasChains()) {
        return null;
    } else {
        String requestURI = this.getPathWithinApplication(request);
        if (requestURI != null && !"/".equals(requestURI) && requestURI.endsWith("/")) {
            requestURI = requestURI.substring(0, requestURI.length() - 1);
        }

        Iterator var6 = filterChainManager.getChainNames().iterator();

        String pathPattern;
        do {
            if (!var6.hasNext()) {
                return null;
            }

            pathPattern = (String)var6.next();
            if (pathPattern != null && !"/".equals(pathPattern) && pathPattern.endsWith("/")) {
                pathPattern = pathPattern.substring(0, pathPattern.length() - 1);
            }
        } while(!this.pathMatches(pathPattern, requestURI));

        if (log.isTraceEnabled()) {
            log.trace("Matched path pattern [" + pathPattern + "] for requestURI [" + Encode.forHtml(requestURI) + "].  Utilizing corresponding filter chain...");
        }

        return filterChainManager.proxy(originalChain, pathPattern);
    }
}
```

如上方法，通过`this.getPathWithinApplication(request)`拿到处理后的路径，然后会处理路径后面的`/`，如请求路径为`/admin/info/`,那么处理后为`/admin/info`，接下来就是与`filterChainManager`中的过滤器按顺序进行匹配，匹配成功则进行绑定。

1.7.1之后的方法

```java
public FilterChain getChain(ServletRequest request, ServletResponse response, FilterChain originalChain) {
    FilterChainManager filterChainManager = this.getFilterChainManager();
    if (!filterChainManager.hasChains()) {
        return null;
    } else {
        String requestURI = this.getPathWithinApplication(request);
        String requestURINoTrailingSlash = removeTrailingSlash(requestURI);
        Iterator var7 = filterChainManager.getChainNames().iterator();

        String pathPattern;
        do {
            if (!var7.hasNext()) {
                return null;
            }

            pathPattern = (String)var7.next();
            if (this.pathMatches(pathPattern, requestURI)) {
                if (log.isTraceEnabled()) {
                    log.trace("Matched path pattern [{}] for requestURI [{}].  Utilizing corresponding filter chain...", pathPattern, Encode.forHtml(requestURI));
                }

                return filterChainManager.proxy(originalChain, pathPattern);
            }

            pathPattern = removeTrailingSlash(pathPattern);
        } while(!this.pathMatches(pathPattern, requestURINoTrailingSlash));

        if (log.isTraceEnabled()) {
            log.trace("Matched path pattern [{}] for requestURI [{}].  Utilizing corresponding filter chain...", pathPattern, Encode.forHtml(requestURINoTrailingSlash));
        }

        return filterChainManager.proxy(originalChain, requestURINoTrailingSlash);
    }
}
```

如上是更新后的，同样也是通过`this.getPathWithinApplication(request)`拿到处理后的路径，然后调用`removeTrailingSlash(requestURI)`处理路径后的`/`得到`requestURINoTrailingSlash`。然后进行匹配，首先会拿到`requestURI`，也就是没有处理过`/`的路径与shiro中注册的路径进行匹配，匹配成功会用`requestURI`进行绑定，如果未匹配成功，会调用`removeTrailingSlash(pathPattern)`处理shiro中注册的路径，然后与被处理过的`requestURINoTrailingSlash`进行匹配，成功则用`requestURINoTrailingSlash`绑定。

如上的方式在特定场景下，会造成权限绕过的问题，如下配置。

```java
filterChainDefinitionMap.put("/admin/*", "authc");
filterChainDefinitionMap.put("/admin/info", "anon");
```

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737774928801-74b882d4-f451-458d-a9a7-98723743d0da.png)

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737775228047-e2fe6bdb-1d38-4982-af00-0d7c50edbd82.png)

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737775294908-05c5785e-5e11-4da0-84d2-588e371cb06f.png)

假设请求为`/admin/info/`，首先会拿`/admin/info/`在`LinkHashMap`中查找，`/admin/*`无法匹配到`/admin/info/`，第一次肯定会找不到，然后会用处理的路径`/admin/info`进行查找，会匹配上`/admin/info`，也同时会返回处理过的`requestURINoTrailingSlash`，通过`requestURINoTrailingSlash`获去对应的过滤器为`anon`，即可绕过验证。

### 漏洞修复

修复之后是通过`filterChainManager.getChainNames()`拿到的路径进行匹配

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737775487415-cc443ea1-4857-43cc-acb3-00252b44a657.png)

## CVE-2022-32532

### 漏洞版本

Shiro <= 1.9.0

### 漏洞环境

<https://github.com/fanygit/CVE-2022-32532> (4ra1n)

配置

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737785238792-6aeeb06a-daf5-447e-9543-4a90537c36db.png)

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737785220395-42fb6cc1-ca2b-4fd6-ae84-899299a40d0f.png)

### 漏洞复现

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737785260277-8f6d0fc0-3613-447a-a864-287d9e36970e.png)

### 漏洞分析

这个漏洞是当`shiro`配置`RegExPatternMatcher`来对路径进行匹配时所造成的漏洞，`RegExPatternMatcher`所使用匹配方式为正则匹配，`.*`代表匹配任意长度的任意字符串，唯独不包括换行，所以，当指定`RegExPatternMatcher`来进行路由匹配时，可通过换行绕过权限校验。

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737785303679-19921566-d13b-4755-8a09-ea56b7083ab3.png)

### 漏洞修复

增加匹配换行，`caseInsensitive`默认为`false`，`32=>0x20=>Pattern.DOTALL`表示匹配换行

![](https://hexo-1253463144.cos.ap-chongqing.myqcloud.com/1737785450247-154b8653-1c0f-41a1-83b7-e1f0cf7706f5.png)

## 参考文章

<https://www.cnblogs.com/wmyskxz/p/10229148.html>

<https://tttang.com/archive/1592/>

<https://su18.org/post/shiro-5/>
