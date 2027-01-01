---
title: 使用bianryninja workflow解混淆0x1 - 双分支间接跳转
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/ctf/auto-re-dev/bnWorkflow0x1
published_at: '2025-12-04'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags:
- Reverse
- BinaryNinja
summary: 用的mtguard.so，算比较麻烦的样本，不能完美解
license: 版权归原作者所有
content_hash: sha256:3fbd40c07cff42c43a678def883e50967cc96b442f85299b8ffd5cc1db4c3c19
---

> **原文标题**：使用bianryninja workflow解混淆0x1 - 双分支间接跳转
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/ctf/auto-re-dev/bnWorkflow0x1>
> **发布日期**：2025-12-04 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-12-04Updated 2025-12-07[Reverse](/categories/Reverse/) / [tools-dev](/categories/Reverse/tools-dev/)39 minutes read (About 5819 words)

用的`mtguard.so`，算比较麻烦的样本，不能完美解

#### bianryninja 的运行流程

`bianryninja`默认带了两个`workflow`，通常我们用的是默认的`metaAnalyze workflow`，`workflow`可以理解成反编译器将二进制文件从机器码逐步提升成伪代码的流程，`bianryninja`的`workflow`由多个`activity`组成，每个`activity`代表了一项分析任务,`activity`之间组成cfg式的结构依次运行，将机器码依次提升到汇编,`llil`,`mlil`,`hlil`，这其实就是`llvm pass`的思路
很多时候二进制样本中会有各种混淆，在`arm64`样本中比较常见的就是间接跳转混淆，此时默认的`workflow`因为算不出来跳转的地址，反编译控制流就会断开，此时有很多修复的方案，比如修改汇编将原本的`br`指令替换成条件跳转，或者修改`il`将`jump`替换成`if`这样的分支语句，这里既然使用到了`workflow`，自然就是使用修改`il`的方式了，修改`il`有很多好处，首先`il`本身包含了许多元数据，可以很方便的查找其前驱和让我们分析数据流，其次`il`本身可以任意修改，包括增加或减少语句的数量，而汇编因为是嵌入在二进制程序里的，如果出现空间问题就很难办，最后就是`il`在处理条件上相比汇编更加简洁，主要是`cesl`和`cest`的判断符太多了，而`il`会自动把条件处理为`cond`变量
这里我们选择在`mlil`层和`hlil`层之间插入我们的

#### 样本分析

来看一下`mtguard.so`中的这个混淆样本

![](./images/01.webp)

![](./images/02.webp)

可以看到美团的这个样本也是很难搞，一处跳转就用了好多处分支赋值指令，而且判断符还不一样
我们从`mlil`入手看一下混淆的结构，因为在`mlil`之前变量定义还未生成，不方便做数据流分析，而且`mlil`一个重要的功能是将未分析出值的变量指定为常量，这样如果bn无法分析表地址，我们还可以手动指定表地址

![](./images/03.webp)

我们的最终目的是求解`x9_1`变量的值，这个值理论有两个，让我们看一下bn已经分析到哪一步了

![](./images/04.webp)

![](./images/05.webp)

![](./images/06.webp)

可以看到其实我们需要的值都有了，只是bn没办法把这些值两两对应起来分析

> 此处补充一个前提，我们假定即使存在多个`csel`类指令，他们都对应同一个`cmp`，即`cond`全部是等价的，做出这种假定的前提是考虑这种混淆生成的方式，假设有n个`cmp`，那可能的状态数就是$2^n$，而正常的代码中的跳转语句大部分就是直接跳转，分支和`switch`三种结构，跳转状态为$2^n$的几乎没有，那我们观察这个结构，怎么看都像是分支，也就是说这个其实是`b.ne`或类似的指令通过`llvm`变换来的，所以说`cmp`大概率只有一个

我们的目标就是将这个跳转的的真假两个分支的的值分别计算出来，也就是把里面有两个值的变量和`TrueBranch`，`FalseBranch`对应起来，因为之前已经论证过`cond`应该都是一样的，所以我们在两个`if`中任意找一个`cond`就行（不排除做一个混淆然后把这两个cond做成相反的情况，但这个样本里没有，如果有的话其实最后拿cond时全拿下来然后判断一下就行，因为你从源代码的角度他大概率就是一句简单的if语句）

