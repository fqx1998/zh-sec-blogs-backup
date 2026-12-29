---
title: 一次移动端风控对抗分析：从端侧特征到行为序列
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/c712
published_at: '2025-12-15'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: 大二上学期的一次风控启蒙。一个跑步软件 代跑、协议刷跑、模拟器自动跑，本质上都是把真实用户的行为替换成脚本或工具。借这个项目，我第一次比较系统地接触到端侧风控、设备指纹、环境画像、行为基线这些概念，也开始理解：一个完整的风险控制系统通常不是靠某个单点检测拦截，而是通过多维度特征交叉验证来识别异常。
  本文重点放在行为风险...
license: 版权归原作者所有
content_hash: sha256:55cad467d445faa992f60ea19cac5d3be967762f82e8d8495b9ef7da768a2183
---

> **原文标题**：一次移动端风控对抗分析：从端侧特征到行为序列
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/c712>
> **发布日期**：2025-12-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

大二上学期的一次风控启蒙。一个跑步软件

代跑、协议刷跑、模拟器自动跑，本质上都是把真实用户的行为替换成脚本或工具。借这个项目，我第一次比较系统地接触到**端侧风控、设备指纹、环境画像、行为基线**这些概念，也开始理解：一个完整的风险控制系统通常不是靠某个单点检测拦截，而是通过多维度特征交叉验证来识别异常。

本文重点放在**行为风险特征的识别与推测**，设备层检测只作为入门。前半部分梳理 App 上报的端侧风险标签，后半部分结合抓包与社区反馈，分析设备、登录、轨迹、参数、时间、网络等行为风控点，以及对应的对抗思路。

## 一、设备层检测分析：端侧风险画像

在 App 上报的字段中，可以看到一批非常明显的风险识别项：Root、模拟器、Hook、调试、断点、SELinux、开发者模式等。它们本质上都是**端侧风险标签**，大部分采用静态特征匹配；单个检测点不算复杂，但组合起来就构成了一份设备环境画像。

![](./images/01.webp)

### 1. Root 检测

Root 检测采用三个维度：系统构建标签、SU 文件存在性、`which su` 命令执行结果，属于最基础的端侧风险规则。

首先是检查 `Build.TAGS` 是否包含 `test-keys`。这里的 `test-keys` 不是应用签名密钥，而是系统构建标签，常见于测试系统、定制系统或部分调试环境。

其次是常见 SU/Superuser 文件探测：

![](./images/02.webp)

最后再通过子进程执行 `which su`，从命令执行结果判断：

![](./images/03.webp)

```
public final boolean c() {
    Process processExec = null;
    try {
        processExec = Runtime.getRuntime().exec(new String[]{"/system/xbin/which", "su"});
        boolean z = new BufferedReader(new InputStreamReader(processExec.getInputStream())).readLine() != null;
        processExec.destroy();
        return z;
    } catch (Throwable unused) {
        if (processExec != null) processExec.destroy();
        return false;
    }
}

public final boolean a() {
    String str = Build.TAGS;
    return str != null && sc5.n3(str, "test-keys", false, 2, null);
}

public final boolean b() {
    String[] strArr = {
        "/system/app/Superuser.apk",
        "/sbin/su",
        "/system/bin/su",
        "/system/xbin/su",
        "/data/local/xbin/su",
        "/data/local/bin/su",
        "/system/sd/xbin/su",
        "/system/bin/failsafe/su",
        "/data/local/su",
        "/su/bin/su"
    };
    for (int i = 0; i < 10; i++) {
        if (new File(strArr[i]).exists()) return true;
    }
    return false;
}

public final boolean d() {
    if (!a() && !b() && !c()) {
        return false;
    }
    return true;
}
```

从风控角度看，Root 检测属于最基础的**端侧风险规则**，技术门槛不高，主要在没有针对性对抗的情况下做设备环境初筛，最终形成 `root=true/false` 的风险标签。它更适合作为多维风险画像中的一个特征，而不是单独作为最终裁决依据。

