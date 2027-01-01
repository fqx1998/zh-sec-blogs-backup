---
title: stalker别来沾边，我怕qbdi误会
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/auto-re-dev/qbdi
published_at: '2025-10-23'
archived_at: '2027-01-01'
category: 08-mobile-security
tags:
- qbdi
- frida
summary: 汇编粒度trace唯一指定框架
license: 版权归原作者所有
content_hash: sha256:76b163597f701cd995882c6af2f7a5753cfb0c39f96c3de027e92fe17b871bb1
---

> **原文标题**：stalker别来沾边，我怕qbdi误会
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/auto-re-dev/qbdi>
> **发布日期**：2025-10-23 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-10-23Updated 2025-11-02[Reverse](/categories/Reverse/) / [tools-dev](/categories/Reverse/tools-dev/)17 minutes read (About 2548 words)

汇编粒度trace唯一指定框架

### 什么是QBDI

`QDBI`全名`QuarkslaB-Dynamic bianry Instrumentation`，是一种基于`DBI`框架的细粒度trace框架，其运行原理和`Frida Stalker`类似，采用对目标程序的指令按基本块切分后`JIT`编译成插入了回调的代码，然后再在目标程序同一进程空间中执行

### why QBDI

`trace`的方案有很多，但`QBDI`是这里面性能最好的，`ebpf`需要在用户态和内核态之间来回切换开销不可接受，而且还不支持windows，`unidbg`需要各种补环境，代码越写越臃肿，`frida-stalker`是这里面最接近`qbdi`方案的，但是`stalker`本身bug很多，而且性能不如`qbdi`，而`QBDI`不仅性能好，而且跨平台跨架构，支持`C API`和`Python API`，还有迁移到`frida`的`js/ts API`

### frida/QBDI

`frida/QBDI`是`qbdi`的`js API`,在设计初就和`frida`联动，而且上手非常容易

#### VM

`VM`是`qbdi`中管理回调和代码执行的对象，这里介绍几个基本的方法

##### VM.addInstrumentedModuleFromAddr(addr)

这个函数将一个地址所在的整个内存段纳入`VM`的插桩范围，注意到`qbdi`的`VM`默认不对任何地址插桩，也就是说就算调用`VM.call`，也需要执行的地址处于插桩范围内才会触发回调，这个`addr`参数可以传`number`也可以传`frida`的`NativePointer`

##### VM.newInstCallback(cbk)

这个函数返回一个指令回调对象，也就是`VM`每执行一句指令就会触发一次的回调,`cbk`参数是一个签名为`function(vm,gpr,fpr,data)`的js函数，这里`vm`就是执行指令的`vm`对象，`gpr`是触发回调时的常规寄存器信息，`fpr`是浮点寄存器信息,`data`是创建回调时用户提供的额外数据,这个函数必须返回一个`VMAction`枚举量`(continue,skip ....)`，否则会导致`vm`的执行出现不可预测的行为

##### VM.addCodeCB(pos, cbk, data, priority)

这个函数用于把一个回调绑定到`VM`对象，`pos`指的是要在指令执行前还是执行后触发该回调`(有PreInst和PostInst)两个选项`，`cbk`是回调对象，`data`则是传递给回调的数据，`priority`指的是这个回调的优先级，处于同一位置，数字越大的回调会越先触发

##### VM.addMemAccessCB(type, cbk, data, priority)

这个函数专门用来为任意位置的内存访问行为添加回调，`type`可以选择读，写或者读写都监测，`cbk`是指令回调对象，`data`和`priority`的意思和`CodeCB`一样

##### VM.switchStackAndCall(address, args, stackSize)

在`VM`中执行并跟踪一个函数，与`VM.call`不同这个函数创建一个新栈然后把`qbdi`引擎放到新栈上执行，而目标函数则在原栈上执行，避免目标函数的行为污染`qbdi`引擎，`address`直接传`NativePointer`即可，`args`传`number`或者`NativePointer`都行，`stacksize`则是分配的栈大小，可以手动设置也可以用默认的

