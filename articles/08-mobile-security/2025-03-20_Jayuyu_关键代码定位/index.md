---
title: 关键代码定位
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/1be8
published_at: '2025-03-20'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: 借鉴文章 https://saucer-man.com/information_security/917.html#cl-20 https://whitebird0.github.io/post/Android%E7%B3%BB%E7%BB%9F%E6%B2%99%E7%9B%92%E5%AE%9A%E5%88%B6%...
license: 版权归原作者所有
content_hash: sha256:549e381f1dc0d5366a3bde58937f63be6c709f729bbd46124bf77dba6ba62687
---

> **原文标题**：关键代码定位
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/1be8>
> **发布日期**：2025-03-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

借鉴文章

<https://saucer-man.com/information_security/917.html#cl-20>

<https://whitebird0.github.io/post/Android%E7%B3%BB%E7%BB%9F%E6%B2%99%E7%9B%92%E5%AE%9A%E5%88%B6%E4%B8%93%E9%A2%98.html>

<https://blog.csdn.net/yi_rui_jie/article/details/115462824>

hook的时候可以观察特征，比如弹窗的代码，可以考虑组件，字符串生成，凭借字符串等方法，找不到类的时候，可以考虑的版本更新或者是重命名的原因，试试枚举类，接口不能hook，只能hook接口的实现类

## 暴力搜索

为什么要单独说，我发现有些app的弹出字符串是可以搜索的，或者说是没有加密的，可是为什么我们直接搜索汉字还是不能搜索到呢，这里可能由于是unicode编码形式，需要转一此unicode编码，再去搜索，说不定能搜索到

![](./images/01.webp)

![](./images/02.webp)

比如这种，我们可以用ciberchef去转换一下utf-8和unicode的转换再去搜索

![](./images/03.webp)

## ArrayList

通过ArrayList的add，addall，set方法

```javascript
var arrayList = Java.use("java.util.ArrayList");
arrayList.add.overload('java.lang.Object').implementation = function (a) {
    if (a.equals("username=12555")) {
        console.log("arrayList.add: ", a);
        console.log(Java.use("android.util.Log").getStackTraceString(Java.use("java.lang.Exception").$new()));
    }
  //Java.use("android.util.Log").getStackTraceString(Java.use("java.lang.Exception").$new()) 这行代码的作用是创建一个新的 Exception 对象，获取其记录的当前调用栈信息，并将其转换为字符串。
    //console.log("arrayList.add: ", a);
    return this.add(a);
}
arrayList.add.overload('int', 'java.lang.Object').implementation = function (a, b) {
    console.log("arrayList.add: ", a, b);
    return this.add(a, b);
}
//这个是ArrayList的插入方法
```

**指定重载方法为java.lang.Object是所有类的基类，表示无论这个add指向什么类型，都会触发这个重载方法**

## showStacks()

会存储函数调用的顺序和关系。

打印出函数堆栈.

但是如果全盘打出的话很容易造成app崩溃，所以需要对堆栈调用的打印进行一个过滤。

```javascript
Java.perform(function(){
//********************************************************
function showStacks(){
console.log(
    Java.use("android.util.Log")
    .getStackTraceString(//这两句相当于Log.getStackTraceString
        Java.use("java.lang.Throwable").$new()//Java.use("java.lang.Throwable").$new()相当于new Throwable()
    )
)
}
//*******************************************************
var hashMap=Java.use("java.util.HashMap");
hashMap.put.implementation=function(a,b){
  if(a.equals("username")){//startsWith，indexof
    //过滤条件,实际使用判断函数根据实际情况而定，不清楚可以都用下
  showStacks();
    console.log("hashMap.put:",a,b);
  }
return this.put(a,b);

}
});
```

## HashMap方法

HashMap类似于python的字典，这个传入的是键值对

