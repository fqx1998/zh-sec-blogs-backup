---
title: Rasp分析[2]-OpenRasp源码阅读
author: stoocea
blog_name: stoocea's blog
blog_url: https://stoocea.github.io/
source_url: https://stoocea.github.io/post/Rasp%E5%88%86%E6%9E%90%5B2%5D-OpenRasp%E6%BA%90%E7%A0%81%E9%98%85%E8%AF%BB.html
published_at: '2026-11-29'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: time thicking away
license: 版权归原作者所有
content_hash: sha256:b7cc3a89df6e6d3d06bdf5b36c53b252690cc940a86088e3eb03b415e4025046
---

> **原文标题**：Rasp分析[2]-OpenRasp源码阅读
> **作者 / 博客**：stoocea（[stoocea's blog](https://stoocea.github.io/)）
> **原文链接**：<https://stoocea.github.io/post/Rasp%E5%88%86%E6%9E%90%5B2%5D-OpenRasp%E6%BA%90%E7%A0%81%E9%98%85%E8%AF%BB.html>
> **发布日期**：2026-11-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

上一节主要对Rasp的基本实现原理进行了分析，后续一直想着继续看看实战中的Rasp是怎么写的以及怎么用的，因为自己在实现一个简单的Rasp原理时心里总是感觉有些地方和实际接轨起来出入很大。现在网上的中文文档聊到Rasp基本上都会提到OpenRasp，因为是开源而且文档详细。所以这一节我也接着来看OpenRasp的分析，巩固一下。

‍

翻了几篇国内关于OpenRasp的分析文章，粗略过一遍之后发现大家都在着重讨论以下几点：RaspAgent是如何被加载的；Hook了哪里；以及如何Hook的。如果不出意外的话，我这篇笔记也还是会围绕这三个点来讲，只不过过程会不同吧。可能最后会有新的方面？

‍

OpenRasp的java版的文件结构如下

![image](./images/01.webp)

​

总计三个jar包，其中被真正加载到应用线程JVM中的是rasp-engine和rasp这两个jar。rasp-install一眼就能看出来是用来帮助各个系统以及各个中间件进行attach的一个api，且openrasp的官方文档中对于部署的教学也是直接通过rasp-install这个jar进行的。所以入口点也自然而然的落在install中。

# 0x01 Rasp-install分析

首先是它的MANIFEST文件，入口类是Main-Class中标注了的App类

![image](./images/02.webp)

​

先看其main方法,其中operateServer方法承担了一切，也是整个项目的入口点

```java
public static void main(String[] args) {
        try {
            operateServer(args);
        } catch (Exception var2) {
            Exception e = var2;
            if (!(e instanceof RaspError) && !(e instanceof UnrecognizedOptionException)) {
                e.printStackTrace();
            } else {
                System.out.println(e.getMessage());
            }

            showNotice();
            System.exit(1);
        }

    }
```

进一步走operateServer的逻辑，大致就是两个部分，为了不过多赘述我这里就用纯文字描述。只需清楚在正式install和uninstall前肯定要解析参数，所以会调用argsParser(args);

分为install和uninstall两个判断逻辑，最开始肯定是走install，它首先根据参数将用来install的功能类installer创建出来，然后调用其install进行具体的加载。

这里不难想到为了适配多种中间件，要给install中的一些细节指定不同的逻辑，但OpenRasp中对于各类中间件的install是统一管理的，也就是`BaseStandardInstaller`​中install方法具体实现了，其余具体中间件的installer都是遵循他这个install进行下载的

install的逻辑分为三个部分

- 读取Rasp本身的配置文件内容进行功能嵌入
- 预先准备好插件目录
- 先修改tomcat(其他中间件也是如此)的启动命令，写入premian的加载参数-javaagent等。然后判断premain还是agentmain形式，如果是agentmain形式则再次读取PID参数，进行进程挂载。

前面的内容不太想搬上来，我们直接看最后的加载

```java
if (this.needModifyScript) {
            this.generateStartScript(installDir.getPath());
            if (App.isAttach) {
                System.out.println("\nAttach the rasp to process: " + App.pid);
                (new Attacher(App.pid + "", App.baseDir)).doAttach("install");
            }

            System.out.println("\nInstallation completed without errors.");
            if (!App.isAttach) {
                System.out.println("Please restart application server to take effect.");
            }
        }
```

`this.generateStartScript`​用来直接修改应用的启动命令，具体的主要修改意图就是增添上javaagent参数，然后指定为rasp.jar。所以OpenRASP启动无论如何都会修改你中间件的启动命令。之后判断App.isAttach，这里App就是install整个jar的启动类，在operateServer方法中会调用到argsParser()方法，读取pid参数，将isAttach参数置为true。默认是false

![image](./images/03.webp)

​

如果为agentmain形式，则还需调用`Attacher`​的attachapi–doAttach方法，比较常规，只是注意loadAgent中第二个参数传入了action–”install”字符串。也就是说agentmain方法触发时，其固定参数`String agentArg`​就是install了

![image](./images/04.webp)

​

整个OpenRasp的启动就分为这几个部分了，可以看到install的jar的作用就是为了对前期做准备，读取配置文件和plugins等，最后就是将rasp.jar加载上去。所以接下来看rasp.jar的内容

‍

# 0x02 RaspAgent分析

通过阅读rasp.jar的MANIFEST文件读到其agent类是`com.baidu.openrasp.Agent`​

premain方法被标识为normal模式，agentmain被标识为Attach模式。两者都要调用init方法进行加载。

![image](./images/05.webp)

​

init方法一开始就将当前rasp.jar添加进当前应用的启动类加载器中（底层还是inst的`appendToBootstrapClassLoaderSearch()`​，封装了一下），跟我们上一节的做法相同，目的是一样的。但实际上真正Hook的功能不在这个jar中，rasp-agent才是真正实现Hook的地方。而rasp-engine.jar又是通过扩展类加载器加载的，这里是为什么我们后续到了再细讲。

然后调用`readVersion`​方法，读取MANIFEST中的版本信息进行一些配置变量的写入。

最后就是调用MouduleLoader.load进行加载了，记住这里的三个参数，我们以agentmain为例。此时mode传入为attach，ation为install（前文提到过），Instrumentation肯定也是得传递的。

![image](./images/06.webp)

​

在跟进之前首先先看一下ModuleLoader的结构，存在静态代码块。load方法其实就是new一个ModuleLoader。所以我们构造方法和静态代码块一起看

![image](./images/07.webp)

​

## 1x01 ModuleLoader-静态代码块

先看静态代码块

```java
static {
        Class clazz;
        try {
            clazz = Class.forName("java.nio.file.FileSystems");
            clazz.getMethod("getDefault").invoke((Object)null);
        } catch (Throwable var4) {
        }

        clazz = ModuleLoader.class;
        String path = clazz.getResource("/" + clazz.getName().replace(".", "/") + ".class").getPath();
        if (path.startsWith("file:")) {
            path = path.substring(5);
        }

        if (path.contains("!")) {
            path = path.substring(0, path.indexOf("!"));
        }

        try {
            baseDirectory = URLDecoder.decode((new File(path)).getParent(), "UTF-8");
        } catch (UnsupportedEncodingException var3) {
            baseDirectory = (new File(path)).getParent();
        }

        ClassLoader systemClassLoader;
        for(systemClassLoader = ClassLoader.getSystemClassLoader(); systemClassLoader.getParent() != null && !systemClassLoader.getClass().getName().equals("sun.misc.Launcher$ExtClassLoader"); systemClassLoader = systemClassLoader.getParent()) {
        }

        moduleClassLoader = systemClassLoader;
    }
```

前面一大段关于File的操作简单来说就是为了定位到当前的工作目录，也就是rasp.jar所在的目录。然后存入baseDirectory变量，后续在加载rasp-engine的时候会用到。

### 2x01 Why ExtClassLoader？

最关键的是下面这段循环操作，它的目的是为了能够循环调用当前applicationClassLoader的getParent方法，获取到当前JVM中的扩展类加载器`ExtClassLoader`​，然后存入moduleClassLoader变量。而此时的moduleClassLoader是为了后续插入Hook代码时可用于指定加载Agent中的Hook类，防止出现因为类加载隔离而报错`NoClassDefFoundError`​的情况。

‍

#### 3x01 Case: BootstrapClassLoader

说是这么说，如何去理解呢？我们这里假设两种情形。

一种是例如我们Rasp分析第一节提到的`java.lang.ProcessBuilder`​的Hook代码插入遇到的问题。此时Java.lang包下所有的类不论是什么情况，都一定是由BootstrapClassLoader启动类加载器去加载。而我们自己的Hook类是JVM调用SystemClassLoader(一般是ApplicationClassLoader)去加载的。此时就会出现一个问题，如果我们将Hook类的Hook方法通过ASM或javassist等字节码操作API插入到了`ProcessBuilder`​的start方法中，假设Runtime的exec开始执行，调用PB的start方法之后，由于隐式类加载机制，当前调用栈上出现了对Hook类的引用，那么JVM会指定`ProcessBuilder`​的类加载器去加载Hook类。但是Bootstrap类加载器是最顶级的类加载器，就算双亲委派去加载，上面也没有类加载器了。而Hook类只由下面几级的application类加载器加载过，BootstrapClassLoader自然找不到Hook类的定义，报错NoClassDefFoundError。

要解决这个问题其实很简单，我们不直接写`com.xxx.Hook().start`​这种会触发隐式类加载的调用方式，直接调用刚才存储的`ExtClassLoader`​扩展类加载器去加载我们的Hook类即可。这么做的前提和我下面接着分析的ModuleLoader的构造方法有关，他会利用这个扩展类加载器去加载rasp-engine.jar，使里面的Hook等功能类都能够被扩展类找到。（这里存在一个适配性的问题，JDK9之后并不存在扩展类加载器，我们后续遇到了再谈）

![image](./images/08.webp)

​

‍

#### 3x02 Case: applicationClassLoader

还有一种情况就是像tomcat这种，我们就拿tomcat举例。

![image](./images/09.webp)

​

一个正式的web服务中一定会出现多个应用的情况，如果使用默认的类加载器机制，那么是无法加载两个相同类库的不同版本的。所以他一般都自定义了类加载器用来打破双亲委派机制，每个应用都有自己单独的类加载器。这个时候JVM用来加载agent类的applicationClassLoader和tomcat的类加载器就会出现隔离的情况，插入Hook时也会报错NoClassDefFoundError。

解决方案有两种，一种是像OpenRasp一样，直接在最开始就通过扩展类加载器去加载Hookagent所在的jar，虽说应用有单独的类加载器，但本质WebappClassLoader共享一个类加载器–sharedLoader，由于要加载共享类库，所以它遵循双亲委派机制，依然能够使用到扩展类加载器的类，也就能够加载到Hook功能类。还有一种是直接agenmain的时候调Instrumentaion.appendToBootstrapClassLoaderSearch（不太推荐，因为rasp.jar已经塞入了，不然rasp-engine.jar会出现同样的问题）

‍

所以总结起来，这里获取`ExtClassLoader`​的原因有两点：1.加载rasp-engine.jar要用到的类加载器。2.保证不论是在BootstrapClassLoader，还是tomcat这种不同application类加载器与HookAgent的类加载器出现隔离的情况，我们插入Hook功能代码都不会报错，保证Hook类能够被正常加载到。

‍

## 1x02 ModuleLoader-构造方法

具体内容如下

![image](./images/10.webp)

​

premain模式关于Jboss的一些处理暂且先不看，这里又涉及到了`ModuleContainer`​类的实例化，主要是用来加载rasp-engine.jar。

![image](./images/11.webp)

​

这里完成了两件事，一是把当前rasp-engine.jar塞入指定的ClassLoader的类搜索路径。而是实例化engineboot类，为调用start方法做准备。

我标出了两个代码块的部分，通过if判断出SystemClassLoader是否继承自URLClassLoader来分割。但根据我们上面的思路，这个问题应该不会出现，不论是EXTClassLoader还是ApplicationClassLoader他们都应该继承自URLClassLoader，所以第一块代码是符合我们上面的分析逻辑，也就是将raspenginejar塞入扩展类加载器的类搜索路径。而为什么会出现不是继承的情况呢？

第二种情况我们可以通过跟进isCustomClassLoader方法来看，当我们进入else分支之后的一段判断

![image](./images/12.webp)

​

也就是说OpenRasp这里判断出是否为WebLogic环境以及是否为JDK之后的模块化环境。weblogic通常会自定义类加载器，这很好理解，但是JDK9之后的模块化什么情况？这里先给出JDK9之后模块化类加载有什么不同

![image](./images/13.webp)

​

JDK9之后EXT扩展类加载器被删除了，取而代之的是PlatformClassLoader。双亲委派也自然要改规则。当平台或者应用类加载器收到了类加载请求的时候，他会先判断当前类是否归属到某一个系统模块，如果找到了这样的归属关系，就会先优先派给那个模块的类加载器去进行加载。如果没有加载到的话，就还是交给双亲加载器去加载。

所以本质上模块化对于我们要解决的类加载的问题就是上面提到的变化–扩展类加载器没了，并且新的平台类加载器和启动类加载器以及应用类加载器都不在继承自URLClassLoader，改成了BuiltinClassLoader。我们一开始就是在获取扩展类加载器去加载rasp-egine.jar，到JDK9之后肯定就不行了。所以这里要改变思路。

JDK9之后的appClassLoader由于不继承URLClassLoader了，addURL这个API肯定也就没有了。但实际上JDK内部还有一个API可以实现同样的效果，这个API所对应的方法就是`appendToClassPathForInstrumentation`​。而所有的自定义类加载器都继承自ApplicationClassLoader，所以我们只要往appClassLoader塞入rasp-engine的类搜索路径，对于Tomcat这种自定义类加载器，插入Hook代码时出现的隐式类加载最终也还是会传到ApplicationClassLoader，保证其不会出现`NoClassDefFoundError`​。而Hook代码处于启动类加载器的情况，我们依然还是通过指定的ClassLoader去loadClass即可。整体功能不变。

这个问题好像国内分析OpenRasp文章并没有提到过，本身也不是什么关键性问题，能跑就行。然后说到这其实有一个疑问一直没有提到和解答，如果我们比较粗暴的直接将engine中的类加载进appclassLoader或者extclassloader，肯定是会出现engine类与业务应用类出现版本误差和类重复加载的问题。但是OpenRasp其实也解决了这个问题，只要翻阅的过源码的师傅应该都见到了openrasp里面对于类重定义类名的操作，比如我们看javassist这个公有依赖，openrasp将其修改进了com.baidu.openrasp包下，也解决了这个问题。

![image](./images/14.webp)

​

‍

ModuleContainer实例化完毕，此时可能更新了新的ClassLoader，也可能照旧。但最终还是实现了将rasp-engine.jar整体加入到了可用的类搜索路径。并且我们实例化了一个位于rasp-enginejar下的EngineBoot类，用于后续start启动。

跟进ModuleContainer的start方法，发现其实就是调用到了ngineBoot的start方法

![image](./images/15.webp)

​

![image](./images/16.webp)

​

最关心的肯定就是我们图上标出的两处了。其中transformer更是迫不及待，终于见到了Hook的起点`CustomClassTransformer`​。开始进入下一章节。

![image](./images/17.webp)

​

‍

# 0x02 rasp-engine分析

此时心中回忆一下，表面上Agent已经被挂载了，并且类加载器也给我们准备好了，engine里面的Hook类被塞进了可用的类加载器搜索路径中，现在就是专心看Hook逻辑的环节。

继续看start方法，先是调用load，加载了一段动态链接库。这里用一句话概括就是加载V8引擎，用于解释和执行JavaScript。后续会解释为什么这么做

![image](./images/18.webp)

​

了解完这个行为，我们直接看自定义ClassTransformer，前面还有两层if判断，分别是loadConfig()方法的执行以及JS.Initialize()初始化。在了解他们做了什么以及为什么这么做之前，我选择先把如何Hook的逻辑看完，有助于理解。

‍

# 1x01 CustomClassTransformer分析

`initTransformer`​方法就是实例化了`CustomClassTransformer`​然后调用retransform保证agentmain。

先看CustomClassTransformer的构造方法

![image](./images/19.webp)

​

前面两行是常规操作，直接看`addAnnotationHook`​方法

![image](./images/20.webp)

​

扫描`com.baidu.openrasp.hook`​包下所有带了`HookAnnotation`​注释的类，并遍历将其实例化加载。之后判断是否继承自AbstractClassHook，如果继承就将其载入私有变量hooks

## 2x01 Hook具体分析

先看hook包下具体内容

![image](./images/21.webp)

​

每一个具体包下都是一个Hook类，其中所有的抽象类都没有打上`HookAnnotation`​的注释，他们的作用是抽离出相同的Hook思路，然后再具体分发到各个漏洞的Hook类。这里最大的Hook抽象类是com.baidu.openrasp.hook.AbstractClassHook。它定义了所有的Hook功能类大致的结构，其中最关键的就是`hookMethod`​方法，用来给各个Hook类写具体Hook逻辑

将这些Hook类装载进hooks变量后，就可以准备进行transform了。最开始有一段关于应用类的依赖路径处理以及JSP类加载器的处理，这两个先不看，直接看标准处理。

![image](./images/22.webp)

​

正在加载的类通过各Hook类的isClassMatched方法进行类名匹配，这里我们依然拿ProcessBuilder举例，相较于上一节中我们自己写的ProcessBuilderHook，OpenRasp对于真正的Hook点选择更加深入

![image](./images/23.webp)

​

之后就是开始插桩写Hook了，调用hook.transformClass方法。然后具体调用到Hook类型的hookMethod()

![image](./images/24.webp)

​

依然拿ProcessBuilder举例（其实每一个Hook类的hookMethod都是如此），每一段代码插桩Hook具体实现Hook的时候都是两步走，1.先调用getInvokeStaticSrc方法将具体的Hook代码组建起来，在暂存为src对象。2.然后通过insertBefore或insertAfter将其插入。在此之前ProcessBuilder的命令执行由于存在不同情况，windows与JDK模块化之后的高版本，ProcessBuilder内部命令执行都是通过ProcessImpl，而linux，mac这种UNIX-like系统且JDK并不是模块化高版本，则采用UNIXProcess的接口，所以获取的时候会有区分

![image](./images/25.webp)

​

我本地环境是windows的，具体的源码只有ProcessImpl的，先跟进windows情况的getInvokeStaticSrc方法

### 3x01 Hook公式插入

`public String getInvokeStaticSrc(Class invokeClass, String methodName, String paramString, Class... parameterTypes)`​位于AbstractClassHook中，这其实是所有Hook类公有的，只需将插入的具体Hook代码名称以及参数占位与参数类型即可。参数占位这个东西我们先看`getInvokeStaticSrc`​的具体内容

![image](./images/26.webp)

​

我分为了3个大的部分，第一个部分是关于parameterTypes参数类型的处理，此时的parameterTypes传入为new Class[]{String[].class, String.class}类型数组。由于存在启动类加载器的类加载，OpenRasp选择获取扩展类加载器对Hook功能类进行加载并反射调用Hook代码。我们知道反射获取方法就得传入参数类型数组，这里第一部分就是循环遍历类型数组一一加载为class，便于后续传入。

这一部分组成`new Class[]{String[].class, String.class}`​代码

之后就是if判断，第一层判断就是是否由启动类加载器加载，如果是，就反射获取调用Hook方法，最终在有参数的情况下组成`com.baidu.openrasp.ModuleLoader.moduleClassLoader.loadClass("com.baidu.openrasp.hook.system.ProcessBuilderHook").getMethod("checkCommand",new Class[]{String[].class, String.class}).invoke(null,new Object[]{"$1,$2"});`​

`paramString`​传入替换为了`$1,$2`​用于参数占位，用于获取具体insert到的方法的形参

如果不是启动类加载器的情况，则直接在trycatch块中写入显式调用，具体组成为`com.baidu.openrasp.hook.system.ProcessBuilderHook.checkCommand($1,$2);`​

关于参数占位，我们稍微回退看insertBefore处的逻辑：

`this.insertBefore(ctClass, "<init>", (String)null, src);`​，也就是说这里ProcessBuilderHook具体插入Hook代码的地方是ProcessImpl的构造方法

定位到ProcessImpl的构造方法中的cmd[]与envblock参数，为第一号参数和第二号参数，对应$1与$2。两者皆替换为调用`checkCommand`​方法的参数

![image](./images/27.webp)

​

所以OpenRasp中的Hook公式就是一个大的trycatch块，里面插入Hook方法调用逻辑，当Hook异常捕获时抛出SecurityException。

‍

### 3x02 JS具体处理

到最终检测的时候，所有的Hook方法最终都要调用到HookHandler的check方法，具体的实现例子看checkCommand。

command与envblock经过封装，最终来到现在这个checkCommand。

![image](./images/28.webp)

​

新建了一段hashmap用于存储具体命令执行字符串，环境变量以及调用的堆栈信息。后续调用`doCheckWithoutRequest`​的时候有一个Type，这里就是我们在最开始不讲那两个if判断的原因，回到之前EngineBoot的start方法

![image](./images/29.webp)

​

其中`Loader.load();`​用于加载V8的dll文件，loadConfig是用于初始化日志文件系统，JS.Initiallize用于给V8引擎设置日志，更新js文件等，还得具体到对应的V8dll的源码中分析，这里先打住。

再看`CheckerManager`​的init，遍历Type里面的值，并且加入到checkers变量中
​

![image](./images/30.webp)

​

此时checkCommand的`doCheckWithoutRequest`​传入的参数就对应了`COMMAND("command", new V8AttackChecker(), 2)`​

![image](./images/31.webp)

​

doCheckWithoutRequest的内容前面就不跟进了，获取云端的一些配置以及请求的信息转载进变量之后，看后续HookHandler的doRealCheckWithoutRequest的调用。

![image](./images/32.webp)

​

一开始有一个`enableHook.get()`​的if判断，如果返回为NULL或者false，这一段进Hook拦截的逻辑就走不进，所以这也算是一个绕过的点。

这里将Type和params封装进了checkParameter，然后调用CheckerManager的check方法判断是否被拦截。封装了一层之后来到com.baidu.openrasp.plugin.checker.AbstractChecker的check方法。

![image](./images/33.webp)

​

AbstractChecker的check方法将检测之后的结果封装为event，然后遍历这个events列表，如果出现了Block属性值说明在检测过程中确实被Hook了，于是返回的isBlock为true。在返回出去的doRealCheckWithoutRequest的逻辑中，最终被`if (isBlock) {handleBlock(parameter);}`​捕获，开始抛出securityException，结束整个请求返回。

![image](./images/34.webp)

​

‍

那现在更关键的是AbstractChecker中check方法中关于具体请求信息的过滤，跟进checkParam，调用到了JS对象的Check方法。这里的JS对象在EngineBoot启动的时候进行初始化，应该还有印象，给V8引擎设置了一段回调函数用于获取java侧的堆栈信息。

![image](./images/35.webp)

​

此时再进Check，最关键的就在trycatch块中的通过JNI调用到V8的check，实际上这里就跟进到C++的部分了

![image](./images/36.webp)

​

整体可以定位到内容：

![image](./images/37.webp)

​

‍

‍

# 0x03 暂存

这里我选择暂存一下，C++的内容和最后的check部分还有一些地方没讲清楚，需要再沉淀一下。不过前半部分的内容我感觉还是燃尽了，师傅们应该还能看得懂一些。我写这篇笔记的思路是从OpenRasp的启动准备，到最后的Hook调用到V8的内容进行检测，在最后这个部分翻了车，师傅们看文笔应该能看出来，不过这篇前面写了这么多思路了，质量上还是能及格的，决定还是放出来，等我再沉淀一段时间，把最后一段分析完毕之后再补充。

‍
