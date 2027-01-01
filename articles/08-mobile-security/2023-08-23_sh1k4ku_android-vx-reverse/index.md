---
title: android vx reverse
author: sh1k4ku
blog_name: sh1k4ku's blog
blog_url: https://sh1k4ku.github.io/
source_url: https://sh1k4ku.github.io/android-vx-reverse
published_at: '2023-08-23'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- vx
- Android reverse
summary: s偷
license: 版权归原作者所有
content_hash: sha256:6366eee009000d4c8221843305248cdae63f58e198644fe137c304ec6836b979
---

> **原文标题**：android vx reverse
> **作者 / 博客**：sh1k4ku（[sh1k4ku's blog](https://sh1k4ku.github.io/)）
> **原文链接**：<https://sh1k4ku.github.io/android-vx-reverse>
> **发布日期**：2023-08-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

s偷

参考https://juejin.cn/post/6844904098328739853

官方提供hook 模板https://frida.re/docs/examples/android/

hook输入框https://www.jianshu.com/p/82d2bfeb4fbf

获取输入框

![image-20230823154613871](./images/01.webp)

![image-20230823154710130](./images/02.webp)

```python
import frida, sys

def on_message(message, data):
    if message['type'] == 'send':
        print("[*] {0}".format(message['payload']))
    else:
        print(message)

jscode = """
Java.perform(() => {
    let MMFlexEditText = Java.use("com.tencent.mm.ui.widget.cedit.api.MMFlexEditText");
    var CharSequence = Java.use("java.lang.CharSequence");
    MMFlexEditText["getText"].implementation = function () {
        console.log(`MMFlexEditText.getText is called`);
        let result = this["getText"]();
        var resultStr = Java.cast(result, CharSequence);
        console.log(`MMFlexEditText.getText result=${resultStr}`);
        return result;
};
});
"""

process = frida.get_usb_device().attach('微信')
script = process.create_script(jscode)
script.on('message', on_message)
print('[*] Running CTF')
script.load()
sys.stdin.read()
```

创建发起动态

![image-20230823162611566](./images/03.webp)

![image-20230823162854590](./images/04.webp)

两个pj.c.l是在输入法展开时进行，返回值恒为4000

# 访问量

![image-20230825103210829](./images/05.webp)

class: android.widget.TextView

resource-id: com.tencent.mm:id/m6r

搜索框类：com.tencent.mm.ui.search.FTSEditTextView.e

![image-20230825105846853](./images/06.webp)

![image-20230825110010120](./images/07.webp)