```javascript
public V put (K key,V value)
//key是传入的键，类型是K，value是插入的值，类型是V
import java.util.HashMap;

public class HashMapExample {
    public static void main(String[] args) {
        HashMap<String, Integer> map = new HashMap<>();
        map.put("apple", 1);
        map.put("banana", 2);
        System.out.println(map); // 输出: {apple=1, banana=2}
    }
}
```

```javascript
var hashMap = Java.use("java.util.HashMap");
hashMap.put.implementation = function (a, b) {
    //a=="username"和a.equals("username")一般都可以
    //如果不行换一下即可
    if (a.equals("username")) {
     console.log("hashMap.put: ", a, b);
        console.log(Java.use("android.util.Log").getStackTraceString(Java.use("java.lang.Exception").$new()));
 }
 return this.put(a, b);
}
```

## TextUtils的isEmpty方法

输入的时候肯定会有判断是不是有空，然后提示你不要输入为空的代码，可以根据这个思路去hook

```javascript
Java.perform(function () {
    // 加载 TextUtils 类
    var textUtils = Java.use('android.text.TextUtils');

    // Hook isEmpty 方法
    textUtils.isEmpty.implementation = function (str) {
        // 输出当前调用 isEmpty 方法时传入的字符串
        console.log("TextUtils.isEmpty called with string: ", str);

        // 输出调用栈信息，方便定位调用该方法的位置
        console.log("Call stack:");
        console.log(Java.use("android.util.Log").getStackTraceString(Java.use("java.lang.Exception").$new()));

        // 调用原始的 isEmpty 方法并获取结果
        var result = this.isEmpty(str);

        // 输出方法的返回结果
        console.log("TextUtils.isEmpty result: ", result);

        // 返回原始方法的结果，确保程序逻辑正常
        return result;
    };
});
```

## log输出

```javascript
var javaClass = Java.use("android.util.Log");    // 修改类
var javFunc = javaClass.w.overload('java.lang.String', 'java.lang.String');           // 修改方法2
console.log(javFunc)
javFunc.implementation = function(){

    console.log("\x1B[33m[Call stack]:\x1B[0m",Java.use("android.util.Log").getStackTraceString(Java.use("java.lang.Exception").$new()));
    for (var j = 0; j < arguments.length; j++) {
        console.log("\x1B[33m["+(j+1).toString()+"]:\x1B[0m",arguments[j] + "")
    }

    var result = javFunc.apply(this, arguments);
    console.log("\x1B[33m[result]:\x1B[0m", "" + result);
    console.log("\x1B[33m=======================================\x1B[0m");
    return result;
}
```

## Collection的sort方法

一般app再进行数据签名时，会先对数据进行排序，因为摘要结果不可逆，所以需要保证服务端和客户端的数据顺序一致。比较常用的排序方法有Collections的sort方法，Array的sort方法，或者自己实现。下面是hook Collections的sort方法:

```javascript
var collections = Java.use("java.util.Collections");
collections.sort.overload('java.util.List').implementation = function (a) {
    showStacks();
    console.log("Collections.sort List: ", a.toString());
    return this.sort(a);
}
collections.sort.overload('java.util.List', 'java.util.Comparator').implementation = function (a, b) {
    showStacks();
    // 直接打印a.strings()会显示object，可以使用Java.cast转为java.util.ArrayList再打印
    var result = Java.cast(a, Java.use("java.util.ArrayList"));
    console.log("Collections.sort List Comparator: ", result.toString());
    return this.sort(a, b);
    return this.sort(a, b);
}
```

## Toast显示的定位

```javascript
var toast = Java.use("android.widget.Toast");
toast.show.implementation=function(){
   console.log("输出调用栈：")
   console.log(Java.use("android.util.Log").getStackTraceString(Java.use("java.lang.Exception").$new()));
   return this.show();
}
```

## Hook so函数