#### workflow

这里先贴一个完整代码

```py
import json
from dataclasses import dataclass,field
from binaryninja import(
    Workflow,
    AnalysisContext,
    Activity,
    MediumLevelILFunction,
    MediumLevelILConstPtr,
    MediumLevelILConstData,
    MediumLevelILConst,
    MediumLevelILAdd,
    MediumLevelILSub,
    MediumLevelILXor,
    MediumLevelILJump,
    RegisterValueType,
    MediumLevelILJumpTo,
    MediumLevelILFunction,
    BinaryView,

)
mlil_const=MediumLevelILConstPtr | MediumLevelILConstData | MediumLevelILConst
from binaryninja import(
    MediumLevelILVarSsa,
    MediumLevelILVarPhi,
    MediumLevelILVar,
    MediumLevelILSetVarSsa,
    MediumLevelILLoadSsa,
    SSAVariable,
    ExpressionIndex,
    MediumLevelILLabel,
    Function,
)
class two_direct_indirect_jump_handler:
    @dataclass
    class resolved_data:
        cond:ExpressionIndex
        trueAddr:int
        falseAddr:int
    def __init__(self,ctx:AnalysisContext):
        self.ctx=ctx
        self.resolved:dict[int,two_direct_indirect_jump_handler.resolved_data]={}
        pass

    @staticmethod
    def search_var_value_ssa(var:SSAVariable,mlil_ssa:MediumLevelILFunction,cond):
        def_site=var.def_site
        # print(hex(def_site.address),var,def_site.get_possible_reg_values_after(var.var.storage))
        lv,rv=None,None
        if isinstance(def_site,MediumLevelILVarPhi):
            lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src[0],mlil_ssa,cond)
            rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src[1],mlil_ssa,cond)
            if lv==None or rv==None:
                raise RuntimeError("phi calc fail\n {} {} \n {} {}".format(def_site.src[0].def_site,def_site.src[1].def_site,hex(def_site.address),def_site))
            return lv | rv

        if isinstance(def_site,MediumLevelILSetVarSsa):
            if isinstance(def_site.src,MediumLevelILLoadSsa):
                tokens=list(def_site.src.traverse(lambda x: x))
                table=def_site.get_possible_reg_values_after(def_site.dest.var.storage)
                if table.type!=RegisterValueType.LookupTableValue:
                    raise RuntimeError("not lookup table {} {}".format(hex(def_site.address),def_site))
                # print(table.mapping)
                res={}
                for token in tokens:
                    if isinstance(token,MediumLevelILVarSsa):
                        mp=two_direct_indirect_jump_handler.search_var_value_ssa(token.var,mlil_ssa,cond)
                        if mp==None:
                            continue
                        try:
                            res|= {"t":table.mapping[mp["t"]],"f":table.mapping[mp["f"]]}
                        except KeyError:
                            try:
                                res|= {"t":table.mapping[mp["t"]//8],"f":table.mapping[mp["f"]//8]}
                            except KeyError:
                                print(mp,token.var,table.mapping)
                                print(hex(def_site.address),def_site)
                                print("key error",mp,table.mapping)
                                raise RuntimeError("maybe not two direct indirect jump {}".format(hex(def_site.address)))

                if len(res)!=2:
                    raise RuntimeError("calc load fail len!=2 {} {}".format(hex(def_site.address),def_site))
                return res
            if isinstance(def_site.src,mlil_const):
                dependence=def_site.branch_dependence
                if len(dependence)==0:
                    print("no dependence",def_site.address,def_site)
                    return def_site.src.value.value
                key=max(dependence.keys())
                if cond["value"]==None:
                    cond["value"]=mlil_ssa[key].condition.non_ssa_form.expr_index
                if "True" in dependence[key].name:
                    return {"t":def_site.src.value.value}
                elif "False" in dependence[key].name:
                    return {"f":def_site.src.value.value}
                else:
                    print("const but unknown branch name",def_site.address,def_site,dependence[key].name)
                    return def_site.src.value.value
                pass
            def calc_cbk(lv,rv,op:function):
                if isinstance(lv,int) and isinstance(rv,int):
                    return op(lv,rv)
                if isinstance(lv,dict) and isinstance(rv,dict):
                    t=op(lv["t"],rv["t"])
                    f=op(lv["f"],rv["f"])
                    return {"t":t,"f":f}
                if isinstance(lv,int) and isinstance(rv,dict):
                    t=op(lv,rv["t"])
                    f=op(lv,rv["f"])
                    return {"t":t,"f":f}
                if isinstance(lv,dict) and isinstance(rv,int):
                    t=op(lv["t"],rv)
                    f=op(lv["f"],rv)
                    return {"t":t,"f":f}
            if isinstance(def_site.src,MediumLevelILXor):
                lv=def_site.src.left
                rv=def_site.src.right
                if isinstance(lv,mlil_const):
                    lv=lv.value.value
                else:
                    lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.left.var,mlil_ssa,cond)
                if isinstance(rv,mlil_const):
                    rv=rv.value.value
                else:
                    rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.right.var,mlil_ssa,cond)
                return calc_cbk(lv,rv,lambda x,y: x^y)
            if isinstance(def_site.src,MediumLevelILAdd):
                lv=def_site.src.left
                rv=def_site.src.right
                if isinstance(lv,mlil_const):
                    lv=lv.value.value
                else:
                    lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.left.var,mlil_ssa,cond)
                if isinstance(rv,mlil_const):
                    rv=rv.value.value
                else:
                    rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.right.var,mlil_ssa,cond)
                return calc_cbk(lv,rv,lambda x,y: x+y)
            if isinstance(def_site.src,MediumLevelILSub):
                lv=def_site.src.left
                rv=def_site.src.right
                if isinstance(lv,mlil_const):
                    lv=lv.value.value
                else:
                    lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.left.var,mlil_ssa,cond)
                if isinstance(rv,mlil_const):
                    rv=rv.value.value
                else:
                    rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.right.var,mlil_ssa,cond)
                return calc_cbk(lv,rv,lambda x,y: x-y)
    def check_manual_update(self,func:Function,addr:int,res:dict):
        auto_branch=func.get_indirect_branches_at(addr)
        print(auto_branch,res)
        if len(auto_branch)!=2:
            return False
        if auto_branch[0].dest_addr!=res["t"] and auto_branch[0].dest_addr!=res["f"]:
            return True
        if auto_branch[1].dest_addr!=res["t"] and auto_branch[1].dest_addr!=res["f"]:
            return True
    def check_addr_vaild(self,addr:int,bv:BinaryView):
        for seg in bv.segments:
            if seg.executable and seg.start<=addr<=seg.end and addr%4==0:
                return True
        return False
    def connect_basic_block(self,func:Function):
        mlil=func.mlil

        for _ in func.unresolved_indirect_branches:
            unsolved_addr=_[1]
            try:
                jump:MediumLevelILJump|MediumLevelILJumpTo=mlil[mlil.get_instruction_start(unsolved_addr)].ssa_form
                if not isinstance(jump,MediumLevelILJump) and not isinstance(jump,MediumLevelILJumpTo):
                    raise RuntimeError("not jump {}".format(hex(jump.address)))
                var=jump.dest.ssa_form.var
                cond={"value":None}
                res=two_direct_indirect_jump_handler.search_var_value_ssa(var,mlil.ssa_form,cond)
                if res==None or cond["value"]==None:
                    raise RuntimeError("calc fail {}".format(hex(jump.address)))
                # print(hex(unsolved_addr),self.check_bug_tag(mlil.source_function,unsolved_addr))
                if  (isinstance(jump,(MediumLevelILJump)) or self.check_manual_update(func,unsolved_addr,res)):
                    print(hex(unsolved_addr),jump,func.mlil.get_expr(cond["value"]),res)
                    func.set_user_indirect_branches(unsolved_addr, [(func.arch,res["t"]),(func.arch,res["f"])],func.arch)
                self.resolved[unsolved_addr]=two_direct_indirect_jump_handler.resolved_data(cond=cond["value"],trueAddr=res["t"],falseAddr=res["f"])
                # print(hex(unsolved_addr),hex(res["t"]),hex(res["f"]))
            except Exception as e:
                print(hex(unsolved_addr),e)
                continue

    def convert_jump_to_if(self,ctx:AnalysisContext):
        new_func=MediumLevelILFunction(ctx.function.arch,low_level_il=ctx.llil)
        old_mlil=ctx.function.mlil
        new_func.prepare_to_copy_function(old_mlil)
        for old_block in old_mlil:
            new_func.prepare_to_copy_block(old_block)
            for instr_idx in range(old_block.start,old_block.end):
                instr=old_mlil[instr_idx]
                if isinstance(instr,MediumLevelILJumpTo) and isinstance(instr.dest,MediumLevelILVar) and not instr.get_possible_reg_values(instr.dest.var.storage).type==RegisterValueType.ConstantValue:
                    # print(old_mlil.source_function.get_tags_at(instr.address,auto=True))
                    for tag in old_mlil.source_function.get_tags_at(instr.address,auto=True):
                        old_mlil.source_function.remove_auto_address_tags_of_type(instr.address,tag.type.name)
                    cond={"value":None}
                    try:
                        res=two_direct_indirect_jump_handler.search_var_value_ssa(instr.dest.ssa_form.var,old_mlil.ssa_form,cond)
                        if res==None or cond["value"]==None or not self.check_addr_vaild(res["t"],ctx.function.view) or not self.check_addr_vaild(res["f"],ctx.function.view):
                            old_mlil.source_function.add_tag("Bugs","need manual analyze jump",instr.address,auto=True)
                            print("add bug tag at {}".format(hex(instr.address)))
                    except Exception as e:
                        old_mlil.source_function.add_tag("Bugs","need manual analyze jump",instr.address,auto=True)
                        print("add bug tag at {}".format(hex(instr.address)))
                        print(e)
                if isinstance(instr,MediumLevelILJumpTo) and instr.address in self.resolved:
                    try:
                        label_t=MediumLevelILLabel()
                        label_f=MediumLevelILLabel()
                        indirect_branches=ctx.function.get_indirect_branches_at(instr.address)
                        if len(indirect_branches)!=2:
                            raise RuntimeError("indirect branches len!=2 {} {}".format(hex(instr.address),indirect_branches))
                        for branch in indirect_branches:
                            if branch.dest_addr==self.resolved[instr.address].trueAddr:
                                label_t.operand=instr.targets[branch.dest_addr]
                            if branch.dest_addr==self.resolved[instr.address].falseAddr:
                                label_f.operand=instr.targets[branch.dest_addr]
                        if_expr=new_func.if_expr(old_mlil.get_expr(self.resolved[instr.address].cond).copy_to(new_func),
                                                 label_t,label_f,old_mlil[instr_idx].source_location)
                        new_func.append(if_expr,old_mlil[instr_idx].source_location)
                    except Exception as e:
                        print(e)
                        new_func.append(old_mlil[instr_idx].copy_to(new_func),old_mlil[instr_idx].source_location)

                else:
                    new_func.append(old_mlil[instr_idx].copy_to(new_func),old_mlil[instr_idx].source_location)
        new_func.finalize()
        new_func.generate_ssa_form()
        ctx.mlil=new_func

    def re_run_calc_check(self,var:SSAVariable):
        cond={"value":None}
        try:
            res=self.search_var_value_ssa(var,self.ctx.function.mlil.ssa_form,cond)
        except Exception as e:
            print(e)
            return False
        if res==None or cond["value"]==None:
            return False
        return True
    def run(self):
        self.connect_basic_block(self.ctx.function)
        self.convert_jump_to_if(self.ctx)

def install_two_direct_indirect_jump_handler(ctx:AnalysisContext):
    handler=two_direct_indirect_jump_handler(ctx)

    handler.run()

wf=Workflow("").clone("satori.function.deobf")
wf.register_activity(Activity(configuration=json.dumps({
    "name":"satori.function.handle_two_direct_indirect_jump.activity",
    "title":"handle_two_direct_indirect_jump",
    "description":"handle_two_direct_indirect_jump",
    "eligibility":{
        "auto":{
            "default":True
        }
    }

}),action=lambda context: install_two_direct_indirect_jump_handler(context)))
wf.insert("core.function.generateHighLevelIL",["satori.function.handle_two_direct_indirect_jump.activity"])

wf.register()
```

