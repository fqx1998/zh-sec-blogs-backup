---
title: HTTP响应状态码以及请求头和响应头（不全）
author: sunempty
blog_name: sunempty
blog_url: https://sun1028.top/
source_url: https://sun1028.top/2025/01/07/http%E5%93%8D%E5%BA%94%E7%8A%B6%E6%80%81%E7%A0%81%EF%BC%88%E4%B8%8D%E5%85%A8%EF%BC%89
published_at: '2025-01-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Web
- Java
- CTF
- 学习笔记
- sunempty
summary: 1xx Informational (信息性状态码) 1xx 状态码表示请求已接收，继续处理。 • 100 C […]
license: 版权归原作者所有
content_hash: sha256:72f26230b8f5973fd42c21f9a96389482bb3354f852cd90191634085bda5b196
---

> **原文标题**：HTTP响应状态码以及请求头和响应头（不全）
> **作者 / 博客**：sunempty（[sunempty](https://sun1028.top/)）
> **原文链接**：<https://sun1028.top/2025/01/07/http%E5%93%8D%E5%BA%94%E7%8A%B6%E6%80%81%E7%A0%81%EF%BC%88%E4%B8%8D%E5%85%A8%EF%BC%89>
> **发布日期**：2025-01-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 1xx Informational (信息性状态码)

### 1xx 状态码表示请求已接收，继续处理。

• 100 Continue：表示客户端应继续请求。如果已经完成请求的发送，可以忽略这个响应。

• 101 Switching Protocols：表示服务器正在根据客户端的请求切换协议。

• 102 Processing (WebDAV) ：表示服务器已接收到请求并正在处理，但无响应可用。

# 2xx Success (成功状态码)

### 2xx 状态码表示请求已成功接收、理解、并接受。

• 200 OK：请求成功。服务器已成功处理请求并返回结果。

• 201 Created：请求成功且资源已被创建。通常用于 POST 或 PUT 请求。

• 202 Accepted：请求已接收，但尚未处理。请求可能会在稍后完成。

• 203 Non-Authoritative Information：请求成功，但返回的信息可能来自其他来源。

• 204 No Content：请求成功，但没有内容返回。通常用于更新操作。

• 205 Reset Content：请求成功，但需要客户端重置视图。

• 206 Partial Content：服务器成功处理了部分 GET 请求。通常用于下载大文件时的断点续传。 3xx Redirection (重定向状态码)

# 3xx 状态码表示需要进一步操作以完成请求。

• 300 Multiple Choices：请求有多个响应选项。用户或用户代理可以选择一个进行后续操作。

• 301 Moved Permanently：请求的资源已永久移动到新的 URI，响应中应包含新的 URI。

• 302 Found：请求的资源临时从不同的 URI 响应。客户端应继续使用原有的 URI 进行请求。

• 303 See Other：请求的资源可在另一个 URI 通过 GET 方法获得。用于 POST 请求后的重定向。

• 304 Not Modified：资源未修改。客户端可以继续使用缓存的版本。

• 305 Use Proxy：请求的资源必须通过代理访问。

• 307 Temporary Redirect：请求的资源临时从不同的 URI 响应。客户端应继续使用原有的 URI 进行请求。

• 308 Permanent Redirect：请求的资源已永久移动到新的 URI，客户端应使用新的 URI 进行请求。

# 4xx Client Error (客户端错误状态码)

### 4xx 状态码表示客户端看起来可能发生了错误。

• 400 Bad Request：服务器无法理解请求，由于客户端发送的请求有误。

• 401 Unauthorized：请求需要用户认证。客户端必须进行身份验证后才能请求该资源。

• 402 Payment Required：保留状态码，用于将来可能的支付请求。

• 403 Forbidden：服务器理解请求但拒绝执行。通常由于权限问题。

• 404 Not Found：请求的资源未找到。服务器找不到请求的资源。

• 405 Method Not Allowed：请求的方法不被允许。服务器禁止使用该方法。

• 406 Not Acceptable：服务器无法生成客户端可接受的响应内容。

• 407 Proxy Authentication Required：客户端必须通过代理进行身份验证。

• 408 Request Timeout：请求超时。服务器等待请求超时。

• 409 Conflict：请求冲突。通常由于请求与服务器的当前状态冲突。

• 410 Gone：请求的资源永久删除且不再可用。

• 411 Length Required：服务器需要客户端发送的请求包含 Content-Length 标头。

• 412 Precondition Failed：客户端在请求头中指定的前提条件未满足。

• 413 Payload Too Large：请求实体过大，服务器无法处理。

• 414 URI Too Long：请求的 URI 过长，服务器无法处理。

• 415 Unsupported Media Type：请求的媒体格式不受支持。

• 416 Range Not Satisfiable：请求范围无效，服务器无法满足。

• 417 Expectation Failed：服务器未能满足客户端在请求头中指定的期望值。

• 418 I’m a teapot：源于一个愚人节玩笑的状态码。表示“我是一个茶壶”。

• 421 Misdirected Request：请求被错误地定向到一个无法生成响应的服务器。

• 422 Unprocessable Entity (WebDAV)：请求格式正确，但由于语义错误无法响应。

• 423 Locked (WebDAV)：请求的资源被锁定。

• 424 Failed Dependency (WebDAV)：由于前一个请求失败，当前请求失败。

• 425 Too Early：服务器不愿意处理过早发送的请求。

• 426 Upgrade Required：客户端应切换到不同的协议。

• 428 Precondition Required：请求需要满足一定条件。

• 429 Too Many Requests：客户端发送了太多请求，触发限流机制。

• 431 Request Header Fields Too Large：请求头字段过大，服务器无法处理。

• 451 Unavailable For Legal Reasons：请求的资源不可用，通常是法律原因。

# 5xx Server Error (服务器错误状态码)

### 5xx 状态码表示服务器在处理请求时发生了错误。

• 500 Internal Server Error：服务器内部错误，无法完成请求。

• 501 Not Implemented：服务器不支持请求的功能。

• 502 Bad Gateway：网关或代理服务器从上游服务器收到无效响应。

• 503 Service Unavailable：服务器暂时不可用，通常是由于过载或维护。

• 504 Gateway Timeout：网关或代理服务器未能及时从上游服务器接收请求。

• 505 HTTP Version Not Supported：服务器不支持请求使用的 HTTP 协议版本。

• 506 Variant Also Negotiates：服务器存在内部配置错误。

• 507 Insufficient Storage (WebDAV)：服务器存储空间不足，无法完成请求。

• 508 Loop Detected (WebDAV)：服务器检测到无限循环。

• 510 Not Extended：请求需要进一步扩展。

• 511 Network Authentication Required：需要进行网络认证。

####

## HTTP Request Header 请求头

| Header | 说明 | 示例 |
| --- | --- | --- |
| Accept | 指定客户端能够接收的内容类型 | Accept: text/plain, text/html |
| Accept-Charset | 浏览器可以接受的字符编码集。 | Accept-Charset: iso-8859-5 |
| Accept-Encoding | 指定浏览器可以支持的 web 服务器返回内容压缩编码类型。 | Accept-Encoding: compress, gzip |
| Accept-Language | 浏览器可接受的语言 | Accept-Language: en,zh |
| Accept-Ranges | 可以请求网页实体的一个或者多个子范围字段 | Accept-Ranges: bytes |
| Authorization | HTTP 授权的授权证书 | Authorization: Basic QWxhZGRpbjpvcGVuIHNlc2FtZQ== |
| Cache-Control | 指定请求和响应遵循的缓存机制 | Cache-Control: no-cache |
| Connection | 表示是否需要持久连接。（HTTP 1.1 默认进行持久连接） | Connection: close |
| Cookie | HTTP 请求发送时，会把保存在该请求域名下的所有 cookie 值一起发送给 web 服务器。 | Cookie: $Version=1; Skin=new; |
| Content-Length | 请求的内容长度 | Content-Length: 348 |
| Content-Type | 请求的与实体对应的 MIME 信息 | Content-Type: application/x-www-form-urlencoded |
| Date | 请求发送的日期和时间 | Date: Tue, 15 Nov 2010 08:12:31 GMT |
| Expect | 请求的特定的服务器行为 | Expect: 100-continue |
| From | 发出请求的用户的 Email | From: user@email.com |
| Host | 指定请求的服务器的域名和端口号 | Host: [www.yiidian.com](https://www.yiidian.com/) |
| If-Match | 只有请求内容与实体相匹配才有效 | If-Match: “737060cd8c284d8af7ad3082f209582d” |
| If-Modified-Since | 如果请求的部分在指定时间之后被修改则请求成功，未被修改则返回 304 代码 | If-Modified-Since: Sat, 29 Oct 2010 19:43:31 GMT |
| If-None-Match | 如果内容未改变返回 304 代码，参数为服务器先前发送的 Etag，与服务器回应的 Etag 比较判断是否改变 | If-None-Match: “737060cd8c284d8af7ad3082f209582d” |
| If-Range | 如果实体未改变，服务器发送客户端丢失的部分，否则发送整个实体。参数也为 Etag | If-Range: “737060cd8c284d8af7ad3082f209582d” |
| If-Unmodified-Since | 只在实体在指定时间之后未被修改才请求成功 | If-Unmodified-Since: Sat, 29 Oct 2010 19:43:31 GMT |
| Max-Forwards | 限制信息通过代理和网关传送的时间 | Max-Forwards: 10 |
| Pragma | 用来包含实现特定的指令 | Pragma: no-cache |
| Proxy-Authorization | 连接到代理的授权证书 | Proxy-Authorization: Basic QWxhZGRpbjpvcGVuIHNlc2FtZQ== |
| Range | 只请求实体的一部分，指定范围 | Range: bytes=500-999 |
| Referer | 先前网页的地址，当前请求网页紧随其后，即来路 | Referer: <http://www.yiidian.com/spring> |
| TE | 客户端愿意接受的传输编码，并通知服务器接受接受尾加头信息 | TE: trailers,deflate;q=0.5 |
| Upgrade | 向服务器指定某种传输协议以便服务器进行转换（如果支持） | Upgrade: HTTP/2.0, SHTTP/1.3, IRC/6.9, RTA/x11 |
| User-Agent | User-Agent 的内容包含发出请求的用户信息 | User-Agent: Mozilla/5.0 (Linux; X11) |
| Via | 通知中间网关或代理服务器地址，通信协议 | Via: 1.0 fred, 1.1 [nowhere.com](https://nowhere.com/) (Apache/1.1) |
| Warning | 关于消息实体的警告信息 | Warn: 199 Miscellaneous warning |

## HTTP Response Header 响应头

| Header | 说明 | 示例 |
| --- | --- | --- |
| Accept-Ranges | 表明服务器是否支持指定范围请求及哪种类型的分段请求 | Accept-Ranges: bytes |
| Age | 从原始服务器到代理缓存形成的估算时间（以秒计，非负） | Age: 12 |
| Cache-Control | 告诉所有的缓存机制是否可以缓存及哪种类型 | Cache-Control: no-cache |
| Content-Encoding | web 服务器支持的返回内容压缩编码类型。 | Content-Encoding: gzip |
| Content-Language | 响应体的语言 | Content-Language: en,zh |
| Content-Length | 响应体的长度 | Content-Length: 348 |
| Content-Location | 请求资源可替代的备用的另一地址 | Content-Location: /index.htm |
| Content-MD5 | 返回资源的 MD5 校验值 | Content-MD5: Q2hlY2sgSW50ZWdyaXR5IQ== |
| Content-Range | 在整个返回体中本部分的字节位置 | Content-Range: bytes 21010-47021/47022 |
| Content-Type | 返回内容的 MIME 类型 | Content-Type: text/html; charset=utf-8 |
| Date | 原始服务器消息发出的时间 | Date: Tue, 15 Nov 2010 08:12:31 GMT |
| ETag | 请求变量的实体标签的当前值 | ETag: “737060cd8c284d8af7ad3082f209582d” |
| Expires | 响应过期的日期和时间 | Expires: Thu, 01 Dec 2010 16:00:00 GMT |
| Last-Modified | 请求资源的最后修改时间 | Last-Modified: Tue, 15 Nov 2010 12:45:26 GMT |
| Location | 用来重定向接收方到非请求 URL 的位置来完成请求或标识新的资源 | Location: <http://www.yiidian.com/spring> |
| Pragma | 包括实现特定的指令，它可应用到响应链上的任何接收方 | Pragma: no-cache |
| Proxy-Authenticate | 它指出认证方案和可应用到代理的该 URL 上的参数 | Proxy-Authenticate: Basic |
| refresh | 应用于重定向或一个新的资源被创造，在 5 秒之后重定向（由网景提出，被大部分浏览器支持） | Refresh: 5;url=<http://www.yiidian.com/spring> |
| Retry-After | 如果实体暂时不可取，通知客户端在指定时间之后再次尝试 | Retry-After: 120 |
| Server | web 服务器软件名称 | Server: Apache/1.3.27 (Unix) (Red-Hat/Linux) |
| Set-Cookie | 设置 Http Cookie | Set-Cookie: UserID=JohnDoe; Max-Age=3600; Version=1 |
| Trailer | 指出头域在分块传输编码的尾部存在 | Trailer: Max-Forwards |
| Transfer-Encoding | 文件传输编码方式 | Transfer-Encoding: chunked |
| Vary | 告诉下游代理是使用缓存响应还是从原始服务器请求 | Vary: * |
| Via | 告知代理客户端响应是通过哪里发送的 | Via: 1.0 fred, 1.1 [nowhere.com](https://nowhere.com/) (Apache/1.1) |
| Warning | 警告实体可能存在的问题 | Warning: 199 Miscellaneous warning |
| WWW-Authenticate | 方案客户端请求实体应该使用的授权 | WWW-Authenticate: Basic |