```javascript
function hook_4000(){
    var module = Process.findModuleByName("libjiagu_64.so");

    Interceptor.attach(module.base.add(0x4000), {
        onEnter: function (args) {
            console.log("[+] All arguments:");
            // 遍历并打印前 3 个参数
            for (var i = 0; i < 3; i++) {
                console.log("[+] Argument " + i + ": " + args[i]);
            }
            var a2_ptr=ptr(args[1].add(0x10));
             console.log("switch with:",(a2_ptr.sub(8)).readInt().toString(16),'\n');
        }
    });
}
```

如果hook的是导出函数就可以直接用

```javascript
let method1_addr = Module.findExportByName('libxiaowei.so', 'Java_com_example_xiaoweiso_MainActivity_method01');
```

## Hook NewStringUTF

## 枚举模块

```javascript
Process.enumerateModules().forEach(function(module) {
  console.log(module.name);
});
```

## Hook initarray

直接hook call_construc tors

1.遍历linker64，找到call_constructors函数

2.找到哪个so调用这个call_constructors函数

hook dl_open匹配要hook的so，然后去找到linker64的call_constructors，然后在这个函数执行前，就可以hook这个init

```javascript
function main(){
	function hook_dlopen(addr,soName,callback){
		Interceptor.attach(addr,{
			onEnter:function(args){
				var sopath=args[0].readCString()
				if(sopath.indexOf(soName)!=-1) hook_init();
			},onLeave:function(retval){

			}
		});
	}
	var dlopen=Module.findExportByName("libdl.so","dlopen");
	console.log(dlopen);
	var android_dlopen_ext=Module.findExportByName("libdl.so","android_dlopen_ext");
	console.log(android_dlopen_ext);
	hook_dlopen(dlopen,myso,hook_init);
	hook_dlopen(android_dlopen_ext,myso,hook_init);
	var isHooked=false;
	function hook_init(){
		console.log("hook_init()");
		var symbols=Process.getModuleByName("linker64").enumerateSymbols();
		var call_constructors_adr=null;
		for(let i=0;i<symbols.length;i++){
			var symbol=symbols[i];
			if(symbol.name.indexOf("_dl__ZN6soinfo17call_constructorsEv")!=-1){
				call_constructors_adr=symbol.address;
			}
		}
		console.log("call_sonstructors_adrress",call_constructors_adr);
		Interceptor.attach(call_constructors_adr,{
			onEnter:function(args){
				if(!isHooked) {
					hookInitArray();

					isHooked = true;

				}
			},onLeave:function(retval){}

		});

	}
	function hookInitArray(){
		if(!isHooked) {
			console.log("hookInitArray()");
			var target=Module.findBaseAddress(myso);
			var init=target.add(0x0003BDC);
			var init2=target.add(0x0000003E64);
			Interceptor.replace(init,new NativeCallback(function(){
				console.log("hookInit1 successfully");

			},"void",[]));
			Interceptor.replace(init2,new NativeCallback(function(){
				console.log("hookInit2 successfully");

			},"void",[]));
			isHooked = true;

		}
	}

}
var myso="libBlackMamBa.so";
setImmediate(main);
```

## Hook导出函数

```javascript
Java.perform(function(){
  //下面这一句代码是指定要Hook的so文件名和要Hook的函数名，函数名即IDA导出表中显示的函数名
  var nativePointer = Module.findExportByName("libfridaso.so", "Java_com_example_fridaso_FridaSoDefine_FridaSo");
  send("native: " + nativePointer);
  Interceptor.attach(nativePointer, {
    onEnter: function(args){
      //进入该函数前要执行的代码，第三个参数才是传入的参数
      send(args[0]);
      send(args[1]);
      send(args[2].toInt32());
      send(args[3].toInt32());
      //send(args[4].toInt32());
    },
    onLeave: function(retval){
      send(retval.toInt32());
      retval.replace(10000);//将输出值替换为10000
      send(retval.toInt32());
    }
  });
});
```

## String的getBytes，isEmpty

