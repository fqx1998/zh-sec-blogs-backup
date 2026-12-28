---
title: IDApython的初步学习
author: huanghunr
blog_name: huanghunr's Blog
blog_url: https://blog.huanghunr.top/
source_url: https://blog.huanghunr.top/2024/12/21/IDApython
published_at: '2024-12-20'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- re
- 工具
summary: 对IDApython进行了解和学习，以及一些脚本总结。
license: 版权归原作者所有
content_hash: sha256:de992bb13bdbd89fbb689a371e223df8cf13cdd8f4d940c2338e39736d9851e8
---

> **原文标题**：IDApython的初步学习
> **作者 / 博客**：huanghunr（[huanghunr's Blog](https://blog.huanghunr.top/)）
> **原文链接**：<https://blog.huanghunr.top/2024/12/21/IDApython>
> **发布日期**：2024-12-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> ida版本为IDA9.0

## 用VScode编写IDApython

- 找到这个项目[IDAcode](https://github.com/ioncodes/idacode),把下来的文件加到你ida的plugins文件夹中。
- 修改idacode_utils/settings.py中的PYTHON路径为本地的python路径
- 在本地中用控制台安装依赖

```
python -m pip install --user debugpy tornado
```

- 在VScode中安装IDAcode插件
- 在VScode按CTRL+Shift+P输入”Open User Settings(JSON)”打开后添加如下代码。

```js
"python.autoComplete.extraPaths": [
        "E:\\CTFtoolsNEW\\Reverse\\IDA90\\python\\3"   //你的ida库路径
     ],
     "python.analysis.extraPaths": [
        "E:\\CTFtoolsNEW\\Reverse\\IDA90\\python\\3"   //你的ida库路径
   ],
```

- 在VScode按CTRL+Shift+P，搜索ida即可找到想要的功能。
- 在ida插件中打开idacode，显示Listening on 127.0.0.1:7065即成功。
- 如果出现找不到依赖的报错，请在ida目录下找到并运行idapyswitch.exe，选择同样的python解释器(切换解释器可能会导致库的缺失，请自行安装缺失的库)。
- 如果写的命令发到ida执行报错，请在VScode中选择同样的python解释器，不要用虚拟解释器。

> [!NOTE]
>
> 在ida9中idc库似乎有些内容被弃用，我们可以用ida_ida库实现相同的功能。官方也说明了idc库中的某些内容可能在将来的版本中被弃用。”This file is subject to change without any notice. Future versions of IDA may use other definitions.”
>
> []: <https://python.docs.hex-rays.com/namespaceidc.html> “hex-rays”
>
> 对于一些ida90的兼容性问题可参考: <https://www.52pojie.cn/thread-1957552-1-1.html>

## 脚本总结

### 模板去花指令

```python
import idautils
import idc
import idaapi

def nop_jzjnz(start_addr,endaddr,pattern):
    length =len(pattern)
    flag = 0
    while start_addr < endaddr:
        getbytes =idc.get_bytes(start_addr,length) #获取指定范围内指定地址的字节码并返回成列表
        if(getbytes[0]==pattern[0] and getbytes[2]==pattern[2] and getbytes[4] == pattern[4] ):  #匹配花指令模板
            flag = 1
            for i in range(length):
                idc.patch_byte(start_addr + i,0x90)  #nop
            print(f"success! nop 0x{hex(start_addr)} to 0x{hex(start_addr + length -1)} length:{length}")
            start_addr += length - 1
        start_addr += 1
    if(flag == 0):
        print("Not find!!!")

def nop_range(start_addr,end_addr):
    while(start_addr <= end_addr):
        idc.patch_byte(start_addr,0x90)
        start_addr += 1
    print(f"success! nop 0x{start_addr} to 0x{end_addr}")

def remount(): #重建光标所指内的函数
    try:
        addr = idc.get_screen_ea()
        func = idaapi.get_func(addr)
        func_start = func.start_ea
        idaapi.del_func(func_start)
        idaapi.add_func(func_start)
        print(f"success!! remount the func in 0X{func}")
    except Exception as a:
        print("some errors occur, remount falrue")
        print(f"error : {a}")

start_addr = 0x0401020
end_addr = 0x040122F

pattern_jzjnz1 = [0x74, 0x00, 0x75, 0x00, 0xE8] # call
pattern_jzjnz2 = [0x74, 0x00, 0x75, 0x00, 0xE9] # jmp

#nop_jzjnz(start_addr,end_addr,pattern_jzjnz1)
#nop_range(0x04010C3,0x04010CB)
#remount()
```

### 获取寄存器

```python
import ida_dbg
ecx = ida_dbg.get_reg_val("ecx")
print(",",ecx,end="")
#在断点处右键edit用三个点输入脚本以dump寄存器的值
```

### 一些函数

```python
idc.get_bytes() #获取指定范围内指定地址的字节码并返回成列表

idc.patch_byte()  #修改地址字节码

idaapi.get_func(addr) #输入一个在函数内的地址，返回一个函数对象，包含了函数的各种信息，可用dir()查看可用属性
idaapi.del_func(func_start) #输入地址，删除一个函数
idaapi.add_func(func_start) #输入地址，建立一个函数
```
