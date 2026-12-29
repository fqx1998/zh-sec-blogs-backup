---
title: 从0到1的llvm学习 (2) ollvm魔改尝试
author: 两只羊
blog_name: twogoatの小站
blog_url: https://twogoat.github.io/
source_url: https://twogoat.github.io/2025/06/01/%E4%BB%8E0%E5%88%B01%E7%9A%84ollvm-2-ollvm%E9%AD%94%E6%94%B9%E5%B0%9D%E8%AF%95
published_at: '2025-06-01'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Hexo Theme Redefine
- Reverse
- 研究
summary: LLVM14下的ollvm编译【清羽】Windows10下编译OLLVM-14.x_ollvm 编译优化后-CSDN博客 参考这位大佬的文章 最终效果原版ollvm的混淆效果 魔改后的 d810无法生效 一些更复杂的例子 普通fla流程分析12set(OLLVM
  "-mllvm -fla -mllvm -split -...
license: 版权归原作者所有
content_hash: sha256:ebc42b9681f8c826faf677630dad0bd2f3a8d46093eb51042254576b57a5e33b
---

> **原文标题**：从0到1的llvm学习 (2) ollvm魔改尝试
> **作者 / 博客**：两只羊（[twogoatの小站](https://twogoat.github.io/)）
> **原文链接**：<https://twogoat.github.io/2025/06/01/%E4%BB%8E0%E5%88%B01%E7%9A%84ollvm-2-ollvm%E9%AD%94%E6%94%B9%E5%B0%9D%E8%AF%95>
> **发布日期**：2025-06-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# LLVM14下的ollvm编译

[【清羽】Windows10下编译OLLVM-14.x_ollvm 编译优化后-CSDN博客](https://blog.csdn.net/qq_41923691/article/details/123258565)

参考这位大佬的文章

# 最终效果

原版ollvm的混淆效果

![image-20250601120351090](./images/01.webp)

魔改后的

![image-20250601120510632](./images/02.webp)

d810无法生效

![image-20250601124442731](./images/03.webp)

一些更复杂的例子

![o2](./images/04.webp)

![](./images/05.webp)

# 普通fla流程分析

```iseeu
set(OLLVM "-mllvm -fla -mllvm -split -mllvm -split_num=3")
add_definitions(${OLLVM})
```

我们先从一个普通的fla样本开始分析，并思考可能的魔改思路

图片中各个块的名称，我都尽量使用ollvm的源码中的变量名，以便后续更方便地阅读和修改代码

![asm](./images/06.webp)

![asm2](./images/07.webp)

流程大概就是，函数从insert块开始，然后进入loopEntry块开始匹配numCase，接着进入到相应的origBB块

在每个origBB块的结尾，都会给switchVar赋一个新的numCase，然后跳转到loopEnd块

loopEnd再跳回loopEntry块中的parentSwDefault块中，在这里，switchVar的值赋给了LoadSwitchVar

然后每一个childSwDefault块，都是对LoadSwitchVar进行匹配，再进行跳转。

# 魔改思路

思考一下我们在进行ollvm去混淆的时候，核心是什么？是寻找所有的origBB块

那么我们又是怎么去寻找origBB块的呢？一般而言，就是去判断当前块的后继，是否为loopEnd块

像普通的ollvm案例，我们只需做一个简单的判断就可以了

![image-20250601101307573](./images/08.webp)

那如果我们每个origBB的后继不是loopEnd块，也就是说不单止跳转到parentSwDefault块，也随机跳转到里面的childSwDefault块呢

那么简单地通过后继寻找orignBB就不可行了

# idapython直接修改尝试与问题思考

## 代码

我们先用idapython尝试一下效果

```iseeu
import random

random.seed(1919810)

class BLOCK:
    def __init__(self, block, addr):
        self.block = block
        self.addr = addr
        self.successors = []
        self.branchType = None

    def print_state(self):
        print(f"addr {self.addr:x} => ", end='')
        if(self.branchType != None):
            print(f"  {self.branchType}", end="  ")
        for succ in self.successors:
            print(f"{succ:x}", end=" ")
        print()

base = 0x400000

REAL_BLOCKS = {}
DISPATCH_BLOCKS = {}

def get_jmp_block(blocks):
    successors = {}
    successors_block = {}
    for block in blocks:
        #print(f"cur_block_addr {block.start_ea:x} => successor")
        succ_blocks = list(block.succs())
        if(len(succ_blocks) == 1):
            if(succ_blocks[0].start_ea not in successors):
                successors[succ_blocks[0].start_ea] = 1
                successors_block[succ_blocks[0].start_ea] = succ_blocks[0]
            else:
                successors[succ_blocks[0].start_ea] += 1
    for key in successors:
        print(hex(key), successors[key])

    max_successors_addr = max(successors, key=lambda k: successors[k])
    print(hex(max_successors_addr))
    return successors_block[max_successors_addr]

def get_real_blocks1(blocks, main_dispatcher_block):

    real_blocks = []
    for block in blocks:
        if(main_dispatcher_block.start_ea == block.start_ea):
            continue

        succ_addrs = []
        #print(f"cur_block_addr {block.start_ea:x} => successor")
        succ_blocks = list(block.succs())

        for succ_block in succ_blocks:
            succ_addrs.append(succ_block.start_ea)

        if(main_dispatcher_block.start_ea in succ_addrs):
            REAL_BLOCKS[block.start_ea] = BLOCK(block, block.start_ea)
            real_blocks.append(block)

    return real_blocks

def print_real_blocks(blocks):
    print("---real_blocks---")
    for block in blocks:
        print(f"    {block.start_ea:x}")
    print("---end---\n")

def find_all_real_block(func_ea):
    real_blocks = []
    blocks = idaapi.FlowChart(idaapi.get_func(func_ea))
    #获取主分发块
    main_dispatch_block = blocks[1]
    jmp_block = get_jmp_block(blocks)
    print(f"jmp_block => {jmp_block.start_ea:x}")

    #通过判断块的后继，检测是否为真实块
    real_blocks = get_real_blocks1(blocks, jmp_block)
    print_real_blocks(real_blocks)

    #获取所有分发块
    dispatcher_blocks = []
    for i in blocks:
        if(i.start_ea not in list(REAL_BLOCKS.keys()) and i.start_ea not in ret_blocks
           and i.start_ea != head_blocks and i.start_ea != jmp_block.start_ea
           and i.start_ea != main_dispatch_block.start_ea):
            dispatcher_blocks.append(i)

    return real_blocks, dispatcher_blocks

import struct

def calculate_branch_offset(current_pc, target_address):
    """
    计算 ARM64 跳转指令的偏移量。

    :param current_pc: 当前指令的地址
    :param target_address: 跳转目标地址
    :return: 偏移量，单位为 4 字节
    """
    # 计算偏移量（目标地址 - 当前地址） / 4
    offset = (target_address - current_pc) // 4

    # 确保偏移量在 26 位有符号整数范围内
    if offset < -0x2000000 or offset > 0x1FFFFFFF:
        raise ValueError("偏移量超出范围，无法表示")

    return offset

def generate_branch_instruction(current_pc, target_address):
    """
    根据当前地址和目标地址生成 ARM64 跳转指令的机器码。

    :param current_pc: 当前指令的地址
    :param target_address: 跳转目标地址
    :return: 机器码（以字节表示）
    """
    # 计算偏移量
    offset = calculate_branch_offset(current_pc, target_address)

    # 生成 B 指令的机器码（imm26 是偏移量）
    instruction = 0x14000000  # B 指令的基本操作码
    instruction |= (offset & 0x03FFFFFF)  # 设置 26 位偏移量

    # 将指令转化为字节
    machine_code = struct.pack("<I", instruction)

    return machine_code

def patch_jmp(block, addr):
    end_addr = block.end_ea - 4
    print(f"{block.start_ea:x} {end_addr:x} => {addr:x}")
    code = generate_branch_instruction(end_addr, addr)
    ida_bytes.patch_bytes(end_addr, code)
    print(code)

def patch_all(real_blocks, dispatcher_blocks):
    for real_block in real_blocks:
        #real_block = real_blocks[0]
        jmp_addr = random.choice(dispatcher_blocks).start_ea
        #jmp_addr = (dispatcher_blocks[random.randint(0, 4)]).start_ea
        patch_jmp(real_block, jmp_addr)

head_blocks = 0x000000000001E51C
ret_blocks = [0x214F8, 0x215B0, 0x215B4, 0x21F50]
real_blocks, dispatcher_blocks = find_all_real_block(head_blocks)

patch_all(real_blocks, dispatcher_blocks)
#print(list(BLOCKS.keys()))
```

可以看到已经生成了更难看的cfg

![QQ图片20250529092553](./images/09.png)

## 问题

虽然修改成功，但实际上修改后的程序跑出来的结果是不对的，直接死循环

![asm2](./images/07.webp)

我们再看回这张图，可以看到再每个origBB的末尾，将numCase赋值到的是switchVar

但在childSwDefault块中，进行判断的是loadSwitchVar值

将switchVar赋值给loadSwitchVar的操作只在parentSwDefault出现

而如果origBB直接跳转到childSwDefault块中，造成的结果将是值永远不变，因此可能会不断地进入一个origBB块造成死循环。

## 解决思路

那么解决方案就有几种

1. 将每个childSwDefault块都修改为判断switchVar的值
2. 在每个childSwDefault块中都添加loadSwitchVar = switchVar的指令

# OLLVM源码修改

有了大概的思路后，我们就可以尝试开始对源码进行修改

## 尝试1 (失败)

先尝试将switch的判断值改为switchVar

查看关键源码

```iseeu
 //这里在insert块中，新建了一个i32类型的switchVar变量，然后又添加了一个给他赋值initNumCase的操作，用于进入第一个origBB
switchVar =
      new AllocaInst(Type::getInt32Ty(f->getContext()), 0, "switchVar", insert);
  new StoreInst(
      ConstantInt::get(Type::getInt32Ty(f->getContext()),
                       llvm::cryptoutils->scramble32(0, scrambling_key)),
      switchVar, insert);

'''

//添加了loadSwitchVar = switchVar的操作

load = new LoadInst(switchVar->getType()->getElementType(), switchVar, "switchVar", loopEntry);

'''
//将loadSwitchVar的值设为该switch指令的condition
switchI = SwitchInst::Create(&*f->begin(), swDefault, 0, loopEntry);
switchI->setCondition(load);
```

我们直接修改为

```iseeu
 //这里在insert块中，新建了一个i32类型的switchVar变量，然后又添加了一个给他赋值initNumCase的操作，用于进入第一个origBB
switchVar =
      new AllocaInst(Type::getInt32Ty(f->getContext()), 0, "switchVar", insert);
  new StoreInst(
      ConstantInt::get(Type::getInt32Ty(f->getContext()),
                       llvm::cryptoutils->scramble32(0, scrambling_key)),
      switchVar, insert);

'''

//添加了loadSwitchVar = switchVar的操作

//load = new LoadInst(switchVar->getType()->getElementType(), switchVar, "switchVar", loopEntry);

'''
//将loadSwitchVar的值设为该switch指令的condition
switchI = SwitchInst::Create(&*f->begin(), swDefault, 0, loopEntry);
switchI->setCondition(switchVar);
```

好好，编译运行一波试试，诶诶，怎么出问题了

![wrong1](./images/10.webp)

试了几次，发现必须要添加了loadSwitchVar = switchVar的操作后，才能做到不报错

SwitchInst::setCondition()传入的参数类型应该为Value

![image-20250601110147744](./images/11.webp)

![image-20250601110434289](./images/12.webp)

最后查看一波IR发现

![image-20250601134344769](./images/13.webp)

这里大概是因为switchVar实质是一个指针，所以必须要先进行一个load的操作，而这样又不可避免地在IR中会产生一个新变量

那我们后面就干脆试一试每个case都加上一个load操作了

## 尝试2 (成功)

通过上面的尝试，我们发现无法直接在switch的结构中直接对switchVar进行判断，而这里又会引出一个新问题

### 新问题

在源码中，每个origBB的结尾会进行这样一个操作

```iseeu
for (std::vector<BasicBlock *>::iterator b = origBB.begin();
     b != origBB.end(); ++b) {
  BasicBlock *i = *b;

  '''

  BranchInst::Create(loopEnd, i);
 }
```

在llvm-pass中，该建立跳转的指令为BranchInst::Create，他的含义为，创建一条从InsertAtEnd跳转到IfTrue块的指令

```iseeu
static BranchInst *Create(BasicBlock *IfTrue, BasicBlock *InsertAtEnd);
```

而对于他的所有重载，操作的单位都只能是BasicBlock类型

![image-20250601111228854](./images/14.webp)

而一个switchI的类型为SwitchInst，每种case无法被拆为BasicBlock，这样是没有办法跳转过去的

### 解决思路

既然switch结构的问题这么多，那么我们为什么不改用简单的if判断结构？

```iseeu
//创建新的If块列表
std::vector<BasicBlock *> cmpDefaultList;

for(int i = 0; i < origBB.size(); i++) {
  cmpDefaultList.push_back(BasicBlock::Create(f->getContext(), "cmpDefault", f, nullptr));
}

int count = 0;

// Put all BB in the switch
for (std::vector<BasicBlock *>::iterator b = origBB.begin();
     b != origBB.end(); ++b) {
  BasicBlock *i = *b;
  ConstantInt *numCase = NULL;

  // Move the BB inside the switch (only visual, no code logic)
  i->moveBefore(loopEnd);

  // Add case to switch
  numCase = cast<ConstantInt>(ConstantInt::get(
      switchI->getCondition()->getType(),
      llvm::cryptoutils->scramble32(switchI->getNumCases(), scrambling_key)));

  switchI->addCase(numCase, i);

  //这里还是要使用load，不然变编译起来
   load = new LoadInst(switchVar->getType()->getElementType(), switchVar, "switchVar", cmpDefaultList[count]);
  //在每一个if块中，设置跳转的指令
  CmpInst* cmpI = CmpInst::Create(Instruction::ICmp, CmpInst::ICMP_EQ, load, numCase, "CmpInst", cmpDefaultList[count]);
  if(count < origBB.size() - 1) {
    BranchInst::Create(i, cmpDefaultList[count + 1], cmpI, cmpDefaultList[count]);
  } else {
    BranchInst::Create(i, loopEnd, cmpI, cmpDefaultList[count]);
  }

  count++;
}
```

生成一波IR看看

这是原本的Switch结构，为一个大Block

![image-20250601112504815](./images/15.webp)

这是我们新添加的if块

![image-20250601112649890](./images/16.webp)

那么接下来就是令每个origBB的随机跳转到进去

```iseeu
count = 0;
std::vector<int> randomArray = generateRandomArray(origBB.size() - 1);
// Recalculate switchVar
for (std::vector<BasicBlock *>::iterator b = origBB.begin();
     b != origBB.end(); ++b) {
  BasicBlock *i = *b;
  ConstantInt *numCase = NULL;

  // Ret BB
  if (i->getTerminator()->getNumSuccessors() == 0) {
    continue;
  }

  // If it's a non-conditional jump
  if (i->getTerminator()->getNumSuccessors() == 1) {
    // Get successor and delete terminator

'''

    BranchInst::Create(cmpDefaultList[randomArray[count]], i);
    count++;
    continue;
  }

  // If it's a conditional jump
  if (i->getTerminator()->getNumSuccessors() == 2) {
    // Get next cases

'''

    BranchInst::Create(cmpDefaultList[randomArray[count]], i);
    count++;
    continue;
  }
}
```

最后将switch块从loopEntry后移除，改为我们的if块

```iseeu
switchI->eraseFromParent();
BranchInst::Create(cmpDefaultList[0], loopEntry);
```

编译成功，可以看到其实编译器最后会帮我们进行优化，现在是直接对switchVar进行判断了

![11](./images/17.webp)

## 最终代码

完整的项目贴在github仓库

[twogoat/ollvm-project at 14.x_modified1](https://github.com/twogoat/ollvm-project/tree/14.x_modified1)

# 总结

通过对真实块的后继的修改，实现了ollvm的简单魔改，可以令d810无法生效

通过这次的尝试也对ollvm-fla原理，llvm-pass的操作有了进一步的了解

接下来还会尝试更多的魔改方案