### 2. 模拟器检测

模拟器检测比 Root 更丰富，包含 JNI 属性读取、Build 字段匹配、模拟器专属文件探测以及 native 层动态探测。先看 JNI 读取设备底层信息：

![](./images/04.webp)

除了 Java 层属性判断，还有 native 层的检测（对应 `EmulatorDetectUtil` / `libemulator_check.so`）：

![](./images/05.webp)

这些都是通过读取系统属性来判断模拟器，属于典型的静态环境特征匹配：

![](./images/06.webp)

同时还结合 QEMU 专属文件和模拟器常见系统属性做交叉判定：

```
// ro.kernel.qemu == "1"
public static boolean o(Context context) {
    return "1".equals(PropertiesGet.a("ro.kernel.qemu"));
}

// model 含 sdk；或 manufacturer 为空；或 manufacturer 不含 unknown 时 device 含 generic
public static boolean l(Context context) {
    if (!TextUtils.isEmpty(PropertiesGet.a("ro.product.model"))
            && PropertiesGet.a("ro.product.model").toLowerCase().contains("sdk")) {
        return true;
    }
    if (TextUtils.isEmpty(PropertiesGet.a("ro.product.manufacturer"))
            || !PropertiesGet.a("ro.product.manufacture").toLowerCase().contains("unknown")) {
        return !TextUtils.isEmpty(PropertiesGet.a("ro.product.device"))
                && PropertiesGet.a("ro.product.device").toLowerCase().contains("generic");
    }
    return true;
}

// ro.product.cpu.abi 含 x86
public static boolean j() {
    String strE = ha.e();
    if (!TextUtils.isEmpty(strE) && strE.contains(DeviceUtils.a)) { // DeviceUtils.a = "x86"
        return true;
    }
    return false;
}

// /proc/cpuinfo 含 intel 或 amd
public static boolean k() {
    zu4.a aVarB = zu4.b("cat /proc/cpuinfo", false);
    String str = aVarB == null ? "" : aVarB.b;
    return !TextUtils.isEmpty(str)
            && (str.toLowerCase().contains("intel") || str.toLowerCase().contains("amd"));
}
```

这些规则理解起来很直接，本质上是把系统属性作为多维特征做交叉验证：`Build` 字段、CPU ABI、内核属性、QEMU 文件和系统属性中任意一项命中，就会被打上模拟器风险标签。它的优点是成本低、部署快；缺点也很明显——静态特征一旦被针对性修改，单独依赖规则的检出率就会下降。

```
if (nc5.J2(Build.FINGERPRINT, "generic", false, 2, null)) return true;
if (sc5.n3(Build.FINGERPRINT.toLowerCase(), "vbox", false, 2, null)) return true;
if (sc5.n3(Build.FINGERPRINT.toLowerCase(), "test-keys", false, 2, null)) return true;
if (sc5.n3(Build.MODEL, "Emulator", false, 2, null)) return true;
if (sc5.n3(Build.MODEL, "Android SDK built for x86", false, 2, null)) return true;
if (sc5.n3(Build.MANUFACTURER, "Genymotion", false, 2, null)) return true;

if (nc5.J2(Build.BRAND, "generic", false, 2, null)
        && nc5.J2(Build.DEVICE, "generic", false, 2, null)) return true;

if (tz1.g("google_sdk", Build.PRODUCT)) return true;
if (sc5.n3(Build.HARDWARE, "goldfish", false, 2, null)) return true;
if (sc5.n3(Build.HARDWARE, "ranchu", false, 2, null)) return true;
if (sc5.n3(Build.HARDWARE, "vbox86", false, 2, null)) return true;
if (sc5.n3(Build.PRODUCT, "sdk", false, 2, null)) return true;
if (sc5.n3(Build.PRODUCT, "google_sdk", false, 2, null)) return true;
if (sc5.n3(Build.PRODUCT, "sdk_x86", false, 2, null)) return true;
if (sc5.n3(Build.PRODUCT, "vbox86p", false, 2, null)) return true;

// BOARD / BOOTLOADER / HARDWARE / PRODUCT / SERIAL 小写后 contains "nox"
if (sc5.n3(Build.BOARD.toLowerCase(), "nox", false, 2, null)) return true;
if (sc5.n3(Build.BOOTLOADER.toLowerCase(), "nox", false, 2, null)) return true;
if (sc5.n3(Build.HARDWARE.toLowerCase(), "nox", false, 2, null)) return true;
if (sc5.n3(Build.PRODUCT.toLowerCase(), "nox", false, 2, null)) return true;
if (sc5.n3(Build.SERIAL.toLowerCase(), "nox", false, 2, null)) return true;

if (tz1.g("google_sdk", Build.PRODUCT)) return true;
if (Settings.Secure.getString(/* resolver */, "android_id") == null) return true;

return new File("/init.goldfish.rc").exists()
        || new File("/sys/qemu_trace").exists()
        || new File("/system/bin/qemu_props").exists()
        || new File("/dev/socket/qemud").exists()
        || new File("/dev/qemu_pipe").exists();
```

