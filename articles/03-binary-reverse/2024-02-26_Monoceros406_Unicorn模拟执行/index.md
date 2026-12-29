---
title: Unicorn模拟执行
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/02/26/Unicorn%E6%A8%A1%E6%8B%9F%E6%89%A7%E8%A1%8C
published_at: '2024-02-26'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向工程
summary: 'Unicorn模拟执行基操导入与初始化123from unicorn import *from unicorn.x86_const import *uc=Uc(UC_ARCH_X86,UC_MODE_64) 手动初始化内存、分配堆栈空间123address=0x400000
  #运行地址stack_addr=0x4100...'
license: 版权归原作者所有
content_hash: sha256:c2f142e39f0042101518efff3468394412d8774492b34aa910d652b2a9df9a7b
---

> **原文标题**：Unicorn模拟执行
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/02/26/Unicorn%E6%A8%A1%E6%8B%9F%E6%89%A7%E8%A1%8C>
> **发布日期**：2024-02-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 基操

### 导入与初始化

```python
from unicorn import *
from unicorn.x86_const import *
uc=Uc(UC_ARCH_X86,UC_MODE_64)
```

### 手动初始化内存、分配堆栈空间

```python
address=0x400000 #运行地址
stack_addr=0x410000 #堆栈地址
data_addr=0x420000 #数据地址
```

### 映射内存

```python
uc.mem_map(address,2*1024*1024) #加载的地址和大小
```

### 内存读写

```python
uc.mem_read(address,length) #要读取的地址 要读取的长度
uc.mem_write(address,Sub_code) #将Sub_code的代码写入运行地址
```

### 寄存器读写

```python
uc.reg_write(UC_X86_REG_ESP,stack_addr)
uc.reg_read(UC_X86_REG_ESP)
```

### 原神启动

```python
uc.emu_start(Startaddr,Endaddr) #模拟开始地址 模拟结束地址
uc.emu_stop()
```

## 实操

### [鹤城杯 2021]Petition

这是个elf可执行文件，Python脚本也得放在Linux下跑。

每深入一层递归函数即为正确一位，类似于单字节加密，直接一个一个字符爆。

```python
from unicorn import *
from capstone import *
from unicorn.x86_const import *
import binascii
param=0 #记录当前正在爆破的flag位
flag=b''
def hook_scanf(uc,address,size,data):
    if address==0x110b: #HOOK start中的scanf 不call直接将flag放入edi
        edi=uc.reg_read(UC_X86_REG_EDI)
        uc.mem_write(edi,flag)
def hook_code(uc,address,size,data):
    global param
    com=bytearray(b'1\xc0\x83\xf0\x01') #仔细观察递归的每一个函数开头都有xor eax,eax;xor eax,1;
    code=uc.mem_read(address,5)
    if code==com:#当执行到每个函数开头时 即正确一位
        param=param+1
def init():
    uc=Uc(UC_ARCH_X86,UC_MODE_32)
    address=0x0 #运行地址
    stack_addr=0x10000 #堆栈地址
    uc.mem_map(address,2*1024*1024) #分配内存空间
    with open("Petition","rb") as f:
        code=f.read()
    uc.mem_write(address,code) #程序写入
    uc.reg_write(UC_X86_REG_EIP,0x1040) #直接从0x1040地址 即start地址处 开始模拟执行
    uc.reg_write(UC_X86_REG_ESP,stack_addr) #esp栈顶指针指向堆栈地址
    uc.mem_write(0x10c6,b'\x90\x90\x90\x90\x90') #NOP掉scanf
    uc.mem_write(0x110b,b'\x90\x90\x90\x90\x90') #NOP掉printf
    uc.hook_add(UC_HOOK_CODE,hook_scanf) #添加钩子
    uc.hook_add(UC_HOOK_CODE,hook_code)
    try:
        uc.emu_start(0x1040,0x29c4)
    except Exception as e:
        print(e)
    uc.emu_stop()
tmp=b''
for i in range(42):
    for j in range(32,128):
        flag=tmp+bytes([j])
        print(flag)
        param=0
        init()
        if(param==i+1):
            tmp+=bytes([j])
            break
init()
print(tmp)
```