##### VM.getInstAnalysis(type)

获取当前指令的信息，这个函数在回调中使用,`type`是下面五个枚举量的掩码

- ANALYSIS_DISASSEMBLY
- ANALYSIS_INSTRUCTION
- ANALYSIS_OPERANDS
- ANALYSIS_SYMBOL
- ANALYSIS_JIT

其中`ANALYSIS_SYMBOL`运行时基本没正常过，`ANALYSIS_JIT`一般用不到，`ANALYSIS_DISASSEMBLY`可以生成指令的汇编，`ANALYSIS_INSTRUCTION`记录指令的地址之类的信息,`ANALYSIS_OPERANDS`记录了指令所有参数的信息

##### VM.getInstMemoryAccess()

获取上一次指令的内存访问信息，记录了访问类型，读写地址，读写值，读写大小

##### VM.setGPRState(state) VM.getGPRState()

获取和设置`VM`对象的常规寄存器信息，通常用在执行前和`frida`同步数据上

##### GPRState.synchronizeContext(FridaCtx, direction)

用于从`FridaCtx(回调里的this.context)`中读取上下文信息并写入到`GPRState`中，`direction`参数因为从`GPR`向`Frida`写入的功能未实现所以并没有什么意义，只能填`FRIDA_TO_QBDI`

##### GPRState.getRegister(rid)

根据寄存器名或寄存器id返回目标上下文中的对应寄存器值

#### InstAnalysis

这个对象是`VM.getInstAnalysis`返回的对指令的分析，有一下几个属性是比较重要的

- inst.address 指令的地址
- inst.disassembly 反汇编
- inst.operands 一个数组，记录了指令的所有参数信息
- inst.operands[i].regAccess 这个参数的寄存器访问类型，0就是没访问，1是读,2是写,3是读写
- inst.operands[i].regName 如果访问了寄存器则这一项是寄存器名
- inst.operands[i].regCtxIdx 寄存器id，注意到如果访问`eax`不会返回`rax`而是返回`eax`，但两者对应的寄存器id是一样的，而`gprState.getRegister`如果以寄存器名为参数只认识`rax`而不认识`eax`，使用寄存器id查询则没有这个问题

#### MemoryAccess

由`vm.getInstMemoryAccess`返回的记录指令内存访问信息的对象，有以下几个属性比较重要

- memAcc[i].instAddress 同样记录了哪个位置的指令访问了内存
- memAcc[i].type 记录了访问类型，即读，写，和读写
- memAcc[i].accessAddress 访问的内存地址
- memAcc[i].size 访问大小
- memAcc[i].value 读或写的值

### 简单Trace模板

#### 代码

有了上面这些API，就能搓一个简单的Trace模板了，这里直接贴代码

