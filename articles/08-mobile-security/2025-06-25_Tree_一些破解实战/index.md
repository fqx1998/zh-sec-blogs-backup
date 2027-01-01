---
title: 一些破解实战
author: Tree
blog_name: TreeSec
blog_url: https://treesec.cn/
source_url: https://treesec.cn/posts/fadb8e88
published_at: '2025-06-25'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- Android
- 脱壳
- 破解
summary: 安卓破解实战
license: 版权归原作者所有
content_hash: sha256:486b7630f7efe84c37eb02569638b0dc5306ee5e5808cddbf1770f56c2cdc3a6
---

> **原文标题**：一些破解实战
> **作者 / 博客**：Tree（[TreeSec](https://treesec.cn/)）
> **原文链接**：<https://treesec.cn/posts/fadb8e88>
> **发布日期**：2025-06-25 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 笔趣阁

## 去签

首先尝试一下签名然后安装看看有无异常

[APK去签Pro](https://wwoo.lanzouu.com/isw6a2sv0r8h) 密码`d86s`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743949941087-4056aedb-36de-4d3d-9e97-3ff84780b42f.png)

签名后安装会闪退，用算法助手看看日志

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743950620828-db1dcf63-1a10-4e89-b8f4-c257a1eacbf0.png)

应该就是有签名校验，懒得手撕了，直接 APK去签Pro 去签

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743951413363-239e06b1-0765-46ca-a4d5-ffd7a5e7c52b.png)

任意选择一个去签方式即可

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743952322590-d0d78dd9-b60a-44b5-bccc-f3fd01e24def.png)

## VIP破解

用 MT 的 Dex编辑器++ 打开 dex 文件

搜索一下常量`会员`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743953151230-78840894-a68a-4b44-ba50-b117261eab2d.png)

`VIP会员`点击搜索定位到方法

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743953247043-5db7580a-6879-45ef-a128-435ecc6d5af6.png)

导航到方法开头

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743953645672-f4207d91-ef63-4a3f-aced-6b38523171ee.png)

转成 Java 看看逻辑

```java
private void initLoginInfo() {
        CharSequence stringBuilder;
        boolean isLogin = CacheUtils.isLogin();	//CacheUtils.isLogin()检查用户是否登录
        boolean isVip = CacheUtils.isVip();		//CacheUtils.isVip()判断是否为VIP会员
        TextView textView = this.tvUsername;
        if (isLogin) {							//已登录显示ID否则显示注册/登录
            StringBuilder stringBuilder2 = new StringBuilder();
            stringBuilder2.append("ID：");
            stringBuilder2.append(CacheUtils.getLoginData().getUserName());
            stringBuilder = stringBuilder2.toString();
        } else {
            stringBuilder = "注册/登录";
        }
        textView.setText(stringBuilder);	//tvStatus控件根据VIP状态显示"VIP会员"（黄色）或"普通会员"（白色）
        this.tvStatus.setText(isVip ? "VIP会员" : "普通会员");
        this.tvStatus.setTextColor(Color.parseColor(isVip ? "#FEDB1F" : "#FFFFFF"));
        int i = 0;							//llDeleteAccount和llExit两个布局的可见性由登录状态控制：登录可见，否则隐藏。
        this.llDeleteAccount.setVisibility(isLogin ? 0 : 8);
        LinearLayout linearLayout = this.llExit;
        if (!isLogin) {
            i = 8;
        }
        linearLayout.setVisibility(i);
}
```

回到 smali 代码，我们直接把`isLogin()`修改成`isVip()`这样就不会验证是否登录了

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743954535003-7cf7f3e0-b1c4-4da4-9600-08c487167bce.png)

接下来跳转到`com.xxoo.net.net.CacheUtils`类的`isVip`方法

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743955142694-05c23bef-e137-4c94-8ffb-694e65e06733.png)

### isVip逻辑分析

将`CacheUtils`类转为 Java 理解一下

