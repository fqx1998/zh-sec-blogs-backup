---
title: ALLATORI反混淆尝试
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/2391.html
published_at: '2025-09-09'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- ALLATORI反混淆
- ALLATORI解密
- 代码审计
- 日常
summary: 项目中遇到一套经过ALLATORI混淆的代码，由于市面上没有类似的反混淆工具，花了几天在Google Gemini 2.5 pro的帮助下实现了一套完整的通用反混淆脚本 特征经过ALLATORI混淆的文件最明显的特征是代码中含有ALLATORIxDEMO，如
  a.g.info(VelcroMessageConsumer...
license: 版权归原作者所有
content_hash: sha256:2ee129964ff35183d8716764598868c72d2f719d9ccf39a08371e82bdc8c8608
---

> **原文标题**：ALLATORI反混淆尝试
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/2391.html>
> **发布日期**：2025-09-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

项目中遇到一套经过`ALLATORI`混淆的代码，由于市面上没有类似的反混淆工具，花了几天在`Google Gemini 2.5 pro`的帮助下实现了一套完整的通用反混淆脚本

# 特征

经过`ALLATORI`混淆的文件最明显的特征是代码中含有`ALLATORIxDEMO`，如

```java
a.g.info(VelcroMessageConsumer.ALLATORIxDEMO("彞剖丶序甥戍逗讴彘皟lxn~~hYtf~c昴含両穷！vf!丠庙申戛送订彎lxn~~hYtf~c昴含远朒！vf"), var3, var4);
```

跟进去会发现这个的解密逻辑，比如这个`VelcroMessageConsumer.ALLATORIxDEMO`就可以在代码头部找到对应的导入的类

```java
import com.xxx.base.msg.xxxMessageConsumer;
```

定位到具体类后会发现这个类里面包含了使用的解密方法`ALLATORIxDEMO`

```java
public class VelcroMessageConsumer {
   private EventMessage H;
   private WXMessage ALLATORIxDEMO;
   private SMSMessage L;
   private EmailMessage e;
   private EmailMessage M;
   private EmailMessage g;
   private IMMessage a;
   protected final Log logger;

   public static String ALLATORIxDEMO(String a) {
      int var10000 = (2 ^ 5) << 4 ^ 4 << 1;
      int var10001 = 3 << 3 ^ 3;
      int var10002 = 1 << 3 ^ 5;
      int var10003 = a.length();
      char[] var10004 = new char[var10003];
      boolean var10006 = true;
      int var5 = var10003 - 1;
      var10003 = var10002;
      int var3;
      var10002 = var3 = var5;
      char[] var1 = var10004;
      int var4 = var10003;
      var10000 = var10002;

      for(int var2 = var10001; var10000 >= 0; var10000 = var3) {
         var10001 = var3;
         char var6 = a.charAt(var3);
         --var3;
         var1[var10001] = (char)(var6 ^ var2);
         if (var3 < 0) {
            break;
         }

         var10002 = var3--;
         var1[var10002] = (char)(a.charAt(var10002) ^ var4);
      }

      return new String(var1);
   }
```

很简单的异或算法，理论上提取到对应的异或key之后就可以进行反混淆

# 思路

有了上述条件，那么实现反混淆的思路就很简单了。

思路参考下图

```
graph TD
    A[扫描识别使用异或算法的文件] --> B[提取异或算法]
    B --> C[提取异或key]
    C --> D[解密+备份原始文件]
```

# 实现

在AI的帮助下，实现了4个脚本（代码100%由AI实现）

1. `find_xor_encryption_files.py`

   这个脚本会生成如下4个文件

   1. `decryption_methods.txt`

      存在异或算法强特征的文件以及对应的方法和传入参数类型。
   2. `decryption_classes.txt`

      包含加密方法的类文件
   3. `files_to_decrypt.txt`

      存在上述方法且需要解密的文件
   4. `analysis_log.txt`

      分析日志
2. `extract_methods.py`

   用于提取`decryption_methods`文件中的相关异或算法代码块，需要安装`javalang`库
3. `key.py`

   用于上一步中动态计算`key`并且生成下一步所需要的`类->key`对应的关系链
4. `deob.py`

   用于反混淆的关键脚本

# 使用顺序

1. 找到你要解密的项目文件，可以反编译过的java文件，不能是class、jar
2. 把4个脚本复制到和你项目同级目录
3. 按照实现中的顺序，先运行`find_xor_encryption_files.py`
4. 新建个`list.txt`，内容从`decryption_methods.txt`中复制

   1. 如果是多个jar包，需要分开复制提取
   2. `list.txt`每行格式应如`classes\com\velcro\base\msg\VelcroMessageConsumer.java#VelcroMessageConsumer.ALLATORIxDEMO(String)`
5. 运行`extract_methods.py`，会生成类似`method_classes_all_extracted.txt`的文件，记住文件名用于下一步传参使用
6. 运行`key.py method_classes_all_extracted.txt`，生成`re-method_classes_all_extracted.txt`文件里面会有相关`类->key`的map
7. 复制上一步的`patterns_map`到`deob.py`，并替换相关代码，替换位置大约在第`79`行，具体可在`deob.py`搜索`#CHANGE HERE#`
8. 运行`python deob.py`享受成果

# 截图

![image-20250910170054166](./images/01.webp)

# 已知BUG

1. 部分场景下变量覆盖问题（跨行解密大概率会出现）

# 下载

```bash
git clone https://github.com/NS-Sp4ce/ALLATORI-deobfuscator
```
