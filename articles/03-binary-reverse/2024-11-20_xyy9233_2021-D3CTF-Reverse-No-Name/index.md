---
title: 2021 D3CTF |Reverse | No Name
author: xyy9233
blog_name: 求知欲，好奇心，勇毅前行
blog_url: https://xyy9233.github.io/
source_url: https://xyy9233.github.io/2024/11/20/2021-d3ctf-reverse-no-name
published_at: '2024-11-20'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 2021 D3CTF
- Reverse
- No Name
- 求知欲
- 好奇心
- 勇毅前行
summary: 2021 D3CTF |Reverse | No Name在群里看到有同学问这个题目，本身mobile逆向学的稀烂，通过这道题识图开天辟地！ 也提到了JAVA反射 出题者曰：题⽬使⽤ Java 的反射特性，运⾏时把⽤来混淆做题者的验证接
license: 版权归原作者所有
content_hash: sha256:c491fc38ea299e70d172df94909cb1da8fa325bc6ed27b5a2b2f23bdbd471872
---

> **原文标题**：2021 D3CTF |Reverse | No Name
> **作者 / 博客**：xyy9233（[求知欲，好奇心，勇毅前行](https://xyy9233.github.io/)）
> **原文链接**：<https://xyy9233.github.io/2024/11/20/2021-d3ctf-reverse-no-name>
> **发布日期**：2024-11-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[Re](/tags/Re/)

发布日期:   2024-11-20

---

在群里看到有同学问这个题目，本身mobile逆向学的稀烂，通过这道题识图开天辟地！

也提到了JAVA反射

> 出题者曰：**题⽬使⽤ Java 的反射特性，运⾏时把⽤来混淆做题者的验证接口替换为真实验证代码。**验证相关代码被 通过 AES 加密存放在 assets ⾥，运⾏时从 native 中获取密钥解密。 native 中存在反调试，但看了 writeup 才反应过来，直接写⼀个 app 调⽤⼀下获取 KEY 的函数就可以解密了， native ⾥⾯的反调试， 防 patch 根本没什么作⽤。解密出来代码⾮常简单，就是抑或⼀下

## 我们来看什么是JAVA反射特性：

#### 一个例子：

通过这种方式，当我们需要访问其他类的时候，不需要改动源码，利用反射，直接修改配置文件即可。

```java
public class FileDemo {

	public static void main(String[] args) throws Exception {

		Class aClass = Class.forName(getValue("className"));

		Method m = aClass.getMethod(getValue("methodName"));

		m.invoke(aClass.getConstructor().newInstance());

	}

	//这个方法用于接收配置文件中与key所对应的value值
	public static String getValue(String key) throws Exception {

		Properties pro = new Properties();   //获取配置文件的对象

		FileReader reader = new FileReader("prop.txt");
		pro.load(reader);  //将流加载到配置文件对象中
        //从输入流中读取属性列表（键和元素对）。通过对指定的文件（比如说上面的 prop.txt 文件）进行装载来获取该文件中的所有键 - 值对。以供 getProperty ( String key) 来搜索。

		reader.close();

		return pro.getProperty(key);//用指定的键在此属性列表中搜索属性。也就是通过参数 key ，得到 key 所对应的 value。
	}

}
//prop.txt文件中的内容
className=fanshe.file.Apple
methodName=taste
//Apple类
public class Apple {

	public void taste() {
		System.out.println("苹果真好吃啊...");
	}

}
//输出：
苹果真好吃啊...
```

首先定位主函数：

![image-20241120221441387](./images/01.webp)

这里有一个明显的函数：

![image-20241120221922464](./images/02.webp)

是AES

![image-20241120221938414](./images/03.webp)

首先查看`extends Application`的类会发现有一个非常明显的`AES`解密`data.enc`并且保存为`/data/user/0/com.d3ctf.noname/data.jar`文件，同时将`FlagChecker`的`mFlagChecker`变量赋值为`com.d3ctf.noname.A`类的实例。

![image-20241120224138608](./images/04.webp)

---

*文章作者:* [W3nL0u](/about)

*文章链接:* <https://github.com/xyy9233/xyy9233.github.io.git/2024/11/20/2021-d3ctf-reverse-no-name/>

*版权声明:* 本博客所有文章除特別声明外，均采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh) 许可协议。转载请注明来源 [W3nL0u](/about) !

[Re](/tags/Re/)

上一篇

[![网络侦察实验](./images/05.webp)

 网络侦察实验](/2024/11/21/wang-luo-zhen-cha-shi-yan/)

2024-11-21  W3nL0u

[笔记](/tags/%E7%AC%94%E8%AE%B0/)

下一篇

[![网络安全综合设计作业](./images/06.webp)

 网络安全综合设计作业](/2024/11/20/vpn-shi-yan/)

2024-11-20  W3nL0u

[笔记](/tags/%E7%AC%94%E8%AE%B0/)

目录