```java
//
// Decompiled by Jadx (from NP Manager)
//
package com.xxoo.net.net;

import android.content.Context;
import android.content.SharedPreferences;
import android.content.SharedPreferences.Editor;
import android.text.TextUtils;
import android.util.Base64;
import android.util.Log;
import com.xxoo.net.net.-$.Lambda.CacheUtils.RxV7noXQYex-FH75g0IDX27hExY;
import com.xxoo.net.net.common.vo.LoginVO;
import com.xxoo.net.net.common.vo.UserFeatureVO;
import com.xxoo.net.net.common.vo.UserPassword;
import com.xxoo.net.net.constants.FeatureEnum;
import com.xxoo.net.net.constants.SysConfigEnum;
import com.xxoo.net.net.util.GsonUtil;
import java.nio.ByteBuffer;
import java.nio.charset.Charset;
import java.util.Map;
import org.json.JSONException;
import org.json.JSONObject;

public class CacheUtils {
    private static String SHARED_PREFERENCE_KEY;
    private static Context context;

    public static boolean isLogin() {
        boolean z = false;
        try {
            if (TextUtils.isEmpty(getUserPassword().getUserName())) {
                return false;
            }
            String token = getToken();
            if (TextUtils.isEmpty(token)) {
                return false;
            }
            String[] split = token.split("\\.");
            if (split.length != 3) {
                return false;
            }
            token = Charset.forName("utf-8").decode(ByteBuffer.wrap(Base64.decode(split[1], 8))).toString();
            try {
                StringBuilder stringBuilder = new StringBuilder();
                stringBuilder.append("token payload: ");
                stringBuilder.append(token);
                Log.d("lhp", stringBuilder.toString());
                if (new JSONObject(token).optLong("exp", TimeUtils.getTimeAfterNow(1, TimeUnitEnum.DAY).getTime()) * 1000 > System.currentTimeMillis()) {
                    z = true;
                }
                return z;
            } catch (JSONException e) {
                e.printStackTrace();
                return false;
            }
        } catch (Exception e2) {
            e2.printStackTrace();
            return false;
        }
    }

    public static LoginVO getLoginData() {
        SharedPreferences publicPreferences = getPublicPreferences();
        String str = "loginData";
        if (!publicPreferences.contains(str)) {
            return new LoginVO();
        }
        String string = publicPreferences.getString(str, "");
        if (TextUtils.isEmpty(string)) {
            return new LoginVO();
        }
        try {
            return (LoginVO) GsonUtil.fromJson(string, new 1().getType());
        } catch (Exception e) {
            e.printStackTrace();
            return new LoginVO();
        }
    }

    private static boolean isTokenValid() {
        String token = getToken();
        boolean z = false;
        if (TextUtils.isEmpty(token)) {
            return false;
        }
        String[] split = token.split("\\.");
        if (split.length != 3) {
            return false;
        }
        token = Charset.forName("utf-8").decode(ByteBuffer.wrap(Base64.decode(split[1], 8))).toString();
        try {
            StringBuilder stringBuilder = new StringBuilder();
            stringBuilder.append("token payload: ");
            stringBuilder.append(token);
            Log.d("lhp", stringBuilder.toString());
            if (new JSONObject(token).optLong("exp", TimeUtils.getTimeAfterNow(1, TimeUnitEnum.DAY).getTime()) * 1000 > System.currentTimeMillis()) {
                z = true;
            }
            return z;
        } catch (JSONException e) {
            e.printStackTrace();
            return false;
        }
    }

    public static void setConfigs(Map<String, String> map) {
        getConfigPreferences().edit().clear().apply();
        Editor edit = getConfigPreferences().edit();
        for (String str : map.keySet()) {
            edit.putString(str, (String) map.get(str));
        }
        edit.apply();
    }

    public static UserPassword getUserPassword() {
        SharedPreferences publicPreferences = getPublicPreferences();
        String str = "login.userName";
        if (!publicPreferences.contains(str)) {
            return new UserPassword();
        }
        String str2 = "";
        return new UserPassword(publicPreferences.getString(str, str2), publicPreferences.getString("login.password", str2));
    }

    public static void setLoginData(LoginVO loginVO) {
        String str = "loginData.token";
        getPublicPreferences().edit().putString("loginData", GsonUtil.toJson(loginVO)).putString(str, loginVO.getToken()).apply();
    }

    public static boolean canUse(FeatureEnum featureEnum) {
        try {
            UserFeatureVO userFeatureVO = (UserFeatureVO) Linq.of(getLoginData().getUserFeatures()).first(new RxV7noXQYex-FH75g0IDX27hExY(featureEnum));
            if (userFeatureVO != null && userFeatureVO.isValid()) {
                return true;
            }
        } catch (Exception e) {
            e.printStackTrace();
        }
        return false;
    }

    public static void save(String str, String str2) {
        getPublicPreferences().edit().putString(str, str2).apply();
    }

    public static void setUserNamePassword(String str, String str2) {
        getPublicPreferences().edit().putString("login.userName", str).putString("login.password", str2).apply();
    }

    public static void exitLogin() {
        getPublicPreferences().edit().clear().apply();
    }

    public static boolean getConfigBoolean(String str, boolean z) {
        try {
            return Boolean.valueOf(getConfig(str, String.valueOf(z))).booleanValue();
        } catch (Exception unused) {
            return z;
        }
    }

    public static int getConfigInt(String str, int i) {
        try {
            return Integer.valueOf(getConfig(str, String.valueOf(i))).intValue();
        } catch (Exception unused) {
            return i;
        }
    }

    public static void init(Context context) {
        context = context;
        SHARED_PREFERENCE_KEY = context.getPackageName();
    }

    public static String getADConfig(SysConfigEnum sysConfigEnum) {
        return getPublicPreferences().getString(sysConfigEnum.getKeyName(), sysConfigEnum.getValue());
    }

    public static String getADConfig(String str, String str2) {
        return getPublicPreferences().getString(str, str2);
    }

    public static String getConfig(SysConfigEnum sysConfigEnum) {
        return getConfigPreferences().getString(sysConfigEnum.getKeyName(), sysConfigEnum.getValue());
    }

    public static String getConfig(String str, String str2) {
        return getConfigPreferences().getString(str, str2);
    }

    public static boolean getConfigBoolean(SysConfigEnum sysConfigEnum) {
        return getConfigBoolean(sysConfigEnum.getKeyName(), sysConfigEnum.getValueBoolean());
    }

    public static int getConfigInt(SysConfigEnum sysConfigEnum) {
        return getConfigInt(sysConfigEnum.getKeyName(), sysConfigEnum.getValueInt());
    }

    private static SharedPreferences getConfigPreferences() {
        return getSharedPreferences("CONFIG");
    }

    private static SharedPreferences getPublicPreferences() {
        return getSharedPreferences(SHARED_PREFERENCE_KEY);
    }

    private static SharedPreferences getSharedPreferences(String str) {
        return context.getSharedPreferences(str, 0);
    }

    public static String getToken() {
        return getPublicPreferences().getString("loginData.token", "");
    }

    public static boolean isNeedPay() {
        return getConfigBoolean("ischarge", false);
    }

    public static boolean isPay() {
        return isNeedPay() && !isVip();
    }

    public static boolean isVip() {
        return canUse(FeatureEnum.YUMAO_BOOK);
    }
}
```