```javascript
var str=Java.use("java.lang.String");
str.getBytes.overload().implementation=function(){
  showStacks();
  var result=this.getBytes();
  var newStr=str.$new(result);
  console.log("str.getBytes result",newStr);
  return result;
}
str.getBytes.overload('java.lang.String').implementation=function(a){
  showStacks();
  var result=this.getBytes(a);
  var newStr=str.$new(result,a);
  console.log("str getBytes result:",newStr);
  return result;
}
```

## 检测哪个so存在frida检测

```c
function hook() {
	var addr = null;
		var module = Process.getModuleByName("libc.so");
		if(module) {
			addr = module.getExportByName("dlopen");

			console.log("dlopen:", addr);
			Interceptor.attach(addr, {
				onEnter: function (args) {
					var loadName = args[0].readCString();
					console.log("dlopen: ", loadName);
				},
				onLeave: function (retval) {}
			});

			var android_dlopen_ext = module.getExportByName("android_dlopen_ext");
			console.log("android_dlopen_ext:", android_dlopen_ext);
			Interceptor.attach(android_dlopen_ext, {
				onEnter: function (args) {
					this.call_hook = false;
					var so_name = ptr(args[0]).readCString();
					console.log("android_dlopen_ext:", so_name);
				},
				onLeave: function (retval) { }
			});
		}else{
			setTimeout(hook, 100);
		}
}
hook();
```

## Hook掉线程里面的检测并用死循环来替代

```javascript
function findSo(name) {
  var lib = null;
  // console.log(`finding ${name}`);
  try {
    lib = Process.findModuleByName(name)
    if (lib === null) {
      setTimeout(findSo, 200, name);
    }
    else {
      console.log(`found ${name} at ${lib.base}`);
      return lib;
    }
  } catch { }
}
function fakePersistentThread() {
  const codeAddr = Memory.alloc(0x1000);
  Memory.protect(codeAddr, 0x1000, 'rwx');	//可执行内存
  const cw = new Arm64Writer(codeAddr, { pc: codeAddr });		//写入指令
  cw.putBLabel('loop');
  cw.putNop();
  cw.putNop();
  cw.putBCondLabel('al', 'loop');		//al表示alaways，，无线循环
  // cw.putRet();
  return codeAddr;
}
function hookInitArrayfunc() {		//干掉线程函数，让检测去掉
  try {
    var lib = findSo("libsummertimelaps.so");
    var destFuncAddr = lib.base.add(0x5276C);
    Interceptor.replace(destFuncAddr, new NativeCallback(function () {
      console.log(`replace func: ${destFuncAddr}`);
      return 0;
    }, 'int', []))
  } catch { }
}
var fakeAddr = fakePersistentThread();		//保存无线循环的shellcode
function hookInitArray() {
  var linkerModule = Process.getModuleByName("linker64");
  var callFuncAddr = null;
  var symbols = linkerModule.enumerateSymbols();
  for (var i = 0; i < symbols.length; i++) {
    var symbol = symbols[i];
    if (symbol.name.indexOf("__dl__ZN6soinfo17call_constructorsEv") != -1) {
      callFuncAddr = symbol.address;
      Interceptor.attach(callFuncAddr, {
        onEnter: function (args) {
          hookInitArrayfunc();
        }
      })
      return;
    }
  }
}
var flag = 0;
function hookThreadCreate() {
  var libc = findSo("libc.so");
  var handel = libc.getExportByName("pthread_create");
  Interceptor.attach(handel, {
    onEnter: function (args) {
      var addr = args[2];
      var lib = findSo("libsummertimelaps.so");
      try {
        var libAddr = lib.base;
        if (lib != null && addr.compare(libAddr) == 1) {		//判断addr > libAddr就能知道这个是不是在这个so里面了
          var funcaddr = addr.sub(libAddr);
          if (funcaddr.compare(new NativePointer(0x51094)) == 0) {
            console.log("pthread_create:" + funcaddr + " " + "to" + " " +
                        fakeAddr);
            args[2] = fakeAddr;
            flag = 1;
          }
        }
      } catch { }
    },
    onLeave: function (retval) {
      if (flag == 1) {
        flag = 0;
        console.log(`HookThread`, retval);
      }
    }
  })
}
hookThreadCreate();
hookInitArray();
Java.perform(function () {
  let StrPool = Java.use("com.huanghunr.summertimelaps.StrPool");
  StrPool["d"].implementation = function (idx) {
    console.log(`StrPool.d is called: idx=${idx}`);
    let result = this["d"](idx);
    console.log(`StrPool.d result=${result}`);
    return result;
  };
})
```

