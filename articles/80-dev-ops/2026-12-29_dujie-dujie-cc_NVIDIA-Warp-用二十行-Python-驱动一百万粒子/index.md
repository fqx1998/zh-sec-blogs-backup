---
title: NVIDIA Warp 用二十行 Python 驱动一百万粒子
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/144.html
published_at: '2026-12-29'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- ' 独立开发'
summary: 从一百万粒子的引力示例到 1.20 版的可微求解器，拆开 NVIDIA Warp 的仓库数据、安装门槛与最近修掉的确定性缺陷。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:0e82baaf850fcf6fbb03764a2284bb83e2d1fb8e718bb594e122d79ea104482c
---

> **原文标题**：NVIDIA Warp 用二十行 Python 驱动一百万粒子
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/144.html>
> **发布日期**：2026-12-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[工具](/category/%25E5%25B7%25A5%25E5%2585%25B7)

![](./images/01.webp)

渡劫·2026年12月29日·6 分钟

从一百万粒子的引力示例到 1.20 版的可微求解器，拆开 NVIDIA Warp 的仓库数据、安装门槛与最近修掉的确定性缺陷。

约 1,800 字6 分钟

NVIDIA/warp 今天在 GitHub Trending 上多出 680 颗星，仓库接口显示总星标 8,674、fork 866、开放 issue 693，建库时间是 2022 年 3 月 18 日，采用 Apache 2.0 许可，最近一次代码推送停在 2026 年 12 月 22 日。它做的事情可以一句话说清，把普通 Python 函数即时编译成能在 CPU 或 GPU 上跑的核函数，服务物理仿真、机器人和机器学习。对写过数值脚本的人来说，这条路线省掉了在 Python 与 CUDA C++ 之间来回搬数据的麻烦，代价是你要接受一套自己的数组和内核写法。

README 把 Warp 定位成 GPU 加速仿真、机器人与机器学习的 Python 框架，用 `@wp.kernel` 标记的函数会被 JIT 编译，同一份代码可以落到 CPU 或 CUDA 设备。更值得留意的是核函数可微分，能直接放进 PyTorch、JAX 和 Paddle 的训练管线。这个特性带来的实际变化是，仿真里的参数可以进梯度，用来做参数拟合或轨迹反推，不必把整套物理循环挪回深度学习框架里重写一遍。仓库主题标签也顺着这个方向排开，cuda、gpu-acceleration、differentiable-programming 都在其中。

上手示例给得相当直接。README 的 Quick Start 用二十行模拟一百万个粒子在引力下的运动，粒子数写成 `num_particles = 1_000_000`，时间步长 `dt = 0.01`，核函数里用 `wp.tid()` 取当前线程对应的粒子序号，距离项加了 `0.01` 做软化，加速度按 `-1000.0 / dist_sq * wp.normalize(position)` 朝着原点拉，位置和速度都装在 `wp.array` 里，类型标成 `wp.vec3`。主循环连续调用 100 次 `wp.launch(gravity_step, dim=num_particles, inputs=[positions, velocities])`，最后用 `positions.numpy()` 把结果读回 NumPy。这段代码把规模摆在最显眼的位置，却也只做了最朴素的引力积分，没有邻居搜索、碰撞约束或边界处理，拿它评估真实物理场景会高估能力。

安装这一页的信息比一句 `pip install warp-lang` 复杂。README 要求 Python 3.11 或更新版本，PyPI 上的 `warp-lang` 轮子覆盖 Windows x86-64 与实验性 Arm64、Linux x86-64 与 AArch64、macOS Apple Silicon。其中 Windows 和 Linux 轮子支持 CPU 执行与 CUDA 加速，macOS 轮子只支持 CPU，没有 Metal 加速。Linux 与 Windows 的 PyPI 及 nightly 轮子按 CUDA Toolkit 13.4 构建，需要 NVIDIA R580 系列以上驱动和 Turing 架构（sm_75）及之后的显卡；留在 CUDA 12 环境的用户得从 GitHub Releases 下载带 `+cu12` 后缀的轮子，或者自己从源码编译。从 1.19.0 起，发布版还带上实验性的 Windows on Arm 轮子。如果你手头是 Mac 或旧驱动，能跑的只是 CPU 路径，这点值得在装包前先确认。