```ts
import {AnalysisType, CallbackPriority, InstPosition, MemoryAccessType, OperandFlag, rword, SyncDirection, VM, VMAction} from './frida-qbdi'

export function startTrace(
    vm: VM,
    module: Module,
    funcOffset: number,
    writeLogInHost: boolean,
    logs: any,
    args?: any[],
) {
  type CallbackDataT = {
    module: Module,
    funcOffset: number,
    logFile: any,
  };
  type RegInfo = {
    name: string,
    idx: number,
  };
  var log = '';
  vm.addInstrumentedModuleFromAddr(module.base.add(funcOffset));
  var RegRead: RegInfo[] = [];
  var RegWrite: RegInfo[] = [];
  var pre_RegValue: Map<string, undefined|NativePointer> = new Map();
  // var post_RegValue: Map<string, undefined|NativePointer> = new Map();

  var pre_inst_callback = vm.newInstCallback(function(
      vm: VM, gprState, fprState, data: CallbackDataT) {
    var inst = vm.getInstAnalysis(
        AnalysisType.ANALYSIS_DISASSEMBLY | AnalysisType.ANALYSIS_INSTRUCTION |
        AnalysisType.ANALYSIS_OPERANDS);
    log = data.module.name + '!+0x' +
        ptr(inst.address).sub(data.module.base).toString(16) + ' ' +
        inst.disassembly;
    RegRead = [];
    RegWrite = [];
    for (let i = 0; i < inst.operands.length; i++) {
      if ((inst.operands[i].regAccess == 3 ||
           inst.operands[i].regAccess == 2) &&
          inst.operands[i].regCtxIdx != -1)
        RegWrite.push({
          name: inst.operands[i].regName as string,
          idx: inst.operands[i].regCtxIdx as number
        });
      else if (
          inst.operands[i].regAccess == 1 && inst.operands[i].regCtxIdx != -1)
        RegRead.push({
          name: inst.operands[i].regName as string,
          idx: inst.operands[i].regCtxIdx as number
        });
      if (inst.operands[i].regAccess != 0 && inst.operands[i].regCtxIdx != -1) {
        pre_RegValue.set(
            inst.operands[i].regName as string,
            gprState.getRegister(inst.operands[i].regCtxIdx as number));
      }
    }
    return VMAction.CONTINUE;
  });

  var post_inst_callback = vm.newInstCallback(function(
      vm: VM, gprState, fprState, data: CallbackDataT) {
    let regReadLog = 'r[';
    for (let i = 0; i < RegRead.length; i++) {
      regReadLog += RegRead[i].name + ':0x' +
          pre_RegValue.get(RegRead[i].name)?.toString(16) + ', ';
    }
    regReadLog += '] ';
    let regWriteLog = 'w[';
    for (let i = 0; i < RegWrite.length; i++) {
      regWriteLog +=
          `${RegWrite[i].name}:${pre_RegValue.get(RegWrite[i].name)}=>${
              gprState.getRegister(RegWrite[i].idx)}, `;
    }
    regWriteLog += ']';
    log += ' ' + regReadLog + regWriteLog + '\n';

    if (writeLogInHost)
      send({type: 'qbdi', log: log});
    else
      (data.logFile as any).write(log);
    return VMAction.CONTINUE;
  });
  var mem_acc_callback = vm.newInstCallback(function(
      vm: VM, gprState, fprState, data: CallbackDataT) {
    var memAcc = vm.getInstMemoryAccess();
    var memlog = '';
    for (let i = 0; i < memAcc.length; i++) {
      let addr = data.module.name + '!+0x' +
          ptr(memAcc[i].instAddress).sub(data.module.base).toString(16);
      addr = '';
      if (memAcc[i].type == MemoryAccessType.MEMORY_READ)
        memlog += `mem_r[0x${memAcc[i].accessAddress.toString(16)}]:0x${
            memAcc[i].value.toString(16)} (size:${memAcc[i].size}) ${addr}\n`
        if (memAcc[i].type == MemoryAccessType.MEMORY_WRITE)
        memlog += `mem_w[0x${memAcc[i].accessAddress.toString(16)}]:0x${
            memAcc[i].value.toString(16)} (size:${memAcc[i].size}) ${addr}\n`
        if (memAcc[i].type == MemoryAccessType.MEMORY_READ_WRITE)
        memlog += `mem_rw[0x${memAcc[i].accessAddress.toString(16)}]:0x${
            memAcc[i].value.toString(16)} (size:${memAcc[i].size}) ${addr}\n`
    }
    if (writeLogInHost)
      send({type: 'qbdi', log: memlog});
    else
      data.logFile.write(memlog);
    return VMAction.CONTINUE;
  });

  vm.addCodeCB(
      InstPosition.PREINST, pre_inst_callback,
      {module: module, funcOffset: funcOffset, logFile: logs});
  vm.addCodeCB(
      InstPosition.POSTINST, post_inst_callback,
      {module: module, funcOffset: funcOffset, logFile: logs});
  vm.addMemAccessCB(
      MemoryAccessType.MEMORY_READ_WRITE, mem_acc_callback,
      {module: module, funcOffset: funcOffset, logFile: logs});

  vm.switchStackAndCall(module.base.add(funcOffset), args);
}

function syncCtx_AndTrace(
    vm: VM, module: Module, funcOffset: number, args: any[], FridaCtx: any,
    logs: any, writeLogInHost: boolean = true) {
  var GPRctx = vm.getGPRState();
  GPRctx.synchronizeContext(FridaCtx, SyncDirection.FRIDA_TO_QBDI);
  vm.setGPRState(GPRctx);
  startTrace(vm, module, funcOffset, writeLogInHost, logs, args);
  send({type: 'qbdi', signal: '[-] Function Return.'});
}

var logs = new (File as any)('trace.log', 'w');
function traceWrapper() {
  var vm = new VM();
  var lib = Process.getModuleByName('test_qbdi');
  var funcOffset = 0x1838;
  var originFunc =
      new NativeFunction(lib.base.add(funcOffset), 'void', ['pointer', 'int']);

  var fridaCbk =
      new NativeCallback(function(str: NativePointer, len: number): void {
        Interceptor.revert(lib.base.add(funcOffset));
        Interceptor.flush();
        // 这条的args与NativeCallback的args一致
        syncCtx_AndTrace(
            vm, lib, funcOffset, [str, len], this.context, logs, false);
        traceWrapper();
      }, 'void', ['pointer', 'int']);

  Interceptor.replace(lib.base.add(funcOffset), fridaCbk);
}
traceWrapper();
```