## frida内存扫描（CE）

<https://mgaic.github.io/2024/09/11/frida-memery-scan/>

```javascript
let matches = [];

function scan(pattern) {
  const locations = new Set();
  console.log(123)
  console.log(Process.enumerateMallocRanges())
  for (const r of Process.enumerateMallocRanges()) {

    for (const match of Memory.scanSync(r.base, r.size, pattern)) {
      locations.add(match.address.toString());
    }
  }
  matches = Array.from(locations).map(ptr);
  console.log('Found', matches.length, 'matches');
}

function linux_scan(pattern) {
  const locations = new Set();
  // console.log(123)

  let target_so = null;
  // const m = Process.enumerateModules()[0];
  for (const process of Process.enumerateModules()){
    // console.log("process ", process.name)
    if(process.name.indexOf("libcheckout.so") != -1){
    // if(process.name.indexOf("libmetasec_ml.so") != -1){
      target_so = process
      break;
    }
  }
  const m = target_so;

  console.log("so--->"+m.name)
  // console.log(hexdump(m.base));

  for (const match of Memory.scanSync(m.base, m.size, pattern)) {
    locations.add(match.address.toString());
  }
  matches = Array.from(locations).map(ptr);
  console.log(ptr(matches - m.base))
  // console.log(matches.)
  // Memory.writeU32(matches[0], 100)
  console.log('Found', matches.length, 'matches');
  console.log("打印 matches")
  for(const match of matches){
    // console.log("match ", ptr(matches - m.base))
    console.log("match ", ptr(match - m.base))
    console.log(hexdump(ptr(match)))
  }
}

function installWatchpoint(address, size, conditions) {
  const thread = Process.enumerateThreads()[0];

  Process.setExceptionHandler(e => {
    console.log(`\n=== Handler got ${e.type} exception at ${e.context.pc}`);

    if (Process.getCurrentThreadId() === thread.id &&
        ['breakpoint', 'single-step'].includes(e.type)) {
      thread.unsetHardwareWatchpoint(0);
      console.log('\tDisabled hardware watchpoint');
      return true;
    }

    console.log('\tPassing to application');
    return false;
  });

  thread.setHardwareWatchpoint(0, address, size, conditions);

  console.log('Ready');
}

function reduce(val) {
  matches = matches.filter(location => location.readU32() === val);
  console.log('Filtered down to:');
  console.log(JSON.stringify(matches));
}

function patternFromU32(val) {
  return new MatchPattern(ptr(val).toMatchPattern().substr(0, 11));
}
```

## hook registNatives

