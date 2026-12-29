---
title: root原理
author: Jayuyu
blog_name: Reverse
blog_url: https://jayuyu.github.io/
source_url: https://jayuyu.github.io/posts/d735
published_at: '2026-04-15'
archived_at: '2026-12-29'
category: 08-mobile-security
tags: []
summary: https://weishu.me/2021/09/13/what-is-root/?utm_source=chatgpt.com 在传统 Linux 权限体系中，Root 通常指拥有 UID（User ID）为 0 的超级用户身份；在
  Android 上还要结合 capabilities 和 SELinux cont...
license: 版权归原作者所有
content_hash: sha256:3744586516f5487207605835154644b27cdc5d801fc2ce97271e2f15e5225423
---

> **原文标题**：root原理
> **作者 / 博客**：Jayuyu（[Reverse](https://jayuyu.github.io/)）
> **原文链接**：<https://jayuyu.github.io/posts/d735>
> **发布日期**：2026-04-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

<https://weishu.me/2021/09/13/what-is-root/?utm_source=chatgpt.com>

在传统 Linux 权限体系中，Root 通常指拥有 UID（User ID）为 0 的超级用户身份；在 Android 上还要结合 capabilities 和 SELinux context 才能判断实际权限。

获取 Root 权限后，进程通常能够借助相应的 Linux Capabilities 突破传统自主访问控制（DAC）的限制，对 Android 系统中的文件、进程、设备节点等资源进行高权限操作。

这里注意，Linux 权限检查主要使用 Capabilities，但内核仍保留部分 UID 0 的特殊处理，例如 root 执行文件时的能力继承规则。Capabilities 把传统 root 权限拆成更细粒度，使进程可以只持有部分能力，降低过度授权风险。

![](./images/01.webp)

然而，Root 权限并不意味着拥有整个设备的最高控制权。一方面，普通 Root 进程仍然受到 SELinux 强制访问控制策略的约束；Magisk 则通过 permissive 的 magisk 域让自身 root 进程绕过实际强制检查，但全局 SELinux 仍可保持 Enforcing。另一方面，其权限范围主要局限于** Android 所运行的普通执行环境（REE，Rich Execution Environment）。**

TEE通常基于 ARM TrustZone 等**硬件安全机制**实现，具有独立的运行环境、内存区域和可信操作系统，与 Android 所处的普通执行环境形成硬件级别的安全隔离。

因此，即使获得 Android 的 Root 权限，也无法直接读取 TEE 的受保护内存、内部数据或安全密钥，只能通过预定义的通信接口请求 TEE 提供相应的安全服务。

**bootloader**

Bootloader 解锁属于**设备启动安全机制层面**的概念，与操作系统内部的 Root 权限属于不同的安全层级。

Android 通过 AVB（Android Verified Boot）建立从硬件信任根、Bootloader 到操作系统镜像的启动信任链，对 `boot`、`init_boot`、`system`、`vendor` 等受保护分区进行完整性与真实性验证。

当 Bootloader 处于锁定状态时，设备通常不允许启动未通过信任链验证的操作系统镜像。

而解锁 Bootloader 后，设备允许在一定范围内刷入和启动非原厂签名的系统镜像，例如第三方 ROM、自定义内核或经过修改的启动镜像。

需要注意的是，Bootloader 解锁并不意味着所有签名验证机制都被彻底关闭，而是意味着设备不再强制要求操作系统镜像必须通过原有信任根的验证才能启动。部分底层固件及安全组件仍然可能受到独立的签名验证机制保护。

![](./images/02.webp)

随着 Android 安全架构的不断演进，其权限管理机制逐渐从传统的 Linux 自主访问控制，发展为 DAC + MAC 并行的多层访问控制体系，从而实现更加细粒度的权限划分与进程隔离。

# DAC（自主访问控制）

DAC 是 Linux 传统的访问控制机制，主要依据进程的用户身份、所属用户组以及目标资源的权限属性来决定是否允许访问。

以文件系统为例，每个文件或目录均具有以下权限属性：

- Owner：所有者
- Group：所属用户组
- Others：其他用户
- Read（r）：读取权限
- Write（w）：写入权限
- Execute（x）：执行权限

DAC 的特点是资源所有者在**一定权限范围内可以自主调整资源的访问权限**，例如通过 `chmod`、`chown` 等方式修改文件权限及归属关系。

然而，传统 DAC 主要依赖用户身份与资源权限属性，难以针对不同进程的职责、运行环境及具体操作行为实施统一且细粒度的安全约束。同时，拥有相应 Capabilities 的 Root 进程能够绕过部分 DAC 限制，因此仅依赖 DAC 难以满足 Android 对最小权限原则和纵深防御的安全需求。

```
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 68248 /usr/bin/passwd
```

比如这个其中，所有者权限中的 `s` 表示该文件设置了 SUID。当普通用户执行 `passwd` 时，在 SUID 正常生效的情况下，进程的有效用户 ID（EUID）将变为文件所有者的 UID，即 0（root），而真实用户 ID（RUID）保持不变，从而使程序能够在通过内部授权检查后，修改普通用户无法直接写入的 `/etc/shadow` 文件。

比如

```
$ ls -l /data/data/com.example/notes.txt
-rw-r----- 1 u0_a100 u0_a100 4096 notes.txt
```

其中，文件所有者和所属组均为 `u0_a100`、权限为 `0640`，表示所有者可读写、所属组成员只读、其他用户无权限，访问进程会依次匹配 Owner、Group 或 Others 权限，因此不属于该组的 `u0_a101` 无法读取该文件，而拥有 `CAP_DAC_OVERRIDE` 的 Root 进程可以绕过这些限制；此外，SUID 等特殊权限还能使程序以文件所有者的有效身份运行，但由于 DAC 仍存在权限粗粒度、Root 可绕过等局限，Android 还通过 SELinux MAC 对进程访问行为进行进一步约束。

# MAC（强制访问控制）

所谓**强制访问控制**，就是每当主体(通常是进程）尝试访问对象（文件）时，都会由操作系统内核强制施行授权规则，由这些特殊的规则来决定是否授予权限；这些规则是独立于文件权限码之外的，因此，即使某个用户（如 root）是某个文件的所有者，通过这些额外的规则，可以让这个用户无法对这个文件执行某些操作

Android 在 DAC 的基础上引入了 SELinux（Security-Enhanced Linux），以实现强制访问控制。

与 DAC 不同，MAC 不仅依据进程的 UID 或 GID 判断访问权限，而是通过安全上下文（Security Context）对访问主体和目标资源进行标记，并根据预先定义的安全策略决定是否允许特定访问行为。

在 SELinux 中，进程通常具有对应的安全域（Domain），而文件、设备节点、Socket 等资源则具有对应的安全类型（Type）。

例如：

| **进程或组件** | **SELinux Domain** |
| --- | --- |
| 普通第三方应用 | `untrusted_app`  及其变体 |
| Zygote 进程 | `zygote` |
| Android 系统服务进程 | `system_server` |
| 系统初始化进程 | `init` |
| ADB Shell 进程 | `shell` |

SELinux 的权限判定主要涉及四个维度：

- Source：发起访问的主体所属安全域。
- Target：被访问资源的安全类型。
- Class：资源类别，例如文件、目录、Socket、Binder。
- Permission：具体操作权限，例如读取、写入、执行、调用。

其典型策略规则可以表示为：

allow source target:class permissions;

因此，即使两个进程拥有相同的 UID，甚至都拥有 Root 权限，只要其所属的 SELinux 安全域不同，它们能够访问的资源及执行的操作也可能完全不同。

在 SELinux Enforcing 模式下，访问行为必须符合相应的安全策略，否则即使 DAC 层允许访问，SELinux 仍然可以拒绝该操作

![](./images/03.webp)

# Magisk

**magisk的root过程：**

magiskd 是常驻的 uid=0 进程。magiskinit 在启动早期修改 init.rc 和 SELinux policy 后 exec 原始 init；Android init 在 post-fs-data 阶段执行 magisk –post-fs-data，这个临时客户端再通过二次 fork 创建 magiskd。普通 shell 想获取 root 时执行 su，su 只是客户端，它通过 socket 把 SuRequest 发给 magiskd；magiskd 根据 socket 对端凭证里的请求方 UID 查询授权策略（Allow / Restrict / Deny），允许时才 fork 出继承其 UID、capabilities 和 SELinux 域的 root 子进程。请求方 App 本身不会被提权。

![](./images/04.webp)

## 挂载

挂载是非常重要的一个概念，是实现systemless的重要方案，**本身的目的是将一个文件系统**** ****或者已有的文件目录，关联到指定路径，使进程通过路径访问对应的内容**

举一个例子，我们要开发一个修改安卓系统字体的模块

原始字体在一下目录

```cpp
/system/fonts/Roboto-Regular.ttf
```

可以看到是在system里面，而system分区是只读的，我们无法直接修改，我们写一个一个模块放在

```cpp
/data/adb/modules/myfont/system/fonts/Roboto-Regular.ttf
```

但是这样没有用，因为安卓系统依然会去原路径读系统的字体，所以才需要有挂载

![](./images/05.webp)

而这个过程，我们没有修改system分区，这就叫systemless，这个动作叫挂载

## 分区

就是在同一块存储空间里，按用途切出来的一段段连续区域，系统启动时候按名字去挂载到某一个目录

记录每一个分区的位置就是GPT（ GUID Partition Table ）

常见的分区：

**boot**分区通常放 Linux 内核；Android 12+ 的 GKI 设备可能把 generic ramdisk 放在 **init_boot**，把 vendor ramdisk 放在 **vendor_boot**。

**ramdisk**就是讲RAM模拟为硬盘的技术，由于读取写入都在内存中，所以速度非常快

**recovery**（老机型常见；新机型可能没有独立分区）恢复模式的系统环境。新机型常把 recovery 的 ramdisk 合并进 boot

**vbmeta**（以及 vbmeta_system / vbmeta_vendor 等，视机型而定）AVB 验证启动的“校验/签名元数据”。它决定哪些分区是否允许被验证、校验链怎么走。

**system**Android 框架与系统核心文件（/system）。你看到的系统 app、framework、/system/bin 等大多在这里。

**userdata**（挂载成 /data）你的应用、应用数据、系统设置、媒体文件（大多在 /data/media/0）都在这里。恢复出厂设置主要就是清这里

## root原理

### 大致流程

Magisk 会先 patch 启动镜像中的 ramdisk（boot、init_boot 或 vendor_boot，视设备而定）

```
./magiskboot cpio $RAMDISK \
    "add 0750 init magiskinit" \
    "mkdir 0750 overlay.d" \
    "mkdir 0750 overlay.d/sbin" \
    "add 0644 overlay.d/sbin/magisk.xz magisk.xz" \
    "add 0644 overlay.d/sbin/init-ld.xz init-ld.xz" \
    "patch" \
    "$SKIP_BACKUP backup ramdisk.cpio.orig" \
    "mkdir 000 .backup" \
    "add 000 .backup/.magisk config"
```

这里首先将magiskinit替换init ，接管启动阶段的代码执行权，并且创建了overlay.d是准备启动阶段的覆盖文件，overlay.d/sbin是准备magisk运行的二进制资源

之所以会替换这个magiskinit，是因为它是用户态的第一个进程，并且拥有root权限

```
// Linux Kernel 控制流示意

kernel_init()
{
    // Finish kernel initialization

    run_init_process("/init");
}
```

```
if getpid() == 1 {
    MagiskInit::new(argv).start().log_ok();
}
```

这个判断pid==1就启动magiskinit，因为init的pid=1，uid=0

```rust
fn start(&mut self) -> LoggedResult<()> {
    ...
    let argv1 = unsafe { *self.argv.offset(1) };

if !argv1.is_null() && unsafe { CStr::from_ptr(argv1) == c"selinux_setup" } {
    self.second_stage();              // 2SI：第二阶段 init
} else if self.config.skip_initramfs {
    self.legacy_system_as_root();     // 旧版 SAR
} else if unsafe {
    CStr::from_ptr(self.config.boot_mode.as_ptr()) == c"charger"
} {
    self.recovery_or_charger();
} else if self.config.force_normal_boot {
    self.first_stage();               // 第一阶段 init
} else if cstr!("/sbin/recovery").exists()
    || cstr!("/system/bin/recovery").exists()
{
    self.recovery_or_charger();
} else if self.check_two_stage() {
    self.first_stage();               // 2SI 第一阶段
} else {
    self.rootfs();
}

    self.exec_init();                     // exec 原始 init
Ok(())
}
```

真正启用 Magisk 的路径最终会走到 patch_rw_root() 或 patch_ro_root()；first_stage 只负责安排二阶段接管，recovery/charger 会恢复原始 init，不启用 Magisk。

`patch_rc_scripts()` 会先读取原始 `init.rc`，在内存中生成一份“原内容 + Magisk 追加内容”的新 `init.rc`，再把这份新内容写到 init 之后会读取的路径。系统只读时，写入 `$MAGISKTMP/.magisk/rootdir/...` 这份临时替换文件，随后用 bind mount 覆盖原路径；当前 rootfs 可写时，就直接替换 `/init.rc`。

这里面修改 init.rc，之后 Android init 会在 post-fs-data 阶段启动 magisk –post-fs-data 临时客户端，这个客户端再通过 connect_daemon 二次 fork 创建 magiskd。因为 init.rc 就是 init 的配置文件，init 启动会解析它，而这个已经被 patch 过，所以可以让 init 自己执行启动 Magisk 的命令。

```
pub fn inject_magisk_rc(fd: RawFd, tmp_dir: &Utf8CStr) {
    debug!("Injecting magisk rc");

    let mut file = unsafe { File::from_raw_fd(fd) };

    write!(
        file,
        r#"
on post-fs-data
    exec {0} 0 0 -- {1}/magisk --post-fs-data

on property:vold.decrypt=trigger_restart_framework
    exec {0} 0 0 -- {1}/magisk --service

on nonencrypted
    exec {0} 0 0 -- {1}/magisk --service

on property:sys.boot_completed=1
    exec {0} 0 0 -- {1}/magisk --boot-complete
"#,
        "u:r:magisk:s0", tmp_dir
    )
    .ok();

    mem::forget(file)
}
```

注意看

```cpp
exec u:r:magisk:s0 0 0 -- /sbin/magisk --post-fs-data
```

这里 rc 使用的是 /sbin/magisk，它由 Magisk tmpfs 提供；系统只读时，真正需要 bind mount 到原路径的是上一步修改后的 init.rc。

mount_overlay(“/“) 会遍历 $MAGISKTMP/.magisk/rootdir 下的替换文件，逐个 bind mount 到对应的真实路径。关键操作在 init/rootdir.rs：

```
if dest.exists() {
    if e.is_dir() {
        self.mount_impl(&src, &dest, mount_list)?;
    } else {
        clone_attr(&dest, &src)?;
        dest.get_secontext(&mut con)?;
        src.bind_mount_to(&dest, false)?;
        ...
    }
}
```

系统只读时，原 /system 文件内容不变，init 打开 /system/etc/init/hw/init.rc 时，读到的是后挂载上去的 Magisk 版本。

这个操作

```
magiskinit（PID 1）
    ├─ patch_rc_scripts()      # 生成修改后的 rc
    ├─ handle_sepolicy()       # 向策略加入 magisk 域
    ├─ mount_overlay("/")      # 用 bind mount 覆盖 /system 下的 rc
    └─ exec_init()             # exec 原始 Android init
                                   ↓
Android init 启动
    └─ 读取 /system/etc/init/hw/init.rc
         └─ 读到的是 Magisk 生成的那份
              └─ 解析 on post-fs-data 块
                   └─ 事件触发时执行 exec magisk --post-fs-data
```

这个 exec 命令启动的临时客户端通过二次 fork 创建 magiskd 守护进程

```
magisk --post-fs-data
   │ fork
   ▼
第一次子进程
   │ fork
   ▼
magiskd（最终子进程，被 init 收养）
```

这个临时客户端把请求交给 magiskd 后，magiskd 的 post_fs_data() 还会

```
1. 确认 /data/adb 存在
2. 清理 su 访问记录
3. 初始化 Magisk 环境，准备 busybox 等
4. 检查安全模式
5. 执行 /data/adb/post-fs-data.d 下的脚本
6. 读取 Zygisk 配置
7. 初始化 denylist
8. handle_modules()：挂载模块，执行模块的 post-fs-data.sh
9. 清理旧挂载
```

注意，magisk 域不是此时才修改的：启动早期 magiskinit 的 handle_sepolicy 已经通过下面的 magisk_rules 创建该域；Android init 执行上面的 exec 时通过 setexeccon 让子进程进入该域。

```rust
impl SePolicy {
    pub fn magisk_rules(&mut self) {
        ...
        rules! {
            use self;

            type_(proc, ["domain"]);
            typeattribute([proc], ["mlstrustedsubject", "netdomain", "appdomain"]);
            type_(file, ["file_type"]);
            typeattribute([file], ["mlstrustedobject"]);
            type_(log, ["file_type"]);
            typeattribute([log], ["mlstrustedobject"]);

            // Make our root domain unconstrained
            allow([proc], [
                "fs_type", "dev_type", "file_type", "domain",
                "service_manager_type", "hwservice_manager_type", "vndservice_manager_type",
                "port_type", "node_type", "property_type"
            ], all, all);

            // Just in case, make the domain permissive
            permissive([proc]);

            ...
            // Let init transit to SEPOL_PROC_DOMAIN
            allow(["kernel"], ["kernel"], ["process"], ["setcurrent"]);
            allow(["kernel"], [proc], ["process"], ["dyntransition"]);

            // Let init run stuffs
            allow(["init"], [proc], ["process"], all);
        }
    }
}
```

这里把 `magisk` 域设置为 permissive。注意这不等同于关闭 SELinux，全局 `getenforce` 通常还是 `Enforcing`，只是 `magisk` 域不执行强制访问控制。

总的来说，magiskinit会在init之前修改 init 会读取的 rc 文件，以及修改 SELinux policy。好让后面init会启动–post-fs-data

总结一遍

```
控制流：
kernel
  → magiskinit
  → exec 原始 Android init
  → post-fs-data 的 exec
  → magisk --post-fs-data
  → 二次 fork
  → magiskd

SELinux：
magiskinit 修改 policy（创建 magisk 域）
  → Android init 在 exec 时 setexeccon("u:r:magisk:s0")
  → magisk --post-fs-data 进入 magisk 域
  → magiskd 继承该域
```

### 执行su

当一个普通 App 执行 su 命令时，su 客户端通过 socket 向 magiskd 发送请求。magiskd 已从启动链继承了 uid=0、capabilities 和 magisk 域；它从 socket 对端凭证取得请求方 UID，按该 UID 查询授权策略：Allow 放行，Restrict 放行但要求 drop_cap，Deny 拒绝。允许时才 fork，子进程继承 magiskd 的凭证，再进入 exec_root_shell。

```
owned_fd fd = connect_daemon(RequestCode::SUPERUSER);
if (fd < 0) exit(1);

req.write_to_fd(fd);
```

```rust
pub fn su_daemon_handler(
    &self,
    mut client: UnixStream,
    cred: UCred,
) {
    let Ok(mut req) = client.read_decodable::<SuRequest>() else {
        client.write_pod(&SuPolicy::Deny.repr).ok();
        return;
    };

    // 根据请求方真实 UID 查询授权
    let info = self.get_su_info(cred.uid as i32);

    self.notify_app(&cred, &info, &req);

    match info.settings.policy {
        SuPolicy::Allow => {}
        SuPolicy::Restrict => {
            req.drop_cap = true;
        }
        _ => {
            client.write_pod(&SuPolicy::Deny.repr).ok();
            return;
        }
    }

    // 由特权守护进程创建子进程
    let child = unsafe { libc::fork() };

    match child {
        0 => {
            exit_on_error(true);
            client.write_pod(&0).ok();

            exec_root_shell(
                client.into_raw_fd(),
                cred.pid.unwrap_or(-1),
                &mut req,
                info.cfg.mnt_ns,
            );
        }
        n if n > 0 => {
            let mut status = 0;

            let result = unsafe {
                libc::waitpid(n, &mut status, 0)
            };

            let code = if result > 0 {
                libc::WEXITSTATUS(status)
            } else {
                -1
            };

            client.write_pod(&code).ok();
        }
        _ => return,
    }
}
```

上面的代码是 magiskd 收到 su 请求后的过程。它先按请求方 UID 查询授权策略（Allow / Restrict / Deny），允许后才 fork。magiskd 的 uid=0、capabilities 和 magisk 域来自启动链继承，fork 出的子进程直接继承这些凭证，这正是 Magisk root 的核心。

### 总结

Magisk 不直接启动 magiskd。

magiskinit 在启动早期修改 init 会读取的 rc，并把 magisk 域及权限规则写入 SELinux policy，然后 execve(“/init”)，让原始 Android init 接管 PID 1。

Android init 在 post-fs-data 阶段解析注入的 rc：

```cpp
exec u:r:magisk:s0 0 0 -- /sbin/magisk --post-fs-data //这里的/sbin/magisk是已经被挂载的magsik的文件
```

子进程在 execv() 前通过 setexeccon(“u:r:magisk:s0”) 进入 magisk 域。该进程是临时客户端，它通过二次 fork 创建常驻的 magiskd，并把 post-fs-data 阶段的请求交给它。

magiskd 从这条 root 启动链继承 UID 0、capabilities 和 magisk 域。模块挂载、post-fs-data.d 脚本、Zygisk 配置、denylist 初始化等由 magiskd 的 post_fs_data() 完成。

普通 App 执行 su 时，su 客户端通过 socket 把请求发给 magiskd。magiskd 根据请求方 UID 查询授权策略：授权通过后 magiskd 调用 fork()，**子进程直接继承它的 UID 0、capabilities 和 magisk 域**；随后 exec_root_shell() 完成文件描述符、命名空间、可选 context、可选降权和目标 UID 处理，最后 exec Shell。请求方 App 本身没有被提权。

因此，su 阶段的关键是：**root 权限早已存在于 magiskd，su 只是经过授权后让 magiskd fork 出一个继承其凭证的 root 子进程**

## zygisk/Riru注入

一个正常app被zygote加载的流程如下

```
system_server 请求 Zygote 启动某个 App 进程
    ↓
Zygote 收到进程参数：uid、gid、gids、SELinux info、包名、进程名等
    ↓
Zygote 调用 Zygote.nativeForkAndSpecialize()
    ↓
native 层执行 fork()
    ↓
子进程执行 specialization：
    setgroups / setresgid / setresuid
    capabilities
    SELinux context
    mount namespace
    rlimits
    调度策略等
    ↓
父进程把子进程 pid 返回 system_server
    ↓
子进程已经变成目标 App 的沙箱进程
    ↓
子进程继续 ZygoteInit / ART / ActivityThread.main，真正运行 App
```

可以看到，这个流程里面最好的一个函数就是specialization。因为app刚fork出来，还是zygote的权限。

```
阶段一：注入 Zygote
安装一个 Zygisk 加载器，让 Zygote 启动时执行我们的代码，并劫持
nativeForkAndSpecialize、nativeForkSystemServer、nativeSpecializeAppProcess。

阶段二：加载模块
Zygote fork 出 App / system_server 后，在真正完成进程隔离之前，
把 Zygisk 模块的 .so 加载到这个子进程，并调用 preAppSpecialize；
原始 specialization 完成后才调用 postAppSpecialize。
```

接下来讲一下magisk的模块如何加载的

首先会在post-fs-data阶段设置native bridge

```
const NBPROP: &Utf8CStr = cstr!("ro.dalvik.vm.native.bridge");

pub fn set_prop(&mut self) {
    if !self.lib_name.is_empty() {
        return;
    }

    let orig = get_prop(NBPROP);

    self.lib_name = if orig.is_empty() || orig == "0" {
        ZYGISKLDR.to_string()
    } else {
        ZYGISKLDR.to_string() + &orig
    };

    set_prop(NBPROP, Utf8CStr::from_string(&mut self.lib_name));
}
```

然后由于magisk的模块挂载，magisk将自己的二进制挂载到了

```
/system/lib/libzygisk.so
/system/lib64/libzygisk.so
```

这个native bridge属性是用于给x架构翻译arm架构用的so，所以他的时机会特别早，由于我们注入了这个so，所以接下来会进行

```
Zygote 读取 ro.dalvik.vm.native.bridge
    ↓
调用 LoadNativeBridge()
    ↓
dlopen("libzygisk.so")
    ↓
找到 NativeBridgeItf
    ↓
调用 NativeBridgeItf.isCompatibleWith
    ↓
执行 hook_entry()
    ↓
返回 false
```

这里返回了false，按理说这个表示不兼容，接下来AOSP 会尝试 dlclose 卸载它。但是zygisk已经hook了dlclose

```
DCL_HOOK_FUNC(static int, dlclose, void *handle) {
    if (!g_hook->self_handle) {
        ZLOGV("dlclose zygisk_loader\n");
        g_hook->post_native_bridge_load(handle);
    }
    return 0;
}
```

这里就不让zygisk去dlclose

并且zygisk还hook了以下函数

```
void HookContext::hook_plt() {
    ...
    PLT_HOOK_REGISTER(native_bridge_dev, native_bridge_inode, dlclose);

    PLT_HOOK_REGISTER(android_runtime_dev, android_runtime_inode, fork);
    PLT_HOOK_REGISTER(android_runtime_dev, android_runtime_inode, unshare);
    PLT_HOOK_REGISTER(android_runtime_dev, android_runtime_inode,
                      selinux_android_setcontext);
    PLT_HOOK_REGISTER(android_runtime_dev, android_runtime_inode, strdup);
    PLT_HOOK_REGISTER_SYM(android_runtime_dev, android_runtime_inode,
                          "__android_log_close",
                          android_log_close);

    if (!lsplt::CommitHook())
        ZLOGE("plt_hook failed\n");
}
```

各自作用是

```
dlclose
    防止 Zygisk 被卸载，并处理原始 Native Bridge

fork
    Zygisk 自己先 fork 并缓存 pid；原始方法内部的 fork 被 hook 成返回这个缓存 pid，避免真的再 fork 一次

unshare
    应用进入私有 mount namespace 时，处理 denylist 的卸载

selinux_android_setcontext
    在 App 切换 SELinux context 前预取 logd fd；实际关闭由 __android_log_close hook 处理

strdup
    用 ZygoteInit 字符串出现的时机安装 Zygote JNI hooks

__android_log_close
    清理 Zygisk 自己持有的 logd fd
```

其中关键的是

```
Zygote.nativeForkAndSpecialize()
    ↓
Zygisk wrapper
    ↓
pre 阶段
    ↓
原始 Zygote 方法
    ↓
post 阶段
```

就是这个 nativeForkAndSpecialize，它是 fork 子进程并完成 specialization 的函数。之所以选择 hook 这个函数，是因为 Zygisk 在 fork_pre 中完成 fork 后、原始 specialization 执行前，可以加载 Zygisk 模块并调用 onLoad、preAppSpecialize；此时子进程还有 Zygote 权限。

```cpp
void ZygiskContext::nativeForkAndSpecialize_pre() {
    process = env->GetStringUTFChars(args.app->nice_name, nullptr);
    ZLOGV("pre  forkAndSpecialize [%s]\n", process);
    flags |= APP_FORK_AND_SPECIALIZE;

    fork_pre();

    if (is_child()) {
        app_specialize_pre();
    }

    sanitize_fds();
}
```

fork_pre：

```cpp
void ZygiskContext::fork_pre() {
    // Do our own fork before loading any 3rd party code
    // First block SIGCHLD, unblock after original fork is done
    sigmask(SIG_BLOCK, SIGCHLD);
    pid = old_fork();

    if (!is_child())
        return;

    // Record all open fds
    ...
        }
```

这里Zygisk 先自己调用一次 fork，然后子进程才去加载模块。

这里因为zygisk肯定会去判断当前fork的进程是什么，才会去选择性的加载模块

```cpp
int ZygiskContext::get_module_info(int uid, rust::Vec<int> &fds) {
    if (int fd = zygisk_request(+ZygiskRequest::GetInfo); fd >= 0) {
        write_int(fd, uid);
        write_string(fd, process);
        #ifdef __LP64__
        write_any<bool>(fd, true);
        #else
        write_any<bool>(fd, false);
        #endif
        xxread(fd, &info_flags, sizeof(info_flags));

        if (zygisk_should_load_module(info_flags)) {
            fds = recv_fds(fd);
        }
        return fd;
    }
    return -1;
}
```

子进程把 uid、进程名和是否 64 位发给 magiskd。magiskd 检查 denylist、denylist 是否启用以及该进程是否为 Magisk App，并把判断结果作为 flags 返回；只有允许加载时，才把各模块的 fd 发下来。子进程用 android_dlopen_ext 直接从 fd 加载模块，找到 zygisk_module_entry，调用 onLoad 和 preAppSpecialize。随后原始 nativeForkAndSpecialize 继续完成 App 的 uid、gid 和 SELinux 等 specialization；它内部的 fork 被 Zygisk 的 hook 改成返回已经缓存好的 pid，不会真的再 fork 一次。最后调用 postAppSpecialize，模块按需卸载，Zygisk 恢复自身 hook 并准备退出 App 进程

总体流程

```
magiskd / post-fs-data
    ├─ set_prop()
    │    ro.dalvik.vm.native.bridge = libzygisk.so
    ├─ inject_zygisk_bins()
    │    把 magisk 二进制挂到 /system/lib(64)/libzygisk.so
    └─ collect_modules()
         打开模块 zygisk/<abi>.so，保存 fd / memfd

Zygote 启动
    ├─ LoadNativeBridge()
    ├─ dlopen libzygisk.so
    ├─ NativeBridgeItf.isCompatibleWith()
    │    ├─ hook_entry()
    │    └─ return false
    ├─ dlclose hook 拦截卸载
    ├─ hook_plt():
    │    dlclose / fork / unshare / strdup /
    │    selinux_android_setcontext / __android_log_close
    └─ strdup("...ZygoteInit...")
         └─ hook_zygote_jni()
              └─ 替换 nativeForkAndSpecialize
                  nativeForkSystemServer
                  nativeSpecializeAppProcess

App fork
    ├─ wrapper pre
    │    ├─ fork_pre(): Zygisk 自己 old_fork()
    │    └─ 子进程 app_specialize_pre()
    │         ├─ 向 magiskd 查询 flags 和模块 fd
    │         ├─ 检查 denylist / Magisk App
    │         ├─ android_dlopen_ext(fd)
    │         ├─ dlsym("zygisk_module_entry")
    │         ├─ onLoad(api, env)
    │         └─ preAppSpecialize(args)
    ├─ 原始 nativeForkAndSpecialize()
    │    └─ 内部 fork hook 返回已创建的 pid
    └─ wrapper post
         ├─ postAppSpecialize(args)
         └─ tryUnload()

system_server 同理，只是回调变成
preServerSpecialize / postServerSpecialize。
```

riru区别

```
Zygisk:
    Zygote 里只放加载器和 hooks
    App 子进程创建后，才把模块加载进去
    每个 App 可以按 uid / 进程名 / denylist 决定加载哪些模块

Riru:
    Zygote 里就把所有 Riru 模块加载好
    App 通过 fork 继承
    然后在 forkAndSpecialize 前后执行模块回调
    最后再尝试卸载
```

一句话是Riru 先把 libriru.so 和所有启用的 Riru 模块加载进 Zygote，之后 App 子进程通过 fork 直接继承这些已加载的模块，只在 specialization 前后执行 pre/post 回调，并在子进程里按需卸载

# KernelSU原理

## LKM/GKI

LKM不会替换设备原有内核，是使用可加载内核模块的方式加载到设备内核中

KernelSU 的 GKI 安装方式会用带 KernelSU 的 GKI 内核镜像替换 boot 中的 kernel；GKI 本身是通用内核镜像规范，不是一种刷机模式，LKM 方式则不替换内核。

![](./images/06.webp)

## busybox

BusyBox 是一个运行在用户态的多功能 ELF 可执行程序，它将 `ls`、`cat`、`mount`、`sh`、`insmod` 等大量 Linux 命令集成到同一个二进制文件中，通过命令名称或参数调用对应的内部功能函数，再通过 Linux 系统调用完成实际操作；KernelSU 和 Magisk 使用 BusyBox 主要是为了提供统一、独立且不受不同 Android 系统命令差异影响的 Shell 执行环境，但 BusyBox 本身不具备提权能力，其执行权限取决于当前进程的安全凭证（`struct cred`）。

![](./images/07.webp)

## 内核root原理

传统 root 在用户空间运行特权守护进程（如 magiskd），由守护进程 fork 出 root 子进程；内核级 root 则把授权逻辑放进内核，在接口路径上检查请求并修改当前任务凭证。二者不是简单的“用户态/内核态”二分，因为 KernelSU 仍需要用户态 ksud 执行命令。

这里的修改进程凭证，是指修改当前任务的 struct cred（通常先 prepare_creds() 复制、修改后 commit_creds() 替换），并设置对应的 SELinux context。

![](./images/08.webp)

```
struct task_struct {
    pid_t pid;
    pid_t tgid;

    const struct cred *real_cred;
    const struct cred *cred;

    struct mm_struct *mm;
    struct files_struct *files;
    struct nsproxy *nsproxy;

    // 其他成员...
};
```

- `cred`：任务主动访问其他对象时所使用的主观凭证。
- `real_cred`：任务作为被访问对象时所使用的客观凭证。
- `current`：内核中用于获取当前正在执行的任务的机制。

### 大致架构

```
Manager App (Kotlin/Compose)
    │ JNI (ksu.cc) → ioctl([ksu_driver] fd)
    ▼
KernelSU 内核模块
    │ - 系统调用拦截 / 权限提升
    │ - 白名单 / 配置管理
    │ - SELinux 策略操作

ksud (Rust)
    │ ioctl([ksu_driver] fd)
    ▼
KernelSU 内核模块
    │ - CLI 命令分发 / 模块生命周期 / init 事件处理
```

Manager 和 ksud 是两条并列的 ioctl 调用方；Manager 并不通过 ksud 访问内核。Manager 进程的匿名 [ksu_driver] fd 由内核在设置 UID 的 hook 路径中安装。

```
┌─────────────────────────────────────────────────────────────────┐
│ 1. 应用进程（UID=10086）                                         │
│    Runtime.exec("/system/bin/su", "-c", "id")                   │
└────────────────────┬────────────────────────────────────────────┘
                     ↓ execve syscall
┌─────────────────────────────────────────────────────────────────┐
│ 2. 内核 Tracepoint                                              │
│    sys_enter_execve() 触发                                       │
│    → ksu_handle_execve_sucompat()                               │
│      - 检查 UID 10086 是否在白名单                               │
│      - 检测路径为 "/system/bin/su"                               │
│      - 重定向 filename 到 "/data/adb/ksud"                       │
│      - 调用 escape_with_root_profile()                          │
│        * 修改 current->cred->uid = 0                            │
│        * 设置 CAP_FULL_SET                                       │
│        * SELinux context → u:r:su:s0                            │
└────────────────────┬────────────────────────────────────────────┘
                     ↓ 继续 execve
┌─────────────────────────────────────────────────────────────────┐
│ 3. ksud 进程启动（现在 UID=0）                                   │
│    main.rs: 识别 argv[0] = "su"                                 │
│    → 解析 su 参数                                               │
│    → exec shell 或指定命令                                       │
└────────────────────┬────────────────────────────────────────────┘
                     ↓ exec（替换当前进程映像）
┌─────────────────────────────────────────────────────────────────┐
│ 4. Shell 进程（UID=0）                                           │
│    执行 "id" 命令                                                │
│    输出: uid=0(root) gid=0(root) context=u:r:su:s0              │
└─────────────────────────────────────────────────────────────────┘
```

内核不适合直接提供交互式 shell 会话，因此由用户态的 ksud 负责解析 su 参数、执行 shell、运行模块脚本和处理启动事件。ksud 以 root 身份运行，由内核注入的 init 配置按 post-fs-data、services、boot-completed 等阶段调用，不是单一的常驻进程。

### SuperCall

Manager 和 ksud 运行在用户空间。KernelSU 核心运行在内核空间。

两者不能像普通 C 函数一样直接相互调用，所以必须建立通信机制。

Linux 常见的用户态与内核态通信方式包括：

| **方式** | **用途** |
| --- | --- |
| `read/write` | 读写设备或文件 |
| `ioctl` | 发送控制命令 |
| `sysfs` | 暴露内核对象和属性 |
| `procfs` | 暴露进程及系统信息 |
| Netlink | 用户态与内核消息通信 |
| System call | 请求内核功能 |

**文件描述符FD**

![](./images/09.webp)

文件描述符本质是进程文件描述符的索引，对应着struct file对象，这个对象又对应了一组操作函数

linux内核驱动就是通过这种机制和用户空间进行的通信，相当于一个通信的媒介

而匿名fd可以让内核不依赖普通文件系统路径的文件，直接将fd暴露给用户空间

而kernelsu选择的是ioctl

int ioctl(int fd, unsigned long request, …);

这里的ioctl正是需要文件描述符fd

kernelSu采用的是匿名的inode，这样不会在文件系统中留下痕迹，并且无需设备节点/dev/ksu

```
int ksu_install_fd(void)
{
    // 1. 获取未使用的 fd
    fd = get_unused_fd_flags(O_CLOEXEC);

    // 2. 创建匿名 inode，名称为 "[ksu_driver]"
    filp = anon_inode_getfile("[ksu_driver]", &anon_ksu_fops, NULL,
                              O_RDWR | O_CLOEXEC);

    // 3. 安装 fd 到进程
    fd_install(fd, filp);

    return fd;
}
```

### 执行su

首先，一个普通执行su命令之后

子进程会发起execve系统调用，然后EL0切到EL1内核态，而前面说了，kernelsu会在系统调用之中插入代码

注意，这个su之后是fork的子进程，子进程会继承父进程的安全凭证，uid跟父进程一样

```
execve 系统调用
    │
    ▼
Linux 系统调用入口
    │
    ▼
Syscall Tracepoint
    │
    ▼
KernelSU Hook 回调
    │
    ▼
ksu_handle_execve_sucompat()
```

`kernel/sucompat.c:118` - `ksu_handle_execve_sucompat()`

```
int ksu_handle_execve_sucompat(const char __user **filename_user, ...)
{
    char path[32];

    // 1. 检查是否为白名单 UID
    if (!ksu_is_allow_uid_for_current(current_uid().val))
        return 0;

    // 2. 读取要执行的文件路径
    strncpy_from_user_nofault(path, *filename_user, sizeof(path));

    // 3. 检测是否为 "/system/bin/su"
    if (memcmp(path, "/system/bin/su", 15) == 0) {
        pr_info("sys_execve su found\n");

        // 4. 重定向到 ksud
        *filename_user = ksud_user_path();  // "/data/adb/ksud"

        // 5. 立即提权！
        escape_with_root_profile();
    }

    return 0;
}
```

并且会在这里查询白名单，如果在白名单内（也就是在manager里面进行了授权）

```
ksu_is_allow_uid_for_current()
              │
              ▼
       UID 授权判断
              │
              ▼
        Allowlist
```

```
bool allowed_for_su(void)
{
    // Manager 或白名单内的 UID
    return is_manager() || ksu_is_allow_uid_for_current(current_uid().val);
}

bool manager_or_root(void)
{
    return current_uid().val == 0 || is_manager();
}
```

注意，内核是通过当前进程的uid来判断当前是不是在白名单之内，而不是包名

如果不在白名单之内，就不会进行su的重定向，原本的系统调用按照正常的系统路径处理，也就是system/bin/su

就会文件不存在，如果在白名单之内

Linux 的 `struct cred` 具有引用计数，已经发布的凭证对象可能被多个任务共享。

因此，凭证更新通常不是直接把旧对象里的 UID 数字覆盖掉。

而是采用以下模式：

```
准备新凭证
    ↓
配置新凭证
    ↓
提交新凭证
    ↓
当前任务使用新的安全身份
```

```
void escape_with_root_profile(void)
{
    struct cred *cred;
    struct root_profile profile;

    // 1. 准备新的凭证结构（COW - Copy on Write）
    cred = prepare_creds();

    // 2. 获取该 UID 的 root profile 配置
    ksu_get_root_profile(cred->uid.val, &profile);

    // 3. 修改 UID/GID 为 profile 指定值（通常是 0）
    cred->uid.val = profile.uid;
    cred->suid.val = profile.uid;
    cred->euid.val = profile.uid;
    cred->fsuid.val = profile.uid;

    cred->gid.val = profile.gid;
    cred->fsgid.val = profile.gid;
    cred->sgid.val = profile.gid;
    cred->egid.val = profile.gid;

    // 4. 更新 user_struct（进程计数）
    new_user = alloc_uid(cred->uid);
    free_uid(cred->user);
    cred->user = new_user;

    // 5. 设置 capabilities（全权限）
    u64 cap_for_ksud = profile.capabilities.effective | CAP_DAC_READ_SEARCH;
    memcpy(&cred->cap_effective, &cap_for_ksud, sizeof(cred->cap_effective));
    memcpy(&cred->cap_permitted, &profile.capabilities.effective,
           sizeof(cred->cap_permitted));

    // 6. 设置附加组
    setup_groups(&profile, cred);

    // 7. 切换 SELinux domain 到 "u:r:su:s0"
    setup_selinux(profile.selinux_domain, cred);

    // 8. 提交凭证（原子操作）
    commit_creds(cred);

    // 9. 禁用 seccomp 过滤器
    disable_seccomp();

    // 10. 标记所有线程启用 syscall tracepoint
    for_each_thread (p, t) {
        ksu_set_task_tracepoint_flag(t);
    }

    // 11. 设置 mount namespace
    setup_mount_ns(profile.namespaces);
}
```

这样fork的子进程成功有了uid=0的身份，并且配置进程的 Capabilities，并切换进程的 SELinux 安全上下文

任务继续加载 `ksud` 用户态程序，由它负责处理 SU 参数以及执行 Shell

其中Manager是一个用户程序，他如何修改内核的白名单的？这就是前文的supercall机制

```
Manager（用户态）
    │
    ▼
JNI
    │
    ▼
ioctl()：SET_APP_PROFILE
    │
════╪════════════════ 用户态与内核态边界
    ▼
Supercall 命令分发器
    │
    ▼
only_manager()
验证调用者是否为真正的 Manager
    │
    ▼
更新 Allowlist 和 App Profile
```

### newfstatat / faccessat 伪装

因为很多应用进程是通过这两个系统调用检测/system/bin/su是否存在从而判断是否root，所以这里是通过讲/system/bin/su重定向成/system/bin/sh从而绕过检测

```
int ksu_handle_stat(int *dfd, const char __user **filename_user, int *flags)
{
    if (!ksu_is_allow_uid_for_current(current_uid().val))
        return 0;

    char path[32];
    strncpy_from_user_nofault(path, *filename_user, sizeof(path));

    // 将 stat("/system/bin/su") 重定向到 stat("/system/bin/sh")
    if (memcmp(path, "/system/bin/su", 15) == 0) {
        *filename_user = sh_user_path();  // "/system/bin/sh"
    }

    return 0;
}
```

### kprobe

内核模块没有固定的执行上下文：它既可以在系统调用、kprobe、tracepoint 等回调路径中执行，也可以自己创建 kthread、workqueue 或 timer。KernelSU 主要利用 hook 回调路径，但并不是内核模块只有两种执行方式。

1. **挂接（hook）**：模块在初始化时把自己的回调注册到内核的执行路径上，例如系统调用入口。此后只要任何进程走到这个执行路径，内核就会调用模块中的代码。
2. **主动调用**：用户态进程（ksud / Manager）通过 `ioctl([ksu_driver] fd)` 调用 supercall 进入内核，主动触发模块中的处理逻辑。

kprobe的流程

kprobe 会在目标指令处写入断点指令（不同架构不同，例如 x86 常用 int3、ARM64 使用 BRK 等），触发异常后由 kprobe 子系统调用 pre_handler；当前 KernelSU 的 syscall hook 主要走 sys_enter tracepoint 和 syscall hook manager。

## 模块

### 用户模块

本质是 通过脚本、文件系统挂载等方式修改 Android 的运行环境 ，跟 Magisk 的用户模块是一个道理，只不过 Magisk 通过 tmpfs 加逐文件 bind mount 完成目录合并，KernelSU 通过 OverlayFS/metamodule 完成模块挂载（具体随版本不同）

```
ksu_demo.zip
├── module.prop
├── customize.sh
├── post-fs-data.sh
├── post-mount.sh
├── service.sh
├── boot-completed.sh
├── uninstall.sh
└── system/
    └── etc/
        └── ksu_demo.txt
```

| **文件** | **作用** | **执行时机** |
| --- | --- | --- |
| `module.prop` | 模块基本信息 | 安装、读取模块时 |
| `customize.sh` | 自定义安装操作 | 安装时 |
| `post-fs-data.sh` | 早期启动脚本 | data 分区可用后 |
| `post-mount.sh` | 挂载完成后的脚本 | 模块挂载阶段之后 |
| `service.sh` | 后期启动脚本 | late_start 阶段 |
| `boot-completed.sh` | 开机完成脚本 | Android 启动完成后 |
| `uninstall.sh` | 卸载清理脚本 | 移除模块时 |
| `system/` | 需要合并到系统视图的文件 | 元模块执行挂载时 |
| `system.prop` | Android 系统属性配置 | 启动配置阶段 |
| `sepolicy.rule` | SELinux 策略配置 | 启动策略处理阶段 |
| `action.sh` | 模块操作脚本 | 用户点击模块操作按钮时 |
| `webroot/` | HTML、CSS、JS 界面 | 用户打开模块 WebUI 时 |

当manager进行安装了模块之后，会显示重启生效

![](./images/10.webp)

这里的post-fs-data阶段是开机中，系统已经准备好/data分区，可以访问在/data/adb下的kernelsu文件

```
fn on_post_data_fs() {
    // 1. 通知 KernelSU 内核组件
    report_post_fs_data();

    // 2. 检查安全模式
    check_safe_mode();

    // 3. 执行公共启动脚本
    run_common_scripts();

    // 4. 处理更新和卸载的模块
    handle_updated_modules();
    prune_modules();

    // 5. 处理安全标签和策略配置
    restorecon();
    load_sepolicy_rule();

    // 6. 初始化相关功能
    initialize_features();

    // 7. 执行元模块早期脚本
    run_metamodule_post_fs_data();

    // 8. 执行普通模块早期脚本
    run_module_post_fs_data();

    // 9. 加载系统属性配置
    load_system_prop();

    // 10. 交给元模块执行文件挂载
    run_metamodule_mount();

    // 11. 执行挂载后脚本
    run_post_mount();
}
```

### 内核模块

这里通过开机流程来讲，首先，linux内核启动之后，进入主要的初始化函数

start_kernel()

它负责初始化

![](./images/11.webp)

这里面的后半段就会加载我们的用户态的第一个进程

```
kernel_init()
      ↓
run_init_process("/init")
      ↓
kernel_execve()
      ↓
加载 /init 的 ELF 程序
      ↓
进入用户态 EL0
      ↓
执行 /init 程序自己的入口函数，此时执行的是 ksuinit，而不是原厂 init
      ↓
ksuinit 主动调用 init_module 系统调用
      ↓
再次进入内核态 EL1
      ↓
加载 kernelsu.ko
      ↓
kernelsu_init()
```

这里的kernel_execve是通过execve来创建的第一个进程

之后执行的init，这里跟magisk很像，都是通过patch了启动镜像，将这里的init替换成了ksuinit

```
int __init kernelsu_init(void)
{
    ksu_feature_init();//初始化功能配置与管理框架

    ksu_supercalls_init();//建立用户态控制接口相关机制

    ksu_syscall_hook_manager_init();//初始化系统调用相关 Hook 管理

    ksu_allowlist_init();//初始化授权数据及默认权限配置

    ksu_throne_tracker_init();//初始化 Manager 身份跟踪

    ksu_ksud_init();//建立 Android 启动阶段相关事件处理

    return 0;
}
```

注意，这里模块加载是在这个init之前

```
int __init kernelsu_init(void)
{
    ksu_feature_init();
    ksu_supercalls_init();
    ksu_syscall_hook_manager_init();
    ksu_allowlist_init();
    ksu_throne_tracker_init();
    ksu_ksud_init();

    return 0;
}

module_init(kernelsu_init);
```

<https://weishu.me/2021/09/13/what-is-root/?utm_source=chatgpt.com>

<https://tsingshui.art/work/kernelsu_root_principle_guide/?utm_source=chatgpt.com>

<https://kernelsu.org/zh_CN/guide/app-profile.html?utm_source=chatgpt.com>

<https://kernelsu.org/zh_CN/guide/module.html>

<https://kernelsu.org/zh_CN/guide/metamodule.html?utm_source=chatgpt.com>

<https://tcc0lin.github.io/posts/%E9%87%8D%E8%AF%BBmagisk%E5%86%85%E9%83%A8%E5%AE%9E%E7%8E%B0%E7%BB%86%E8%8A%824/>
