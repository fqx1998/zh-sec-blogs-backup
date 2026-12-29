---
title: frida检测
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/f8da
published_at: '2025-12-10'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: '[翻译]多种特征检测 Frida-外文翻译-看雪-安全社区|安全招聘|kanxue.com 对于Frida的一些思考 https://bailan2.github.io/2025/02/11/Android-frida_root%E6%A3%80%E6%B5%8B/#%E5%B8%B8%E8%A7%84%E7%9A%8...'
license: 版权归原作者所有
content_hash: sha256:f197364c1b3dcebb9428fa57b10be86b2cbb704cc73d743a38d3ed7df49e9a24
---

> **原文标题**：frida检测
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/f8da>
> **发布日期**：2025-12-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[[翻译]多种特征检测 Frida-外文翻译-看雪-安全社区|安全招聘|kanxue.com](https://bbs.kanxue.com/thread-217482.htm)

[对于Frida的一些思考](https://www.jianshu.com/p/87769bc0f19e)

<https://bailan2.github.io/2025/02/11/Android-frida_root%E6%A3%80%E6%B5%8B/#%E5%B8%B8%E8%A7%84%E7%9A%84root%E6%A3%80%E6%B5%8B>

## ptrace占坑

### 前置知识

在Linux，Andorid系统中，一个进程在正常情况下只能被一个调试器附加，这也是很多反调试检测利用的一个特点，当一个进程调用 ptrace(PTRACE_TRACEME) 的时候，如果已经有其他进程附加，那么这个调用就会返回-1失败

### ptrace基本原理

在类 UNIX 系统中（包括 Linux 和 Android），`ptrace` 是一个系统调用，主要用于进程间的调试。调试器（如 gdb）利用 `ptrace` 附加到目标进程，并监控或修改其状态。

- **PTRACE_TRACEME**：被调试进程调用，告诉内核自己愿意被跟踪；
- **PTRACE_ATTACH**：调试器调用，将自己附加到目标进程；

所以APP防止注入就会在app里用ptrace（0，0，0，0）自己附加自己，也可能是子进程附加主进程

### 解决办法

用spawn方式注入，只是在app启动前就注入这种方式注入只用一瞬间的时间，注入成功后就退出

```javascript
frida -U -f com.example.app -l frida.js
```

## 检测frida的监听端口

### 前置知识

**pid：进程的id**

**ppid：父进程的id**

---

Frida Server 在安卓设备上运行后，**会自动监听两个 TCP 端口：**

![](./images/01.webp)

```c
// 伪代码，扫描本地端口
for (int port = 27040; port <= 27045; port++) {
    if (connect_to("127.0.0.1", port)) {
        // 检测到 Frida
        exit(-1); // 退出或崩溃
    }
}
```

### 解决办法

frida换端口

```c
frida-server -l 127.0.0.1:12345
```

## 检测 `D-Bus`协议通信

### 前置知识

Frida使用的D-Bus协议通信的，可以遍历/proc/net/tcp文件或者从0到65535，向每个开放的端口发送D-Bus认证信息，哪个端口回复了REJECT，哪个就是frida-server

D-bus是一种进程间通信机制，支持远程调用，一个进程去调用另外一个进程的函数，就跟调用自己的函数一样

虽然现在安卓的主要IPC是binder，不过这个D-bus还是被第三方组件使用者

```
ps -A|grep com.test           //查找pid
cd /proc/15782
cd net
cat tcp
```

```c
/*
 * Mini-portscan to detect frida-server on any local port.
 */
for(i = 0 ; i <= 65535 ; i++) {
    sock = socket(AF_INET , SOCK_STREAM , 0);
    sa.sin_port = htons(i);
    if (connect(sock , (struct sockaddr*)&sa , sizeof sa) != -1) {
        __android_log_print(ANDROID_LOG_VERBOSE, APPNAME,  "FRIDA DETECTION [1]: Open Port: %d", i);
        memset(res, 0 , 7);
        // send a D-Bus AUTH message. Expected answer is “REJECT"
        send(sock, "\x00", 1, NULL);
        send(sock, "AUTH\r\n", 6, NULL);
        usleep(100);
        if (ret = recv(sock, res, 6, MSG_DONTWAIT) != -1) {
            if (strcmp(res, "REJECT") == 0) {
               /* Frida server detected. Do something… */
            }
        }
    }
    close(sock);
}
```

```c
char line[512];
FILE* fp;
fp = fopen("/proc/self/maps", "r");
if (fp) {
    while (fgets(line, 512, fp)) {
        if (strstr(line, "frida")) {
            /* Evil library is loaded. Do something… */
        }
    }
    fclose(fp);
    } else {
       /* Error opening /proc/self/maps. If this happens, something is off. */
    }
}
```

### 解决方法

直接hook这个比较或者hook返回值就行

```javascript
var bbase;
function my_hook_dlopen(soName = '') {
	Interceptor.attach(Module.findExportByName(null, "android_dlopen_ext"),
		{
			onEnter: function (args) {
				var pathptr = args[0];
				if (pathptr !== undefined && pathptr != null) {
					var path = ptr(pathptr).readCString();
					if (path.indexOf(soName) >= 0) {
						//console.log("soname"+path.split('/').pop());
						this.is_can_hook = true;
					}
				}
			},
			onLeave: function (retval) {
				if (this.is_can_hook) {
					replace_str();
				}
			}
		}
	);
}
setImmediate(my_hook_dlopen,"libjiagu_64.so");

function replace_str() {
	var pt_strstr = Module.findExportByName("libc.so", 'strstr');
	var pt_strcmp = Module.findExportByName("libc.so", 'strcmp');

	Interceptor.attach(pt_strstr, {
		onEnter: function (args) {
			var str1 = args[0].readCString();
			var str2 = args[1].readCString();
			if (str2.indexOf("REJECT") !== -1) {
				//console.log("strcmp-->", str1, str2);
				this.hook = true;
			}
		}, onLeave: function (retval) {
			if (this.hook) {
				retval.replace(0);
			}
		}
	});

	Interceptor.attach(pt_strcmp, {
		onEnter: function (args) {
			var str1 = args[0].readCString();
			var str2 = args[1].readCString();
			if (str2.indexOf("REJECT") !== -1) {
				//console.log("strcmp-->", str1, str2);
				this.hook = true;
			}
		}, onLeave: function (retval) {
			if (this.hook) {
				retval.replace(0);
			}
		}
	})

}

replace_str();
```

## 扫描maps文件

### 前置知识

maps文件用于显示当前app中加载的依赖库。Frida在运行时会先确定当前路径下是不是有re.frida.server文件夹，若没有则创建该文件夹并存**放frida-agent.so**等文件，该so会出现在maps文件夹中。

**maps文件也是proc通信文件中**的

```
cd /proc/15782
cat maps|grep 进程名
```

这里面的就是so加载到内存中的数据和可执行的代码

因为frida进行注入的时候，会注入一个frida-agent.so

![](./images/02.webp)

可以先注入测试一下

```
cat maps|grep frida
```

之后会看到里面有**frida-agent，或者字符串：LIBFRIDA** 这就是一个检测点

因为这种是frida-server启动后就会检测，所以还可以通过zigisk注入，减少监测点，依旧可以满足frida hook的效果

并且在hook的时候还会去修改内存段的权限页，修改之后会导致maps段中间出现若干个rwxp权限的内存段，正常情况下xp的段应该是完整的，而且一旦改了权限并且写入了字节，还会出现脏字在proc/self/smaps的

Private_Dirty字段会＞0（写入字节，该页变脏）

我们可以当frida-server启动的时候去检测

```javascript
libc.so
libselinux.so
libandroid_runtime.so
```

这三个so的text段

```c
static int check_frida() {
    FILE* fp = fopen("/proc/self/maps", "r");
    if (!fp) {
        return 0;  // 打不开就当没检测到
    }

    char line[512];
    while (fgets(line, sizeof(line), fp)) {
        if (strstr(line, "frida") || strstr(line, "gum-js") || strstr(line, "gmain")) {
            fclose(fp);
            return 1;  // 检测到
        }
    }
    fclose(fp);
    return 0;
}

// 线程函数，持续检测
static void* frida_watchdog(void* arg) {
    (void)arg;
    while (1) {
        if (check_frida()) {
            _exit(1);  // 发现Frida直接退出
        }
        sleep(2);  // 每2秒检测一次，防止占用CPU太多
    }
    return NULL;
}

// JNI_OnLoad，加载SO时调用
JNIEXPORT jint JNICALL JNI_OnLoad(JavaVM* vm, void* reserved) {
    (void)vm;
    (void)reserved;

    pthread_t tid;
    int ret = pthread_create(&tid, NULL, frida_watchdog, NULL);
    if (ret != 0) {
    } else {
        pthread_detach(tid);  // 线程自动回收资源
    }

    return JNI_VERSION_1_6;  // 返回JNI版本
}
```

## 扫描task目录

注入之后线程会有frida的特征字符串或者其他的信息

这种检测方式是扫描目录下所有的proc/self**/task/pid/status中的Name**字段

寻找是否存在frida注入的特征，具体线程名位**gmain，gdbus，gum-js-loop，pool-frida**字段等等

以及还有proc/self/net/unix

## readlink查看目录

通过readlink查看**/proc/self/fd 、/proc/self/task/pid/fd**下所有打开的文件，检测是不是有frida相关文件

这个readlink是打开的同时进行读取

## 常用于检测的系统函数

![](./images/03.webp)

## 其他

cmdline 检测进程名，防止重打包

status 检测进程名是不是被附加

stat 检测进程是否被附加

riru的特征文件

解决方法：

huluda-sever

葫芦娃处理了re.frida.server文件夹以及该文件夹下的文件的名字

## TracePid字段

```c
char *sub_DECD0()
{
  int v0; // w0
  int v1; // w19
  __int64 v2; // x20
  char *result; // x0
  char buf[4096]; // [xsp+8h] [xbp-1008h] BYREF
  __int64 v5; // [xsp+1008h] [xbp-8h]

  v5 = *(_QWORD *)(_ReadStatusReg(ARM64_SYSREG(3, 3, 13, 0, 2)) + 40);
  v0 = __open_2("/proc/self/status", 0LL);
  if ( v0 == -1
    || (v1 = v0, v2 = read(v0, buf, 0xFFFu), close(v1), v2 <= 0)
    || (buf[v2] = 0, (result = strstr(buf, "TracerPid:")) != 0LL)
    && (result = (char *)atoi(result + 10), (_DWORD)result) )
  {
    _exit(1);
  }
  return result;
}
```

这个/proc/self/status描述了当前进程的运行时状态信息，如进程id，内存使用，线程数等

当进程未被调试的时候，TracerPid值为零，调试的时候，这个调试器的进程ID为非零状态,这个TracerPid就是自己有没有被附加

### 解决办法

就是在运行的时候修改这个traceid的值就可以了，或者调试的时候直接绕过

或者可以Hook`read` 或 `strstr` 函数

## frida inlineHook检测

frida的inlineHook都是会留下特征的。比如在PrettyMethod方法 art::ArtMethod::PrettyMethod

PrettyMethod返回对应函数的全称，形式为**返回值 包名.类名.函数名(参数)，可以说是完整的函数声明**

![](./images/04.webp)

会在这个方法下留下16字节的痕迹，比如跳转

```javascript
.text:00000000000DC724                         ; __int64 __fastcall art::ArtMethod::PrettyMethod(art::ArtMethod *__hidden this, bool)
.text:00000000000DC724                                         EXPORT _ZN3art9ArtMethod12PrettyMethodEb
.text:00000000000DC724                         _ZN3art9ArtMethod12PrettyMethodEb       ; CODE XREF: art::ArtMethod::Invoke(art::Thread *,uint *,uint,art::JValue *,char const*)+200↑p
.text:00000000000DC724                                                                 ; art::ArtMethod::RegisterNative(void const*,bool)+BC↓p ...
.text:00000000000DC724                         ; __unwind {
.text:00000000000DC724 50 00 00 58                             LDR             X16, =0x7104FFD600
.text:00000000000DC728 00 02 1F D6                             BR              X16
.text:00000000000DC728                         ; End of function art::ArtMethod::PrettyMethod(bool)
.text:00000000000DC728
.text:00000000000DC728                         ; ---------------------------------------------------------------------------
.text:00000000000DC72C 00 D6 FF 04 71 00 00 00 off_DC72C       DCQ 0x7104FFD600        ; DATA XREF: art::ArtMethod::PrettyMethod(bool)↑r
.text:00000000000DC734                         ; ---------------------------------------------------------------------------
.text:00000000000DC734 F4 4F 10 A9                             STP             X20, X19, [SP,#0x100]
.text:00000000000DC738 FD 7B 11 A9                             STP             X29, X30,
```

## 防止线程名检测

```javascript
// 拦截 pthread_setname_np 函数，防止线程名被检测
var pthread_setname_np = Module.findExportByName(null, "pthread_setname_np");
if (pthread_setname_np) {
  Interceptor.attach(pthread_setname_np, {
    onEnter: function (args) {
      var name = args[1] ? args[1].readCString() : null;
      if (name && (name.includes("frida") || name.includes("gum-js-loop"))) {
        // 检测到要设置Frida相关线程名，将其替换为一个无害的名字
        var fakeName = "hwui_task";
        this.fakeName = Memory.allocUtf8String(fakeName);
        args[1] = this.fakeName;
      }
    }
  });
}
```

## 内存字符串擦除

```javascript
Java.perform(function () {
  var ranges = Process.enumerateRanges('r--'); // 搜索只读内存
  var signatures = ["frida:rpc", "LIBFRIDA", "frida-agent", "gadget"];

  signatures.forEach(function (sig) {
    ranges.forEach(function (range) {
      try {
        Memory.scan(range.base, range.size, sig, {
          onMatch: function (address, size) {
            console.log("[!] 发现特征字符串: " + sig + " 在: " + address);
            // 申请内存读写权限并覆写
            Memory.protect(address, size, 'rwx');
            Memory.writeUtf8String(address, "HIDDEN_" + Math.random().toString(16).substr(2));
            console.log("[+] 已成功隐藏: " + sig);
          },
          onComplete: function () {}
        });
      } catch (e) {}
    });
  });
});
```