```javascript
function hook_registNatives() {
	var env = Java.vm.getEnv();
	var handlePointer = env.handle.readPointer();
	console.log("handle: " + handlePointer);
	var nativePointer = handlePointer.add(215 * Process.pointerSize).readPointer();
	console.log("register: " + nativePointer);
	/**
   typedef struct {
      const char* name;
      const char* signature;
      void* fnPtr;
   } JNINativeMethod;
   jint RegisterNatives(JNIEnv* env, jclass clazz, const JNINativeMethod* methods, jint nMethods)
	 */

	Interceptor.attach(nativePointer, {
		onEnter: function onEnter(args) {
			var env = Java.vm.getEnv();
			var p_size = Process.pointerSize;
			var methods = args[2];
			var methodcount = args[3].toInt32();
			var name = env.getClassName(args[1]);
			console.log("==== class: " + name + " ====");
			console.log("==== methods: " + methods + " nMethods: " + methodcount + " ====");

			for (var i = 0; i < methodcount; i++) {
				var idx = i * p_size * 3;
				var fnPtr = methods.add(idx + p_size * 2).readPointer();
				var infoArr = getModuleInfoByPtr(fnPtr);
				var modulename = infoArr[0];
				var modulebase = infoArr[1];
				var logstr = "name: " + methods.add(idx).readPointer().readCString() + ", signature: " + methods.add(idx + p_size).readPointer().readCString() + ", fnPtr: " + fnPtr + ", modulename: " + modulename + " -> base: " + modulebase;

				if (null != modulebase) {
					logstr += ", offset: " + fnPtr.sub(modulebase);
				}

				console.log(logstr);
			}
		}
	});
}
setImmediate(hook_registNatives);
```

## 定位退出函数

```python
function printNativeStack(context, tag) {
	console.log("\n========== " + tag + " native backtrace ==========");

	try {
		var bt = Thread.backtrace(context, Backtracer.ACCURATE)
			.map(function (addr) {
				return addr + " " + DebugSymbol.fromAddress(addr);
			})
			.join("\n");

		console.log(bt);
	} catch (e) {
		console.log("[-] printNativeStack error:", e);
	}

	console.log("========== end ==========\n");
}

function printJavaStack(tag) {
	if (!Java.available) {
		return;
	}

	Java.perform(function () {
		try {
			var Log = Java.use("android.util.Log");
			var Exception = Java.use("java.lang.Exception");
			console.log("\n========== " + tag + " java stack ==========");
			console.log(Log.getStackTraceString(Exception.$new()));
			console.log("========== end ==========\n");
		} catch (e) {
			console.log("[-] printJavaStack error:", e);
		}
	});
}

function hookNativeExit() {
	function hook(name, callback) {
		var addr = Module.findExportByName(null, name);
		if (addr === null) {
			console.log("[-] not found:", name);
			return;
		}

		console.log("[+] hook", name, addr);

		Interceptor.attach(addr, {
			onEnter: function (args) {
				console.log("\n[!] native call:", name);

				if (callback) {
					callback.call(this, args);
				}

				printNativeStack(this.context, name);
			}
		});
	}

	hook("exit", function (args) {
		console.log("[!] exit status:", args[0].toInt32());
	});

	hook("_exit", function (args) {
		console.log("[!] _exit status:", args[0].toInt32());
	});

	hook("abort", function (args) {
		console.log("[!] abort called");
	});

	hook("raise", function (args) {
		console.log("[!] raise signal:", args[0].toInt32());
	});

	hook("kill", function (args) {
		console.log("[!] kill pid:", args[0].toInt32(), "sig:", args[1].toInt32());
	});

	hook("tgkill", function (args) {
		console.log("[!] tgkill tgid:", args[0].toInt32(), "tid:", args[1].toInt32(), "sig:", args[2].toInt32());
	});

	hook("pthread_kill", function (args) {
		console.log("[!] pthread_kill thread:", args[0], "sig:", args[1].toInt32());
	});

	hook("__android_log_assert", function (args) {
		console.log("[!] __android_log_assert");
		console.log("[!] cond:", args[0].isNull() ? "null" : args[0].readCString());
		console.log("[!] tag:", args[1].isNull() ? "null" : args[1].readCString());
	});
}

function hookJavaExit() {
	if (!Java.available) {
		return;
	}

	Java.perform(function () {
		try {
			var System = Java.use("java.lang.System");

			System.exit.overload("int").implementation = function (code) {
				console.log("\n[!] Java System.exit:", code);
				printJavaStack("System.exit");
				return System.exit.overload("int").call(this, code);
			};

			console.log("[+] hook java.lang.System.exit");
		} catch (e) {
			console.log("[-] hook System.exit failed:", e);
		}

		try {
			var Runtime = Java.use("java.lang.Runtime");

			Runtime.exit.overload("int").implementation = function (code) {
				console.log("\n[!] Java Runtime.exit:", code);
				printJavaStack("Runtime.exit");
				return Runtime.exit.overload("int").call(this, code);
			};

			Runtime.halt.overload("int").implementation = function (code) {
				console.log("\n[!] Java Runtime.halt:", code);
				printJavaStack("Runtime.halt");
				return Runtime.halt.overload("int").call(this, code);
			};

			console.log("[+] hook java.lang.Runtime.exit/halt");
		} catch (e) {
			console.log("[-] hook Runtime failed:", e);
		}

		try {
			var ProcessCls = Java.use("android.os.Process");

			ProcessCls.killProcess.overload("int").implementation = function (pid) {
				console.log("\n[!] Java android.os.Process.killProcess:", pid);
				printJavaStack("android.os.Process.killProcess");
				return ProcessCls.killProcess.overload("int").call(this, pid);
			};

			console.log("[+] hook android.os.Process.killProcess");
		} catch (e) {
			console.log("[-] hook killProcess failed:", e);
		}
	});
}

function hookExceptionHandler() {
	Process.setExceptionHandler(function (details) {
		console.log("\n========== Process exception ==========");
		console.log("[!] type:", details.type);
		console.log("[!] address:", details.address);
		console.log("[!] memory:", JSON.stringify(details.memory));
		console.log("[!] context pc:", details.context.pc);
		console.log("[!] context lr:", details.context.lr);
		console.log("[!] context sp:", details.context.sp);

		printNativeStack(details.context, "exception " + details.type);

		console.log("========== exception end ==========\n");

		// false = 不吞异常，让进程按原样崩溃
		// true = 尝试忽略异常，不建议随便 true，容易卡死或状态异常
		return false;
	});

	console.log("[+] Process.setExceptionHandler installed");
}

function installDeathTracer() {
	hookExceptionHandler();
	hookNativeExit();
	hookJavaExit();
}

installDeathTracer();
```

