---
title: llvm常见函数收集
author: Xman
blog_name: Xman
blog_url: https://xiananren.github.io/
source_url: https://xiananren.github.io/2023/02/21/%E5%B8%B8%E7%94%A8%E5%87%BD%E6%95%B0
published_at: '2023-02-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 数据类型ConstantInt(整形常量和布尔常量共用)1This class represents both boolean and integral constants. APINT(无符号数类型)是”unsigned”,
  “unsigned long” 或者 “uint64_t”的替代，不过功能更加强大，可以支持...
license: 版权归原作者所有
content_hash: sha256:54a6a2728ca863e8486e0cd0dbeb2f61748853f0d28825cf1c4c757ec2eac0bf
---

> **原文标题**：llvm常见函数收集
> **作者 / 博客**：Xman（[Xman](https://xiananren.github.io/)）
> **原文链接**：<https://xiananren.github.io/2023/02/21/%E5%B8%B8%E7%94%A8%E5%87%BD%E6%95%B0>
> **发布日期**：2023-02-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 数据类型

## ConstantInt(整形常量和布尔常量共用)

```
This class represents both boolean and integral constants.
```

## APINT(无符号数类型)

是”unsigned”, “unsigned long” 或者 “uint64_t”的替代，不过功能更加强大，可以支持不同bit wise的数

```
APInt provides a variety of arithmetic operators and methods to manipulate integer values of any bit-width. It supports both the typical integer arithmetic and comparison operations as well as bitwise manipulation.
```

```c++
APInt c = val->getValue() - (randA * randX + randB * randY);
```

### 需要注意

- 未初始化时是0
- 一旦bit width设置了，除了通过截断，符号扩展，或零扩展，都不会改变
- 所有运算必须在一样的bit width上进行

## LoadInst(读取内存)

读取内存的指令

```c++
LoadInst *opX = new LoadInst(val->getType(), x, "", BI);
```

# 使用技巧

```c++
bool Test::runOnFunction(Function &F){
	for(BasicBlock &BB : F){
        vector<Instruction*> Inst;
        outs() << "\n";
        for(Instruction &I: BB){//都是需要用迭代器遍历！
            outs() << "this is I "  << I << "\n";
            outs() << "this is BB " << *BB.begin()  << "\n";
            Inst.push_back(&I);
        }
        for(Instruction *I:Inst){
            if(BinaryOperator *BI = dyn_cast<BinaryOperator>(I)){
                if(BI->getType()->isIntegerTy(32)){
                    constReplace(I);
                }
            }
        }
    }
}
```

像这些BasicBlock这些数据结构都需要用迭代器来遍历！

# 函数

## Function

### getName(返回函数名字)

获取函数的名字

```
F.getName()
```

# 判断

## isa<X>(判断是否为X类型)

判断isa<X>(xxx)中的xxx是否为X类型

```c++
if(isa<ConstantInt>(BI->getOperand(i)))
```

上方的代码，如果BI->getOperand(i)等于ConstantInt的话，返回true

# 指令

## BinaryOperator

### getNumOperands(获取操作数数目)

获取操作数的数目

# 基本块

## splitBasicBlock(指定指令处将基本块分割)

```c
BasicBlock *splitBasicBlock(iterator I, const Twine &BBName = "",
                              bool Before = false);
BasicBlock *splitBasicBlock(Instruction *I, const Twine &BBName = "",
                              bool Before = false) {
```

指定指令I，以这个指令为基准将block进行分割
