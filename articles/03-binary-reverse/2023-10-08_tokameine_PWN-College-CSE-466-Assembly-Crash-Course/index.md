---
title: PWN College CSE 466 - Assembly Crash Course
author: tokameine
blog_name: TokameinE - 雨声淅淅沥沥，犬吠永不止息
blog_url: https://tokameine.top/
source_url: https://tokameine.top/2023/10/08/Assembly%20Crash%20Course
published_at: '2023-10-08'
archived_at: '2027-01-01'
category: 03-binary-reverse
tags: []
summary: '文章发布时间: 2023-10-08 最后更新时间: 2024-12-29 ← 下一篇 香山杯2023决赛-PWN部分 writeup PWN College CSE 466 - Program Interaction 上一篇
  → ∧≡'
license: 版权归原作者所有
content_hash: sha256:329aa00919649522fb4d7616abe45ba49356fe78c962f85ffcbd33699c03d0c9
---

> **原文标题**：PWN College CSE 466 - Assembly Crash Course
> **作者 / 博客**：tokameine（[TokameinE - 雨声淅淅沥沥，犬吠永不止息](https://tokameine.top/)）
> **原文链接**：<https://tokameine.top/2023/10/08/Assembly%20Crash%20Course>
> **发布日期**：2023-10-08 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

文章发布时间:

2023-10-08

最后更新时间:

2024-12-29

---

# level1

```as
.section .text
    mov $0x1337,%rdi
```

```sh
as -o asm.o asm.S
objcopy -O binary --only-section=.text asm.o asm.bin
cat ./asm.bin | /challenge/run
```

# level2

```
.section .text
    add $0x331337,%rdi
```

# level3

```as
.section .text
    imul %rsi,%rdi
    add %rdx,%rdi
    mov %rdi,%rax
```

# level4

```
.section .text
    mov %rdi,%rax
    divq %rsi
```

# level5

```
.section .text
    mov %rdi,%rax
    divq %rsi
    mov %rdx,%rax
```

# level6

```
.section .text
   movb %dil, %al
   movw %si, %bx
```

# level7

```
.section .text
   shl $24,%rdi
   shr $56, %rdi
   mov %rdi,%rax
```

# level8

```
.section .text
   xor %rax,%rax
   and %rdi,%rsi
   xor %rsi,%rax
```

# level9

```
.section .text
   xor %rax,%rax
   and $1,%rdi
   xor %rdi,%rax
   xor $1,%rax
```

# level10

```python
from pwn import *
context.arch="amd64"
context.log_level="debug"
sc="""
mov rax,[0x404000]
mov rdi,rax
add rdi,0x1337
mov byte ptr[0x404000],rdi
"""
p=process("/challenge/run")

p.send(asm(sc))
p.interactive()
```

# level11

```python
mov al,byte ptr[0x404000]
mov bx,word ptr[0x404000]
mov ecx,dword ptr[0x404000]
mov rdx,qword ptr[0x404000]
```

# level12

```
mov rax,0xdeadbeef00001337
mov qword ptr[rdi],rax
mov rax,0xc0ffee0000
mov qword ptr[rsi],rax
```

# level13

```
mov rax,[rdi]
mov rbx,[rdi+8]
add rax,rbx
mov [rsi],rax
```

# level15

```
pop rax
sub rax,rdi
push rax
```

# level16

```
mov rax,[rsp]
add rax,[rsp+8]
add rax,[rsp+16]
add rax,[rsp+24]
mov rbx,4
div rbx
push rax
```

# level17

```python
sc="""
jmp $+0x53
"""+"""nop
"""*0x51+"""
pop rdi
mov rax,0x403000
jmp rax
"""
```

# level18

```
mov eax,dword ptr [rdi]
cmp rax,0x7f454c46
jne case2
mov eax,dword ptr [rdi+4]
add eax,dword ptr [rdi+8]
add eax,dword ptr [rdi+12]
jmp out
case2:
cmp eax,0x00005A4D
jne case3
mov eax,dword ptr [rdi+4]
sub eax,dword ptr [rdi+8]
sub eax,dword ptr [rdi+12]
jmp out
case3:
mov eax,dword ptr [rdi+4]
mov ebx,dword ptr [rdi+8]
mul ebx
mov ebx,dword ptr [rdi+12]
mul ebx
```

# level19

```
xor rax,rax
cmp rdi,3
jbe tcase
mov rax,qword ptr[rsi+8*4]
jmp rax
tcase:
mov rax,qword ptr[rsi+8*rdi]
jmp rax
```

# level20

```
xor rax,rax
xor rcx,rcx
mov rbx,rsi
loop:
sub rbx,1
mov rcx,qword ptr [rdi+rbx*8]
add rax,rcx
cmp rbx,0
jne loop
div rsi
```

# level21

```
mov rax,0
cmp rdi,0
je done
mov rsi,-1
loop:
add rsi,1
mov rbx,[rdi+rsi]
cmp rbx,0
jne loop
mov rax,rsi
done:
```

# level22

```
mov rax,0
mov rsi,rdi
cmp rsi,0
je done
loop:
mov bl,[rsi]
cmp bl,0
je done
cmp bl,90
ja next
mov dil,bl
mov rdx,rax
mov rcx,0x403000
call rcx
mov [rsi],al
mov rax,rdx
add rax,1
next:
add rsi,1
jmp loop
done:
ret
```

# level23

```
push 0
mov rbp,rsp

mov rax,-1
sub rsi,1
sub rsp,rsi
loop1:
        add rax,1
        cmp rax,rsi
        jg next
        mov rcx,0
        mov cl,[rdi+rax]
        mov r11,rbp
        sub r11,rcx
        mov dl,[r11]
        add dl,1
        mov [r11],dl
        jmp loop1

next:
mov rax,0
mov rbx,rax
mov rcx,rax
mov ax,-1
loop2:
        add ax,1
        cmp ax,0xff
        jg return
        mov r11,rbp
        sub r11,rax
        mov dl,[r11]
        cmp dl,bl
        jle loop2
        mov bl,dl
        mov cl,al
        jmp loop2

return:
mov rax,rcx
mov rsp,rbp
pop rbx
ret
```

[← 下一篇 香山杯2023决赛-PWN部分 writeup](/2023/11/20/xiangshanbei2023/)

[PWN College CSE 466 - Program Interaction 上一篇 →](/2023/10/08/Program%20Interaction/)

∧[≡](#toc-div "文章目录")