除上述静态属性与文件特征外，native 侧还加入了更偏动态的执行环境探测：申请可执行内存，把一段 ARM64 指令桩写入其中并执行，同时配合信号处理和执行结果来判断当前环境。

![](./images/07.webp)

相比单纯读取属性，这类检测更接近**运行时环境探测**：它不仅判断设备“看起来像不像模拟器”，还在验证当前执行环境是否具备真实 ARM64 语义。在非 ARM 架构或指令翻译不完整的模拟器环境中，这类探针更容易出现异常，因此相对于修改 Build 字段，绕过成本会更高，也更难通过简单的静态伪装解决。

![](./images/08.webp)

此外，native 侧还内置了一组模拟器路径特征库：

```
/system/lib/egl/libEGL_tencent.so
/system/lib/egl/libGLESv2_tencent.so
/system/lib64/egl/libEGL_tencent.so
/system/lib64/egl/libGLESv2_tencent.so

/system/bin/droid4x
/system/bin/droid4x-prop
/system/bin/droid4x-vbox-sf
/system/bin/droid4x_setprop

/data/data/com.android.flysilkworm
/ueventd.android_x86.rc
/init.android_x86.rc
/fstab.android_x86

/data/data/com.bignox.app.store.hd
/system/bin/nox-prop
/system/bin/nox-vbox-sf
/system/bin/noxd
/system/lib/libnoxd.so
/system/app/Helper/NoxHelp_zh.apk

/system/etc/mumu-configs/device-prop-configs/mumu.config
/data/data/com.mumu.store

/system/bin/ludashi-prop
/system/etc/init.ludashi.sh

/data/data/com.microvirt.market

/system/etc/init.tiantian.sh
/system/lib/egl/libEGL_tiantianVM.so
/system/lib/egl/libGLESv1_CM_tiantianVM.so
/system/lib/egl/libGLESv2_tiantianVM.so
```

这些路径覆盖腾讯手游助手、Droid4X、BlueStacks/智游、夜神、MuMu、鲁大师、逍遥、天天等常见模拟器，属于典型的**静态文件特征库**。

从对抗角度看，模拟器检测的关键并不在于修改单个属性，而是让整套环境特征保持自洽：Build 字段、系统属性、CPU ABI、文件系统、硬件特征之间不能出现明显矛盾。设备层检测的价值更多是提高攻击成本、补充风险画像，而不是单独承担最终判定。

### 3. Hook / 检测

这一部分属于**运行时完整性检测**。Java 层先通过 frida-server 文件和 XposedBridge 类名做弱特征判断：

![](./images/09.webp)

![](./images/10.webp)

