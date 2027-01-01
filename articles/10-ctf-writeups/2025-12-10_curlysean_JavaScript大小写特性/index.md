---
title: JavaScript大小写特性
author: curlysean
blog_name: CurlySean's Blog
blog_url: https://curlysean.github.io/
source_url: https://curlysean.github.io/2025/12/10/JavaScript%E5%A4%A7%E5%B0%8F%E5%86%99%E7%89%B9%E6%80%A7
published_at: '2025-12-10'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags:
- trick
summary: 这里是 CurlySean 的个人技术博客，记录漏洞研究、代码审计与攻防实践，整理可以复现、验证与继续推演的技术细节。
license: 版权归原作者所有
content_hash: sha256:4b05976cbeecb5c351fbd0c882e847fce1423060d9659311cf40e3c61cde9364
---

> **原文标题**：JavaScript大小写特性
> **作者 / 博客**：curlysean（[CurlySean's Blog](https://curlysean.github.io/)）
> **原文链接**：<https://curlysean.github.io/2025/12/10/JavaScript%E5%A4%A7%E5%B0%8F%E5%86%99%E7%89%B9%E6%80%A7>
> **发布日期**：2025-12-10 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

FIELD NOTE / 2025

[trick ↗](/categories/trick/)

ON THIS PAGE

本文没有分节目录。

发布2025.12.10

更新2025.12.10

阅读**约 1 分钟**

标签**1**

这个特性在CTF比赛中好像挺常见的，之前打ctf的时候遇到过

`toUpperCase`是javascript中将小写转换成大写的函数。`toLowerCase`是javascript中将大写转换成小写的函数

用ai来写一个fuzz脚本，看一看哪些字符在经过`toUpperCase`转换后，是大写字母`A-Z`

```java
public class UnicodeCaseAnalysisUpper {

    public static String fromCodePoint(int codePoint) {
        if (codePoint < 0 || codePoint > Character.MAX_CODE_POINT) {
            throw new IllegalArgumentException("Invalid code point: " + codePoint);
        }
        return new String(Character.toChars(codePoint));
    }

    public static void main(String[] args) {
        List<String> results = new ArrayList<>();

        for (char upperChar = 'A'; upperChar <= 'Z'; upperChar++) {
            for (int codePoint = 0; codePoint <= 0xFFFF; codePoint++) {
                try {
                    String lowerChar = fromCodePoint(codePoint);
                    String upperCase = lowerChar.toUpperCase();

                    if (upperCase.equals(String.valueOf(upperChar)) &&
                        !lowerChar.equals(upperCase)) {
                        results.add("Character: " + lowerChar +
                                    " (U+" + Integer.toHexString(codePoint).toUpperCase() +
                                    ") -> " + upperChar);
                    }
                } catch (IllegalArgumentException e) {
                    continue;
                }
            }
        }

        // 输出结果
        System.out.println("Unicode lowercase characters mapping to A-Z:");
        for (String result : results) {
            System.out.println(result);
        }

        System.out.println("\nTotal characters found: " + results.size());
    }
}
```

运行后可以看到，多出来两个比较奇怪的字符`ı`和`ſ`

`ı`经过`toUpperCase`转换后是`_I_`*，*`ſ`经过`toUpperCase`转换后是`S`，我们可以通过这个特性来绕waf等操作

![JavaScript大小写特性](./images/01.webp)

同样`toLowerCase`也有较为特别的字符，同样写出Fuzz脚本

```java
public class UnicodeCaseAnalysisLower {

    public static String fromCodePoint(int codePoint) {
        if (codePoint < 0 || codePoint > Character.MAX_CODE_POINT) {
            throw new IllegalArgumentException("Invalid code point: " + codePoint);
        }
        return new String(Character.toChars(codePoint));
    }

    public static void main(String[] args) {
        List<String> results = new ArrayList<>();

        // 遍历 a-z 每个小写字母
        for (char lowerChar = 'a'; lowerChar <= 'z'; lowerChar++) {
            // 遍历 Unicode 基本多文种平面 (BMP) 的代码点
            for (int codePoint = 0; codePoint <= 0xFFFF; codePoint++) {
                try {
                    String upperChar = fromCodePoint(codePoint);
                    String lowerCase = upperChar.toLowerCase();

                    // 检查是否匹配当前小写字母且不是自身
                    if (lowerCase.equals(String.valueOf(lowerChar)) &&
                            !upperChar.equals(lowerCase)) {
                        results.add("Character: " + upperChar +
                                " (U+" + Integer.toHexString(codePoint).toUpperCase() +
                                ") -> " + lowerChar);
                    }
                } catch (IllegalArgumentException e) {
                    // 跳过无效的代码点
                    continue;
                }
            }
        }

        // 输出结果
        System.out.println("Unicode uppercase characters mapping to a-z:");
        for (String result : results) {
            System.out.println(result);
        }

        System.out.println("\nTotal characters found: " + results.size());
    }
}
```

看到`K`经过`toLowerCase`转换后变成了`k`，也可以作为绕waf的一个点

![JavaScript大小写特性](./images/02.webp)

[# trick](/tags/trick/)

[更新一篇
**Error Based XXE**](/2025/12/12/Error%20Based%20XXE/)
[更早一篇
**Java环境下xxe结合jar协议实现缓存**](/2025/12/10/Java%E7%8E%AF%E5%A2%83%E4%B8%8Bxxe%E7%BB%93%E5%90%88jar%E5%8D%8F%E8%AE%AE%E5%AE%9E%E7%8E%B0%E7%BC%93%E5%AD%98/)
