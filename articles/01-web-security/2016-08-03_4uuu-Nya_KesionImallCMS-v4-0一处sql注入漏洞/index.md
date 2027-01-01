---
title: KesionImallCMS v4.0一处sql注入漏洞
author: 4uuu Nya
blog_name: 4uuu Nya HomePage
blog_url: https://qvq.im/
source_url: https://qvq.im/post/kesionimall-cms-sqli
published_at: '2016-08-03'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- 4uuu
- security
- web
- Iot
- CTF
summary: 之前发在补天上的。搬过来 用户登录页面在 user/userlogin.aspx，看看点击登录按钮后的处理 1 2 3 4 5 6 7 8 9 10 11 12 protected void Button1_Click(object
  sender, EventArgs e) {
license: 版权归原作者所有
content_hash: sha256:10f51190f465aada4f2da77e4847e5628f43f3bcfcccde77602fd15d5c384611
---

> **原文标题**：KesionImallCMS v4.0一处sql注入漏洞
> **作者 / 博客**：4uuu Nya（[4uuu Nya HomePage](https://qvq.im/)）
> **原文链接**：<https://qvq.im/post/kesionimall-cms-sqli>
> **发布日期**：2016-08-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2016-08-03
约 544 字
预计阅读 2 分钟

之前发在补天上的。搬过来

用户登录页面在 user/userlogin.aspx，看看点击登录按钮后的处理

```
    protected void Button1_Click(object sender, EventArgs e)
    {
        string text = this.UserName.Text;
       string text2 = this.PassWord.Text;
       Utils.MD5(text2, 16);
       int int_ = 0;
       if (this.Cookies.Checked)
       {
            int_ = 3;
       }
        this.method_2(text, text2, this.VerifyCode.Text, int_, true);
    }
```

跟入method2，发现是一堆一堆的登录验证流程，非常繁琐，验证登录成功之后，会进入method3的方法中显示判断用户是否被锁定之类的，然后可以看到一句有意思的代码

```csharp
    CheckUserLogin.UpdateLoginInfo(username, password, lastlogintime, int_0, rndPassWord);
```

跟进去发现这是登录成功后，更新一些和当前用户相关的信息，看到这个地方

```
    DataFactory.ExecuteNonQuery(string.Concat(new string[]
    {
        "Update KS_ProShoppingCart Set UserName='",
        username,
        "' Where userName='",
        BaseFun.GetTempUserName(),
        "'"
    }));
    DataFactory.ExecuteNonQuery(string.Concat(new string[]
    {
        "Update KS_ProAddress Set UserName='",
        username,
        "' Where userName='",
        BaseFun.GetTempUserName(),
        "'"
    }));
```

更新购物车和地址信息，跟入 BaseFun.GetTempUserName方法

```
    public static string GetTempUserName()
    {
            string text = KSCMS.GetCookie("myShop", "userName");
            if (string.IsNullOrEmpty(text))
            {
                    text = Utils.RndNum(12).ToLower();
                    HttpCookie httpCookie = new HttpCookie("myShop" + KSCMS.SiteSN);
                    if (BaseConfigManage.AllowSubDomain.ToLower().Equals("true"))
                    {
                            httpCookie.Domain = BaseConfigManage.RootDomain;
                    }
                    httpCookie.Values.Add("userName", text);
                    httpCookie.Expires = DateTime.Now.AddDays(30.0);
                    HttpContext.Current.Response.AppendCookie(httpCookie);
            }
            return text;
    }
```

取cookie中myshop，如果不为null或者空就返回这个值，看看怎么取的

```
    public static string GetCookie(string Key, string Name)
    {
        string result;
        try
        {
                result = HttpUtility.UrlDecode(Utils.GetCookie(Key, Name));
        }
        catch
        {
                result = string.Empty;
        }
        return result;
    }
```

做个UrlDecode就返回回来了，没有任何过滤措施，那么回过头来看看更新信息的地方，在登陆之前修改一条myshop的cookie，值为注入语句，然后去登录一个正常用户，登陆成功的时候就是注入成功的时候，demo演示

![354f164626194d0a2ac2cef34b2d60af.jpg](./images/01.webp)

![7d31eb8398c8f606242fed9e854c126e.jpg](./images/02.webp)