配套材料分两层。NVIDIA Accelerated Computing Hub 提供四份能在 Colab 打开的教程笔记本，依次是 Warp 介绍、Ising 模型、二维 Navier-Stokes 求解器，以及 Warp 中的可微仿真。仓库内的 `warp/examples` 则按方向铺开，core 目录里能找到离散元、流体、图捕获、网格、nvdb、光线投射、光线步进、SPH、波动方程、周期盒内的二维不可压湍流，还有分单卡与多卡版本的三维 FDTD Luneburg 透镜。运行前装 `warp-lang[examples]`，用 `python -m warp.examples.browse` 翻源码，多数例子在 CPU 或 CUDA 上都能跑，少数强制要求 CUDA 并在脚本开头写明，部分例子会输出带时间采样的 USD 文件，交给 UsdView 或 Blender 查看。对想先看效果再读实现的人，这套示例比文档更省时间。

版本记录能看出项目近期的重心。1.20.1 在 2026 年 12 月 11 日发布，只修了一个具体缺陷，确定性 CUDA 核读取结构体数组里的字段，例如 `items[i].values` 时，`wp.launch()` 会抛出一个报告内部错误的 `wp.WarpDeterminismError`（GH-2537），修复后这类读取恢复正常，但前向过程同时做确定性原子更新的核仍会触发该错误。再往前，11 月 30 日的 1.20.0 加入了实验性的 `wp.JetSpace()` 与 `wp.JetSpace2()`，一次前向就能通过普通 `@wp.func` 拿到一阶导数乃至稠密 Hessian，配套例子用四元数 jet 在分子形状匹配时并行计算旋转梯度。同一版还带来 `warp.optim.linear.KrylovSolve`，预建一次线性求解器后复用工作区，支持 CG、CR、BiCGSTAB、GMRES 与 CUDA graph 重放，以及支持自动微分的 `wp.tile_lu()` 和 `wp.tile_ldlt()`。从这些条目看，1.20 把力气花在可微数值例程和可复用求解器上，紧随其后的补丁又说明确定性执行路径的边角还在持续收拾。

examples 目录里还有两条容易被忽略的分支。optim 目录收着 diffray、流体检查点的基础版与自定义反向版、粒子排斥、Navier-Stokes 扰动、隐式投影和四元数形状匹配，这些都是把仿真塞进优化循环的现成样本。tile 目录摆出 mlp、nbody 与 mcgp，interop 目录放了一个 cuTile neural sdf 例子。想顺着可微仿真往下读，这些脚本比单纯看 API 列表更直观，因为它们直接展示了反向传播要经过哪些中间量，以及检查点策略怎么写。

打包方式也决定了部署时的边界。README 写明预编译包把 NVRTC、CUDA runtime、nvPTXCompiler 和 nvJitLink 静态链进库里，同时附带 libdevice 位码库，用 `build_lib.py` 从源码构建时还会自动下载 NVIDIA libmathdx。实验性的 cuTile 互通模块并不随轮子打包，需要额外安装 `cuda-tile` 或 `warp-lang[cutile]`，1.20.0 里 `warp.experimental.cutile.export_func()` 要求 cuTile Python 1.8.1 以上以及 CUDA Toolkit 13.5 的 tileiras。学习材料方面，仓库列出 GTC 2026 的 GPU 计算物理教程、SIGGRAPH 2024 课程幻灯片和 GTC 2021 至 2024 的多场演讲，问题反馈则分流到 GitHub Issues 与 Discussions。

我的判断是，Warp 适合已经用得上 CUDA 显卡、又希望用 Python 写仿真并接梯度的人，尤其是做机器人、流体或几何处理的开发者。它把入门示例压到二十行，但真正的门槛落在驱动版本、CUDA Toolkit 和 Linux 或 Windows 的平台选择上，Mac 用户目前只能把它当 CPU 仿真库看待。仓库里 693 个开放 issue 也提醒了另一件事，这类贴近底层数值与 CUDA 的项目，维护负担并不轻。本文没有在这台环境里做 GPU 实测，上面的版本号、参数与数量均来自仓库接口、README 与 CHANGELOG。

素材来源

- GitHub 仓库与星标数据 <https://github.com/NVIDIA/warp>
- README 与快速上手 <https://github.com/NVIDIA/warp/blob/main/README.md>
- 更新日志 1.20.1 与 1.20.0 <https://github.com/NVIDIA/warp/blob/main/CHANGELOG.md>
- 今日 Trending 榜单数据来自本次采集简报 state/brief-2026-12-29-morning.json

✿

感谢阅读，希望这篇记录对你有用。

[# 独立开发](/tag/%25E7%258B%25AC%25E7%25AB%258B%25E5%25BC%2580%25E5%258F%2591)