##### search_var_value_ssa

```py
def search_var_value_ssa(var:SSAVariable,mlil_ssa:MediumLevelILFunction,cond):
    def_site=var.def_site
    # print(hex(def_site.address),var,def_site.get_possible_reg_values_after(var.var.storage))
    lv,rv=None,None
    if isinstance(def_site,MediumLevelILVarPhi):
        lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src[0],mlil_ssa,cond)
        rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src[1],mlil_ssa,cond)
        if lv==None or rv==None:
            raise RuntimeError("phi calc fail\n {} {} \n {} {}".format(def_site.src[0].def_site,def_site.src[1]def_site,hex(def_site.address),def_site))
        return lv | rv
    if isinstance(def_site,MediumLevelILSetVarSsa):
        if isinstance(def_site.src,MediumLevelILLoadSsa):
            tokens=list(def_site.src.traverse(lambda x: x))
            table=def_site.get_possible_reg_values_after(def_site.dest.var.storage)
            if table.type!=RegisterValueType.LookupTableValue:
                raise RuntimeError("not lookup table {} {}".format(hex(def_site.address),def_site))
            # print(table.mapping)
            res={}
            for token in tokens:
                if isinstance(token,MediumLevelILVarSsa):
                    mp=two_direct_indirect_jump_handler.search_var_value_ssa(token.var,mlil_ssa,cond)
                    if mp==None:
                        continue
                    try:
                        res|= {"t":table.mapping[mp["t"]],"f":table.mapping[mp["f"]]}
                    except KeyError:
                        try:
                            res|= {"t":table.mapping[mp["t"]//8],"f":table.mapping[mp["f"]//8]}
                        except KeyError:
                            print(mp,token.var,table.mapping)
                            print(hex(def_site.address),def_site)
                            print("key error",mp,table.mapping)
                            raise RuntimeError("maybe not two direct indirect jump {}".format(hex(def_siteaddress)))
            if len(res)!=2:
                raise RuntimeError("calc load fail len!=2 {} {}".format(hex(def_site.address),def_site))
            return res
        if isinstance(def_site.src,mlil_const):
            dependence=def_site.branch_dependence
            if len(dependence)==0:
                print("no dependence",def_site.address,def_site)
                return def_site.src.value.value
            key=max(dependence.keys())
            if cond["value"]==None:
                cond["value"]=mlil_ssa[key].condition.non_ssa_form.expr_index
            if "True" in dependence[key].name:
                return {"t":def_site.src.value.value}
            elif "False" in dependence[key].name:
                return {"f":def_site.src.value.value}
            else:
                print("const but unknown branch name",def_site.address,def_site,dependence[key].name)
                return def_site.src.value.value
            pass
        def calc_cbk(lv,rv,op:function):
            if isinstance(lv,int) and isinstance(rv,int):
                return op(lv,rv)
            if isinstance(lv,dict) and isinstance(rv,dict):
                t=op(lv["t"],rv["t"])
                f=op(lv["f"],rv["f"])
                return {"t":t,"f":f}
            if isinstance(lv,int) and isinstance(rv,dict):
                t=op(lv,rv["t"])
                f=op(lv,rv["f"])
                return {"t":t,"f":f}
            if isinstance(lv,dict) and isinstance(rv,int):
                t=op(lv["t"],rv)
                f=op(lv["f"],rv)
                return {"t":t,"f":f}
        if isinstance(def_site.src,MediumLevelILXor):
            lv=def_site.src.left
            rv=def_site.src.right
            if isinstance(lv,mlil_const):
                lv=lv.value.value
            else:
                lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.left.var,mlil_ssa,cond)
            if isinstance(rv,mlil_const):
                rv=rv.value.value
            else:
                rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.right.var,mlil_ssa,cond)
            return calc_cbk(lv,rv,lambda x,y: x^y)
        if isinstance(def_site.src,MediumLevelILAdd):
            lv=def_site.src.left
            rv=def_site.src.right
            if isinstance(lv,mlil_const):
                lv=lv.value.value
            else:
                lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.left.var,mlil_ssa,cond)
            if isinstance(rv,mlil_const):
                rv=rv.value.value
            else:
                rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.right.var,mlil_ssa,cond)
            return calc_cbk(lv,rv,lambda x,y: x+y)
        if isinstance(def_site.src,MediumLevelILSub):
            lv=def_site.src.left
            rv=def_site.src.right
            if isinstance(lv,mlil_const):
                lv=lv.value.value
            else:
                lv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.left.var,mlil_ssa,cond)
            if isinstance(rv,mlil_const):
                rv=rv.value.value
            else:
                rv=two_direct_indirect_jump_handler.search_var_value_ssa(def_site.src.right.var,mlil_ssa,cond)
            return calc_cbk(lv,rv,lambda x,y: x-y)
```

