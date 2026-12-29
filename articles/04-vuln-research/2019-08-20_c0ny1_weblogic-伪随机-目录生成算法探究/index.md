---
title: weblogic“伪随机”目录生成算法探究
author: c0ny1
blog_name: 回忆飘如雪
blog_url: https://gv7.me/
source_url: https://gv7.me/articles/2019/weblogic-pseudo-random-dir-generation-algorithm-exploration
published_at: '2019-08-20'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- 信息安全
- 代码审计
- 漏洞艺术
- 漏洞挖掘
- 漏洞复现
- 漏洞利用
- 漏洞修复
summary: 0x01 背景说明我们在渗透测试过程中，可以很容易发现weblogic的 server name一旦被修改，其web应用有一个目录就会发生改变，导致我们在部署war拿shell时受阻。 比如bea_wls_internal这个weblogic自带web应用的web目录物理路径为：
  weblogic10.3.6.0\us...
license: 版权归原作者所有
content_hash: sha256:6fcc2e3bfdee155b14a7266a8b77a75cfc74f0d308613aafafda3046c4c6df18
---

> **原文标题**：weblogic“伪随机”目录生成算法探究
> **作者 / 博客**：c0ny1（[回忆飘如雪](https://gv7.me/)）
> **原文链接**：<https://gv7.me/articles/2019/weblogic-pseudo-random-dir-generation-algorithm-exploration>
> **发布日期**：2019-08-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 0x01 背景说明

我们在渗透测试过程中，可以很容易发现weblogic的 `server name`一旦被修改，其web应用有一个目录就会发生改变，导致我们在部署war拿shell时受阻。

比如bea_wls_internal这个weblogic自带web应用的web目录物理路径为：

**weblogic10.3.6.0\user_projects\domains\base_domain\servers\AdminServer\tmp\_WL_internal\bea_wls_internal\9j4dqk\war**

PS：为了后面的讨论，这里统一下概念，域名为`base_domain`,`server name`为`AdminServer`,web应用名为`bea_wls_internal`,伪随机目录为`9j4dqk`。

这时如果`server name`修改为`c0ny1`的话，经过测试其伪随机目录会变成`qn64ct`，即该web应用物理路径变为：

**weblogic10.3.6.0\user_projects\domains\base_domain\servers\c0ny1\tmp\_WL_internal\bea_wls_internal\qn64ct\war**

## 0x02 真随机 or 伪随机？

在此前我一直以为改目录是随机的无法。直到我做了下面的测试，将两个域的`server name`都改为`c0ny1`。

![bea_wls_internal随机目录变化](./images/01.webp)

![bea_wls9_async_reponses随机目录变化](./images/02.webp)

发现两个域下相同web应用的随机目录名相同，这说明随机数目录其实是伪随机，它是有算法来生成的。**而通过结果我们很容易就判断出该随机数和域名无关，和`server name`与`application name`有关！**

## 0x03 探究生成算法

于是我打算跟踪下weblogic源码，扒出负责生产伪随机数的算法函数。由于其生成伪随机目录在weblogic未启动完全情况下，故通过weblogic配置的调试比较难。这种情况下更好的思路是插桩，但要插哪个函数的桩呢？

我在翻阅weblogic的源码（weblogic.jar）时，着重关注文件操作和部署接口的代码，发现了一个相关性很大的方法。该函数就在weblogic的路径工具类（weblogic.application.utils.PathUtils）中。

![相关方法](./images/03.webp)

在判断不失误的情况下，我们只要知道其传入的参数值就知道改函数如何使用了。为此我编写了如下代码，使用javassist将打印函数参数值的代码注入到该函数中。

```java
import javassist.ClassPool;
import javassist.CtClass;
import javassist.CtMethod;

public class Test {
    public static void changeMethode() {
        try {
            ClassPool.getDefault().insertClassPath("/Users/c0ny1/IdeaProjects/weblogic-path-test/lib/weblogic.jar");

            // 获取需要修改的类
            CtClass cls = ClassPool.getDefault().getCtClass("weblogic.application.utils.PathUtils");
            // 获取类中的printTest方法
            CtMethod m = cls.getDeclaredMethod("generateTempPath");
            // 在方法中插入新的代码
            //m.insertBefore("System.out.println($1 + File.separator + Long.toString((long)Math.abs(var3.toString().hashCode()), 36));") ;
            // 修改该方法的内容
            m.setBody("{StringBuffer var3 = new StringBuffer();\n" +
                    "        if ($1 != null) {\n" +
                    "            var3.append($1);\n" +
                    "        }\n" +
                    "\n" +
                    "        if ($2 != null) {\n" +
                    "            var3.append(\"_\").append($2);\n" +
                    "        }\n" +
                    "\n" +
                    "        if ($3 != null) {\n" +
                    "            var3.append(\"_\").append($3);\n" +
                    "        }\n" +
                    "\n" +
                    "        String str = $2 + java.io.File.separator + Long.toString((long)Math.abs(var3.toString().hashCode()), 36);\n" +
                    "        System.out.println(\"[+] p1:\" + $1);\n" +
                    "        System.out.println(\"[+] p2:\" + $2);\n" +
                    "        System.out.println(\"[+] p3:\" + $3);\n" +
                    "        System.out.println(\"[+] \" + str);\n" +
                    "        return str;}");

            // 解除代码锁定,恢复可编辑状态
            cls.defrost();
            // 写出到外存中
            cls.writeFile("./PathUtils.class");
            // testJarClass.writeFile(other path);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    public static void main(String[] args) {
        changeMethode();
    }
}
```

![被注入代码后的PathUtils类](./images/04.webp)

将插桩后的PathUtils类通过Winrar软件覆盖weblogic.jar原来的类，然后重新启动weblogic，即可从控制台查看到如下：

![weblogic重启运行结果](./images/05.webp)

由此我们知道web应用bea_wls9_async_response的随机目录被生成时，该函数被调用并传入`server name`和`application name`，这也验证我们之前的猜想。

```java
generateTempPath("c0ny1","bea_wls9_async_response","bea_wls9_async_response.war")
```

## 0x04 伪随机目录生成代码编写

到这里写计算伪随机目录生成程序就是很简单的事了。

```java
public class WeblogicPathBuilder {
    public static String generateTempPath(String paramString1, String paramString2, String paramString3) {
        StringBuffer stringBuffer = new StringBuffer();

        if (paramString1 != null) stringBuffer.append(paramString1);

        if (paramString2 != null) {
            stringBuffer.append("_").append(paramString2);
        }

        if (paramString3 != null) {
            stringBuffer.append("_").append(paramString3);
        }
        return Long.toString(Math.abs(stringBuffer.toString().hashCode()), 36);
    }

    public static void main(String[] args) {
        String ServerName = args[0];
        String AppName = args[1];
        String AppWarName = AppName + ".war";
        System.out.println(generateTempPath(ServerName,AppName,AppWarName));
    }
}
```

计算结果和weblogic实际生成完全吻合！！！

![计算结果](./images/06.webp)

之后的几天逛Github时，发现早就有人发现其规律。

<https://github.com/dr0op/WeblogicScan/blob/master/app/plugins/CVE-2019-2618.py>