这段代码分别检查 Frida 和 Xposed 的典型落地特征，属于典型的**文件级、类级静态特征匹配**：

```
public final boolean a() {
    return new File("/data/local/tmp/frida-server").exists();
}

public final boolean b() throws ClassNotFoundException {
    try {
        Class.forName(an.b);
        return true;
    } catch (ClassNotFoundException unused) {
        return false;
    }
}

public final boolean c() {
    if (!b() && !a()) {
        return false;
    }
    return true;
}
```

`/data/local/tmp/frida-server` 文件、`XposedBridge` 类名都是常见弱特征，优点是实现简单、误报低，缺点是对抗成本也很低：文件可以改名，类名可以被隐藏，因此它们更适合作为风险画像中的辅助标签。

native 侧还增加了运行时内存特征扫描：

![](./images/11.webp)

它扫描 `/proc/self/maps` 中非 `/dev/`、可读且位于 `/data/` 下并以 `.so` 结尾的映射，校验该映射是 ELF64 ET_DYN 文件后，在其内存字节中搜索 11 字节特征 `"frida:rpc"`。这类检测比文件名和类名匹配更强一些，属于**模块级内存特征**，但本质仍是静态字符串特征匹配，一旦特征被改名、抹除或替换，同样存在漏报空间。

### 4. Debug 与断点检测

调试态识别主要由几部分构成：调试器连接状态、等待调试状态、应用是否 debuggable，以及本地端口特征。

![](./images/12.webp)

```
public final boolean a() {
    File file = new File("/proc/net/tcp");
    return file.exists() && file.canRead()
            && sc5.n3(lb1.D(file, null, 1, null), "0100007F:0016", false, 2, null);
}

public final boolean e() {
    return (App.d.a().getApplicationInfo().flags & 2) != 0;
}

public final boolean b() {
    return Debug.isDebuggerConnected();
}

public final boolean c() {
    return Debug.waitingForDebugger();
}

public final boolean d() {
    if (!b() && !c() && !a() && !e()) {
        return false;
    }
    return true;
}
```

从风控视角看，这些都属于**反调试特征**：调试器连接、等待调试、debuggable 标志和本地调试端口中的任意一项命中，都会被记为调试态风险标签。它们实现简单、误报低，通常与 Hook、Root、模拟器等标签一起组成端侧风险评分，而不是单独作为最终判断。

### 5. 断点与跟踪检测

```
public final boolean a() throws IOException {
    try {
        BufferedReader bufferedReader = new BufferedReader(
                new FileReader(new File(String.format(Locale.US, "/proc/%d/status",
                        Integer.valueOf(Process.myPid())))));
        while (true) {
            String line = bufferedReader.readLine();
            line.getClass();
            if (line == null) break;
            if (sc5.n3(line, "TracerPid", false, 2, null)) {
                String[] strArr = (String[]) sc5.o5(line, new String[]{":"},
                        false, 0, 6, null).toArray(new String[0]);
                if (strArr.length == 2) {
                    String str = strArr[1];
                    // 去空白
                    int length = str.length() - 1;
                    int i = 0;
                    boolean z = false;
                    while (i <= length) {
                        boolean z2 = tz1.t(str.charAt(!z ? i : length), 32) <= 0;
                        if (z) {
                            if (!z2) break;
                            length--;
                        } else if (z2) {
                            i++;
                        } else {
                            z = true;
                        }
                    }
                    if (Integer.parseInt(str.subSequence(i, length + 1).toString()) != 0) {
                        return true;
                    }
                } else {
                    continue;
                }
            }
        }
    } catch (Exception unused) {
    }
    return false;
}
```

这段逻辑读取 `/proc/self/status` 中的 `TracerPid`：不为 0 即表示当前进程被 ptrace 或调试器跟踪。它属于典型的反调试特征，在风控系统中通常作为辅助风险标签，与调试端口、debuggable 标志一起综合判断。