这是整个`activity`的核心函数，通过搜索来查找各变量的值，顺带收集`cond`，这里采用`SSA`形式的`mlil`是因为常规`mlil`的变量定义位置`def_site`可能很多，因为变量会被复用

> SSA是反编译领域的一种代码格式，指的是一个变量只在其被定义的时候赋值一次，这种格式的代码非常适合做数据流分析

`BianryNinja`的变量搞得比较臃肿，有`*LevelILVar`,`*LevelILVarSsa`,`Variable`,`SSAVariable`，其中前两个是从指令的参数中直接取出来的，后两个可以由前两个的`.var`成员获取，前两个直接可以通过`ssa_form`和`non_ssa_form`成员互相转化（因为前两个其实本质是`expr`）

> 在BianryNinja IL 中，用户看到的一条条的指令称为`instruction`,而组成指令的操作数，操作符称为`expression`，`expression`使用类似AST的结构组成`instruction`，`instruction`和`expression`在**每个函数中**分别独立拥有自己的`index`，bn正是通过维护这些`index`来将分析的结果不停的传给下一个`activity`

这里使用`SSAVariable`类型进行搜索，因为就这种类型有`def_site`
这里考虑一种更加泛化的思路，对于我们在正在搜索的一个变量，他首先有这几种情况

