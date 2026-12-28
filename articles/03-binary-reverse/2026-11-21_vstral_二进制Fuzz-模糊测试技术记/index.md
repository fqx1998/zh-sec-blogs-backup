---
title: 二进制Fuzz 模糊测试技术记
author: vstral
blog_name: vstral's blog
blog_url: https://www.vstral.top/
source_url: https://www.vstral.top/2026/11/21/fuzz
published_at: '2026-11-21'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: Fuzz是什么？Fuzz是通过自动或半自动化的生成随机数据并输入到目标程序中，监控程序异常状态（如崩溃、断言失败等），从而发现bug甚至是安全漏洞 Fuzz处于随机输入和程序分析之间，大致可以分为三种类型： 白盒fuzz：在有完整目标程序源
license: 版权归原作者所有
content_hash: sha256:486b480cde81ff28d30566b86ab9cf0c7ba2db26f97b7f3a9ecffdb348e373c9
---

> **原文标题**：二进制Fuzz 模糊测试技术记
> **作者 / 博客**：vstral（[vstral's blog](https://www.vstral.top/)）
> **原文链接**：<https://www.vstral.top/2026/11/21/fuzz>
> **发布日期**：2026-11-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

2026年11月21日
·
约 18 分钟阅读

[二进制安全](/tags/%E4%BA%8C%E8%BF%9B%E5%88%B6%E5%AE%89%E5%85%A8/)

# Fuzz是什么？

Fuzz是通过自动或半自动化的生成随机数据并输入到目标程序中，监控程序异常状态（如崩溃、断言失败等），从而发现bug甚至是安全漏洞

Fuzz处于随机输入和程序分析之间，大致可以分为三种类型：

- 白盒fuzz：在有完整目标程序源代码或二进制代码的时候，利用程序的结构信息来生成测试用例，其特点是更容易发现隐藏和深层的漏洞，但需要对代码或二进制进行深入分析，因此通常更为耗时。
- 灰盒fuzz：介于Whitebox和Blackbox之间，具有部分程序内部知识。它结合了Blackbox的速度和Whitebox的深度；通常使用轻量级的代码覆盖率信息来指导测试。
- 黑盒fuzz：无需知道程序内部信息，只对程序的输入和输出进行测试，不依赖源代码或二进制分析。它速度更快，但可能错过一些深层次的漏洞。

根据测试数据的产生方式，Fuzzing可以被分为两种类型：

1. Generation-based Fuzzing：即从零开始，根据某种预定义的规范或模型生成测试数据。
2. Mutation-based Fuzzing：从现有的合法输入数据开始，通过应用一系列随机或半随机变化来产生新的测试用例。

# fuzz实例

## 对 Xpdf PDF viewer 3.02 进行fuzz

1. target：选用目标Xpdf viewer 3.02作为fuzz测试目标
2. 测试环境：Ubuntu 22.04.5 LTS（服务器）
3. 框架：AFL++

### 配置基础环境及测试

```
cd $HOME
mkdir fuzzing_xpdf && cd fuzzing_xpdf/
sudo apt install build-essential
wget https://dl.xpdfreader.com/old/xpdf-3.02.tar.gz
tar -xvzf xpdf-3.02.tar.gz
```

build Xpdf:

```
cd xpdf-3.02
sudo apt update && sudo apt install -y build-essential gcc
./configure --prefix="$HOME/fuzzing_xpdf/install/"
make
make install
```

下载几个pdf样例：

```
cd $HOME/fuzzing_xpdf
mkdir pdf_examples && cd pdf_examples
wget https://github.com/mozilla/pdf.js-sample-files/raw/master/helloworld.pdf
wget https://cdn.ai2done.com/sample-file/document/sample-100KB.pdf
wget https://cdn.ai2done.com/sample-file/document/sample-150KB-scanned.pdf
```

测试是否能打开：

```
$HOME/fuzzing_xpdf/install/bin/pdfinfo -box -meta $HOME/fuzzing_xpdf/pdf_examples/helloworld.pdf
```

![image.png](./images/01.webp)

安装AFL++

Install the dependencies

```
sudo apt-get update
sudo apt-get install -y build-essential python3-dev automake git flex bison libglib2.0-dev libpixman-1-dev python3-setuptools
export LLVM_CONFIG=llvm-config-14
export AFL_CC=clang-14
export AFL_CXX=clang++-14

CC=$HOME/AFLplusplus/afl-clang-fast \
CXX=$HOME/AFLplusplus/afl-clang-fast++ \
./configure --prefix="$HOME/fuzzing_xpdf/install/"
```

Checkout and build AFL++

```
set -o pipefail

make -j2 2>&1 | tee /tmp/xpdf-afl-build.log

make install
```

运行afl-fuzz测试运行成功即可

AFL是一种基于覆盖率的Fuzz工具，它会为每个经过变异的输入收集覆盖率信息，以此发现新的执行路径及潜在漏洞。当有源代码可用时，AFL 可以通过在每个基本块（函数、循环等）的开头插入函数调用来实现这一功能。为了为目标应用程序启用调试功能，我们需要使用 AFL 的编译器来编译代码。

第一步：清理之前的编译结果

```
cd ~/fuzzing_xpdf/xpdf-3.02

make distclean 2>/dev/null || true

rm -rf ~/fuzzing_xpdf/install
```

第二步：配置 AFL++ 编译器

注意，现在使用 LLVM 14，不再使用之前的 LLVM 11。

```
export LLVM_CONFIG=llvm-config-14
export AFL_CC=clang-14
export AFL_CXX=clang++-14

CC=$HOME/AFLplusplus/afl-clang-fast \
CXX=$HOME/AFLplusplus/afl-clang-fast++ \
./configure --prefix="$HOME/fuzzing_xpdf/install/"
```

确认配置成功，没有出现：

```
configure: error: C compiler cannot create executables
```

第三步：编译安装

```
set -o pipefail

make -j2 2>&1 | tee /tmp/xpdf-afl-build.log

make install
```

检查编译日志：

```
grep -E 'afl-clang-fast(\+\+)?' \
  /tmp/xpdf-afl-build.log | head -20
```

应该能看到 AFL++ 编译器参与 Xpdf 的编译。

第四步：验证 Xpdf 插桩

先找到一个 PDF 样本：

```
PDF=$(find ~/fuzzing_xpdf/pdf_examples \
  -type f -iname '*.pdf' | head -n 1)

echo "$PDF"
```

然后：

```
~/AFLplusplus/afl-showmap \
  -o /tmp/xpdf.map \
  -- ~/fuzzing_xpdf/install/bin/pdftotext \
  "$PDF" /dev/null
```

检查：

```
wc -l /tmp/xpdf.map
```

验收标准

`afl-showmap` 成功运行，并捕获非空覆盖率记录。

第五步：正式启动 Fuzzing

建议先使用新的输出目录，避免之前失败的启动留下目录状态：

```
~/AFLplusplus/afl-fuzz \
  -i ~/fuzzing_xpdf/pdf_examples/ \
  -o ~/fuzzing_xpdf/out_fixed/ \
  -s 123 \
  -- ~/fuzzing_xpdf/install/bin/pdftotext \
  @@ /dev/null
```

各个选项的简要介绍

```
-i 表示输入案例放在哪个目录
-o 表示AFL++将修改后的文件存储的目录
-s 表示使用的静态随机种子
-- 指目标程序
@@ 占位符，表示AFL会使用每个输入文件名来替换命令行内容
```

### 正式开始Fuzz

成功启动后，你应该能看到 AFL++ 的实时监控界面。

![image.png](./images/02.webp)

途中重点关注以下指标：

map density：当前正在处理的输入所触发的覆盖图占比 / 整个Corpus 累计覆盖图占比。意思就是记录程序执行时经过的分支边，当不同输入出发不同的执行路径的时候，bitmap就会出现新的覆盖记录。

count coverage：执行路径中各个tuple的命中次数分布
favored items：AFL++优先关注的样本
**new edges on**：产生新边覆盖的样本数量，表示当前98哥测试样本带来了新edge覆盖，占当前corpus约36.43（Corpus：fuzz过程中喂给被测程序的一组测试输入样本集）
Total crashes：0，表示尚未发现崩溃
total tmount：1，表示出现过1次超时
now trying：havoc。 表示当前处于AFL++的随机变异阶段，他会进行多种组合操作，例如翻转bit、覆盖字节、修改整数、删除数据、复制数据、随机变异等
exec speed：每秒运行次数，AFL++官方给出参考理想情况应超过500

这里可以选用fuzzing-corpus仓库提供的corpus：<https://github.com/strongcourage/fuzzing-corpus/tree/master/pdf>

可以发现，明显大量提高了crash的产生率

![image.png](./images/03.webp)

### 分析结果

![image.png](./images/04.webp)

仅仅3分钟多时间，产出22个crash，可以明显感受到corpus的重要性

停止运行，可以看到导致程序崩溃的输入：

![image.png](./images/05.webp)

拿到这些输入之后可以用gdb进行调试，分析出现问题的位置

解读：id:000000,sig:11,src:000005,time:56056,execs:22154,op:havoc,rep:4

- id：序号
- sig：崩溃信号：SIGSEGV段错误
- src：5 来源于队列中ID为5的测试样本
- time：fuzzer启动56.056秒发现
- execs：当前累计执行了22154次
- op：通过havoc随机变异阶段触发
- rep：本次变异操作的重复次数为4

### 开始调试

重新编译带调试的程序：

```bash
cd $HOME/fuzzing_xpdf/xpdf-3.02/
make clean
CFLAGS="-g -O0" CXXFLAGS="-g -O0"
make
```

gdb调试：

```bash
gdb --args $HOME/fuzzing_xpdf/xpdf-3.02/xpdf/pdftotext ~/fuzzing_xpdf/out_mopt/default/crashes/id:000001,sig:11,src:000005,time:56081,execs:22171,op:havoc,rep:7  $HOME/fuzzing_xpdf/output
```

![image.png](./images/06.webp)

![image.png](./images/07.webp)

可以看到最终出现问题的位置是在ObjectStream::getObject，找到源代码对应

![image.png](./images/08.webp)

汇编代码为：

```
cmp    dword ptr [rax + rdi*4], r14d
```

寄存器状态：

```
pwndbg> info r
rax            0x0                 0x0
rbx            0x19                0x19
rcx            0x1                 0x1
rdx            0x425c              0x425c
rsi            0x19                0x19
rdi            0x0                 0x0
rbp            0x5555559f3660      0x5555559f3660
rsp            0x7fffffffddb0      0x7fffffffddb0
r8             0x7fffffffde58      0x7fffffffde58
r9             0x55555572926c      0x55555572926c
r10            0x7ffff7c6ed40      0x7ffff7c6ed40
r11            0xef6548e3a6f483fc  0xef6548e3a6f483fc
r12            0x5555559f5470      0x5555559f5470
r13            0xa8                0xa8
r14            0x38                0x38
r15            0x55555572d8b0      0x55555572d8b0
rip            0x555555673503      0x555555673503 <XRef::fetch(int, int, Object*)+1443>
eflags         0x10206             [ PF IF RF ]
cs             0x33                0x33
ss             0x2b                0x2b
ds             0x0                 0x0
es             0x0                 0x0
fs             0x0                 0x0
gs             0x0                 0x0
fs_base        0x7ffff7a4fb80      0x7ffff7a4fb80
gs_base        0x0                 0x0
```

rax为0，rdi也为0，相当于对一个空地址做了解引用

再次看调用链是main->PDFDoc->Outline->XRef::fetch->ObjectStream::getObject，访问objNums[objIdex]出现异常

总结：根据这个crash，攻击者只需要给出一个构造的pdf文件，就可以使得xpdf进程崩溃，属于Dos类

类似于[CVE-2019-13288](https://www.cvedetails.com/cve/CVE-2019-13288/)，但不是同一条路径，而是一个新的路径

## Libexif

### 环境准备

```bash
cd ~/fuzzing_libexif/exif-0.6.15

# 清理旧配置，避免继续使用 GCC
make distclean

# 重新生成 autotools 文件
autoreconf -fvi

# 设置 AFL++ 编译器
export LLVM_CONFIG=llvm-config-14
export CC=$HOME/AFLplusplus/afl-clang-lto

# 设置 libexif 依赖路径
export PKG_CONFIG_PATH="$HOME/fuzzing_libexif/install/lib/pkgconfig:$PKG_CONFIG_PATH"

# 重新配置
./configure \
  --enable-shared=no \
  --prefix="$HOME/fuzzing_libexif/install/"

# 确认编译器
grep '^CC[[:space:]]*=' Makefile exif/Makefile

# 编译
make -j2

# 安装
make install
```

验证插桩：

```bash
afl-showmap \
  -o /tmp/exif.map \
  -- ~/fuzzing_libexif/install/bin/exif --version

wc -l /tmp/exif.map
```

### 多核运行

默认状态下只会使用一个CPU核心，需要做一些调整去启用多cpu：可以使用AFL++双实例并行fuzzing，一个master，一个secondary，主从方式运行，共享输出目录

1. 查看fuzzer 的pid：

```bash
pgrep -af afl-fuzz
```

2. 找到pid后,记下当前使用的 `-i` 输入目录。：

```bash
tr '\0' ' ' < /proc/实际PID/cmdline
echo
```

3. 启动master：

```bash
~/AFLplusplus/afl-fuzz \
  -M main \
  -i ~/fuzzing_libexif/seeds_jpg/ \
  -o ~/fuzzing_libexif/out/ \
  -s 456 \
  -- ~/fuzzing_libexif/install/bin/exif @@
```

### 分析fuzz结果

![image.png](./images/09.webp)

使用gdb分别分析调用栈：

```bash
BIN=~/fuzzing_libexif/install/bin/exif

for f in \
  ~/fuzzing_libexif/out/default/crashes/id:000000* \
  ~/fuzzing_libexif/out/main/crashes/id:000000*
do
    echo "================================"
    echo "Analyzing: $f"

    gdb -q -batch \
      -ex 'set pagination off' \
      -ex 'set debuginfod enabled off' \
      -ex run \
      -ex 'bt 20' \
      --args "$BIN" "$f"
done
```

发现其实是同一个点：

![image.png](./images/10.webp)

与历史CVE：[CVE-2012-2836](https://www.cve.org/CVERecord?id=CVE-2012-2836) 高度契合

### 调试复现CVE

用gdb调试启动

```bash
gdb --args \
  ~/fuzzing_libexif/install/bin/exif \
  ~/fuzzing_libexif/out/main/crashes/id:000000,sig:11,src:000103,time:74051,execs:73717,op:havoc,rep:28
```

![image.png](./images/11.webp)

![image.png](./images/12.webp)

漏洞成因：假设你要解析一个jpeg图片，图片告诉程序：EXIF元数据在离文件开头4GB的位置，但是实际上图片只有几kb大小，正常情况下，程序应该判断发现偏移量超出图片大小，拒绝解析，在这个漏洞中，程序本来想检查这个偏移量是否合法，由于整数溢出，把一个很大的数字解析成了一个很小的数字。

在代码中，有如下变量：

- d：EXIF 数据缓冲区的起始地址
- ds：EXIF 数据缓冲区的总长度
- offset：IDF1（主图像信息）
- n：IFD1中的目录项数量

程序本来想做的事是先检查IFD1的位置是否合法，在读取IFD1的目录项数量，在816行代码中，offset是一个32位无符号整数（最大值2^32 - 1 = 0xFFFFFFFF），攻击者构造一个异常偏移量，offset = 0xfffffff9

![image.png](./images/13.webp)

然后程序执行检查offset（816行）offset + 6 + 2 > ds
0xfffffff9 + 6 + 2 = 0x100000001 超过了32位整数大小，实际得到了0x00000001
于是就通过了偏移长度检查

于是就可以实现DoS 或 越界读

### 漏洞修复

![image.png](./images/14.webp)

在最新版代码中，增加了offset > ds的判断，从而避免了加上8之后产生整数溢出
