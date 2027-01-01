---
title: 批量运营CodeQL Cli扫描结果(简易版)
author: muhe
blog_name: o0xmuhe's blog
blog_url: https://o0xmuhe.github.io/
source_url: https://o0xmuhe.github.io/2023/05/11/%E6%89%B9%E9%87%8F%E8%BF%90%E8%90%A5CodeQL-Cli%E6%89%AB%E6%8F%8F%E7%BB%93%E6%9E%9C-%E7%AE%80%E6%98%93%E7%89%88
published_at: '2023-05-11'
archived_at: '2027-01-01'
category: 05-code-audit
tags:
- CodeQL
summary: 背景&目标​ CodeQL Cli适合批量做扫描，但是扫描结果并不适合直接做批量的运营，仅适合一些实锤的问题，对于一些还需要人工处理判断的结果就不太适合了(要看源码、调用上下文)；如果使用VSCode插件来做，也只是单条规则扫单个/多个数据库，结果倒是很友好，点点点就能读代码来分析了，所以这种用法不适合批量的query...
license: 版权归原作者所有
content_hash: sha256:61486086ae089ab44bc4d43fce1edea39c65182ce27cdb783234cac0db28d37d
---

> **原文标题**：批量运营CodeQL Cli扫描结果(简易版)
> **作者 / 博客**：muhe（[o0xmuhe's blog](https://o0xmuhe.github.io/)）
> **原文链接**：<https://o0xmuhe.github.io/2023/05/11/%E6%89%B9%E9%87%8F%E8%BF%90%E8%90%A5CodeQL-Cli%E6%89%AB%E6%8F%8F%E7%BB%93%E6%9E%9C-%E7%AE%80%E6%98%93%E7%89%88>
> **发布日期**：2023-05-11 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 背景&目标

​ `CodeQL Cli`适合批量做扫描，但是扫描结果并不适合直接做批量的运营，仅适合一些实锤的问题，对于一些还需要人工处理判断的结果就不太适合了(要看源码、调用上下文)；如果使用`VSCode`插件来做，也只是单条规则扫单个/多个数据库，结果倒是很友好，点点点就能读代码来分析了，所以这种用法不适合批量的`query`扫描。

​ 如果付费的话自然是可以解决了，可以在`CI/CD`中集成，就方便多了 -。- 但是对于个人使用者来说不太现实，所以我就想用一个简单的办法来实现这个目的

`CodeQL cli`批量扫描结束后，导入数据库+历史`query`结果，直接在`vscode`里运营结果，流程为：

```bash
CI/CD 扫描 ---> 结果(数据库+扫描结果) ---> 导入VSCode运营
```

目标拆解

1. 批量导入数据库，而不是通过`GUI`点点点导入
2. 导入扫描结果，历史`query`不要清理，为的是把`cli`的扫描结果导入对应目录之后可以直接在`CodeQL`的`query history`中看到

## 工作流程

### 批量导入数据库

查看日志，猜测是类似的做法，解析某个配置文件，然后导入，所以要么修改文件，要么直接把数据库目录`copy`过去就行

```bash
Initializing database manager.
Found 1 persisted databases: file:///home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48
Initializing database panel.
Initializing evaluator log viewer.
Initializing query history manager.
Initializing results panel interface
```

存储位置

```typescript
/**
 * databases.ts
 * ------------
 * Managing state of what the current database is, and what other
 * databases have been recently selected.
 *
 * The source of truth of the current state resides inside the
 * `DatabaseManager` class below.
 */

/**
 * The name of the key in the workspaceState dictionary in which we
 * persist the current database across sessions.
 */
const CURRENT_DB = "currentDatabase";

/**
 * The name of the key in the workspaceState dictionary in which we
 * persist the list of databases across sessions.
 */
const DB_LIST = "databaseList";
```

导出信息就能看到了，所以直接改数据库就能添加多个数据库了

`/home/muhe/.config/Code/User/workspaceStorage/693bdf324f8bd69cec87e06d65e8d000/state.vscdb`

```json
{
    "databaseList": [
        {
            "uri": "file:///home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48",
            "options": {
                "ignoreSourceArchive": false,
                "dateAdded": 1684233047172,
                "language": "cpp"
            }
        }
    ],
    "currentDatabase": "file:///home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48"
}
```

尝试直接修改这个数据库 就可以批量导入了，不需要挨个点点点了 :)

### 导入扫描结果

#### `query-history`

扫描结果的导入是有个json文件描述的