> phi指令也是ssa分析中的一种概念，指的是同一变量的不同版本（因为只在其定义时被赋值，所以会有很多版本）在分支的合并处进行值合并

- phi指令，也就是两种逻辑分支的值进行合并
- set指令，也就是被一个表达式赋值，而这又可以分出三种情况
  - `MediumLevelILLoadSsa`，从查找表中取值
  - 数值运算，比如`sub`,`add`等
  - 定值赋值，这个可能出现在常量中，也可能出现在`if`分支开始的地方

对于phi指令，其实就是csel的两个分支做合并了，这里使用key为`t`,`f`的字典储存结果，显然这里只需要把两个变量搜出来的结果合并即可
也就是把`t`和`f`的case或一下，按理说不出bug的情况肯定是`t`和`f`各一个

查找表取值的情况直接用`traverse`先把查找语句中所有的`expr`都取出来，然后依次遍历，常量就不管，通常这里只有一个变量，因为有两个变量的话`get_possible_reg_values_after`取不出来映射表，我们这里的目的是吧`index -> value`的映射即`LookupTable`转换为`t/f -> value`的映射，遇到变量后直接以这个变量开始搜
数值运算的话稍微分类讨论下，根据左右值为字典或常量分出4种case，然后求解即可，这里其实就是把两个搜出来的结果做合并
赋值的话直接返回常量，没什么好说的

