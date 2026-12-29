---
title: 从代码层面理解java的00截断漏洞
author: c0ny1
blog_name: 回忆飘如雪
blog_url: https://gv7.me/
source_url: https://gv7.me/articles/2018/java-00-truncation
published_at: '2018-09-06'
archived_at: '2026-12-29'
category: 04-vuln-research
tags:
- 00截断
summary: 我们一般研究00截断，基本都是使用php来写的漏洞demo。所以都知道php下的00截断是和move_upload_file()这个函数有关，和这个漏洞相关的CVE有两个（CVE-2006-7243和CVE-2015-2348
  ）。但搜索了网上的资料，发现对java的00截断的研究文章甚少。 完全搞不清在java中这个...
license: 版权归原作者所有
content_hash: sha256:b38ec76a41a1c53ee58de4f018ce3d1765ac7e91eff0a340bfed071db6cc5dda
---

> **原文标题**：从代码层面理解java的00截断漏洞
> **作者 / 博客**：c0ny1（[回忆飘如雪](https://gv7.me/)）
> **原文链接**：<https://gv7.me/articles/2018/java-00-truncation>
> **发布日期**：2018-09-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

我们一般研究00截断，基本都是使用php来写的漏洞demo。所以都知道php下的00截断是和`move_upload_file()`这个函数有关，和这个漏洞相关的CVE有两个（CVE-2006-7243和CVE-2015-2348 ）。但搜索了网上的资料，发现对java的00截断的研究文章甚少。 **完全搞不清在java中这个漏洞是和系统，中间件，jdk，还是代码有关？如果是代码问题，那是某个函数存在漏洞呢，还是代码逻辑问题？**

## 一、实验编码

在系统c盘根目录新建两个文件，分别如下：

#### 1.1 test.jsp

```
this is test.jsp
```

#### 1.2 test.txt

```
this is test.txt
```

#### 1.3 测试代码

```java
import java.io.File;
import java.io.FileInputStream;
import java.io.FileNotFoundException;
import java.io.IOException;
import java.net.URLDecoder;

public class T1 {
	public static void main(String[] args) {
		String path = "c://test.jsp"+URLDecoder.decode("%00")+"test.txt";
		System.out.println("filename:" + path);
		File file = new File(path);
		System.out.print("content:");
		try {
			FileInputStream fis = new FileInputStream(file);
			int b;
			while((b = fis.read()) != -1){
				System.out.print((char)b);
			}
			fis.close();
		} catch (FileNotFoundException e) {
			e.printStackTrace();
		} catch (IOException e) {
			e.printStackTrace();
		}
	}
}
```

## 二、测试结果

jdk1.6.0

![](./images/01.webp)

jdk1.7.0

![](./images/02.webp)

jdk1.7.08（最新的1.7版本）

![](./images/03.webp)

## 三、总结

目前的结论：java的00截断和jdk版本有关。漏洞更深层次的原理，我会在代码审计完，进行更细致的研究，到时候更新文章。最后感谢公司背影表哥的指点。
