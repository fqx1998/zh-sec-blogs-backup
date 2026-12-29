---
title: Java下多种执行命令的姿势及问题 | Y4er
author: Y4er
blog_name: Y4er's Blog
blog_url: https://y4er.com/
source_url: https://y4er.com/posts/java-exec-command
published_at: '2020-01-30'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Java
summary: Java中执行命令有很多姿势，但是有时候带有|, 等符号的命令没办法正常执行。为什么呢？
license: 版权归原作者所有
content_hash: sha256:d161056eb0f4ddca491b87b901c602e465bea25ff1cec4afeb8dad28cf6e34c1
---

> **原文标题**：Java下多种执行命令的姿势及问题 | Y4er
> **作者 / 博客**：Y4er（[Y4er's Blog](https://y4er.com/)）
> **原文链接**：<https://y4er.com/posts/java-exec-command>
> **发布日期**：2020-01-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[← 全部文章](/posts/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)

# Java下多种执行命令的姿势及问题

Java中执行命令有很多姿势，但是有时候带有|, 等符号的命令没办法正常执行。为什么呢？

Y4er2020年1月30日5 分钟阅读

[#Java](/tags/Java/)

文章目录

[命令执行](#命令执行)[Runtime](#runtime)[ProcessBuilder](#processbuilder)[ProcessImpl](#processimpl)[问题](#问题)[Windows](#windows)[Linux](#linux)[better？](#better)

Java中执行命令有很多姿势，但是有时候带有`|`,`<`,`>`等符号的命令没办法正常执行。为什么呢？

## 命令执行

要想了解为什么，我们首先需要知道Java中有哪些方式可以执行命令。

### Runtime

```java
package exec;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;

public class RuntimeExec {

    public static void main(String[] args) throws Exception {
        InputStream in = Runtime.getRuntime().exec("whoami").getInputStream();
        byte[] bcache = new byte[1024];
        int readSize = 0;   //每次读取的字节长度
        ByteArrayOutputStream infoStream = new ByteArrayOutputStream();
        while ((readSize = in.read(bcache)) > 0) {
            infoStream.write(bcache, 0, readSize);
        }
        System.out.println(infoStream.toString());
    }
}
```

![20200130160246](./images/01.webp)

### ProcessBuilder

```java
package exec;

import java.io.ByteArrayOutputStream;
import java.io.InputStream;

public class ProcessExec {
    public static void main(String[] args) {
        try {
            InputStream in = new ProcessBuilder("whoami").start().getInputStream();
            byte[] bs = new byte[2048];
            int readSize = 0;   //每次读取的字节长度
            ByteArrayOutputStream infoStream = new ByteArrayOutputStream();
            while ((readSize = in.read(bs)) > 0) {
                infoStream.write(bs, 0, readSize);
            }
            System.out.println(infoStream.toString());
        } catch (Exception e) {
            System.out.println(e.toString());
        }
    }
}
```

![20200130160321](./images/02.webp)

### ProcessImpl

ProcessImpl是更为底层的实现，Runtime和ProcessBuilder执行命令实际上也是调用了ProcessImpl这个类，对于ProcessImpl类我们不能直接调用，但是可以通过反射来间接调用ProcessImpl来达到执行命令的目的。

```java
package exec;

import java.io.ByteArrayOutputStream;
import java.lang.ProcessBuilder.Redirect;
import java.lang.reflect.Method;
import java.util.Map;

public class ProcessImplExec {
    public static void main(String[] args) throws Exception {
        String[] cmds = new String[]{"whoami"};
        Class clazz = Class.forName("java.lang.ProcessImpl");
        Method method = clazz.getDeclaredMethod("start", String[].class, Map.class, String.class, Redirect[].class, boolean.class);
        method.setAccessible(true);
        Process e = (Process) method.invoke(null, cmds, null, ".", null, true);
        byte[] bs = new byte[2048];
        int readSize = 0;
        ByteArrayOutputStream infoStream = new ByteArrayOutputStream();
        while ((readSize = e.getInputStream().read(bs)) > 0) {
            infoStream.write(bs, 0, readSize);
        }
        System.out.println(infoStream.toString());
    }
}
```

![20200130160338](./images/03.webp)

## 问题

了解了Java中的几种执行命令的函数，我们来看下有什么问题。

### Windows

在windows中，命令前缀要加`cmd /c`

```java
package exec;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.Charset;
import java.util.Timer;

public class RuntimeExec {

    public static void main(String[] args) {
        Process process = null;
        try {
            String cmd ="echo 1 > 1.txt";
            process = Runtime.getRuntime().exec(cmd);
            BufferedReader br = new BufferedReader(new InputStreamReader(process.getInputStream(), Charset.forName("gbk")));
            String line = null;
            while ((line = br.readLine()) != null) {
                System.out.println(line);
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
```

![20200130160405](./images/04.webp)

加上`cmd /c`之后

![20200130160425](./images/05.webp)

打断点分析下，跟进exec()函数java.lang.Runtime#exec(java.lang.String)

```java
public Process exec(String command) throws IOException {
    return exec(command, null, null);
}
```

继续跟进

```java
public Process exec(String command, String[] envp, File dir)
    throws IOException {
    if (command.length() == 0)
        throw new IllegalArgumentException("Empty command");

    StringTokenizer st = new StringTokenizer(command);
    String[] cmdarray = new String[st.countTokens()];
    for (int i = 0; st.hasMoreTokens(); i++)
        cmdarray[i] = st.nextToken();
    return exec(cmdarray, envp, dir);
}
```

先判断了command传入的命令是否为空，然后经过StringTokenizer类

![20200130160447](./images/06.webp)

继续往下看之后发现，经过StringTokenizer类之后返回了一个以空格分隔的数组

![20200130160500](./images/07.webp)

接着往下跟发现走到了

```java
public Process exec(String[] cmdarray, String[] envp, File dir)
    throws IOException {
    return new ProcessBuilder(cmdarray)
        .environment(envp)
        .directory(dir)
        .start();
}
```

也就是说Runtime的底层实际上还是ProcessBuilder。我们知道ProcessBuilder.start方法是命令执行，那么跟进这个start()。

![20200130160527](./images/08.webp)

发现`String prog = cmdarray[0]`拿到的就是我们可执行文件，然后判断security是否为null，如果不为null就会校验checkExec。接下来return了一个java.lang.ProcessImpl.start

![20200130160548](./images/09.webp)

也就是说Runtime和ProcessBuilder的底层实际上都是ProcessImpl。而不能执行echo命令的原因是因为java找不到这个东西，也就是没有环境变量。所以加上`cmd /c`就行了。

### Linux

在谈Linux下的问题时，我们首先要知道一个点

![20200130160612](./images/10.png)

如图所示，`/bin/sh -c echo 111 > 3.txt`虽然也创建了文件，但是并没有内容，也就是说我们一般通过`/bin/sh -c "echo 111 > 3.txt"`这种方式来写文件，转化为代码的话就是

```java
String command="/bin/sh -c \"echo 111 > 3.txt\""
```

但是在上文我们知道了一点，`StringTokenizer`会根据空格将我们的命令划分为数组，那么我们的命令会被划分为`{"/bin/sh","-c",""echo","111",">","3.txt""}`，那么整个命令就变味了，达不到我们想要的效果。

怎么办呢？在ProcessBuilder中有几个构造方法，当传入字符串时会分割为数组

```java
public ProcessBuilder(String... command) {
    this.command = new ArrayList<>(command.length);
    for (String arg : command)
        this.command.add(arg);
}

public ProcessBuilder(List<String> command) {
    if (command == null)
        throw new NullPointerException();
    this.command = command;
}
```

但是传入的是字符串数组时会直接`this.command = command`，避免了`StringTokenizer`的空格问题。

```java
package exec;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.Charset;

public class RuntimeExec {

    public static void main(String[] args) {
        Process process = null;
        try {
            String[] cmd = {"/bin/sh", "-c", "echo 111 > 3.txt"};
            process = Runtime.getRuntime().exec(cmd);
            BufferedReader br = new BufferedReader(new InputStreamReader(process.getInputStream(), Charset.forName("gbk")));
            String line = null;
            while ((line = br.readLine()) != null) {
                System.out.println(line);
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
```

### better？

有没有更好的办法？有的！Linux下可以用bash的base64编码，Windows下用powershell的base64编码。

**文笔垃圾，措辞轻浮，内容浅显，操作生疏。不足之处欢迎大师傅们指点和纠正，感激不尽。**

[← 上一篇**Weblogic CVE-2015-4852 反序列化RCE分析**](/posts/weblogic-cve-2015-4852/)

[下一篇 →**ysoserial CommonsCollections 5 反序列化分析**](/posts/ysoserial-commonscollections-5/)

Continue reading

## 相关文章

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年6月8日4 分钟阅读

## [VMware VRealize Network Insight 命令注入和目录穿越及补丁绕过](/posts/vmware-vrealize-network-insight-command-inject-and-directory-traversal/)

本文分为两部分，前半部分主要是对VMSA-2022-0031的分析，后半部分是我挖的补丁绕过，官方公告是VMSA-2023-0012。

[#vRNI](/tags/vRNI/)[#Java](/tags/Java/)[#RCE](/tags/RCE/)

[→](/posts/vmware-vrealize-network-insight-command-inject-and-directory-traversal/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年6月8日4 分钟阅读

## [Nacos Hessian 反序列化 RCE](/posts/nacos-hessian-rce/)

漏洞概述 由于7848端口采用hessian协议传输数据，反序列化未设置白名单导致存在RCE漏洞。

[#nacos](/tags/nacos/)[#Java](/tags/Java/)[#RCE](/tags/RCE/)

[→](/posts/nacos-hessian-rce/)

[代码审计](/categories/%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1/)2023年4月12日3 分钟阅读

## [VMware vROPS RCE of java bean](/posts/vmware-vrops-rce-of-java-bean/)

前言 这个漏洞是看了mrme的文章之后 顺手看了看vROPS，发现也存在这个漏洞，于是有此文，漏洞比较简单，下面简单写一下。这是一个授权后的RCE漏洞。

[#Java](/tags/Java/)[#bean](/tags/bean/)[#RCE](/tags/RCE/)[#vROPS](/tags/vROPS/)

[→](/posts/vmware-vrops-rce-of-java-bean/)