### 6. 模拟定位与开发者模式检测

![](./images/13.webp)

客户端还会通过系统设置接口读取开发者选项、模拟定位等状态，并将其转化为端侧风险标签。这类检测更偏向**位置可信度校验**：客户端负责采集和打标，服务端再结合轨迹时序、速度变化、电子围栏与定位精度综合判断是否存在异常定位。

![](./images/14.webp)

### 7. SELinux 检测

样本中存在两套 SELinux 检测实现。第一套来自快手 SDK：通过反射读取当前进程的 SELinux 域上下文，并与期望的 `u:r:untrusted_app...` 前缀比较。

```
public boolean f(Context context) throws ClassNotFoundException {
    try {
        int i = context.getApplicationInfo().targetSdkVersion;
        Class<?> cls = Class.forName("android.os.SELinux");
        String str = (String) cls.getDeclaredMethod("getContext", null).invoke(cls, null);
        String strA = a(i, Build.VERSION.SDK_INT);
        if (TextUtils.isEmpty(str)) {
            return false;
        }
        return !str.startsWith(strA);
    } catch (Exception unused) {
        return false;
    }
}

private String a(int i, int i2) {
    return i2 < 26 ? "u:r:untrusted_app"
        : i >= i2 ? "u:r:untrusted_app:s0"
        : i < 26 ? "u:r:untrusted_app_25:s0"
        : i2 == 27 ? i >= 26 ? "u:r:untrusted_app:s0" : "u:r:untrusted_app"
        : (i2 == 28 || i2 == 29) ? i >= 26 ? "u:r:untrusted_app_27:s0" : "u:r:untrusted_app"
        : i2 == 30 ? i >= 29 ? "u:r:untrusted_app_29:s0" : "u:r:untrusted_app_27:s0"
        : "u:r:untrusted_app";
}
```

另一套来自 OPPO 原生库：通过子进程执行 `getenforce`，读取当前 SELinux 的强制模式。

```
stream = popen("getenforce", "r");
if (!stream) {
    // false
} else {
    while (!feof(stream)) {
        if (fgets(buf, 128, stream))
            strcat(buffer, buf);
    }
    pclose(stream);

    if (strstr(buffer, "Permissive")
            || strstr(buffer, "Disabled")) {
        // selinux.result = true
        // 写 detail
    } else {
        // selinux.result = false
    }
}
```

从风控视角看，两套 SELinux 检测分别关注域隔离完整性与 SELinux 强制模式，通常会与 Root、Hook、调试等标签一起构成系统完整性画像。

设备层检测整体可以概括为：以静态特征匹配为主，把系统属性、文件路径、类名、端口、进程状态、SELinux 域等信息转化为端侧风险标签。它的优势是成本低、覆盖广，适合作为前置过滤；缺点是单点特征一旦被针对性修改就容易失效。因此设备层检测更像第一道门禁，最终风险判断仍然依赖服务端的行为分析。

## 二、行为风控监测点分析

参数逆向完毕后，接下来是脚本完善与对抗迭代。协议逆向解决“请求能不能构造出来”，行为风控解决“这些数据放在一起像不像真实用户产生的”。以下结合抓包结果与社区中的封号反馈，分析可能触发服务端风控的几个关键点。

### 1. 不同设备登录：设备指纹与账号—设备关联

社区中有用户反馈，换设备登录后账号被封。从风控视角看，这通常对应**账号—设备关联**策略：账号长期绑定某一设备指纹，一旦发生跨设备迁移，并且行为模式同步变化，就可能触发设备风险评分或强规则。

在这个 App 的逆向分析中，`uniqueCode` 是一个稳定的设备指纹字段。从代码与抓包结果推测，它由本地设备标识拼接后经 MD5 生成（如 android_id、oaid 一类原始标识）；抓包中只出现 `uniqueCode`，没有出现原始字段，因此后端很可能把它作为设备唯一性识别的重要依据。

