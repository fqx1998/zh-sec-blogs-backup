---
title: 登录暴力破解 | 逆向笔记(一)
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/reverse.html
published_at: '2017-09-30'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- 逆向
summary: 前阵子ONDragon之前在群中了做了一个公开课，我觉得蛮受用的。决定和各位分享下，自己的过程，同时也是给我自己做个笔记。 因为本机是OSX 懒得用windows下编译，我这里直接用mingw32 编译，用wine运行，结果是输错账户密码，循环让用户输入，直到正确的用户名和密码。
  将secist.exe 拖入IDA查看...
license: 版权归原作者所有
content_hash: sha256:22d794b35c298c0a47c7f19f9638a09e6c9eecdfbf029b861e0954237106ee59
---

> **原文标题**：登录暴力破解 | 逆向笔记(一)
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/reverse.html>
> **发布日期**：2017-09-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/reverse-engineering-with-radare2-quick-introduction.1280x600.jpg)

前阵子ONDragon之前在群中了做了一个公开课，我觉得蛮受用的。决定和各位分享下，自己的过程，同时也是给我自己做个笔记。

## 1.源代码

```markdown
#include <stdio.h>
#include <windows.h>
#include <stdio.h>
#include <iostream>
using namespace std;
string userName("ONDragon"), passWord("666");   \\设定用户名密码
#define  Log(str) {{printf("[Log] => %s\n",str);}}
BOOL check(string name, string pass)
{
	if ( name.empty() || pass.empty() )
	{
		return FALSE;
	}
	if (name == userName && pass ==passWord)   \\判断用户名和密码是否正确，逻辑判断
	{
	 return TRUE;
	}
	else
	{
		return FALSE;
	}
}
int main()
{
	Log("Begain Main");
	char name[100];   \\定义用户名和密码是char类型
	char pass[100];
	while (TRUE)
	{
		cout << "Please input your userName :" << endl;     \\输入用户名和密码
		cin >> name;
		cout << "Please input your passWord :" << endl;
		cin >> pass;
		if (check(string(name), string(pass)))    \\关键函数check
  	{
			Log("Login Successful");   \\登录成功
			Sleep(5000);
			return 1;
		}
		else
		{
			Log("Login Failed");    \\否则失败就会循环重复输入用户名密码
		}
	}
	Log("End Main");
	return 0;
}
```

&nbsp;

## 2.编译运行

```markdown
root@demon:~# ls
  FirstClass.cpp
root@demon:~# i586-mingw32msvc-g++  -o secist.exe FirstClass.cpp
FirstClass.cpp:61:2: warning: no newline at end of file
root@demon:~# wine secist
[Log] => Begain Main
Please input your userName :
1123
Please input your passWord :
123
```

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/93FEF6CF-4A88-42B7-B0C8-8101C40FC874.png)

因为本机是OSX 懒得用windows下编译，我这里直接用mingw32 编译，用wine运行，结果是输错账户密码，循环让用户输入，直到正确的用户名和密码。
&nbsp;

## 3.载入IDA

将secist.exe 拖入IDA查看下流程图，看下程序是如何运行

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/3C7D5B10-E2AC-4C0B-BE96-E4ABBCDF5668.png)

这里我们需要将他跳到

这里很明显可以看到，从程序入口点到键入用户名和密码，是如何循环的
1.JNZ : jump if not zero 结果不为零则转移，单标志条件转移，当ZF＝0时转移。
2.我们这里需要将它跳转到不为0，也就是z标志位为1
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/E666E83C-DBAC-4691-BDD3-7DAC94862F37.png)

## 4.载入Ollydebug

接下来我们将程序载入OD 看看。前面我们已经知道程序的整个流程了，我们需要找到jmp的关键处

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506776242908.jpg)

&nbsp;
我们在反汇编窗口，右键，使用字符串搜索功能，搜索关键处。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506776432739.jpg)

&nbsp;
在搜索处，我们可以看到熟悉的字符串
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/A4B2650B-09C8-4607-AC51-8118BA467431.png)

&nbsp;
这里我们可以找Login successful  ,我们这里双击跟进跟踪，我们找到Login successful相关的汇编代码，在往上看我们可以看到，我们之前在IDA看到的 jnz  汇编跳转指令。

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/A688CA17-21BB-436F-A099-BE97E4E723DB.png)

我们这里可以使用几种方法。
判断后如果不跳，就会到下一个jmp，jmp是无条件跳,既然错误的话，jnz会跳到错误信息,那么我们输入错误后，jz就肯定不跳. (Akkuman师傅教了我也很多)

## 修改Z标志位。

我们来看看 jnz ，也就说jmp not zero（跳转不是0的地方） 现在z标志位为1，需要将其修改为 0.即可实现输入错误信息，就跳转到成功登陆。

1.我们在 jnz 处下个断点。（断点快捷点F2）
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506778553462.jpg)

&nbsp;
2.我们将其程序运行，输出错误的用户名和密码，断点处，自动断下。
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506778655119.jpg)

&nbsp;
这里我们可以看到Z标注处为1

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506779013665.jpg)

&nbsp;
我们将其z标志位 双击 修改成1
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/CDF92339-9DB7-4E30-9755-8C074FCA19C6.png)

&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506780080102.jpg)

&nbsp;
 我们将其程序运行，显示登录成功
 &nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506780093452.jpg)

程序停止

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506780105042.jpg)

## 修改汇编指令

我们重新载入OD ，依旧找到 jnz 位置，双击jnz 处汇编代码，将jnz其修改为je

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506780236693.jpg)

JE——若ZF=1，则跳转，jnz 与je 相反
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/908A788C-B88E-4611-8457-E4B02705BDD1.png)

&nbsp;
修改完后，我们将其运行程序，同样得到成功登录
&nbsp;

![enter description here](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1506780615266.jpg)

&nbsp;
学无止境，有兴趣看OND 老哥的逆向课，可以加入技术群 群号:307283889 ，一起交流技术性探讨。如有文章相关不对的地方，可指出，谢谢！！！