## 定位native函数的地址

```python
function findRegisterNatives() {
    var p = Process.findModuleByName("libart.so");
    var symbols = p.enumerateSymbols();
    for (var s of symbols) {
        // 排除 CheckJNI 版本，取实现符号
        if (s.name.indexOf("CheckJni") === -1 &&
            s.name.indexOf("RegisterNatives") !== -1) {
            return s.address;
        }
    }
    return null;
}

var targetSig = "(IIJLjava/lang/String;Ljava/lang/Object;)Ljava/lang/Object;";

// ===== 1. RegisterNatives：同步安装 =====
(function () {
    var art = Process.findModuleByName("libart.so");
    if (!art) { console.log("!! libart 未就绪，重跑"); return; }
    art.enumerateSymbols().forEach(function (s) {
        if (s.name.indexOf("RegisterNatives") !== -1 && s.name.indexOf("CheckJni") === -1) {
            console.log("[*] hook: " + s.name);
            Interceptor.attach(s.address, {
                onEnter: function (args) {
                    var methods = args[2], n = args[3].toInt32();
                    for (var i = 0; i < n; i++) {
                        try {
                            var e = methods.add(i * 3 * Process.pointerSize);
                            var name = e.readPointer().readCString();
                            var sig  = e.add(Process.pointerSize).readPointer().readCString();
                            var fn   = e.add(2 * Process.pointerSize).readPointer();
                            var mod  = Process.findModuleByAddress(fn);
                            var off  = mod ? (mod.name + " + 0x" + fn.sub(mod.base).toString(16)) : "???";
                            if (sig === targetSig)
                                console.log("!!!!! HIT !!!!! " + name + " " + sig + " -> " + off);
                            else if (name.length <= 2)   // 混淆短名全部记录，便于旁证
                                console.log("[RN-short] " + name + " " + sig + " -> " + off);
                        } catch (e2) {}
                    }
                }
            });
        }
    });
})();
```
