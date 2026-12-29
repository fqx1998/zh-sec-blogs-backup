---
title: 记某节拍器app的一次简单破解
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2025/04/09/%E8%AE%B0%E6%9F%90%E8%8A%82%E6%8B%8D%E5%99%A8app%E7%9A%84%E4%B8%80%E6%AC%A1%E7%AE%80%E5%8D%95%E7%A0%B4%E8%A7%A3
published_at: '2025-04-09'
archived_at: '2026-12-29'
category: 08-mobile-security
tags:
- Hexo Theme Redefine
- 实战
- Reverse
- 安卓
summary: 一个适合练手的小app，不涉及native层的分析 jadx打开，直接搜索vip字符串 定位到com.eumlab.prometronome.baselib.util.UserCache的isPro方法 这里把hook掉isPro的返回值为true就可以直接使用vip功能了
  但是点进去用户界面会直接闪退，应该是后续对u...
license: 版权归原作者所有
content_hash: sha256:9860cf62931edc8f2313884cc40db5545c7fe54f794b27170173689a8697d32d
---

> **原文标题**：记某节拍器app的一次简单破解
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2025/04/09/%E8%AE%B0%E6%9F%90%E8%8A%82%E6%8B%8D%E5%99%A8app%E7%9A%84%E4%B8%80%E6%AC%A1%E7%AE%80%E5%8D%95%E7%A0%B4%E8%A7%A3>
> **发布日期**：2025-04-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

一个适合练手的小app，不涉及native层的分析

jadx打开，直接搜索vip字符串

![图片](./images/01.webp)

定位到com.eumlab.prometronome.baselib.util.UserCache的isPro方法

这里把hook掉isPro的返回值为true就可以直接使用vip功能了

![图片](./images/02.webp)

但是点进去用户界面会直接闪退，应该是后续对user中CustomerVip的实例进行了操作，但我们直接hook的isPro所以导致其实user的vip成员仍然为null

![图片](./images/03.webp)

![图片](./images/04.webp)

所以我们只需手动构造一个CustomerVip并调用该user实例的setVip方法就可以了

```iseeu
function main(){
    Java.perform(function(){

        var String = Java.use("java.lang.String");
        var CustomerVip = Java.use("com.eumlab.prometronome.baselib.data.db.entity.CustomerVip")

        var MyCustomerVip = CustomerVip.$new();
        var MyCustomerVip_level = String.$new("114514");
        var MyCustomer_customerId = String.$new("114514");
        var MyCustomer_startDate = String.$new("114514-14-19");
        var MyCustomer_endDate = String.$new("114513-14-19");
        var MyCustomerVip_level = String.$new("114514");

        MyCustomerVip.setStatus(1)
        MyCustomerVip.setVipLevel(MyCustomerVip_level);
        MyCustomerVip.setStartDate(MyCustomer_startDate)
        MyCustomerVip.setEndDate(MyCustomer_endDate)
        MyCustomerVip.setCustomerId(MyCustomer_customerId)
        dumpAllFieldValue(MyCustomerVip)

        var User = Java.use("com.eumlab.prometronome.baselib.data.db.entity.User")
        var getVip = User.getVip
        getVip.implementation = function(){
            this.setVip(MyCustomerVip)
            var result = this.getVip()
            console.log("getVip => ", result)
            return result
        }

    })
}
setImmediate(main)

//frida -U -f "com.eumlab.android.prometronome" -l
```

最后结果

![图片](./images/05.webp)
