---
title: 镜像 gh-pages 老是被拒，为什么必须强推
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/87.html
published_at: '2026-12-12'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 架构篇讲完 happy path 与回滚，这篇讲最底层的 Git 组织：孤儿分支为什么必须 force push、显式 refspec 保活、双工作流职责分离、Gitee Pages 国内访问实测与实名认证的坑。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:bce41380b538f435f5bd943328e7d986db7563420172b195c719ec6a87ffbff5
---

> **原文标题**：镜像 gh-pages 老是被拒，为什么必须强推
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/87.html>
> **发布日期**：2026-12-12 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月12日·7 分钟

架构篇讲完 happy path 与回滚，这篇讲最底层的 Git 组织：孤儿分支为什么必须 force push、显式 refspec 保活、双工作流职责分离、Gitee Pages 国内访问实测与实名认证的坑。

[![镜像 gh-pages 老是被拒，为什么必须强推](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-087.webp)

约 2,100 字7 分钟

多仓库发布跑通一次不难，难的是推送被拒、页面 404、CI 变红的时候，知道该带 force 还是不该带，该等还是该查。这篇讲 Git 本身怎么把三个仓库组织起来，refs 怎么写、orphan 分支是什么、force push 到底意味着什么，还有 Gitee Pages 在国内的真实表现。如果你正在搭 GitHub + Cloudflare Pages + Gitee 三端发布，或者镜像死活推不上去、Gitee 页面打不开，可以照着这里一步步排查。

## 镜像 gh-pages 老是被拒，为什么必须强推

**现象** 往镜像仓推 gh-pages，不带 `--force` 就是推不上去，fast-forward 检查直接失败。

**原因** gh-pages 是孤儿分支，跟 main 没有共同祖先。非强推那套 fast-forward 检查，对两个没有共同历史的分支永远失败。这不是权限问题，是 Git 对象模型的问题。

**修复** 镜像它必须带 `--force`。想明白这一点，你才知道哪些操作必须带 force，哪些场景下带 force 就是犯罪。

**验证** 先把仓库拓扑摆出来看，谁写谁、哪条是事实源，一目了然。

| 仓库/分支 | 啥身份 | 谁往里写 |
| --- | --- | --- |
| gjsvip/blog @ main | 唯一事实源 | 人 + 本地生成器 |
| gjsvip/blog @ gh-pages | 孤儿分支，Pages 部署产物 | Actions（force_orphan） |
| dujie_nb_admin/blog @ main | 只读镜像 | Actions 强推 |
| dujie_nb_admin/blog @ gh-pages | Gitee Pages 源 | Actions 强推 |

三端能力对比摆一块儿，分工也就清楚了。

| 能力 | CF Pages | GitHub Pages | Gitee Pages |
| --- | --- | --- | --- |
| 国内访问 | 一般 | 差 | 优 |
| 国际访问 | 优 | 优 | 一般 |
| 分支预览部署 | 有 | 无 | 无 |
| 一键回滚 | 有 | 无 | 无 |
| 更新延迟 | 秒级 | 分钟级 | 分钟级 |
| 前置条件 | 无 | 无 | 实名认证 |

结论直接写进架构。CF Pages 当主力（预览 + 回滚 + 国际），GitHub Pages 当规范镜像（.html 形态兼容搜索引擎），Gitee Pages 当国内兜底。没有哪一端不可替代，这也正是每一端都能说扔就扔的原因。

## 推送报 deny updating a hidden ref 怎么办

**现象** 早期执行 `git push gitee main:gh-pages`，被 Gitee 用 `deny updating a hidden ref` 拒了。

**原因** Gitee 对隐式 refspec 有额外校验。

**修复** 把两侧 ref 名都显式写全就好了。

Shell

```
git push --force gitee origin/gh-pages:refs/heads/gh-pages
#                    ~~~~~~~~~~~~~~~~~~ ~~~~~~~~~~~~~~~~~
#                    本地 remote-tracking ref   远端完整 ref 名
```

镜像那边也一样。等 gh-pages 就绪的循环里，fetch 也得写显式 refspec，`+refs/heads/gh-pages:refs/remotes/origin/gh-pages`，不然按默认 fetch 配置，可能取不到刚生成的分支。

**验证** fetch 完跑一次 `git rev-parse --verify origin/gh-pages`，能过就说明 ref 确实到位了，没到位就走跳过分支，别硬推。

纪律就一句，多仓库操作，ref 永远写全，别赌默认值。平台对你猜出来的 refspec，各有各的洁癖。

## Gitee 抽风把主部署也拖红了怎么办

**现象** 一个 job 串到底，Gitee 那边一出问题，CF Pages 明明部署成功了也跟着变红。

**原因** 职责没切干净，失败被绑在一条链上。

**修复** 拆成两个工作流。deploy-cf-pages.yml 是主部署，里头两个 job，deploy 用 cloudflare/wrangler-action 推 CF Pages，update-gh-pages 用 peaceiris/actions-gh-pages 以 `force_orphan` 生成 gh-pages，后者 `needs: deploy` 串成一条线。mirror-to-gitee.yml 是独立镜像，等 gh-pages 就绪（带 2 分钟超时的等待循环），再把 main 和 gh-pages 强推到 Gitee。

拆开有三个理由。失败隔离，Gitee 抽风不该把 CF Pages 部署成功也拖红。重跑粒度，镜像挂了只重跑镜像，不动主部署。跳过语义，Gitee Secret 没配的时候镜像步骤显式 `exit 0` 跳过，主流程根本没感觉。

YAML

```
- name: Mirror to Gitee
  run: |
    if [ -z "$GITEE_USER" ] || [ -z "$GITEE_TOKEN" ]; then
      echo "未配置 Secret，跳过 Gitee 镜像"; exit 0
    fi
    git remote add gitee "https://$GITEE_USER:$GITEE_TOKEN@gitee.com/$GITEE_USER/blog.git"
    git push --force gitee main:main
    if git rev-parse --verify origin/gh-pages >/dev/null 2>&1; then
      git push --force gitee origin/gh-pages:gh-pages
    else
      echo "仓库无 gh-pages 分支，跳过"
    fi
  env:
    GITEE_USER: ${{ secrets.GITEE_USER }}
    GITEE_TOKEN: ${{ secrets.GITEE_TOKEN }}
    GIT_TERMINAL_PROMPT: 0
```

令牌这块单独说。Gitee 令牌只进 Actions Secrets，工作流里只有变量引用。`GIT_TERMINAL_PROMPT=0` 是防交互卡死。本地 remote 里要是存了令牌，那个文件永远别进仓库，文档和 workflow 里一律写占位符。

**验证** 不配 Secret 跑一次，主部署照样绿，镜像步骤只打印跳过信息，说明两条线真的解耦了。

## Gitee Pages 打开 404 或者迟迟不更新怎么办

先看它为什么值得留。三端并存的核心目的就是国内能打开。GitHub Pages 在国内间歇性超时是祖传技能，CF Pages 主域国际访问很棒。Gitee Pages 的国内访问完全是另一个世界，同一个网络环境下首字节稳定在几十毫秒级，首页一秒内加载完，这就是把博客放 Gitee 镜像的全部理由。渡劫code 的落地页还做了国内外分流提示，Worker 通过 `/api/region` 读 CF 的 country 字段，给国内访客推荐 Gitee/Pages 入口。

坑也是真的。

**页面 404 且没有任何提示** Gitee 账号得完成实名认证，还得手动开仓库的 Pages 服务，缺一不可。缺了就是 404，排查全靠猜，先去把这两项确认掉。

**push 成功了页面没变** Pages 刷新有分钟级延迟。验证时别把还没生效当故障，先去看 Gitee 的部署记录。

**想拿它当第一道防线** 它没有 CF Pages 那种分支预览部署。所以镜像的只能是已经验证过的 gh-pages，它不配当第一道防线，只配当国内备份。

**想按地域 302 跳转** 别做。国内访客分流靠落地页提示，不按地域 302，跳转在国内网络下反而制造二次故障，多一次 DNS 就多一次失败概率。

## CI 全挂了还得发文章怎么办

**现象** Actions 挂了，或者推完心里没底，不知道远端到底有没有收到。

**修复** 本地配双 remote，这是最后的保险。顺序永远是先主仓后镜像，GitHub 是事实源，镜像仓的任何状态都能随时被覆盖重建。

Shell

```
git remote -v   # origin=GitHub 主仓，gitee=镜像仓
git push origin main && git push gitee main:main
git ls-remote origin main   # 必须等于本地 HEAD，防「以为推了其实没推」
```

**验证** `git ls-remote origin main` 的输出必须等于本地 HEAD。永远别直接往镜像仓推内容，这是三端同步的第一条铁律。

**推送收尾别用管道** 绝不用 `git push | tail` 这种写法，退出码被管道吞了，失败会显示成成功，这个坑咬过所有迷信命令行管道的人。

`rev-parse origin/gh-pages` **直接失败** 镜像 job 的 checkout 必须 `fetch-depth: 0`。默认浅克隆只有最近一次提交，孤儿分支的历史不在里头。一行 `fetch-depth: 0` 换来完整历史，是多仓库 CI 的隐形门票。

## 速查

| 遇到的问题 | 解法 |
| --- | --- |
| 镜像 gh-pages 推不上去 | 孤儿分支没有共同祖先，必须 `--force` |
| 报 `deny updating a hidden ref` | 两侧 ref 名显式写全 |
| fetch 取不到刚生成的 gh-pages | fetch 用显式 refspec `+refs/heads/gh-pages:refs/remotes/origin/gh-pages` |
| Gitee 抽风拖红主部署 | 拆两个工作流，失败隔离 |
| Secret 没配就报错 | 检查为空时 `exit 0` 跳过 |
| Gitee Pages 404 且无提示 | 实名认证 + 手动开仓库 Pages 服务 |
| push 完页面没变 | 分钟级延迟，先看 Gitee 部署记录 |
| 想拿 Gitee 做预览 | 它没有分支预览，只镜像已验证的 gh-pages |
| 以为推了其实没推 | `git ls-remote origin main` 对比本地 HEAD |
| 推送失败却显示成功 | 别用管道收尾 |
| `rev-parse origin/gh-pages` 失败 | checkout 加 `fetch-depth: 0` |

多仓库同步搞到啥程度算稳，我自己看三条。每条 ref 都写全，每一端都能重建，本地再留条应急通道。Git 的对象模型决定了 orphan + force 是镜像唯一的正确姿势，CI 的 job 划分决定了出故障时影响范围有多大。把这些固定下来，剩下的交给 Actions。

✿

感谢阅读，希望这篇记录对你有用。