```bash
Reading query history
Reading cached query history from '/home/muhe/.config/Code/User/workspaceStorage/693bdf324f8bd69cec87e06d65e8d000/GitHub.vscode-codeql/workspace-query-history.json'.
Successfully finished extension initialization.
CodeQL extension version: 1.8.4
CodeQL CLI version: 2.13.1
Platform: linux x64
```

我这里随意跑了两个Query，查看这个文件可以看到这两次记录:

```json
{
  "version": 2,
  "queries": [
    {
      "initialInfo": {
        "queryText": "/**\n * @name Empty block\n * @kind problem\n * @problem.severity warning\n * @id cpp/example/empty-block\n */\n\nimport cpp\n \nfrom BlockStmt b\nwhere b.getNumStmt() = 0\nselect b, \"This is an empty block.\"\n",
        "isQuickQuery": false,
        "isQuickEval": false,
        "queryPath": "/home/muhe/Tools/vscode-codeql-starter/codeql-custom-queries-cpp/example.ql",
        "databaseInfo": {
          "databaseUri": "file:///home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48",
          "name": "XNU-revision-2018-October-28--14-31-48"
        },
        "start": "2023-05-16T10:44:25.321Z",
        "id": "example.ql-g8Dji9oz8xqxh-XoF96jF"
      },
      "t": "local",
      "evalLogLocation": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-DQ3x1MPMGzVEtt7SAYjJ9/evaluator-log.jsonl",
      "evalLogSummaryLocation": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-DQ3x1MPMGzVEtt7SAYjJ9/evaluator-log.summary",
      "completedQuery": {
        "query": {
          "querySaveDir": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-DQ3x1MPMGzVEtt7SAYjJ9",
          "dbItemPath": "/home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48",
          "databaseHasMetadataFile": true,
          "metadata": {
            "name": "Empty block",
            "kind": "problem",
            "problem.severity": "warning",
            "id": "cpp/example/empty-block"
          },
          "resultsPaths": {
            "resultsPath": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-DQ3x1MPMGzVEtt7SAYjJ9/results.bqrs",
            "interpretedResultsPath": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-DQ3x1MPMGzVEtt7SAYjJ9/interpretedResults.sarif"
          }
        },
        "result": {
          "runId": 0,
          "queryId": 0,
          "resultType": 0,
          "evaluationTime": 11424,
          "message": "finished in 11 seconds"
        },
        "successful": true,
        "message": "finished in 11 seconds",
        "resultCount": 1461,
        "sortedResultsInfo": {}
      }
    },
    {
      "initialInfo": {
        "queryText": "/**\n * @name Empty block\n * @kind problem\n * @problem.severity warning\n * @id cpp/example/empty-block\n */\n\nimport cpp\n \nfrom BlockStmt b\nwhere b.getNumStmt() = 0\nselect b, \"This is an empty block.\"\n",
        "isQuickQuery": false,
        "isQuickEval": false,
        "queryPath": "/home/muhe/Tools/vscode-codeql-starter/codeql-custom-queries-cpp/example.ql",
        "databaseInfo": {
          "databaseUri": "file:///home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48",
          "name": "XNU-revision-2018-October-28--14-31-48"
        },
        "start": "2023-05-16T10:45:23.082Z",
        "id": "example.ql-2I3wLwL9OlUi_h2VbLFuj"
      },
      "t": "local",
      "evalLogLocation": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-tPeM-xPnZG3MkZC0duLSE/evaluator-log.jsonl",
      "evalLogSummaryLocation": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-tPeM-xPnZG3MkZC0duLSE/evaluator-log.summary",
      "completedQuery": {
        "query": {
          "querySaveDir": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-tPeM-xPnZG3MkZC0duLSE",
          "dbItemPath": "/home/muhe/Work/codeql_multi_work/XNU-revision-2018-October-28--14-31-48",
          "databaseHasMetadataFile": true,
          "metadata": {
            "name": "Empty block",
            "kind": "problem",
            "problem.severity": "warning",
            "id": "cpp/example/empty-block"
          },
          "resultsPaths": {
            "resultsPath": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-tPeM-xPnZG3MkZC0duLSE/results.bqrs",
            "interpretedResultsPath": "/home/muhe/.config/Code/User/globalStorage/github.vscode-codeql/queries/example.ql-tPeM-xPnZG3MkZC0duLSE/interpretedResults.sarif"
          }
        },
        "result": {
          "runId": 0,
          "queryId": 0,
          "resultType": 0,
          "evaluationTime": 31,
          "message": "finished in 0 seconds"
        },
        "successful": true,
        "message": "finished in 0 seconds",
        "resultCount": 1461,
        "sortedResultsInfo": {}
      }
    }
  ]
}
```

