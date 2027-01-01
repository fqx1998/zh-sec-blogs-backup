---
title: frida for windows
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/06/15/%E6%9F%90apk%E7%AE%80%E5%8D%95%E5%88%86%E6%9E%90
published_at: '2025-06-14'
archived_at: '2027-01-02'
category: 08-mobile-security
tags: []
summary: 某apk简单分析看到一些师傅有破解的文章遂想自己独立尝试 有加固 尝试脱壳机 ok啊 搞出来了 jeb打开 研究一下vip的获取方式 可以使用激活码 抓包看一眼 使用reqable进行抓包 响应 去dex中查找一下内容 查找一下字符串
  ‍ 在这里查找一下关于网络的方法 可以找得到关于
license: 版权归原作者所有
content_hash: sha256:18563dfc0c32647c21c831f71b8a1d071fa04d5bf323debd9110bf4a6e9cf665
---

> **原文标题**：frida for windows
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/06/15/%E6%9F%90apk%E7%AE%80%E5%8D%95%E5%88%86%E6%9E%90>
> **发布日期**：2025-06-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-06-152025-06-15

# 某apk简单分析

看到一些师傅有破解的文章遂想自己独立尝试

![image](./images/01.webp)

有加固 尝试脱壳机

![image](./images/02.webp)

ok啊 搞出来了 jeb打开 研究一下vip的获取方式

![image](./images/03.webp)

可以使用激活码 抓包看一眼 使用reqable进行抓包

![image](./images/04.webp)

响应

![image](./images/05.webp)

去dex中查找一下内容 查找一下字符串

![image](./images/06.webp)

‍

在这里查找一下关于网络的方法 可以找得到关于发送的请求头

![image](./images/07.webp)

‍

接下来去寻找一下解析响应的方法

![image](./images/08.webp)

找个方法交叉引用一下

```
package com.itally.base.data;

import android.text.TextUtils;
import com.alibaba.fastjson.n;
import com.alibaba.fastjson.parser.Feature;
import com.itally.base.data.bean.DailyResponse;
import com.itally.base.data.bean.Respons401;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.UUID;
import lc.a;
import mc.c;
import okhttp3.Response;
import org.greenrobot.eventbus.EventBus;
import p2.b;
import tc.e;
import y6.h;
import zb.d;

/* loaded from: 5112868.dex */
public abstract class DailyCallBack<T> extends a<DailyResponse<T>> {
    private static final String KEY = "06fdrlDr625oTBbW";
    private final Class aClass;
    private final String content;
    private c convert = new c();

    public DailyCallBack(Class cls, String str) {
        this.aClass = cls;
        this.content = str;
    }

    public abstract void loadSuccess(DailyResponse<T> dailyResponse);

    /* JADX WARN: Multi-variable type inference failed */
    @Override // lc.a, lc.b
    public void onStart(com.lzy.okgo.request.base.c<DailyResponse<T>, ? extends com.lzy.okgo.request.base.c> cVar) {
        super.onStart(cVar);
        String valueOf = String.valueOf(yb.c.a());
        cVar.headers("timestamp", valueOf);
        String uuid = UUID.randomUUID().toString();
        if (TextUtils.isEmpty(uuid)) {
            uuid = String.valueOf((int) (Math.random() * 1000000.0d));
        }
        String replace = uuid.replace("-", "");
        cVar.headers("nonce", replace);
        ArrayList arrayList = new ArrayList();
        LinkedHashMap<String, String> linkedHashMap = cVar.getHeaders().headersMap;
        String str = linkedHashMap.get("channel");
        String str2 = linkedHashMap.get("deviceinfo");
        String str3 = linkedHashMap.get("platform");
        String str4 = linkedHashMap.get("clientversion");
        String str5 = linkedHashMap.get("deviceid");
        if (!TextUtils.isEmpty(this.content)) {
            arrayList.add(this.content);
        }
        arrayList.add(str);
        if (!TextUtils.isEmpty(str2)) {
            arrayList.add(str2);
        }
        arrayList.add(str3);
        arrayList.add(str4);
        if (!TextUtils.isEmpty(str5)) {
            arrayList.add(str5);
        }
        arrayList.add(valueOf);
        arrayList.add(replace);
        Collections.sort(arrayList);
        StringBuffer stringBuffer = new StringBuffer();
        Iterator it = arrayList.iterator();
        while (it.hasNext()) {
            String str6 = (String) it.next();
            if (str6 == null) {
                str6 = "";
            }
            stringBuffer.append(str6);
        }
        String e10 = d.e(KEY.getBytes(), stringBuffer.toString().getBytes());
        h.a("yzd", e10);
        h.a("yzd", stringBuffer.toString());
        cVar.headers("signature", e10);
    }

    @Override // lc.b
    public void onSuccess(e<DailyResponse<T>> eVar) {
        loadSuccess(eVar.a());
    }

    @Override // mc.a
    public DailyResponse<T> convertResponse(Response response) throws Throwable {
        String convertResponse = this.convert.convertResponse(response);
        response.close();
        if (convertResponse == null) {
            DailyResponse<T> dailyResponse = new DailyResponse<>();
            dailyResponse.setCode(1);
            dailyResponse.setMsg("返回body为空");
            return dailyResponse;
        }
        DailyResponse<T> dailyResponse2 = (DailyResponse) com.alibaba.fastjson.a.parseObject(convertResponse, (n) new n<DailyResponse<T>>(this.aClass) { // from class: com.itally.base.data.DailyCallBack.1
        }, (Feature[]) new b[0]);
        if (dailyResponse2.getCode() == 401) {
            EventBus.getDefault().post(new Respons401(response, this.content, convertResponse));
        }
        return dailyResponse2;
    }
}
```

