---
title: angr速刷
author: grand
blog_name: grand
blog_url: https://bygeee.github.io/
source_url: https://bygeee.github.io/2025/05/26/angr
published_at: '2025-05-25'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: '前言速刷一下angr 学习一下较为浅薄层面的angr应用 基础脚本12345678910111213141516171819202122232425262728293031323334353637import angrimport
  sysdef Go(): path_to_binary ='
license: 版权归原作者所有
content_hash: sha256:00d28bdd872f86accb7dbc99ad1d340d212a790b83613052ac37e09f888e4977
---

> **原文标题**：angr速刷
> **作者 / 博客**：grand（[grand](https://bygeee.github.io/)）
> **原文链接**：<https://bygeee.github.io/2025/05/26/angr>
> **发布日期**：2025-05-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

grand2025-05-262025-05-27

# 前言

速刷一下angr 学习一下较为浅薄层面的angr应用

# 基础脚本

```
import angr
import sys
def Go():
    path_to_binary = "angr2"
    project = angr.Project(path_to_binary, auto_load_libs=False)#创建实例
    initial_state = project.factory.entry_state()#得到程序的入口
    simulation = project.factory.simgr(initial_state)#创建仿真模拟器负责管理程序运行的路径
    print(project.arch)#输出框架
    print(hex(project.entry))#入口
    print(project.filename)#路径

    def is_successful(initial_state):
        stdout_output = initial_state.posix.dumps(sys.stdout.fileno())#这里改1也行 获取程序的标准输出
        if b'Good Job.' in stdout_output:
            return True
        else:
            return False

    def should_abort(initial_state):
        stdout_output = initial_state.posix.dumps(sys.stdout.fileno())
        if b'Try again.' in stdout_output:
            return True
        else:
            return False

    simulation.explore(find=is_successful, avoid=should_abort)#这里的参数也可以是Boolean类型 没绷住

    if simulation.found:#查询到了正确的路径
        solution_state = simulation.found[0]
        solution = solution_state.posix.dumps(1)#0是标准输入 1标准输出 2标准错误
        print(format(solution.decode("utf-8")))
    else:
        raise Exception('Could not find the solution')

if __name__ == "__main__":
    Go()
```

# 00_angr_find

![image-20250525144203863](./images/01.webp)

简单的修改 套以上脚本即可

![image-20250525144842378](./images/02.webp)

# 01_angr_avoid01_angr_avoid

![image-20250525145206851](./images/03.png)

![image-20250525145420812](./images/04.webp)

相较于上面的避免输出 这次选择地址可以更快的梭哈

```
import angr
import sys
def Go():
    path_to_binary = "01_angr_avoid"
    project = angr.Project(path_to_binary, auto_load_libs=False)#创建实例
    initial_state = project.factory.entry_state()#得到程序的入口
    simulation = project.factory.simgr(initial_state)#创建仿真模拟器负责管理程序运行的路径
    print(project.arch)#输出框架
    print(hex(project.entry))#入口
    print(project.filename)#路径

    def is_successful(initial_state):
        stdout_output = initial_state.posix.dumps(sys.stdout.fileno())#这里改1也行 获取程序的标准输出
        if b'Good Job.' in stdout_output:
            return True
        else:
            return False

    def should_abort(initial_state):
        stdout_output = initial_state.posix.dumps(sys.stdout.fileno())
        if b'Try again.' in stdout_output:
            return True
        else:
            return False

    simulation.explore(find=is_successful, avoid=0x80485A8)#这里的参数也可以是Boolean类型 没绷住

    if simulation.found:#查询到了正确的路径
        solution_state = simulation.found[0]
        solution = solution_state.posix.dumps(1)#0是标准输入 1标准输出 2标准错误
        print(format(solution.decode("utf-8")))
    else:
        raise Exception('Could not find the solution')

if __name__ == "__main__":
    Go()
```

# 02_angr_find_condition

![image-20250525145603918](./images/05.webp)

![image-20250525145758722](./images/06.webp)

基础脚本速通

# 03_angr_symbolic_registers

![image-20250525150018580](./images/07.webp)

![image-20250525150034113](./images/08.webp)

![image-20250525150324610](./images/09.webp)

无伤大雅 依旧一把梭

# 04_angr_symbolic_stack

![image-20250525150526234](./images/10.webp)

依旧

# 05_angr_symbolic_memory

![image-20250525152237147](./images/11.webp)

# 06_angr_symbolic_dynamic_memory

![image-20250525152340747](./images/12.webp)