所以把query结果按照这个格式填进去就行了。

#### 配置文件中需要的CodeQL cli信息获取

```bash
❯ tree -L 1 .
.
├── evaluator-log-end.summary
├── evaluator-log.jsonl
├── evaluator-log.summary
├── evaluator-log.summary.map
├── interpretedResults.sarif
├── query.log
├── results.bqrs
├── results.dil
└── timestamp
```

经过测试，**运营只需要扫描结果就行**，其他的可以忽略

- Evaluator Log 相关可以不要
- DIL 也可以不要，可以用于query调优啥的，我们只运营结果就不考虑了

FYI: 其他的文件(log、dil等)是为了下面菜单中展示的功能做的：

![image-20230516184801557](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20230516184801557.png)

## 批量query & 导入结果分析

> 一般来说，我们会使用到开源的规则以及自己写的规则，如果有一定的积累的话，自己的规则可以搞成一个qlpack，方便后面对新目标的快速分析或者批量查找问题。

### 通用规则/开源规则

第一种情况，可以利用下面的命令，批量跑特定的规则集

```bash
# muhe @ muhe-NUC11PAHi5 in ~/Tools/vscode-codeql-starter/ql/cpp/ql/src/codeql-suites on git:codeql-cli/latest o [18:53:36]
$ tree -L 1 .
.
|-- cpp-code-scanning.qls
|-- cpp-lgtm-full.qls
|-- cpp-lgtm.qls
|-- cpp-security-and-quality.qls
|-- cpp-security-experimental.qls
|-- cpp-security-extended.qls
`-- exclude-slow-queries.yml

0 directories, 7 files
```

比如我们尝试使用`cpp-security-and-quality.qls`这个规则集跑老版本的XNU作为演示

```json
codeql database run-queries --ram=16384 --threads=12 XNU-revision-2018-October-28--14-31-48  --min-disk-free=1024 -v ~/Tools/vscode-codeql-starter/ql/cpp/ql/src/codeql-suites/cpp-security-and-quality.qls
```

![image-20230516191008453](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20230516191008453.png)

FYI: 可以使用 `codeql resolve queries ~/Tools/vscode-codeql-starter/ql/cpp/ql/src/codeql-suites/cpp-security-and-quality.qls --format=text` 获取这个规则集包含了哪些query

![image-20230516185953628](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20230516185953628.png)

### 特有规则

第二种就使用规则仓库中PICO的pack就行，或者直接指定一个qls扫，就是类似的做法了，比如可以自己搞一个qlpack：

```bash
codeql database run-queries --ram=16384 --threads=8  --min-disk-free=1024  -- [database] [qlpack]
```

### 结果处理

对于这种跑query的方式，如果不指定输出，默认结果会放在数据库的 `results`目录下，比如:

![image-20230516191056186](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20230516191056186.png)

所以可以写个脚本

- 修改`state.vscdb`，批量把`codeql db`导入
- 修改`query-history`文件，把扫描结果导入

## 最终效果

最终实现的效果如下 :)

![image-20230516195840932](https://my-own-image.oss-cn-beijing.aliyuncs.com/img/image-20230516195840932.png)

FYI: 两个关键文件的路径不同平台下大同小异:

```python
if 'macOS' in current_platform:
    globalStorage = f'{os.getenv("HOME")}/Library/Application Support/Code/User/globalStorage'
    workspaceStorage = f'{os.getenv("HOME")}/Library/Application Support/Code/User/workspaceStorage'
elif 'Linux' in current_platform:
    globalStorage = f'{os.getenv("HOME")}/.config/Code/User/globalStorage'
    workspaceStorage = f'{os.getenv("HOME")}/.config/Code/User/workspaceStorage'
elif 'Windows' in current_platform:
    globalStorage = f'{os.getenv("APPDATA")}\\Code\\User\\globalStorage'
    workspaceStorage = f'{os.getenv("APPDATA")}\\Code\\User\\workspaceStorage'
else:
    # error
```

## 参考

- [Analyzing databases with the CodeQL CLI](https://docs.github.com/en/code-security/codeql-cli/using-the-codeql-cli/analyzing-databases-with-the-codeql-cli#running-codeql-database-analyze)
- [About CodeQL packs](https://docs.github.com/en/code-security/codeql-cli/codeql-cli-reference/about-codeql-packs)
- [CodeQl Usage Tricks](https://sumsec.me/2022/CodeQL-Usage-Tricks.html)