这个函数最终要么返回常量，要么返回`t/f`的字典，要么直接抛错误，我们这里只要返回字典的情况

##### connect_basic_block

```py
def connect_basic_block(self,func:Function):
    mlil=func.mlil

    for _ in func.unresolved_indirect_branches:
        unsolved_addr=_[1]
        try:
            jump:MediumLevelILJump|MediumLevelILJumpTo=mlil[mlil.get_instruction_start(unsolved_addr)].ssa_form
            if not isinstance(jump,MediumLevelILJump) and not isinstance(jump,MediumLevelILJumpTo):
                raise RuntimeError("not jump {}".format(hex(jump.address)))
            var=jump.dest.ssa_form.var
            cond={"value":None}
            res=two_direct_indirect_jump_handler.search_var_value_ssa(var,mlil.ssa_form,cond)
            if res==None or cond["value"]==None:
                raise RuntimeError("calc fail {}".format(hex(jump.address)))
            # print(hex(unsolved_addr),self.check_bug_tag(mlil.source_function,unsolved_addr))
            if  (isinstance(jump,(MediumLevelILJump)) or self.check_manual_update(func,unsolved_addr,res)):
                print(hex(unsolved_addr),jump,func.mlil.get_expr(cond["value"]),res)
                func.set_user_indirect_branches(unsolved_addr, [(func.arch,res["t"]),(func.arch,res["f"])],funcarch)
            self.resolved[unsolved_addr]=two_direct_indirect_jump_handler.resolved_data(cond=cond["value"]trueAddr=res["t"],falseAddr=res["f"])
            # print(hex(unsolved_addr),hex(res["t"]),hex(res["f"]))
        except Exception as e:
            print(hex(unsolved_addr),e)
            continue
```

