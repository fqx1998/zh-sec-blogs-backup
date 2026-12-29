---
title: 内存DUMP数据的一些尝试
author: blog
blog_name: 正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一
blog_url: https://blog.hz2016.com/
source_url: https://blog.hz2016.com/2023/05/%E5%86%85%E5%AD%98dump%E6%95%B0%E6%8D%AE%E7%9A%84%E4%B8%80%E4%BA%9B%E5%B0%9D%E8%AF%95
published_at: '2023-05-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- MISC
summary: 近期某大学在公告版中发送了查询学生考场的EXE文件，一开始我以为是钓鱼的，后来经多方确认属实。 经过断网确认后…
license: 版权归原作者所有
content_hash: sha256:a76ecf57bee1f4ceabaf3a92969d7cb9dbb317f165773da3dee76cbb00495e01
---

> **原文标题**：内存DUMP数据的一些尝试
> **作者 / 博客**：blog（[正汰的学习笔记 - 即使某天正汰消失了，正太依旧是我的唯一](https://blog.hz2016.com/)）
> **原文链接**：<https://blog.hz2016.com/2023/05/%E5%86%85%E5%AD%98dump%E6%95%B0%E6%8D%AE%E7%9A%84%E4%B8%80%E4%BA%9B%E5%B0%9D%E8%AF%95>
> **发布日期**：2023-05-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

近期某大学在公告版中发送了查询学生考场的EXE文件，一开始我以为是钓鱼的，后来经多方确认属实。
[![](./images/01.webp)](/wp-content/uploads/2023/05/wp_editor_md_d3562e74ac412c87364f1a2eff934843.jpg)
经过断网确认后可知，数据打包在应用内部。
首先尝试了binwalk/foremost无过，只分离出一些bmp文件
拖进IDA，找到动态链接库但是显示unknowlib，静态数据中也没有相关信息。
这里可以采用的方式有两个
1. IDA动态调试
2. DUMP内存

这里使用的是第二种方法，DUMP内存有多种方法，可以采用VS的DEBUG工具进行内存DUMP，但是我们借助任务管理器简单创建完整的转储文件。

```bash
Task Manager->Processes->Right Click->Create dump file
```

[![](./images/02.webp)](/wp-content/uploads/2023/05/wp_editor_md_8f64c776d0c3a39832a9b43f177b4191.jpg)
通过WinHex查看转储文件，存在相应的明文数据
数据头为
“`… … 49 00 43 00 4F 00 4E 00“`

[![](./images/03.webp)](/wp-content/uploads/2023/05/wp_editor_md_1c682edcc3c0017439b878aa7661ec32.jpg)
数据尾为
“`06 00 00 00“`

[![](./images/04.webp)](/wp-content/uploads/2023/05/wp_editor_md_d1335fca01a6d9726bb8ccfd4844e2bf.jpg)
写脚本提取后分隔导出为csv文件即可
下面为Payload

```python
with open('memory.dmp', 'rb') as f:
    data = f.read()
head=data.find(b'M\x00A\x00I\x00N\x00I\x00C\x00O\x00N\x00')
data=data[head+16:]
tail=data.find(b'\x06\x00\x00\x00')
data=data[:tail]
data=data.split(b'\x0d\x0a')
with open('memory.csv', 'w') as f:
    for item in data:
        item=item.decode('gbk')
        f.write(item.replace('@',',')+'\n')
```

原本为了保护学生隐私的设计反而最终成为了泄露隐私的地方。
这里的信息还包括身份证后三位，也就是说我们可以通过户籍地+生日反推出最后一位。
具体有如下解决方法：
不存储明文，只存储加盐后的学号+姓名+身份证后三位的哈希/md5信息再查询，最后的是为什么不能在线查呢？很急。

PS1:后缀改成txt可以直接读出数据
PS2:用Notepad++以GB2312读写可以直接读出所有数据
[![](./images/05.webp)](/wp-content/uploads/2023/05/wp_editor_md_d024ecc3718d9f54e8aed0d75f135705.jpg)