应对思路上，我把 `uniqueCode` 固定下来，避免每次请求随机生成；同时把 `brand`、`model` 等设备画像字段写入配置，使用真实设备信息保持整体一致。

不过从对抗角度看，固定唯一指纹只是避免“账号—设备”关系频繁跳变。如果多个账号共用同一个 `uniqueCode` 或同一套设备画像，也容易在设备维度形成**设备聚类**风险，所以仍需控制账号、设备、IP 之间的关联结构。

![](./images/15.webp)

### 2. 频繁登录与会话保持

公开反馈中没有看到因频繁登录被封的明确案例，但登录行为本身会进入风控的会话特征：登录频率、token 刷新频率、登录设备/IP/时间分布、会话持续时长、登录失败次数等。

为此，我参考 Android 客户端的行为方式：首次登录后把 `refresh_token` 写入本地 txt；后续直接读取 token 登录，同时保留完整的登录函数，在 token 失效时自动回退重新登录。这样做的本质是提高**会话粘性**，减少不必要的登录请求，避免触发登录频控或产生异常的会话序列。

![](./images/16.webp)

### 3. 端侧风险字段上报

App 中 hook、SELinux、root、开发者模式、debug 等检测结果，最终都会转化为端侧风险标签上报。构造跑步上报包时，我们将这些字段置为 `false` 或正常值。

但从风控视角看，端侧字段只是“客户端自己上报的风险标签”，并不是最终裁决结果。服务端还会结合设备画像、账号历史行为、登录会话、轨迹序列、参数联合分布、时间线和网络环境进行交叉验证。因此，把端侧字段全部改掉只能消除显性风险标签，真正决定放行与否的，仍然是服务端的行为风控模型与策略引擎。

![](./images/17.webp)

### 4. 轨迹高度相似：时空序列与行为基线

这是整个项目中最难处理、也最能体现行为风控思路的部分。服务端完全可能通过轨迹相似度、轨迹聚类、序列建模、路网匹配等方式识别“固定路线 + 随机扰动”的脚本轨迹：当账号次数足够多、样本足够大时，重复出现相似轨迹就很容易被聚成一类，形成**轨迹高度相似风险**。

这也是为什么轨迹问题比单纯伪造经纬度麻烦得多——这个 App 收集的远不止坐标。

![](./images/18.webp)

从抓包内容看，每个轨迹点包含的字段大致如下（字段含义是结合上下文推测的，并非服务端定义）：

{“a”: “纬度”, “c”: “计时秒数”, “e”: “累计步数”, “i”: “是否结尾冻结点”, “l”: “信号等级”, “o”: “经度”, “s”: “速度m/s”, “t”: “时间戳ms”}

真实轨迹是一条**多维时空序列**：位置、时间、速度、步数、定位精度和状态共同组成序列。服务端可能关注的不只是“去了哪里”，而是点与点之间的时间间隔是否合理、速度变化是否连续、步数与距离是否匹配、步频步幅是否符合运动规律、轨迹是否始终位于电子围栏内，以及整条轨迹的形态、速度分布和停留点是否与历史轨迹高度相似。

因此，轨迹模拟的目标不只是“生成一串坐标”，而是构造一条满足运动学与时空约束的行为序列。当时设计的算法主要遵循以下原则：

1. **电子围栏优先**：不超过电子围栏是第一准则；
2. **起点随机**：避免每次起点固定；
3. **方向向中心收缩**：让路线自然回到活动区域中心；
4. **限制转向次数**：转弯、掉头总次数控制在 4 次以内；
5. **经过多轮实测**：让路线整体自然，避免明显机械重复；
6. **保持字段间一致**：速度、步数、距离、时间等参数需要相互吻合，而不是各自独立随机。

