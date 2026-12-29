---
title: SEKAI 2025 Discrepancy
author: enoch
blog_name: ENOCH-lyn Blog
blog_url: https://enoch.host/
source_url: https://enoch.host/archives/sekai-2025
published_at: '2025-08-19'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- wp
summary: '本文首发于先知社区（为了赚点积分（ 探究python中pickle，_pickle和pickletools的解析差异问题 前言 来看SEKAI 2025的Discrepancy ### IMPORTS ### from pickle
  import _Unpickler as py_unpickler'
license: 版权归原作者所有
content_hash: sha256:476417832ac6e81040a2c3866356028c665b176f649b5473e74ba5f2f17e4fb5
---

> **原文标题**：SEKAI 2025 Discrepancy
> **作者 / 博客**：enoch（[ENOCH-lyn Blog](https://enoch.host/)）
> **原文链接**：<https://enoch.host/archives/sekai-2025>
> **发布日期**：2025-08-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2025-08-19*

更新于
*2025-08-
21*

作者
*ENOCH*

*46~59 分钟*
阅读

本文首发于先知社区（为了赚点积分（

**探究python中pickle，_pickle和pickletools的解析差异问题**

## **前言**

来看SEKAI 2025的Discrepancy

```
### IMPORTS ###
from pickle import _Unpickler as py_unpickler
from _pickle import Unpickler as c_unpickler
from pickletools import dis
from io import BytesIO
DEBUG = False
​
​
​
### HELPER FUNCTIONS ###
def py_pickle_wrapper(data: bytes) -> bool:
    """
    Wrapper function for Python's pickle.loads.
    """
​
    class SafePyUnpickler(py_unpickler):
        def find_class(self, module_name: str, global_name: str):
            print("no no no")
            exit(1)
​
    try:
        SafePyUnpickler(BytesIO(data)).load()
        return True
    except Exception:
        if DEBUG:
            print("Failed SafePyUnpickler")
        return False

def c_pickle_wrapper(data: bytes) -> bool:
    """
    Wrapper function for C's pickle.loads.
    """
​
    class SafeCUnpickler(c_unpickler):
        def find_class(self, module_name: str, global_name: str):
            print("no no no")
            exit(1)
​
    try:
        SafeCUnpickler(BytesIO(data)).load()
        return True
    except Exception:
        if DEBUG:
            print("Failed SafeCUnpickler")
        return False

def pickletools_wrapper(data: bytes) -> bool:
    """
    Wrapper function for pickletools.genops.
    """
    try:
        dis(data)
        return True
    except Exception:
        if DEBUG:
            print("Failed genops")
        return False

def get_input() -> bytes:
    inp = input("Pickle bytes in hexadecimal format: ")
    if inp.startswith("0x"):
        inp = inp[2:]
​
    b = bytes.fromhex(inp)[:8]
    return b
​
​
​
### MAIN ###
if __name__ == "__main__":
    # Check 1
    print("Check 1")
    b1 = get_input()
    if py_pickle_wrapper(b1) and c_pickle_wrapper(b1) and not pickletools_wrapper(b1):
        print("Passed check 1")
    else:
        print("Failed check 1")
        exit(1)
​
    # Check 2
    print("Check 2")
    b2 = get_input()
    if not py_pickle_wrapper(b2) and c_pickle_wrapper(b2) and pickletools_wrapper(b2):
        print("Passed check 2")
    else:
        print("Failed check 2")
        exit(1)
​
    # Check 3
    print("Check 3")
    b3 = get_input()
    if py_pickle_wrapper(b3) and not c_pickle_wrapper(b3) and pickletools_wrapper(b3):
        print("Passed check 3")
    else:
        print("Failed check 3")
        exit(1)
​
    # Check 4
    print("Check 4")
    b4 = get_input()
    if not py_pickle_wrapper(b4) and not c_pickle_wrapper(b4) and pickletools_wrapper(b4):
        print("Passed check 4")
    else:
        print("Failed check 4")
        exit(1)
​
    # Check 5
    print("Check 5")
    b5 = get_input()
    if not py_pickle_wrapper(b5) and c_pickle_wrapper(b5) and not pickletools_wrapper(b5):
        print("Passed check 5")
    else:
        print("Failed check 5")
        exit(1)
​
    # get flag
    print("All checks passed")
    FLAG = open("flag.txt", "r").read()
    print(FLAG)
​
```

先来分析这道题，这道题import了三个不同的pickle库

```
from pickle import _Unpickler as py_unpickler
from _pickle import Unpickler as c_unpickler
from pickletools import dis
```

并且要求选手输入十六进制数据，程序会用三个库进行解析，并设置了5个关卡进行验证，要求选手找到三个库的解析差异。

需要一部分库解析成功，一部分库解析失败

而且题目限制了用户输入长度，只能输入8位，也就是4字节

## **第一关**

```
    print("Check 1")
    b1 = get_input()
    if py_pickle_wrapper(b1) and c_pickle_wrapper(b1) and not pickletools_wrapper(b1):
        print("Passed check 1")
    else:
        print("Failed check 1")
        exit(1)
```

第一关要求解析时pickle和_pickle正常但是pickletools报错

我们可以修改题目代码进行测试

```
from pickle import _Unpickler as py_unpickler
from _pickle import Unpickler as c_unpickler
from pickletools import dis
from io import BytesIO
DEBUG = 1
​
def py_pickle_wrapper(data: bytes) -> bool:
    class SafePyUnpickler(py_unpickler):
        def find_class(self, module_name: str, global_name: str):
            print("no no no")
            exit(1)
    try:
        SafePyUnpickler(BytesIO(data)).load()
        return True
    except Exception as e:
        if DEBUG:
            print("Failed SafePyUnpickler：", e)
        return False

def c_pickle_wrapper(data: bytes) -> bool:
    class SafeCUnpickler(c_unpickler):
        def find_class(self, module_name: str, global_name: str):
            print("no no no")
            exit(1)
    try:
        SafeCUnpickler(BytesIO(data)).load()
        return True
    except Exception as e:
        if DEBUG:
            print("Failed SafeCUnpickler：", e)
        return False

def pickletools_wrapper(data: bytes) -> bool:
    try:
        dis(data)
        return True
    except Exception as e:
        if DEBUG:
            print("Failed genops：", e)
​
        return False
​
data = b''
​
print(py_pickle_wrapper(data))
print(c_pickle_wrapper(data))
print(pickletools_wrapper(data))
```

其中data是我们输入的数据，输出是三个解码的成功与否

先看dis函数的具体实现

```
def dis(pickle, out=None, memo=None, indentlevel=4, annotate=0):
    #省略
    stack = []          # 定义了一个栈
    #具体实现
​
    print("highest protocol among opcodes =", maxproto, file=out)
    #检查栈是否为空
    if stack:
        raise ValueError("stack not empty after STOP: %r" % stack)
```

dis的实现中有对栈的模拟，如果程序结束后栈不为空那么就会报错，从而通过检查1

在源码的opcodes数组中定义了不同操作码的行为

为了不让另外两个也报错，我们末尾需要STOP命令表示结束，那么可以先看看STOP命令的行为

```
    I(name='STOP',
      code='.',
      arg=None,
      stack_before=[anyobject],
      stack_after=[],
      proto=0,
      doc="""Stop the unpickling machine.
​
      Every pickle ends with this opcode.  The object at the top of the stack
      is popped, and that's the result of unpickling.  The stack should be
      empty then.
      """)
```

可以看到会从栈中弹出一个对象，那么只需要在此之前压入两个对象即可

我们随便从操作码中选一个即可，这里我选择的NONE

```
    I(name='NONE',
      code='N',
      arg=None,
      stack_before=[],
      stack_after=[pynone],
      proto=0,
      doc="Push None on the stack."),
​
    # Ways to spell bools, starting with proto 2.  See INT for how this was
    # done before proto 2.
```

这个操作码会将None压入栈中

那么最后的data就是"NN."，我们运行一下程序看看效果

```
True
True
    0: N    NONE
    1: N    NONE
    2: .    STOP
highest protocol among opcodes = 0
Failed genops： stack not empty after STOP: [None]
False
```

可以看到成功让pickletools报错，报错就是我们想要的`stack not empty`

然后将payload转换为16进制输入即可通过关卡1

## **第二关**

第二关要求py_pickle报错但是其他不报错

这里我们可以参考[Pickle](https://github.com/python/cpython/issues/135573) `APPENDS` [和](https://github.com/python/cpython/issues/135573) `ADDITEMS` [缺少检查 · 问题 #135573 · python/cpython --- Pickle](https://github.com/python/cpython/issues/135573) `APPENDS` [and](https://github.com/python/cpython/issues/135573) `ADDITEMS` [missing check · Issue #135573 · python/cpython](https://github.com/python/cpython/issues/135573)

这里我们直接引用原文

> `pickle` 和 `_pickle` 在行为上存在一个小的不一致，对于 `ADDITEMS` 和 `APPENDS` 操作码。这两个操作码的目的是通过弹出由 `MARK` 对象分隔的所有对象来向集合或列表添加项目。然后，调用 `add()` / `extend()` / `append()` 属性函数将新项目添加到对象中。 在 C 中，添加的项目数量在两个操作码中都进行了明确检查，如果为 0 则提前返回。
>
> ```
> if (len == mark)  /* nothing to do */
>   return 0;
> ```
>
> ```
> if (len == x)  /* nothing to do */
>   return 0;
> ```
>
> 然而在 Python 版本中，没有检查 0 个元素的情况。
>
> ```
> def load_additems(self):
>   items = self.pop_mark()
>   set_obj = self.stack[-1]
>   if isinstance(set_obj, set):
>       set_obj.update(items)
>   else:
>       add = set_obj.add
>       for item in items:
>           add(item)
> ```
>
> ```
> def load_appends(self):
>   items = self.pop_mark()
>   list_obj = self.stack[-1]
>   try:
>       extend = list_obj.extend
>   except AttributeError:
>       pass
>   else:
>       extend(items)
>       return
>   append = list_obj.append
>   for item in items:
>       append(item)
> ```
>
> 这通常不会导致任何不一致，除非堆栈顶部的项目（即要追加到的列表或集合）实际上不是一个列表或集合。例如，如果我们把一个整数而不是列表压入堆栈，并使用 `APPENDS` 指令码来添加 0 个项目，它会在 `pickle` 时出错，因为整数没有 `append()` 属性，但会由于检查而在 `_pickle` 时直接返回。

根据这篇文章，我们构造4字节的payload为`N(e.`

首先先了解一下另外两个操作码

`(` (全名: MARK)将一个特殊的、内部使用的 markobject 对象压入栈顶

```
    def load_mark(self):
        self.metastack.append(self.stack)
        self.stack = []
        self.append = self.stack.append
    dispatch[MARK[0]] = load_mark
```

`e` (全名: APPENDS)用来将一系列对象追加到一个列表 (list) 中

源码中`items = self.pop_mark()`可以看到这个操作码会先将markobject弹出

在这个payload中，会先将None和markobject压入，然后 APPENDS 将markobject弹出。由于pickle缺少检查会对栈中剩下的None调用append方法，从而触发AttributeError

我们可以将data修改然后运行来验证

```
Failed SafePyUnpickler： 'NoneType' object has no attribute 'append'
False
True
    0: N    NONE
    1: (    MARK
    2: e        APPENDS    (MARK at 1)
    3: .    STOP
highest protocol among opcodes = 1
True
```

可以看到报错信息证明了我们的猜想

## **第三关**

第三关要求c_pickle报错

参考[pickle](https://github.com/python/cpython/issues/128965) `load_build` [function checks if](https://github.com/python/cpython/issues/128965) `state` [is None, not False · Issue #128965 · python/cpython](https://github.com/python/cpython/issues/128965)

> 在 pickle 的 `BUILD` 操作码的 `load_build()` 函数内部，C accelerator 在某个时刻检查 `state` 是否为 `Py_None` ，而 Python 版本仅检查 `if state`
>
> [**cpython/Modules/_pickle.c**](https://github.com/python/cpython/blob/34ded1a1a10204635cad27830fcbee2f8547e8ed/Modules/_pickle.c#L6638)
>
> `if (state != Py_None) {`
>
> [**cpython/Lib/pickle.py**](https://github.com/python/cpython/blob/34ded1a1a10204635cad27830fcbee2f8547e8ed/Lib/pickle.py#L1765)
>
> `if state:`
>
> 也就是说如果 `state` 类似于空字典或元组， `if` 语句下的代码块将在 `_pickle.c` 中运行，但在 `pickle.py` 中不会运行

所以只需要压入空字典然后BUILD即可，其中BUILD会弹出两个对象，一个作为state另一个作为instance，所以我们需要压入两个空字典

我们可以通过分析源码得到这一点

```
load_build(PickleState *st, UnpicklerObject *self)
{
    PyObject *inst, *slotstate;
    PyObject *setstate;
    int status = 0;
    //省略

    PyObject *state;
    PDATA_POP(st, self->stack, state);// 从栈顶弹出一个元素给 state
    if (state == NULL)
        return -1;

    inst = self->stack->data[Py_SIZE(self->stack) - 1]; // 从栈顶弹出一个元素给 inst
    //省略

    if (state != Py_None) {
        PyObject *dict;
        PyObject *d_key, *d_value;
        Py_ssize_t i;
        if (!PyDict_Check(state)) {
            PyErr_SetString(st->UnpicklingError, "state is not a dictionary");  //错误
            goto error;
        }
    //省略
  error:
        status = -1;

    return status;
}
```

所以我们使用`]]b.`，结果如下

```
True
Failed SafeCUnpickler： state is not a dictionary
False
    0: ]    EMPTY_LIST
    1: ]    EMPTY_LIST
    2: b    BUILD
    3: .    STOP
highest protocol among opcodes = 1
True
```

成功让c_pickle报错

## **第四关**

第四关要求只有pickletools不报错

pickletools 是一个**静态分析器和反汇编器**，只会模拟操作而不会真正执行，所以只要写一个语法正确但是执行会出错的即可

我们这次使用payload为`(.`

先来看pickletools的行为，它遇到MARK，在它的模拟栈上放了一个 markobject。这只是在栈上增加了一个元素而已。然后遇到STOP从栈顶弹出一个对象作为结果，于是它模拟弹出这个对象，没有检查对象类型

但是pickle和_pickle来运行都会有一定问题

先来看_pickle的源码

```
Pdata_stack_underflow(PickleState *st, Pdata *self)
{
    PyErr_SetString(st->UnpicklingError,
                    self->mark_set ?
                    "unexpected MARK found" :
                    "unpickling stack underflow");
    return -1;
}
```

在这里会有校验，检查mark_set标志位，而MARK会将标志位设置为1。因此会报错`unexpected MARK found`

pickle的错误则来自于最后的STOP

```
    def load_mark(self):
        self.metastack.append(self.stack)
        self.stack = []
        self.append = self.stack.append
    dispatch[MARK[0]] = load_mark

    def load_stop(self):
        value = self.stack.pop()
        raise _Stop(value)
    dispatch[STOP[0]] = load_stop
```

这里MARK会将当前整个 self.stack 列表作为一个元素，压入 self.metastack，然后创建新栈

然而此时stack为空，直接STOP会导致`IndexError: pop from empty list`

## **第五关**

第五关要求只有_pickle不报错

_pickle底层是c语言实现，我们可以利用c语言的特性

参考[Pickle 反序列化空字节差异 · 问题 #126996 · python/cpython --- Pickle deserialization null byte discrepancy · Issue #126996 · python/cpython](https://github.com/python/cpython/issues/126996)

这篇Issues讲解了在c的实现下由于空字节造成的差异问题

> On [line 5208](https://github.com/python/cpython/blob/main/Modules/_pickle.c#L5208) (for `INT`) and [line 5362](https://github.com/python/cpython/blob/main/Modules/_pickle.c#L5362) (for `LONG`), `_Unpickler_Readline(state, self, &s)` reads everything (including a null byte) into the `s` variable, which is `char *`. However, `strtol` or `PyLong_FromString` ([1](https://github.com/python/cpython/blob/main/Modules/_pickle.c#L5223), [2](https://github.com/python/cpython/blob/main/Modules/_pickle.c#L5374)) stop when the first null byte is encountered, meaning everything including and after the null byte is ignored, returning 1 (in the above example).

我们参考文章并修改payload为4字节即可`I\x00\n.`

pickle和pickletools会读取I到换行符的内容并转化成int，然而遇到空字节会直接报错`invalid literal for int() with base 0: b'\x00\n'`

_pickle底层实现是c，因此将空字节视为了字符串的结束符并返回了0，因此不会报错

```
Failed SafePyUnpickler： invalid literal for int() with base 0: b'\x00\n'
False
True
Failed genops： invalid literal for int() with base 10: b'\x00'
False
```

[wp,](/categories/wp)
[文章](/categories/article)

[wp](/tags/wp)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[6月 7, 2026

#### 京麒CTF2026 Web 出题小记

这次出了ColorNote和NoteBoard两道题 依旧被非预期，，， ColorNote本意是打悬空标记注入，使用utf-16编码绕过谷歌浏览器限制 但被CSSLeak给非预期了，在12s的bot窗口内按位泄露token，，， 下次应该把token改长一点（ 以下是出题时写的WP： ColorN](/archives/jqctf-2026)

[5月 11, 2026

#### ACTF 2026 web 部分

CTF越来越没意思了，已经几乎纯AI了 AI越强就越要防AI，于是题目愈发变难，人类也无能为力，最后还是交给AI 至于人类何去何从？希腊奶 12307 看 Dockerfile： COPY --chmod=0600 --chown=root:root flag /flag
...
chown roo](/archives/actf-2026-web)

[3月 15, 2026

#### DesCTF 2026 WP

一个小队去打，最终是拿了三等奖（总榜第五） Misc infrared_code 题目给了一段智能电视遥控器的红外指令数据，以及一张电视输入界面的截图 先看红外数据，可以发现里面大量重复出现几类命令码。结合附件里的电视型号资料，可以把几个关键按键对上： 16 对应 Up](/archives/desctf-2026-wp)

[下一篇

hackthebox Pod Diagnostics](/archives/hackthebox-pod-diagnostics)
[上一篇

LILCTF 2025 wp](/archives/lilctf-2025-wp)