这个函数主要的工作是遍历所有标记了`unresolved_indirect_branch`的地址，然后尝试计算跳转情况并且使用`set_user_indirect_branches`将当前基本块与算出来的地址所在的基本块连起来，**注意到`set_user_indirect_branches`会触发BinaryNinja的重分析事件**，也就是说workflow会在此时立刻被打断且从头开始，因此这里需要小心处理避免产生死循环
这里`check_manual_update`的情况是有可能先前因为表地址错误之类的原因导致算出来的地址是错的，因此要通过手动`set user variable value`来修正错误，此时算出来的结果肯定和`get_indirect_branches_at`获取到的的不一样，因此要重新设置此处的`indirect_branches`
，至于已经连接过的，就把结果添加到`resolved`在之后使用

##### convert_jump_to_if

```py
def convert_jump_to_if(self,ctx:AnalysisContext):
    new_func=MediumLevelILFunction(ctx.function.arch,low_level_il=ctx.llil)
    old_mlil=ctx.function.mlil
    new_func.prepare_to_copy_function(old_mlil)
    for old_block in old_mlil:
        new_func.prepare_to_copy_block(old_block)
        for instr_idx in range(old_block.start,old_block.end):
            instr=old_mlil[instr_idx]
            if isinstance(instr,MediumLevelILJumpTo) and isinstance(instr.dest,MediumLevelILVar) and not instrget_possible_reg_values(instr.dest.var.storage).type==RegisterValueType.ConstantValue:
                # print(old_mlil.source_function.get_tags_at(instr.address,auto=True))
                for tag in old_mlil.source_function.get_tags_at(instr.address,auto=True):
                    old_mlil.source_function.remove_auto_address_tags_of_type(instr.address,tag.type.name)
                cond={"value":None}
                try:
                    res=two_direct_indirect_jump_handler.search_var_value_ssa(instr.dest.ssa_form.var,old_mlilssa_form,cond)
                    if res==None or cond["value"]==None or not self.check_addr_vaild(res["t"],ctx.function.view)or not self.check_addr_vaild(res["f"],ctx.function.view):
                        old_mlil.source_function.add_tag("Bugs","need manual analyze jump",instr.addressauto=True)
                        print("add bug tag at {}".format(hex(instr.address)))
                except Exception as e:
                    old_mlil.source_function.add_tag("Bugs","need manual analyze jump",instr.address,auto=True)
                    print("add bug tag at {}".format(hex(instr.address)))
                    print(e)
            if isinstance(instr,MediumLevelILJumpTo) and instr.address in self.resolved:
                try:
                    label_t=MediumLevelILLabel()
                    label_f=MediumLevelILLabel()
                    indirect_branches=ctx.function.get_indirect_branches_at(instr.address)
                    if len(indirect_branches)!=2:
                        raise RuntimeError("indirect branches len!=2 {} {}".format(hex(instr.address)indirect_branches))
                    for branch in indirect_branches:
                        if branch.dest_addr==self.resolved[instr.address].trueAddr:
                            label_t.operand=instr.targets[branch.dest_addr]
                        if branch.dest_addr==self.resolved[instr.address].falseAddr:
                            label_f.operand=instr.targets[branch.dest_addr]
                    if_expr=new_func.if_expr(old_mlil.get_expr(self.resolved[instr.address].cond).copy_t(new_func),
                                             label_t,label_f,old_mlil[instr_idx].source_location)
                    new_func.append(if_expr,old_mlil[instr_idx].source_location)
                except Exception as e:
                    print(e)
                    new_func.append(old_mlil[instr_idx].copy_to(new_func),old_mlil[instr_idx].source_location)

            else:
                new_func.append(old_mlil[instr_idx].copy_to(new_func),old_mlil[instr_idx].source_location)
    new_func.finalize()
    new_func.generate_ssa_form()
    ctx.mlil=new_func
```

