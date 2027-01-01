---
title: 奇奇怪怪的函数01
author: 3zureus
blog_name: 3zureusの小屋
blog_url: https://azureussimu.github.io/
source_url: https://azureussimu.github.io/2022/08/01/%E5%A5%87%E5%A5%87%E6%80%AA%E6%80%AA%E7%9A%84%E5%87%BD%E6%95%B001
published_at: '2022-08-01'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- CTF
- Re
summary: 记录自己遇到的陌生函数
license: 版权归原作者所有
content_hash: sha256:0ac5367b5429f10794951ed185d1928e4eaf1a65f9fa25d955f7fe5a84057e58
---

> **原文标题**：奇奇怪怪的函数01
> **作者 / 博客**：3zureus（[3zureusの小屋](https://azureussimu.github.io/)）
> **原文链接**：<https://azureussimu.github.io/2022/08/01/%E5%A5%87%E5%A5%87%E6%80%AA%E6%80%AA%E7%9A%84%E5%87%BD%E6%95%B001>
> **发布日期**：2022-08-01 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 1、FindResourceA

```pgsql
HRSRC FindResourceA(
  HMODULE hModule,
  LPCSTR  lpName,
  LPCSTR  lpType
);
FindResourceA function
Determines the location of a resource with the specified type and name in the specified module.
确定具有指定类型和名称的资源在指定模块中的位置。
hModule：处理包含资源的可执行文件的模块。NULL值则指定模块句柄指向操作系统通常情况下创建最近过程的相关位图文件。
lpName：指定资源名称。
lpType：指定资源类型。
返回值：如果函数运行成功，那么返回值为指向被指定资源信息块的句柄。为了获得这些资源，将这个句柄传递给LoadResource函数。如果函数运行失败，则返回值为NULL。
```

# 2、SizeofResource

```
表示该函数返回指定资源的字节数大小。
```

# 3、LoadResource

```ada
LoadResource function
检索一个句柄，该句柄可用于获取指向内存中指定资源的第一个字节的指针。
```

# 4、__gmpz_init_set_str

```axapta
其实就是 mpz_init_set_str int mpz_init_set_str (mpz_t rop, const char *str, int base) 函数：

这三个参数分别是多精度整数变量，字符串，进制。 这个函数的作用就是将 str 字符数组以 base 指定的进制解读成数值并写入 rop 所指向的内存。

mpz_init_set_str(b, “200000”, 10)； //即 b=200000，十进制
```

# 5、 mpz_powm

```smali
mpz_powm (mpz_t rop, const mpz_t base, const mpz_t exp, const mpz_t mod) 函数：
其实就是计算 base 的 exp 次方，并对 mod 取模，最后将结果写入 rop 中， 这个运算的过程和RSA的加密过程一样。

mpz_powm(op1,op2,op3,op4)； //求幂模函数 即 op1=op2^op3 mod op4;
```

# 6、 CreateThread

在C/C++中可以通过CreateThread函数在进程中创建线程，函数的具体格式如下：

```cpp
HANDLE CreateThread(
                    LPSECURITY_ATTRIBUTES lpThreadAttributes,
                    DWORD dwStackSize,
                    LPTHREAD_START_ROUTINE lpStartAddress,
                    LPVOID lpParameter,
                    DWORD dwCreationFlags,
                    LPDWORD lpThreadID
                   );
/*
参数的含义如下：
lpThreadAttrivutes：指向SECURITY_ATTRIBUTES的指针，用于定义新线程的安全属性，一般设置成NULL；

dwStackSize：分配以字节数表示的线程堆栈的大小，默认值是0；

lpStartAddress：指向一个线程函数地址。每个线程都有自己的线程函数，线程函数是线程具体的执行代码；

lpParameter：传递给线程函数的参数；

dwCreationFlags：表示创建线程的运行状态，其中CREATE_SUSPEND表示挂起当前创建的线程，而0表示立即执行当前创建的进程；

lpThreadID：返回新创建的线程的ID编号；
*/
```

如果函数调用成功，则返回新线程的句柄，调用`WaitForSingleObject`函数等待所创建线程的运行结束。函数的格式如下：

```cpp
DWORD WaitForSingleObject(
                          HANDLE hHandle,
                          DWORD dwMilliseconds
                         );
/*
参数的含义如下：
hHandle：指定对象或时间的句柄；

dwMilliseconds：等待时间，以毫秒为单位，当超过等待时间时，此函数返回。如果参数设置为0，则该函数立即返回；如果设置成INFINITE，则该函数直到有信号才返回。
*/
```

一般情况下需要创建多个线程来提高程序的执行效率，但是多个线程同时运行的时候可能调用线程函数，在多个线程同时对一个内存地址进行写入操作，由于CPU时间调度的问题，写入的数据会被多次覆盖，所以要使线程同步。

就是说，当有一个线程对文件进行操作时，其它线程只能等待。可以通过临界区对象实现线程同步。临界区对象是定义在数据段中的一个CRITICAL_SECTION结构，Windows内部使用这个结构记录一些信息，确保同一时间只有一个线程访问改数据段中的数据。

使用临界区的步骤如下：

（1）初始化一个CRITICAL_SECTION结构；在使用临界区对象之前，需要定义全局CRITICAL_SECTION变量，在调用`CreateThread`函数前调用`InitializeCriticalSection`函数初始化临界区对象；

（2）申请进入一个临界区；在线程函数中要对保护的数据进行操作前，可以通过调用`EnterCriticalSection`函数申请进入临界区。由于同一时间内只能有一个线程进入临界区，所以在申请的时候如果有一个线程已经进入临界区，则该函数就会一直等到那个线程执行完临界区代码；

（3）离开临界区；当执行完临界区代码后，需要调用`LeaveCriticalSection`函数离开临界区；

（4）删除临界区；当不需要临界区时调用`DeleteCriticalSection`函数将临界区对象删除；

# 7、 CloseHandle

```cpp
CloseHandle函数

　　BOOL CloseHandle(
　　					HANDLE hObject
　　					);

　　/*
　　参数
　　hObject ：代表一个已打开对象handle。

　　返回值
　　TRUE：执行成功；
　　FALSE：执行失败，可以调用GetLastError()获知失败原因。

　　函数说明：
　　关闭一个内核对象。其中包括文件、文件映射、进程、线程、安全和同步对象等。在CreateThread成功之后会返回一个hThread的handle，且内核对象的计数加1，CloseHandle之后，引用计数减1，当变为0时，系统删除内核对象。
　　若在线程执行完之后，没有调用CloseHandle，在进程执行期间，将会造成内核对象的泄露，相当于句柄泄露，但不同于内存泄露，这势必会对系统的效率带来一定程度上的负面影响。但当进程结束退出后，系统会自动清理这些资源。
*/
```

> Closing a thread handle does not terminate the associated thread. To remove a thread object, you must terminate the thread, then close all handles to the thread.

1，线程和线程句柄（Handle）不是一个东西，线程是在cpu上运行的.....（说不清楚了），线程句柄是一个内核对象。我们可以通过句柄来操作线程，但是线程的生命周期和线程句柄的生命周期不一样的。线程的生命周期就是线程函数从开始执行到return，线程句柄的生命周期是从`CreateThread`返回到你`CloseHandle()`。

2，所有的内核对象（包括线程Handle）都是系统资源，用了要还的，也就是说用完后一定要`closehandle`关闭之，如果不这么做，你系统的句柄资源很快就用光了。

3，如果你`CreateThread`以后需要对这个线程做一些操作，比如改变优先级，被其他线程等待，强制`TermateThread`等，就要保存这个句柄，使用完了在`CloseHandle`。如果你开了一个线程，而不需要对它进行如何干预，`CreateThread`后直接`CloseHandle`就行了。

所以 `CloseHandel(ThreadHandle );` 只是关闭了一个线程句柄对象，表示我不再使用该句柄，即不对这个句柄对应的线程做任何干预了。并没有结束线程。