这里我们先注册指令前和指令后回调分别记录指令执行前后的寄存器信息，然后再注册一个内存读写回调记录内存读写信息，然后做一点简单的格式化，把采集到的信息以相对整齐的格式记录下来，主要是指令地址，寄存器变化和内存变化，这里还可以用`frida`获取到的二进制文件基址来算出指令的偏移并记录，这样`Trace`回调的部分就完成了
然后设计`Trace`触发的部分，这里我们希望其尽可能还原真实运行的状态，所以我们用`frida`替换原函数，然后在hook触发时先恢复原函数入口点，这一点很重要，不然`qbdi`会跑进`frida`的指令里，然后我们直接同步上下文并把原函数hook到的参数传进去，同步寄存器后直接运行，采用`switchStackAndCall`是因为这个api会让指令在原栈上运行且不用我们自己管理栈

#### 目标测试程序

```c
#include <stdio.h>
int add(int x, int y) { return x + y; }
int sub(int x, int y) { return x - y; }
int runCnt = 0;
void _xor(char *data_, int len) {
  for (int i = 0; i < len; i++) {
    data_[i] ^= 0x55;
  }
  runCnt++;
}

int main() {
  int a, b, c;
  a = 3, b = 4, c = 5;
  printf("%d %d %d\n", a, b, c);
  char data[] = "Hello, World!";
  _xor(data, sizeof(data) - 1);
  printf("%d %d\n", add(a, b), sub(b, c));
  _xor(data, sizeof(data) - 1);
  printf("%s\n", data);
  printf("%d\n", runCnt);
  return 0;
}
```

这里trace `_xor`这个函数

![](./images/01.webp)

#### trace日志

最后甚至可以在日志中加点`ANSI`字符上色，忽略ai做的幽默配色

![](./images/02.webp)

可以看出来效果还是不错的，配合`vscode`相同字符串高亮还可以帮忙分析循环节
缺点就是`qbdi`在`x86`上还是有不少bug，这个代码的内存读写监视部分在`x86`上就随机出现内存访问错误，导致内存监视不全，对`arm64`测试下来倒是没发现问题

stalker别来沾边，我怕qbdi误会

<https://sgsgsama.github.io/ctf/auto-re-dev/qbdi/>

###### Author

SGSG

###### Posted on

2025-10-23

###### Updated on

2025-11-02

###### Licensed under

#[qbdi](/tags/qbdi/)[frida](/tags/frida/)
