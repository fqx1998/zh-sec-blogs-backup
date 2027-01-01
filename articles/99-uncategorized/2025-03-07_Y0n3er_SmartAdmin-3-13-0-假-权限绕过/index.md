---
title: SmartAdmin-3.13.0-”假”权限绕过
author: Y0n3er
blog_name: Y0n3er's Blog
blog_url: https://y0n3er.github.io/
source_url: https://y0n3er.github.io/2025/03/SmartAdmin-3-13-0-%E2%80%9D%E5%81%87%E2%80%9D%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87
published_at: '2025-03-07'
archived_at: '2027-01-01'
category: 99-uncategorized
tags: []
summary: 本文首发于先知社区：https://xz.aliyun.com/news/17175 为什么说是假呢？因为这个”权限绕过“只是方便开发测试，毕竟应该没人会把开发环境直接放到公网吧 项目地址Releases · 1024-lab/smart-admin
  https://gitee.com/lab1024/smart-ad...
license: 版权归原作者所有
content_hash: sha256:d9885c1e4d4c64d9f1226eebef65dca69bf5cf3a29d102c73a19a9f85686ece0
---

> **原文标题**：SmartAdmin-3.13.0-”假”权限绕过
> **作者 / 博客**：Y0n3er（[Y0n3er's Blog](https://y0n3er.github.io/)）
> **原文链接**：<https://y0n3er.github.io/2025/03/SmartAdmin-3-13-0-%E2%80%9D%E5%81%87%E2%80%9D%E6%9D%83%E9%99%90%E7%BB%95%E8%BF%87>
> **发布日期**：2025-03-07 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> **本文首发于先知社区：<https://xz.aliyun.com/news/17175>**

为什么说是假呢？因为这个”权限绕过“只是方便开发测试，毕竟应该没人会把开发环境直接放到公网吧

## 项目地址

[Releases · 1024-lab/smart-admin](https://github.com/1024-lab/smart-admin)

<https://gitee.com/lab1024/smart-admin/>

## 漏洞分析（权限绕过）

首先看了看项目的依赖，基本上没得搞，fastjson为2，看一下拦截器在`MvcConfig` 下注册添加了
`AdminInterceptor` 为拦截器

```java
@Override
public void addInterceptors(InterceptorRegistry registry) {
    registry.addInterceptor(adminInterceptor)
            .excludePathPatterns(SwaggerConfig.SWAGGER_WHITELIST)
            .addPathPatterns("/**");
}
```

`excludePathPatterns` 方法为不需要拦截的路径，即SWAGGER_WHITELIST中的内容

```java
public static final String[] SWAGGER_WHITELIST = {
        "/swagger-ui/**",
        "/swagger-ui/index.html",
        "/swagger-ui.html",
        "/swagger-ui.html/**",
        "/v3/api-docs",
        "/v3/api-docs/**",
        "/doc.html",
};
```

这样一来表示这些路径不需要登录即可访问，`addPathPatterns` 为需要拦截的，这里用的通配符表示除上面所有的接口都需要经过拦截器，那么如果拦截器中权限校验写的有问题就会出现权限绕过的问题，下面来看看拦截器`AdminInterceptor`

```java
// --------------- 第一步： 根据token 获取用户 ---------------

String tokenValue = StpUtil.getTokenValue();
boolean debugNumberTokenFlag = isDevDebugNumberToken(tokenValue);

String loginId = null;
if (debugNumberTokenFlag) {
    //开发、测试环境，且为数字的话，则表明为 调试临时用户，即需要调用 sa-token switch
    loginId = UserTypeEnum.ADMIN_EMPLOYEE.getValue() + StringConst.COLON + tokenValue;
    StpUtil.switchTo(loginId);
} else {
    loginId = (String) StpUtil.getLoginIdByToken(tokenValue);
}

RequestEmployee requestEmployee = loginService.getLoginEmployee(loginId, request);
```

首先是获取token，`StpUtil.getTokenValue()` 为sa-token依赖的原生方法

![image.png](./images/01.webp)

可以看到这里获取的tokenname为x-access-token，即从配置文件中获取定义的token名

![image.png](./images/02.webp)

获取完之后经过`isDevDebugNumberToken` 方法

![image.png](./images/03.webp)

检查是否是数字或者为null，这里主要关注为数字的情况

![image.png](./images/04.webp)

是数字就会检测是开发环境还是测试环境，任意一个都会返回true，这样即进入后面的if中

![image.png](./images/05.webp)

此时`loginId`就会变为`1:123` 的形式，123即我们传入的token，1即admin权限id

```java
Method method = ((HandlerMethod) handler).getMethod();
NoNeedLogin noNeedLogin = ((HandlerMethod) handler).getMethodAnnotation(NoNeedLogin.class);
if (noNeedLogin != null) {
    checkActiveTimeout(requestEmployee, debugNumberTokenFlag);
    return true;
}
```

后续就是判断你所访问的controller是否有无需登录的注解，这里有关键的一行

```java
RequestEmployee requestEmployee = loginService.getLoginEmployee(loginId, request);
```

这里`requestEmployee` 最终的结果必须不为null否则就会出现未登录

![image.png](./images/06.webp)

那么就跟进看看处理逻辑

![image.png](./images/07.webp)

可以看到这里必须为存在的用户，而且后面还有权限校验，先看一下本地数据库，直接能得到管理员id就是1

![image.png](./images/08.webp)

后面从代码可以看到超管无需权限校验

![image.png](./images/09.webp)

而这个admin即为超管，id为1即可绕过

![image.png](./images/10.webp)

## 漏洞验证

随便拿个接口验证即可`/goods/exportGoods`

当`x-access-token`无值的情况

![image.png](./images/11.webp)

当不为超管的情况

![image.png](./images/12.webp)

为超管的情况

![image.png](./images/13.webp)

分析完其实这个只能算方便开发环境测试，生产环境`debugNumberTokenFlag` 返回的也是false

![image.png](./images/14.webp)

所以只能算是学习吧

## 参考

<https://mp.weixin.qq.com/s/5FFh9-4pIzIXh9OJNz_blg>

深情哥还是牛的，一开始没仔细看都没发现这个权限绕过
