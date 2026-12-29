---
title: 从0到1的llvm学习 (1) ndk与llvm pass调试环境搭建
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2025/05/31/%E4%BB%8E0%E5%88%B01%E7%9A%84ollvm-1-ndk%E4%B8%8Ellvm-pass%E8%B0%83%E8%AF%95%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA
published_at: '2025-05-31'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hexo Theme Redefine
- Reverse
- 研究
summary: 最近在学习ollvm魔改的过程中，首先就被配环境困扰了好久现在就来总结一下 主要参考的是这位大佬的博客，照理来说跟着就可以了，这里补充自己的一些踩坑点 【清羽】Windows10下编译OLLVM-14.x_ollvm 编译优化后-CSDN博客
  cmake，ninja用最新版的就好了 ollvm版本使用该大佬的 http...
license: 版权归原作者所有
content_hash: sha256:58554fd9f71bb4d91725cfd06b8e5ef53851c6a0c2e0f0b6f3235fe2da7dbcba
---

> **原文标题**：从0到1的llvm学习 (1) ndk与llvm pass调试环境搭建
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2025/05/31/%E4%BB%8E0%E5%88%B01%E7%9A%84ollvm-1-ndk%E4%B8%8Ellvm-pass%E8%B0%83%E8%AF%95%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA>
> **发布日期**：2025-05-31 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在学习ollvm魔改的过程中，首先就被配环境困扰了好久现在就来总结一下

主要参考的是这位大佬的博客，照理来说跟着就可以了，这里补充自己的一些踩坑点

[【清羽】Windows10下编译OLLVM-14.x_ollvm 编译优化后-CSDN博客](https://blog.csdn.net/qq_41923691/article/details/123258565)

cmake，ninja用最新版的就好了

ollvm版本使用该大佬的

<https://github.com/yangyiyu08/ollvm-project>

gcc用visuial studio的会疯狂报错，必须使用llvm的clang工具

<https://github.com/mstorsjo/llvm-mingw/releases/download/20220323/llvm-mingw-20220323-ucrt-x86_64.zip>

接着环境变量的设置，必须只保留mingw，将Visual studio的gcc删去

![image-20250531165853375](./images/01.png)

然后才能成功构建

```iseeu
cmake -S llvm -B build -G Ninja -DLLVM_ENABLE_PROJECTS="clang" -DCMAKE_BUILD_TYPE=Release -DLLVM_INCLUDE_TESTS=OFF -DLLVM_ENABLE_NEW_PASS_MANAGER=OFF -DLLVM_EXPORT_SYMBOLS_FOR_PLUGINS=ON

cmake --build build -j16
```

![image-20250531170050271](./images/02.webp)

编译好后，如果想直接添加ollvm混淆，又必须重新将Visual studio的gcc环境置顶，否则编译好的ollvm-clang将会无法编译

![image-20250531170137940](./images/03.png)

ollvm调用成功，且自己添加的pass部分也能执行

![image-20250531170411508](./images/04.webp)

在android stdudio的环境也也能成功编译

![image-20250531170727076](./images/05.webp)

## 使用参数说明

1. ````iseeu
   -fla
       用于控制流平坦化（control flow flattening）的Pass

      - `-mllvm -fla`: 激活控制流平坦化
      - `-mllvm -split`: 激活基本块分割。一起使用时可提高平坦度。
      - `-mllvm -split_num=3`: 如果激活这个Pass，则在每个基本块上应用 3 次。默认值：1

   2. ```
      -sub

    用于指令替换（instruction substitution）的Pass

   - `-mllvm -sub`: 激活指令替换
   - `-mllvm -sub_loop=3`: 如果这个Pass被激活，则每个函数使用 3 次。默认值：1。
   ````
2. ```
   -bcf
   ```

   用于虚假控制流（bogus control flow）的Pass

   - `-mllvm -bcf`: 激活虚假控制流
   - `-mllvm -bcf_loop=3`: 如果这个Pass被激活，则每个函数使用 3 次。默认值：1。
   - `-mllvm -bcf_prob=40`: 如果激活这个Pass，基本区块将以 40% 的概率被混淆。默认值：30%
