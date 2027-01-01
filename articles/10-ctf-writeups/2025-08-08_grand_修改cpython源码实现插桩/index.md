---
title: 修改cpython源码实现插桩
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/08/09/%E4%BF%AE%E6%94%B9cpython%E6%BA%90%E7%A0%81%E5%AE%9E%E7%8E%B0%E6%8F%92%E6%A1%A9
published_at: '2025-08-08'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags: []
summary: 修改cpython源码实现插桩参考2024 Ciscn长城杯铁人三项 逆向题Cython_[长城杯 2024]cython-CSDN博客 编译1git checkout 3.11 修改要的版本 直接执行 第一次就是有点慢 ‍
  ‍ ‍ ‍ 修改目标E:\cpython\Objects\abstr
license: 版权归原作者所有
content_hash: sha256:03937ca6acfc036f1e8a8349ce82ca1e3b8737e49e2b4d2b3b8a2956f50460e5
---

> **原文标题**：修改cpython源码实现插桩
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/08/09/%E4%BF%AE%E6%94%B9cpython%E6%BA%90%E7%A0%81%E5%AE%9E%E7%8E%B0%E6%8F%92%E6%A1%A9>
> **发布日期**：2025-08-08 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-08-092025-08-09

# 修改cpython源码实现插桩

# 参考