‍

‍

![image](./images/09.webp)

这里给了一个key

![image](./images/10.webp)

分析一下

![image](./images/11.webp)

牵扯的代码有点多懒的贴图了

```
Java.perform(function(){
let d = Java.use("zb.d");
d["e"].implementation = function (bArr, bArr2) {
    console.log(`d.e is called: bArr=${bArr}, bArr2=${bArr2}`);
    let result = this["e"](bArr, bArr2);
    console.log(`d.e result=${result}`);
    return result;
};
})
```

![image](./images/12.webp)

算法助手全勾 查找对应的内容 得出加密方式

![image](./images/13.webp)

也对应上了

![image](./images/14.webp)

![a3bb8036c004ac0f3f375c6d6f6eb6ee](./images/15.webp)

![image](./images/16.webp)

虽然但是想发送激活码搞通vip基本不可能 他应该是有自己的判断方法 找一下 根据字符串用户界面的字符串定位

‍

![image](./images/17.webp)

![image](./images/18.webp)

呃呃呃 直接hook就完了

![image](./images/19.webp)

![image](./images/20.webp)

```
Java.perform(function(){
let d = Java.use("zb.d");
d["e"].implementation = function (bArr, bArr2) {
    console.log(`d.e is called: bArr=${bArr}, bArr2=${bArr2}`);
    let result = this["e"](bArr, bArr2);
    console.log(`d.e result=${result}`);
    return result;
};

let e = Java.use("v3.e");
e["d"].implementation = function () {
    console.log(`e.d is called`);
    let result = this["d"]();
    console.log(`e.d result=${result}`);
    return true;
};

let UserInfo = Java.use("com.itally.base.data.bean.UserInfo");
UserInfo["foreverVip"].implementation = function () {
    console.log(`UserInfo.foreverVip is called`);
    let result = this["foreverVip"]();
    console.log(`UserInfo.foreverVip result=${result}`);
    return true;
};

})
```

当然这种一退再进就没了 当然也可以手搓一个模块

‍
