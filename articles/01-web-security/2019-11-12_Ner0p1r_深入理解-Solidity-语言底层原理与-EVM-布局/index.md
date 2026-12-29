---
title: 深入理解 Solidity 语言底层原理与 EVM 布局
author: Ner0p1r
blog_name: Ner0p1r's Blog
blog_url: https://iloli.moe/
source_url: https://iloli.moe/posts/learning-the-underlying-principles-of-solidity
published_at: '2019-11-12'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web3
- Ner0p1r
- IceCliffs
- iloli.moe
summary: 学习 Solidity 不能只停留在语法层面，真正做智能合约开发与安全审计时，必须把 EVM 底层存储、调用约定、ABI 编码与 Gas 计费规则摸清楚。这篇笔记系统整理了 Solidity 的七个核心底层机制。 查看全图Solidity
  / EVM 存储槽打包布局与 ABI Calldata 结构 S...
license: 版权归原作者所有
content_hash: sha256:0e8e0fc6ebe92ae15aadf19feb47930e5f71add18e3501a75bcef03190332c38
---

> **原文标题**：深入理解 Solidity 语言底层原理与 EVM 布局
> **作者 / 博客**：Ner0p1r（[Ner0p1r's Blog](https://iloli.moe/)）
> **原文链接**：<https://iloli.moe/posts/learning-the-underlying-principles-of-solidity>
> **发布日期**：2019-11-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

学习 Solidity 不能只停留在语法层面，真正做智能合约开发与安全审计时，必须把 EVM 底层存储、调用约定、ABI 编码与 Gas 计费规则摸清楚。这篇笔记系统整理了 Solidity 的七个核心底层机制。

![Solidity / EVM 存储槽打包布局与 ABI Calldata 结构](./images/01.webp)

查看全图

Solidity / EVM 存储槽打包布局与 ABI Calldata 结构

## Storage Layout（状态变量存储布局）

EVM 的持久化存储（Storage）本质上是一张从 `2^256` 个 32 字节（256-bit）槽位（Slot）映射到 32 字节值的键值表，每个 Slot 初始全为 `0`。

| 数据类型 | 存储位置规则 | 典型特点 |
| --- | --- | --- |
| 定长值类型（`uint256`、`bool`、`address`） | 按声明顺序从 `slot 0` 依次排列 | 小于 32 字节的相邻变量会自动紧缩打包（Packing）到同一槽位 |
| 定长数组（`uint256[3]`） | 连续占用 `3` 个槽位 | 长度编译期确定 |
| 动态数组（`T[]`） | `slot p` 存数组长度 `length`，元素存放在 `keccak256(p) + i` | 访问需一次哈希寻址 |
| 映射（`mapping(K => V)`） | `slot p` 占位为空，键 `k` 对应值位于 `keccak256(h(k) . p)` | 无法原生遍历所有键 |
| `bytes` / `string` | 长度 `<= 31` 字节时直接内联存于当前槽位；`>= 32` 字节时当前槽存 `length * 2 + 1`，数据存于 `keccak256(p)` | 短字符串极省 Gas |

```
// 槽位打包示例：a、b、c 合计 22 字节，共同占用 slot 0；d 单独占用 slot 1
contract PackingDemo {
    address a;  // 20 bytes
    uint8 b;    // 1 byte
    bool c;     // 1 byte  -> 与 a、b 打包在 slot 0
    uint256 d;  // 32 bytes -> slot 1
}
```

> 审计要点：可升级代理合约（Transparent / UUPS）中，逻辑合约的 Storage 布局必须与代理合约严格对齐，只能追加不能随意重排已有变量，否则会发生严重的存储槽冲突（Storage Collision）。

## Calling Mechanism（合约调用机制）

EVM 提供了四种核心跨合约调用指令，它们在上下文（`msg.sender`、`msg.value`、Storage 归属）上有本质区别：

| 调用方式 | `msg.sender` | Storage 上下文 | 是否允许修改状态 | 典型用途 |
| --- | --- | --- | --- | --- |
| `CALL` | 切换为当前合约 | 被调用合约 | 允许 | 常规外部调用、ETH 转账 |
| `DELEGATECALL` | 保持原始调用者 | **当前调用者合约** | 允许 | 代理升级（Proxy）、库合约复用 |
| `STATICCALL` | 切换为当前合约 | 被调用合约 | **禁止**（修改则 Revert） | `view` / `pure` 只读查询 |
| `CALLCODE`（已弃用） | 切换为当前合约 | 当前调用者合约 | 允许 | 早期历史指令，已被 `DELEGATECALL` 取代 |

底层 `call` 在执行失败时不会自动向外抛出异常，而是返回 `(bool success, bytes memory data)`，因此工程实践中必须检查返回值，防止静默失败。

## Function Selector（函数选择器）

调用合约时，`calldata` 的前 **4 个字节**被称为函数选择器（Function Selector），由函数规范签名做 Keccak-256 哈希后取前 4 字节得到：

```
transfer(address,uint256)
  -> keccak256("transfer(address,uint256)")
  -> 0xa9059cbb2ab09eb219583f4a59a5d0623ade346d962bcd4e46b11da047c9049b
  -> Selector = 0xa9059cbb
```

- 签名中**不包含**参数名、空格和返回值类型；整型简写 `uint` 必须展开为规范类型 `uint256`。
- 合约入口的 Dispatcher 会将 `calldata[0:4]` 与所有 `public`/`external` 函数的选择器逐一比对；若均未命中，则路由至 `receive()`（空 calldata 且附带 ETH）或 `fallback()`。
- 因为选择器只有 4 字节（约 42.9 亿种可能），在代理合约场景中存在管理员函数与业务函数发生 4 字节哈希碰撞的风险。

## Memory & Stack（内存与栈）

- **Stack（栈）**：EVM 是基于栈的虚拟机，字长 256 位，最大深度为 **1024**；单条指令（`DUP1..DUP16`、`SWAP1..SWAP16`）最多直接触达栈顶往下 16 个槽位，因此局部变量过多时会触发经典的 `Stack too deep` 编译错误（可通过结构体封装、局部代码块作用域或开启 `viaIR` 缓解）。
- **Memory（内存）**：单次调用期间有效的线性字节数组，按 32 字节扩展并按二次方曲线计收扩展 Gas。Solidity 约定以下保留内存地址：
  - `0x00 - 0x3f`（64 字节）：哈希计算的临时草稿区（Scratch Space）
  - `0x40 - 0x5f`（32 字节）：空闲内存指针（Free Memory Pointer，初始指向 `0x80`）
  - `0x60 - 0x7f`（32 字节）：零槽（Zero Slot，供空动态内存数组初始指向）
- **Calldata**：只读的外部函数入参区域，在 `external` 函数中优先使用 `calldata` 而非 `memory` 可省去整块内存拷贝的 Gas。

## ABI Encoding & Decoding（ABI 编解码）

ABI（Application Binary Interface）定义了合约与外部世界交互时的二进制序列化规范：

- **标准编码（`abi.encode`）**：每个静态参数按 32 字节对齐；动态类型（`string`、`bytes`、动态数组）在头部存放相对偏移量（Offset），尾部依次存放长度与按 32 字节补齐后的实际字节。
- **紧凑编码（`abi.encodePacked`）**：不补齐 32 字节，直接拼接原始字节。**风险提示**：当同时传入两个以上动态类型（如 `abi.encodePacked(strA, strB)`）用于哈希签名时，不同拆分组合（`"ab"+"c"` 与 `"a"+"bc"`）会产生相同结果，引发哈希碰撞漏洞，安全场景应优先使用 `abi.encode`。
- **带选择器编码**：`abi.encodeWithSelector` 与 `abi.encodeWithSignature` 常用于动态构造跨合约 `call` 的 `calldata`。

## Lifecycle & Deployment（合约生命周期与部署）

合约部署本质上是一笔 `to` 地址为空（`0x0`）的交易，其 `data` 负载由 **Creation Code（初始化代码）** 与 **构造函数 ABI 参数** 拼接而成：

1. EVM 执行 Creation Code，运行 `constructor` 逻辑并初始化状态变量；
2. Creation Code 最终通过 `RETURN` 指令返回 **Runtime Code（运行时字节码）**；
3. 节点将返回的 Runtime Code 持久化写入新生成的合约地址，此后所有发往该地址的交易均执行 Runtime Code。

地址计算方式有两种：

- `CREATE`：`keccak256(rlp([deployer, nonce]))[12:]`，依赖部署者当前 `nonce`；
- `CREATE2`：`keccak256(0xff ++ deployer ++ salt ++ keccak256(init_code))[12:]`，可在部署前确定性地预测合约地址（广泛用于工厂合约与账户抽象钱包）。

> 注：以太坊 Cancun 升级（EIP-6780）后，`SELFDESTRUCT` 仅在合约创建的同一笔交易内才会真正清除代码与存储，常规调用仅转移剩余余额。

## Gas & DoS（Gas 计费模型与拒绝服务风险）

EVM 通过为每条操作码分配 Gas 成本来限制计算资源消耗、防止无限循环拖垮节点。常见的 Gas 相关设计陷阱与拒绝服务（DoS）场景包括：

- **无界循环（Unbounded Loop）**：随着数组长度增长，单次遍历消耗的 Gas 超过区块 Gas 上限（Block Gas Limit），导致分发或清算函数永久无法执行。应采用**拉取支付模式（Pull over Push）**，让用户自行领取而非合约循环批量转账。
- **外部调用回滚阻塞**：批量给多个地址 `transfer` / `call` 时，若其中某个接收方是恶意合约并在 `receive()` 中主动 `revert()`，整笔交易都会被连带回滚。
- **Cold / Warm 访问开销（EIP-2929）**：同一交易中首次读取存储槽（`SLOAD`）耗费 2100 Gas（Cold），后续再次读取仅需 100 Gas（Warm），将高频读取的状态变量缓存到局部变量（Stack）能显著降低 Gas 成本。