我们只看对我们有用的，

#### 方法定义

`isVip()`方法定义直接调用 `canUse(FeatureEnum.YUMAO_BOOK)`，通过检查用户是否具备 `YUMAO_BOOK` 功能来判断是否是VIP。

```java
public static boolean isVip() {
    return canUse(FeatureEnum.YUMAO_BOOK);
}
```

#### 依赖的 canUse 方法

```java
public static boolean canUse(FeatureEnum featureEnum) {
    try {
        // 从登录数据中获取用户功能列表，并筛选匹配的 FeatureEnum
        UserFeatureVO userFeatureVO = (UserFeatureVO) Linq.of(getLoginData().getUserFeatures())
                .first(new RxV7noXQYex-FH75g0IDX27hExY(featureEnum));

        // 检查功能是否有效
        if (userFeatureVO != null && userFeatureVO.isValid()) {
            return true;
        }
    } catch (Exception e) {
        e.printStackTrace();
    }
    return false;
}
```

通过 `Linq` 工具类筛选出与 `FeatureEnum.YUMAO_BOOK` 匹配的功能。

##### 数据来源与依赖

- `getLoginData()：`

从 `SharedPreferences` 中读取缓存的登录数据（`loginData` 键）。反序列化为 `LoginVO` 对象，包含用户的功能列表 `userFeatures`。

- `UserFeatureVO：`

表示用户功能的实体类，可能包含功能的有效期、状态等字段。`isValid()`方法可能检查时间有效性（例如会员是否过期）。

#### UserFeatureVO

我们到`com.xxoo.net.net.constants.FeatureEnum`类看看`isValid()`方法，就是一个是否在有效期的检查

```java
public boolean isValid() {
    if (!this.limitAmount || this.amount > 0) {
        if (this.limitExpireTime) {
            Timestamp timestamp = this.expireTime;
            if (timestamp != null && timestamp.getTime() > System.currentTimeMillis()) {
            }
        }
        return true;
    }
    return false;
}
```

其实再看下去也不需要了，我们基本可以确定，将`isVip`强制返回 true 应该就可以破解了

回到`isVip`的`smali`代码，在`return v0`前加上`const/4 v0,0x1`即强制把`return`返回值赋值为`1`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743957676533-6fae6eef-f25b-4fca-a708-7aef15362a20.png)

同样`isLogin`返回值前也可以加上

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743957907770-03d4fdaa-b4a4-4ae4-9aea-72061b9f9fdb.png)

保存后安装

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1743958054822-0b5ecbe5-41ce-4408-94d6-0aed057854a4.png)

# forest 专注森林

## 脱壳

有腾讯御安全的壳

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744366105493-388c204b-d663-4598-bad9-00b2ec434162.png)