[2024 Ciscn长城杯铁人三项 逆向题Cython_[长城杯 2024]cython-CSDN博客](https://blog.csdn.net/qq_36791177/article/details/144590128)

# 编译

```
git checkout 3.11
```

修改要的版本

![image](./images/01.webp)

直接执行

![image](./images/02.webp)

第一次就是有点慢

‍

‍

‍

‍

# 修改目标

E:\cpython\Objects\abstract.c

测试样例就是ciscn2024的cython题

```
import ez

flag = "a"*24
flag1 = list(flag)
value = []
b = 0
ck = 0
if len(flag1) == 24:
	for i in range(0,len(flag1),4):
		b = ord(flag1[i]) << 24 | ord(flag1[i+1]) << 6 | ord(flag1[i+2]) << 8 | ord(flag1[i+3])
		value.append(b)

key = [102, 108, 97, 103]
flag_encrypt = []
for i in range(0,6,2):
	res = ez.encrypt(value[i],value[i+1],key)
	flag_encrypt.append(res)
ck = ez.check(flag_encrypt)
print(ck)
```

‍

‍

‍

‍

# 修改a

## add

简单加点log试试

```
PyObject *
PyNumber_Add(PyObject *v, PyObject *w)
{
    PyObject *result = BINARY_OP1(v, w, NB_SLOT(nb_add), "+");
    if (result != Py_NotImplemented) {
        return result;
    }
    Py_DECREF(result);

    PySequenceMethods *m = Py_TYPE(v)->tp_as_sequence;
    if (m && m->sq_concat) {
        result = (*m->sq_concat)(v, w);
        assert(_Py_CheckSlotResult(v, "+", result != NULL));
        return result;
    }

    return binop_type_error(v, w, "+");
}
```

改为

```
PyObject *
PyNumber_Add(PyObject *v, PyObject *w)
{
    PyObject *result = BINARY_OP1(v, w, NB_SLOT(nb_add), "+");
    if (result != Py_NotImplemented) {

        if (PyLong_Check(v) && PyLong_Check(w)) {
            int overflow_v = 0, overflow_w = 0;
            long long new_v = PyLong_AsLongLongAndOverflow(v, &overflow_v);
            long long new_w = PyLong_AsLongLongAndOverflow(w, &overflow_w);

            if (!overflow_v && !overflow_w) {
                printf("0x%llx += 0x%llx\n", new_v, new_w);
            } else {
                printf("Integer too big to convert: v_overflow=%d, w_overflow=%d\n", overflow_v, overflow_w);
            }
        } else {
            printf("Add: non-integer types v=%s, w=%s\n", Py_TYPE(v)->tp_name, Py_TYPE(w)->tp_name);
        }

        return result;
    }

    Py_DECREF(result);

    PySequenceMethods *m = Py_TYPE(v)->tp_as_sequence;
    if (m && m->sq_concat) {
        result = (*m->sq_concat)(v, w);
        assert(_Py_CheckSlotResult(v, "+", result != NULL));
        return result;
    }

    return binop_type_error(v, w, "+");
}
```

这里我只打印了数值的log 拼接逻辑的就没动

![image](./images/03.webp)

‍

## `InPlaceAdd`​

和上面的逻辑一样

```
PyObject *
PyNumber_InPlaceAdd(PyObject *v, PyObject *w)
{
    PyObject *result = BINARY_IOP1(v, w, NB_SLOT(nb_inplace_add),
                                   NB_SLOT(nb_add), "+=");
    if (result == Py_NotImplemented) {
        PySequenceMethods *m = Py_TYPE(v)->tp_as_sequence;
        Py_DECREF(result);
        if (m != NULL) {
            binaryfunc func = m->sq_inplace_concat;
            if (func == NULL)
                func = m->sq_concat;
            if (func != NULL) {
                result = func(v, w);
                assert(_Py_CheckSlotResult(v, "+=", result != NULL));

        //          if (PyLong_Check(v) && PyLong_Check(w)) {
        //     int overflow_v = 0, overflow_w = 0;
        //     long long new_v = PyLong_AsLongLongAndOverflow(v, &overflow_v);
        //     long long new_w = PyLong_AsLongLongAndOverflow(w, &overflow_w);

        //     if (!overflow_v && !overflow_w) {
        //         printf("0x%llx += 0x%llx\n", new_v, new_w);
        //     } else {
        //         printf("Integer too big to convert: v_overflow=%d, w_overflow=%d\n", overflow_v, overflow_w);
        //     }
        // } else {
        //     printf("Add: non-integer types v=%s, w=%s\n", Py_TYPE(v)->tp_name, Py_TYPE(w)->tp_name);
        // }

                return result;
            }
        }
        result = binop_type_error(v, w, "+=");
    }

    if (PyLong_Check(v) && PyLong_Check(w)) {
        int overflow_v = 0, overflow_w = 0;
        long long new_v = PyLong_AsLongLongAndOverflow(v, &overflow_v);
        long long new_w = PyLong_AsLongLongAndOverflow(w, &overflow_w);

        if (!overflow_v && !overflow_w) {
            printf("InPlaceAdd: 0x%llx += 0x%llx\n", new_v, new_w);
        } else {
            printf("InPlaceAdd: Integer too big to convert. v_ovf=%d, w_ovf=%d\n", overflow_v, overflow_w);
        }
    } else {
        printf("InPlaceAdd: Non-integer types: v=%s, w=%s\n", Py_TYPE(v)->tp_name, Py_TYPE(w)->tp_name);
    }

    return result;
}
```

![image](./images/04.webp)

![image](./images/05.webp)

ok进行一下基础的验证

‍

## 其他

源码

```
#define BINARY_FUNC(func, op, op_name) \
    PyObject * \
    func(PyObject *v, PyObject *w) { \
        return binary_op(v, w, NB_SLOT(op), op_name); \
    }

BINARY_FUNC(PyNumber_Or, nb_or, "|")
BINARY_FUNC(PyNumber_Xor, nb_xor, "^")
BINARY_FUNC(PyNumber_And, nb_and, "&")
BINARY_FUNC(PyNumber_Lshift, nb_lshift, "<<")
BINARY_FUNC(PyNumber_Rshift, nb_rshift, ">>")
BINARY_FUNC(PyNumber_Subtract, nb_subtract, "-")
BINARY_FUNC(PyNumber_Divmod, nb_divmod, "divmod()")
```

这些函数都没有像add的独立的实现都是依靠binary_op来生成 所以处理就很麻烦

```
static PyObject *
binary_op(PyObject *v, PyObject *w, const int op_slot, const char *op_name)
{

    // === 日志部分 ===
    const char* type_v = Py_TYPE(v)->tp_name;
    const char* type_w = Py_TYPE(w)->tp_name;

    // 先打印基本类型信息
    printf("[binary_op] op: %s, v: %s, w: %s\n", op_name, type_v, type_w);

    // 根据不同运算符决定是否打印值
    if (PyLong_Check(v) && PyLong_Check(w)) {
        int ovf1 = 0, ovf2 = 0;
        long long a = PyLong_AsLongLongAndOverflow(v, &ovf1);
        long long b = PyLong_AsLongLongAndOverflow(w, &ovf2);
        if (!ovf1 && !ovf2) {
            if (strcmp(op_name, "^") == 0) {
                printf("[XOR] 0x%llx ^ 0x%llx = 0x%llx\n", a, b, a ^ b);
            }
            else if (strcmp(op_name, "&") == 0) {
                printf("[AND] 0x%llx & 0x%llx = 0x%llx\n", a, b, a & b);
            }
            else if (strcmp(op_name, "|") == 0) {
                printf("[OR ] 0x%llx | 0x%llx = 0x%llx\n", a, b, a | b);
            }
            else if (strcmp(op_name, "<<") == 0) {
                printf("[LSHIFT] 0x%llx << 0x%llx = 0x%llx\n", a, b, a << b);
            }
            else if (strcmp(op_name, ">>") == 0) {
                printf("[RSHIFT] 0x%llx >> 0x%llx = 0x%llx\n", a, b, a >> b);
            }
            else if (strcmp(op_name, "-") == 0) {
                printf("[SUB] 0x%llx - 0x%llx = 0x%llx\n", a, b, a - b);
            }
            else {
                // 默认打印
                printf("[DEBUG] %s: 0x%llx %s 0x%llx\n", op_name, a, op_name, b);
            }
        }
    }

    fflush(stdout);  // 确保立即输出

    PyObject *result = BINARY_OP1(v, w, op_slot, op_name);
    if (result == Py_NotImplemented) {
        Py_DECREF(result);

        if (op_slot == NB_SLOT(nb_rshift) &&
            PyCFunction_CheckExact(v) &&
            strcmp(((PyCFunctionObject *)v)->m_ml->ml_name, "print") == 0)
        {
            PyErr_Format(PyExc_TypeError,
                "unsupported operand type(s) for %.100s: "
                "'%.100s' and '%.100s'. Did you mean \"print(<message>, "
                "file=<output_stream>)\"?",
                op_name,
                Py_TYPE(v)->tp_name,
                Py_TYPE(w)->tp_name);
            return NULL;
        }
        return binop_type_error(v, w, op_name);
    }
    return result;
}
```

‍

```
static PyObject *
binary_iop(PyObject *v, PyObject *w, const int iop_slot, const int op_slot,
                const char *op_name)
{

    PyObject *result = BINARY_IOP1(v, w, iop_slot, op_slot, op_name);
    if (result == Py_NotImplemented) {
        Py_DECREF(result);
        return binop_type_error(v, w, op_name);
    }
    // === 日志部分 ===
    const char* type_v = Py_TYPE(v)->tp_name;
    const char* type_w = Py_TYPE(w)->tp_name;

    fprintf(stderr, "[binary_iop] op: %s, v type: %s, w type: %s\n",
        op_name, type_v, type_w);

    // 如果都是整数类型，打印其值和计算结果
    if (PyLong_Check(v) && PyLong_Check(w)) {
        int ovf1 = 0, ovf2 = 0;
        long long a = PyLong_AsLongLongAndOverflow(v, &ovf1);
        long long b = PyLong_AsLongLongAndOverflow(w, &ovf2);

        if (!ovf1 && !ovf2) {
            if (strcmp(op_name, "^=") == 0) {
                fprintf(stderr, "[XOR] 0x%llx ^ 0x%llx = 0x%llx\n", a, b, a ^ b);
            }
            else if (strcmp(op_name, "&=") == 0) {
                fprintf(stderr, "[AND] 0x%llx & 0x%llx = 0x%llx\n", a, b, a & b);
            }
            else if (strcmp(op_name, "|=") == 0) {
                fprintf(stderr, "[OR ]  0x%llx | 0x%llx = 0x%llx\n", a, b, a | b);
            }
            else if (strcmp(op_name, "<<=") == 0) {
                fprintf(stderr, "[LSHIFT] 0x%llx << 0x%llx = 0x%llx\n", a, b, a << b);
            }
            else if (strcmp(op_name, ">>=") == 0) {
                fprintf(stderr, "[RSHIFT] 0x%llx >> 0x%llx = 0x%llx\n", a, b, a >> b);
            }
            else if (strcmp(op_name, "-=") == 0) {
                fprintf(stderr, "[SUB] 0x%llx - 0x%llx = 0x%llx\n", a, b, a - b);
            }
            else {
                // 兜底打印
                fprintf(stderr, "[DEBUG] %s: 0x%llx %s 0x%llx\n", op_name, a, op_name, b);
            }
        }
    }
    return result;
}
```

‍

‍

我这里是直接根据opname进行判断来选择对应的输出 但是逆天的是没输出左移和右移

![image](./images/06.webp)

好歹给个左移和右移吧

![image](./images/07.webp)

骚的来了 nnd单独搞他就有输出 一跑pyd直接不走 ida大法 有pdb 大胆调

![image](./images/08.webp)

![image](./images/09.webp)

逆天的就在这里 这不是有吗为什么不走

![image](./images/10.webp)

逆一下题目的dll

![image](./images/11.webp)

set ip一下就行了

![image](./images/12.webp)

这个pyd不走这个我是没想到的全部patch一下就行了 这里不知道是python版本问题还是说就是这么设计的 其他的运算也可以自己搞搞

‍

‍