这个函数负责两个工作，一是根据之前的计算结果构造`if`指令，这样本来非常丑的`switch`就会变成`if`，二是检查计算结果是否合法，如果不合法的话要打上tag之后再修复
构造if指令主要麻烦的点在于设置`label`，这里的话必须把原函数整个拷贝一遍，根据文档中的说法要对函数和基本块依次调用`prepare_to_copy_function`和`prepare_to_copy_block`，这两个方法会向新函数中复制一些元数据，然后遍历指令，匹配`MediumLevelILJumpTo`(设置了`indirect branch`后`jump`会自动变成`jumpTo`)并且检查地址是否在`resolved`里（似乎有点重复），这里`dest_addr`和`target`中的`key`和我们当初设置的`addr`是完全一样的，而其对应的`mlil`的`address`属性的值和我们设置的`addr`不一定是一样的，这可能是因为`mlil`指令的宽度问题，但是bn在这里的处理不是很好，目前看来从`indirect_branches`和`targets`将地址转换为`instrution index`是比较好的
设置`label`目前就只能通过直接构造，然后给`oprand`属性赋值的办法，在调用`finalize`会自动处理`label`，除此之外找不到更好的设置`mlil label`的方式，`get_label_for_source_instruction`完全不好用
然后就是把之前顺带搜到的`cond`复制到新的`mlil`里，然后构造`if_expr`

对于添加`tag`的部分，主要是`mtguard.so`的这种跳转表地址不是唯一的，也就是对于一个`load`，他的表变量不是常量，可能有`preA`和`preB`两个前驱，这里显然是需要手动指定表地址的，而bn在分析的过程中，可能`preB`还没修复完毕就分析了这里，那很可能就会算出错的结果，而当`preB`也修复完后，此处的计算会正确的抛出错误，但是我们没法撤销这里设置的跳转，因为这里的控制流可能会往前指，撤销设置触发重分析后可能又会导致计算不抛错误，那就死循环了
所以我们的处理方式是最后再跑一次计算，如果发现算出来结果不一样，或者抛错误了，就设置一个`Bugs`标签

最后所有指令都复制完了，调用`finalize`和`generate_ssa_form`，然后把新构造好的mlil对象赋值给旧的做替换

##### 效果

![](./images/07.webp)

这里设置一下函数的分析方式，使用我们自己的`workflow`分析`satori.function.deobf`

![](./images/08.webp)

修完大概长这样，看着还可以，他计算cond应该是用了mba表达式，乱七八糟的计算比较多，没有删掉显得比较多

使用bianryninja workflow解混淆0x1 - 双分支间接跳转

<https://sgsgsama.github.io/ctf/auto-re-dev/bnWorkflow0x1/>

###### Author

SGSG

###### Posted on

2025-12-04

###### Updated on

2025-12-07

###### Licensed under

#[Reverse](/tags/Reverse/)[BinaryNinja](/tags/BinaryNinja/)