### frida_dump

[frida_dump/dump_dex.js at master · lasting-yang/frida_dump](https://github.com/lasting-yang/frida_dump/blob/master/dump_dex.js)

利用 frida dump dex

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744366638395-0e4a0aaa-df2d-480e-89dd-3441741c95e1.png)

### DEX修复

全选修复一下 DEX

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744367147411-b12d43ec-6c9d-49d7-8588-198279b703c2.png)

重命名一下

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744367243044-da6e1d70-5a20-4341-81e2-50e8082fee79.png)

### 入口点修改

MT管理修改 xml 会闪退，这里使用 NP管理器

用DEX编辑Plus 打开 dex

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744367743754-4753b40b-4ccc-4480-a6ed-aa898ee0cf0f.png)

找到`com.wrapper.proxyapplication.WrapperProxyApplication`方法

找到入口方法名`cc.forestapp.applications.ForestApp`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744367925814-ea28e834-cd4d-479f-81ef-38612ae9e893.png)

编辑`AndroidManifest.xml`，找到入口方法`MyWrapperProxyApplication`

替换成`cc.forestapp.applications.ForestApp`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368017308-ee4d8085-6d03-47a9-97eb-29b36eeae348.png)

保存即可，记得不要自动签名

### dex替换

回到 MT管理器 将 dump 的 dex 替换回安装包里

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368282569-b6a2079f-a080-4859-9af9-75e1072e787f.png)

### 特征删除

主要有几个特征需要删除

主目录下的`tencent_stub`
`assets`目录下的`0OO00l111l1l`、`o0oooOO0ooOo.dat`、`t86`、`tosversion`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368555141-42443793-d563-4814-9785-2ec4bb88872c.png)

`lib`目录下个架构的`so`文件里的
`libshella-x.so`（x为版本号）、`libshell-super.2019.so`（这个可能没有）

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368774305-63baa026-386c-45f6-a3c0-ec1fd456f6ff.png)

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368809719-b9c7f17f-42bc-4e0b-9dff-ea4908bb284f.png)

## 去签

修改完成后可以看到已经没有加固了。

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368872318-51843b15-d4d4-448c-a2b2-3da435da1b71.png)

我们需要过一下签名校验，点击功能-去除签名校验

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744368949822-3236b55d-523c-4b35-89df-07ff86e4095b.png)

完成，安装即可

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744369012433-6947b793-0fbf-4473-8679-8253a5d1d444.png)

可正常打开运行

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744369079352-7a5f398b-5f6f-4048-ae3a-5cf9f5f1dea0.png)

## 破解

搜索方法名`ispremium`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744369199504-3bbd4216-057a-4cdb-9f7e-9b61db50f4a4.png)

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744369304239-3f7658d2-7391-4bdc-8f9d-aa040759df46.png)

定位到 smali 代码

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744370405592-0aef0c59-6ec1-4725-8dac-b51a973a6301.png)

转为 Java 阅读一下

```java
public void setIsPremium(boolean z) {
    if (!isPremium() && z) {						//仅在用户升级为Premium时触发
        ArrayList arrayList = new ArrayList();		//创建一个包含 UserDefault 配置的列表，并将其持久化
        arrayList.add(new UserDefault(UDKeys.S1.name(), String.valueOf(false)));
        UserDefault.c.O(getContext(), arrayList);	//存储配置
    }
    put(isPremiumKey, z);							//更新本地存储的Premium状态
    this.mIsPremiumFlow.setValue(Boolean.valueOf(z));
}
public boolean isPremium() {
    boolean z = false;
    if (getBoolean(isPremiumKey, false) || getBoolean(isASUnlockedKey, false) || getBoolean(isCTUnlockedKey, false)) {
        z = true;
    }	//用户满足以下任一条件即为Premium：
        //直接标记为Premium（isPremiumKey）。
        //通过其他途径解锁（isASUnlockedKey 或 isCTUnlockedKey）
    Boolean valueOf = Boolean.valueOf(z);	//将当前状态同步到 mIsPremiumFlow
    MutableStateFlow mutableStateFlow = this.mIsPremiumFlow;
    if (mutableStateFlow != null) {
        mutableStateFlow.setValue(valueOf);
    }
    return valueOf.booleanValue();			//返回最终的Premium状态。
}
```

分析完，和上面思路一样，同样是在`return`前加`const/4 v0,0x1`把返回值改为`1`

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744370550031-c3fba81a-92f9-4c0a-a709-cb836b00bf38.png)

![](https://cdn.nlark.com/yuque/0/2025/png/34882471/1744370855169-7155ff6f-57c8-4726-ba6c-ed709f4edb06.png)
