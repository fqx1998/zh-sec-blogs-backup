---
title: cobaltstrike3.8 破解版
author: Ridter
blog_name: Evi1cg's blog
blog_url: https://evi1cg.me/
source_url: https://evi1cg.me/archives/CobaltStrike_3_8_Cracked-html.html
published_at: '2017-09-07'
archived_at: '2026-12-29'
category: 02-redteam-intranet
tags:
- cobaltstrike
summary: '之前一直想下载3.8，但是没下载到，看到小伙伴留言发了一个试用版的链接（安全性未知）。链接：戳我 然后就下载了一下,发现这个并不是破解版。如下图: 所以就对其进行了简单的修改，并把方法分享给大家，以便大家使用。首先，对cobaltstrike.jar进行解压，解压以后找到common\License.class,使用j...'
license: 版权归原作者所有
content_hash: sha256:4dffa723a5815ab3e8d8f2a5806fd642447d11bd0e80450581a21bd2cc6b4f0f
---

> **原文标题**：cobaltstrike3.8 破解版
> **作者 / 博客**：Ridter（[Evi1cg's blog](https://evi1cg.me/)）
> **原文链接**：<https://evi1cg.me/archives/CobaltStrike_3_8_Cracked-html.html>
> **发布日期**：2017-09-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![C568E2BB-3369-4EB1-993A-EBEA12790162.png](./images/01.webp)

之前一直想下载3.8，但是没下载到，看到小伙伴留言发了一个试用版的链接（安全性未知）。

![B49E21D6-8C9D-405B-AA10-B0B3B3275F95.png](./images/02.webp)

链接：[戳我](https://f001.backblazeb2.com/file/thedarkcloud/cobaltstrike/cobaltstrike-trial.tgz)

然后就下载了一下,发现这个并不是破解版。如下图:

![E0C37677-323F-4D1A-A00D-0CC6068D73A1.png](./images/03.webp)

所以就对其进行了简单的修改，并把方法分享给大家，以便大家使用。
首先，对cobaltstrike.jar进行解压，解压以后找到**`common\License.class`**,使用[jad](https://varaneckas.com/jad/)进行反编译。

```bash
C:\Users\evi1cg\Desktop\jad>jad License.class
Parsing License.class... Generating License.jad
```

之后编辑License.jad文件，修改以下参数。找到life,修改为**65535L**:

![4E7F56F9-72A6-4038-BAD5-778BC8FAF54C.png](./images/04.webp)

之后将License.jad重命名为License.java，置于解压以后的CobaltStrike的根目录，之后使用javac进行编译。

```bash
javac -classpath . License.java
```

编译以后得到License.class，使用winrar打开未解压的CobaltStrike，使用修改后的License.class替换原来的License.class即可。

如果不想打开的时候弹框，可使用以下License.java进行编译

```java
package common;

import aggressor.Prefs;

public class License
{

    public License()
    {
    }

    private static long getTimeSinceStart()
    {
        Prefs prefs = Prefs.getPreferences();
        today = System.currentTimeMillis();
        start = prefs.getLongNumber("cobaltstrike.start.int", 0L);
        if(start == 0L)
        {
            prefs.set("cobaltstrike.start.int", (new StringBuilder()).append("").append(today).append("").toString());
            prefs.save();
            start = today;
        }
        difference = (today - start) / 0x5265c00L;
        return difference;
    }

    public static void checkLicenseGUI()
    {
        getTimeSinceStart();
    }

    public static boolean isTrial()
    {
        return true;
    }

    public static void checkLicenseConsole()
    {
    }

    private static long life = 65535L;
    private static long today = 0L;
    private static long start = 0L;
    private static long difference = 0L;

}
```

在这里有个坑，参照这个[文章](http://dobest1.com/cobalt-strike-cracked/)进行破解是有问题的，他直接修改了common.License.isTrial()的返回值为flase。

```java
public static boolean isTrial()
  {
    return true;
    // 必须修改函数
    // return false; //edit here
  }
```

导致在ArtifactUtils类中处理函数XorEncode直接走向payload的Encode。

```processing
public static byte[] XorEncode(byte data[], String arch)
{
    if(License.isTrial())
    {
        CommonUtils.print_trial((new StringBuilder()).append("Disabled ").append(arch).append(" payload stage encoding.").toString());
        return data;
    }
    AssertUtils.Test(data.length > 16384, "XorEncode used on a stager (or some other small thing)");
    AssertUtils.TestArch(arch);
    if("x86".equals(arch))
    {
        byte decoder[] = CommonUtils.pickOption("resources/xor.bin");
        byte payload[] = XorEncoder.encode(data);
        return CommonUtils.join(decoder, payload);
    }
    if("x64".equals(arch))
    {
        byte decoder[] = CommonUtils.readResource("resources/xor64.bin");
        byte payload[] = XorEncoder.encode(data);
        return CommonUtils.join(decoder, payload);
    } else
    {
        return new byte[0];
    }
}
```

但是由于试用版不存在xor.bin以及xor64.bin,所以会导致无法创建监听。所以我们还是只改时间好了。然后我们的cs就可以使用了，缺点就是不能加密payload。

![5CE4860A-6B52-4E1F-A895-48EBFE03657F.png](./images/05.webp)

修改版下载链接: 链接: [戳我](https://pan.baidu.com/s/1o8icLaq) 密码: 86f3 **安全性请自行验证！！**
