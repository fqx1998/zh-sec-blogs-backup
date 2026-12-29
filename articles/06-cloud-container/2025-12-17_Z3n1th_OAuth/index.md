---
title: OAuth
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2025/12/oauth
published_at: '2025-12-17'
archived_at: '2026-12-29'
category: 06-cloud-container
tags:
- IAM
- OAuth
summary: Z3n1th blog
license: 版权归原作者所有
content_hash: sha256:7cc50fa313779ee7a570531b6037aea2298bcbcff56d2165f264212c2b97dbad
---

> **原文标题**：OAuth
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2025/12/oauth>
> **发布日期**：2025-12-17 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## Introduction

OAuth 全称为 `Open Authorization`,是一种允许网站或应用程序代表用户访问其他 Web 应用程序托管资源的标准,OAuth 2.0 协议从 2012 年后替代了 OAuth 1.0 协议,故此下文提及的 OAuth 协议默认代指 OAuth 2.0 协议。OAuth 2.0 是一种授权协议而不是身份验证协议,核心的点在于 OAuth 允许用户授予访问权限,而无需向请求应用程序公开其登录凭据(即不必交出账号的全部控制权)

## Roles

1.Resource Owner: 有权授予对受保护资源访问权限的实体,当资源所有者为个人则称为最终用户

2.Resource Server: 托管受保护资源的服务器,接受且验证 `Access Token` 并将相应受保护资源返回给客户端

3.Client: `An application making protected resource requests on behalf of the resource owner and with its authorization.` (代表资源所有者并拥有授权发出受保护资源请求的应用程序)

4.Authorization Server: 在成功验证资源所有者身份并获得授权后,向客户端颁发 `Access Token` 的服务器

## Authorization Grant Types

`Authorization Grant` 代表资源所有者对其受保护资源的授权,客户端使用该凭证获取 `Access Token`,OAuth 的规范定义了主要四种授权类型和其他授权类型:

[Authorization Code](https://auth0.com/docs/api-auth/tutorials/authorization-code-grant):授权服务器向客户端返回一个一次性使用的授权码,客户端随后用该授权码交换 `Access Token`

[Implicit](https://auth0.com/docs/api-auth/tutorials/implicit-grant) :一种简化的流程,其中访问令牌直接返回给客户端(作为回调 URI 中的参数返回或者作为表单提交的响应返回)

[Resource Owner Credentials Grant Type](https://auth0.com/docs/api-auth/tutorials/password-grant):此授权类型要求客户端首先获取资源所有者的凭证,并将这些凭证传递给授权服务器(无法用在需要重定向到授权服务器的场景)

[Client Credentials Grant Type](https://auth0.com/docs/api-auth/tutorials/client-credentials):用于非交互式应用程序如自动化流程和微服务等,通过客户端 id 和 secret 进行验证

[Device Authorization Flow](https://auth0.com/docs/flows/concepts/device-auth):允许应用程序在输入受限的设备上使用如 TV

[Refresh Token Grant](https://auth0.com/blog/refresh-tokens-what-are-they-and-when-to-use-them/):涉及将刷新令牌交换为新的访问令牌的流程

现在使用较多的较为安全的 OAuth 的流程为 [Authorization Code Grant with Proof Key for Code Exchange (PKCE)](https://auth0.com/docs/flows/concepts/auth-code-pkce),这个流程会多一个随机 `code_verifier` 并生成 `code_challenge` 然后再进行校验防止 code 的泄露造成安全风险(使其对移动/原生应用程序和 SPA 更安全)

## Authorization Process

### Authorization Code Grant

![image.png](./images/01.webp)

1.Authorization Request

客户端应用将用户浏览器重定向到 OAuth 服务的授权端点，请求访问用户数据。

```http
GET /authorization?client_id=12345&redirect_uri=https://client-app.com/callback&response_type=code&scope=openid%20profile&state=ae13d1232131232 HTTP/1.1
Host: oauth-authorization-server.com
```

参数说明：

- `client_id`：客户端应用在 OAuth 服务中注册的唯一标识
- `redirect_uri`：授权完成后跳转回客户端的地址
- `response_type=code`：表示使用**授权码模式**
- `scope`：请求的用户数据范围
- `state`：用于防止 CSRF，需与客户端会话绑定

2.User Login && Authorize

OAuth 授权服务器展示登录页面，用户登录 OAuth 提供方账号（如微信、QQ、Google），并确认是否授权客户端访问其数据。(若用户已登录并授权过，可能自动完成该步骤)

3.Get Authorization Code

用户同意后，浏览器被重定向回客户端的回调地址，并携带授权码。

```http
GET /callback?code=a1b2c3d4e5f6g7h8&state=ae13d489bd00e3c24 HTTP/1.1 Host: client-app.com
```

- `code`：一次性授权码
- `state`：应与最初请求中的 state 完全一致

4.Token Request

客户端后端使用授权码向 OAuth 服务的 `/token` 端点请求访问令牌。

```http
POST /token HTTP/1.1
Host: oauth-authorization-server.com

......
client_id=12345&client_secret=SECRET&redirect_uri=https://client-app.com/callback&grant_type=authorization_code&code=a1b2c3d4e5f6g7h8
```

`client_secret`:客户端应用程序必须通过包括在向OAuth服务注册时分配的密钥来对自己进行身份验证

`grant_type`: 用于确保新端点知道客户端应用程序要使用哪种授予类型，在这种情况下应该将其设置为authorization_code

该请求为服务器到服务器通信, `client_secret` 不会暴露给浏览器

5.Get Access Token

OAuth 服务验证请求成功后，返回访问令牌。

6.API Call

客户端使用 `Access Token` 调用资源服务器接口获取用户信息

```http
GET /userinfo HTTP/1.1
Host: oauth-resource-server.com
Authorization: Bearer 11bsadhjuk
```

7.Obtain Resources

资源服务器验证 token 有效后返回用户数据。

### Implicit Grant

![image.png](./images/02.webp)

1.Authorization Request

客户端通过浏览器发起授权请求,和上面请求方法唯一不同点是 `response_type=token`

```http
GET /authorization?client_id=12345&redirect_uri=https://client-app.com/callback&response_type=token&scope=openid%20profile &state=ae13d489asdw HTTP/1.1
Host: oauth-authorization-server.com
```

2.User Login && Authorize

流程与授权码模式相同，用户登录 OAuth 提供方并确认授权。

3.Get Access Token

用户同意后，OAuth 服务将 `Access Token` 直接返回给浏览器,通过 URL/表单传递。

```http
GET /callback#access_token=z0y9x8w7v6u5&token_type=Bearer%20123hkh&expires_in=5000&scope=openid%20profile&state=ae13d489asdw HTTP/1.1
Host: client-app.com
```

`Access Token` 不会发送到服务器

4.API Call

浏览器直接携带 `Access Token` 请求资源服务器

```http
GET /userinfo HTTP/1.1
Host: oauth-resource-server.com
Authorization: Bearer 11bsadhjuk
```

5.Obtain Resources

资源服务器验证 token 有效后返回用户数据。

本文参考链接:

<https://datatracker.ietf.org/doc/html/rfc6749>

<https://auth0.com/intro-to-iam/what-is-oauth-2>

<https://www.freebuf.com/articles/vuls/418923.html>
