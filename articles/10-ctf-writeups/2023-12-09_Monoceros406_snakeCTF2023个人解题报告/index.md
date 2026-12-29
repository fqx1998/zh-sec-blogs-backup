---
title: snakeCTF2023个人解题报告
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2023/12/09/snakeCTF2023%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A
published_at: '2023-12-09'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- 解题报告
summary: snakeCTF2023个人解题报告static warmup差一点三血…不开心。 发现侧信道攻击点0x401FD3，直接用Pintools插桩去打： 1234567891011121314151617181920212223242526272829303132#include
  <iostream>#include <...
license: 版权归原作者所有
content_hash: sha256:7010b7abbacfbc2a3909f38e3d57c2ab39011b5882f29949561d83ee87402380
---

> **原文标题**：snakeCTF2023个人解题报告
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2023/12/09/snakeCTF2023%E4%B8%AA%E4%BA%BA%E8%A7%A3%E9%A2%98%E6%8A%A5%E5%91%8A>
> **发布日期**：2023-12-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## static warmup

差一点三血…不开心。

发现侧信道攻击点0x401FD3，直接用Pintools插桩去打：

```c++
#include <iostream>
#include <fstream>
#include "pin.H"
using std::cerr;
using std::endl;
using std::string;
static UINT64 icount=0;
VOID docount(VOID* addr) {
    if ((long)addr==0x401FD3)
        icount++;
    return;
};
VOID Instruction(INS ins,VOID* v){
    INS_InsertCall(ins,IPOINT_BEFORE,(AFUNPTR)docount,IARG_INST_PTR,IARG_END);
};
KNOB<string> KnobOutputFile(KNOB_MODE_WRITEONCE,"pintool","o","inscount.out","specify output file name");
VOID Fini(INT32 code,VOID* v){
    std::cout<<"Count "<<icount<<endl;
};
INT32 Usage(){
    cerr<<"This tool counts the number of dynamic instructions executed"<<endl;
    cerr<<endl<<KNOB_BASE::StringKnobSummary()<<endl;
    return -1;
};
int main(int argc,char* argv[]){
    if(PIN_Init(argc,argv))
        return Usage();
    INS_AddInstrumentFunction(Instruction,0);
    PIN_AddFiniFunction(Fini,0);
    PIN_StartProgram();
    return 0;
};
```

用Python脚本施行爆破：

```python
import subprocess,time,copy,os
STR_LEN=30
start_time=time.time()
out_file_path=r"ttext.txt"
exe_path=r"/home/monoceros406/SharedFiles/pintools/crackme"
dll_path=r"./MyPinTool.so"
record_ins_nums={}
except_str="snakeCTF{"
except_inss=0
find_str=""
s_map="0123456789qwertyuiopasdfghjklzxcvbnm{}-_"
def sub_intreaction(input_msg):
    global start_time
    sh=subprocess.Popen(['./pin','-t',dll_path,'-o',out_file_path,'--',exe_path,input_msg.ljust(36,"0")],
                            stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    get_input=sh.stdout.readlines()
    lenn=int(get_input[1][6:])
    if record_ins_nums and lenn>max(record_ins_nums.values()):
        record_ins_nums[input_msg]=lenn
        sh.kill()
        print(input_msg," : ",get_input)
        return 1
    record_ins_nums[input_msg]=lenn
    sh.kill()
    print(input_msg," : ",get_input)
    if b"success" in get_input[1]:
        print("Oh,my sir, you may got the flag:")
        print(input_msg)
        print(time.time() - start_time)
        exit()
    return 0
def intreaction():
    for i in range(len(s_map)):
        if sub_intreaction(except_str+s_map[i])==1:
            return
def pintools():
    global except_str,v,record_ins_nums,except_inss
    intreaction()
    for k,v in record_ins_nums.items():
        if v>=except_inss:
            except_str=copy.deepcopy(k)
            except_inss=v
    print(except_str," ",except_inss)
    record_ins_nums={}
    pintools()
if __name__=='__main__':
    pintools()
```