关于“穿河、穿楼”等问题，当时没有专门处理，主要出于以下判断：真实 GPS 本身存在漂移，正常跑步也可能出现坐标落入建筑或水体的情况；逐栋楼、逐条河建立电子围栏的成本过高；服务端更可能从轨迹级特征、相似度和异常检测模型入手，不太可能逐点校验建筑级空间关系；同时定位精度高度依赖硬件，坐标偏差可以解释为设备误差。

当然，如果服务端后续接入更强的路网匹配、地图匹配或地理语义校验，这类问题就可能变成新的风险特征。这也体现了行为风控的一个特点：**单个坐标不是强特征，完整序列的整体分布才是强特征**。

#### 轨迹预设模拟（contributed by le0n）

除算法生成外，也可以通过 GPX 预设若干路线，降低随机生成的不确定性，让起点、终点、转弯点和整体形状更可控。在 GPX 上绘制几条预设跑步路线：

![](./images/19.webp)

### 5. 参数相似度

对步数、距离、运动时间做随机化处理，是为了避免多次上传的参数分布过于接近。

从风险控制角度看，不能只做独立随机，还要保持**参数联合分布**的一致性：时间、距离、速度要满足运动学关系；步数与距离要符合步幅规律；轨迹点速度与整体平均速度要相互对应；每次上传的参数不能总是落在同一个窄区间。如果每个参数单独随机，但组合起来不符合真实跑步规律，反而会产生新的异常特征。因此，随机化应该在合理可行域内进行，而不是简单乱填。

![](./images/20.webp)

### 6. 时间不合理+埋点上报

这个点看起来风险不算大，但保险起见还是做了处理：如果一登录就立刻发送跑步包，时间线明显不自然。

因此我在上传前加入 `sleep`，让等待时间与跑步时长合理匹配，使整个时间线符合真实用户的行为节律。

从风控视角看，这对应的是**会话生命周期与行为时间线一致性**：

埋点是行为序列分析的重要输入，所以我将整个一启动的包都实现了还原

登录 → 浏览/准备 → 开始运动 → 运动持续 → 结束 → 上传

每个阶段之间的时间间隔都需要合理，不能出现明显的时间压缩、倒序或跳变。

![](./images/21.webp)

### 7. 代理与网络环境

使用 httpx 直连即可，开着代理也能跑通，但建议关闭梯子。

从风控角度看，网络层可能关注：出口 IP、ASN、IP 归属地、代理/VPN 标记、IP 地理位置与 GPS 位置是否一致、TLS 指纹、请求指纹，以及请求时间与网络时延是否异常。不过从实际测试看，开着代理也能正常请求，说明当前网络层校验可能不是核心竞争力；保持直连、关闭全局代理仍然可以降低额外的网络环境风险标签。

# 总结

回头看，这次分析的核心并不在绕过某一个单点检测，而在于让“设备—登录—定位—轨迹—参数—时间”这条链路彼此自洽。

很多时候，困难其实并不在于协议逆向和环境检测，**而在于行为检测**。前两者解决的是“请求能不能构造、环境能不能过”，行为检测解决的却是“这些数据放在一起像不像一个真实用户产生的”。以跑步记录为例，轨迹点只是表面结果，后端真正看的是点与点之间的时间间隔、速度变化、步频步数、距离累计、定位精度与电子围栏之间的关系，以及一次完整运动从登录、开始、暂停到结束的时间线是否自然。单个字段都可以伪造，但要让几百个点、几十分钟的过程在统计上同时成立，难度远高于改几个布尔值。

也正因如此，本地检测更像是门槛，行为检测才是真正决定成败的地方：前者靠特征，后者靠数据之间的互相印证。

从风控体系的视角看，这次遇到的是典型的**纵深防御**结构：

- **端侧风控**：通过 Root、模拟器、Hook、调试、SELinux 等静态特征提高攻击成本，形成第一道风险标签；
- **云端行为风控**：通过设备指纹、账号—设备关联、登录会话、轨迹序列、参数联合分布、时间线和网络环境做交叉验证、异常检测与风险评分；
