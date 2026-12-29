---
title: 浅谈Tarjan
author: nvme0n1p
blog_name: 溴化锂的笔记本
blog_url: https://nvme0n1p.dev/
source_url: https://nvme0n1p.dev/posts/7fbb0566
published_at: '2021-01-21'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 联通块
summary: 浅谈Tarjan 干啥的 Tarjan是用来求强连通分量的算法 有向图强连通分量：在有向图G中，如果两个顶点vi,vj间（vi>vj）有一条
license: 版权归原作者所有
content_hash: sha256:070807355f53f87d38de99cae0c6c98b4d82eb1ccc704fc5371aa308351d0d3a
---

> **原文标题**：浅谈Tarjan
> **作者 / 博客**：nvme0n1p（[溴化锂的笔记本](https://nvme0n1p.dev/)）
> **原文链接**：<https://nvme0n1p.dev/posts/7fbb0566>
> **发布日期**：2021-01-21 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

浅谈Tarjan

## 干啥的

Tarjan是用来求强连通分量的算法

> 有向图强连通分量：在有向图G中，如果两个顶点vi,vj间（vi>vj）有一条从vi到vj的有向路径，同时还有一条从vj到vi的有向路径，则称两个顶点强连通(strongly connected)。如果有向图G的每两个顶点都强连通，称G是一个强连通图。有向图的极大强连通子图，称为强连通分量。

是不是看不懂？举个栗子

![graph (1)](./images/01.webp)

graph (1)

这个图中的强连通分量有。

tarjan算法的过程大概就是DFS，上代码！

```cpp
void tarjan(int x){//
    low[x]=dfn[x]=++depth;
    vis[x]=1;
    q.push(x);
    Graph(i,x)
        if(!dfn[e[i].v])tarjan(e[i].v),low[x]=min(low[x],low[e[i].v]);
        else if(vis[e[i].v])low[x]=min(low[x],low[e[i].v]);
    if(dfn[x]==low[x])
        while(y=q.top()){//缩点main(找到了强连通分量，加入一个点中)
        	q.pop();
        	sd[y]=x;
        	vis[y]=0;
        	if(x==y)break;
        	a[x]+=a[y];
    	}
}

```

## 有啥用

### 1.缩点

有时候在一张图上出现了环，于是很多事情变得不太方便会卡死，这时候缩点就很有必要了，你可以把一个有环的图变成有向无环图。

用上面的图举个例子吧

**缩点前**

![graph (1)](./images/02.webp)

graph (1)

**缩点后**

![graph (2)](./images/03.webp)

graph (2)

这个点6就包括了点1，2，3。

### 2.割点

> 在一个无向图中，如果有一个顶点集合，删除这个顶点集合以及这个集合中所有顶点相关联的边以后，图的连通分量增多，就称这个点集为割点集合。
> 如果某个割点集合只含有一个顶点X（也即{X}是一个割点集合），那么X称为一个割点。

就是说这个点删除后强连通块增加了，那么这个点就是割点，如图，点1即为割点

![graph (3)](./images/04.webp)

graph (3)

怎么求割点呢？

其实和之前强连通分量中的tarjan差不多了，如果这个点的dfn比low要小，说明他的子树中没有能够到达他祖先的点，他是这个双连通分量的一个割点，但要加一个特判，根节点如果有两个及以上的儿子，那么他也是割点。

## 例题

[P3387 【模板】缩点](https://www.luogu.com.cn/problem/P3387)

[P3388 【模板】割点（割顶）](https://www.luogu.com.cn/problem/P3388)

## 参考资料

[Graph Editor](https://csacademy.com/app/graph_editor/)

[强连通分量](https://baike.baidu.com/item/%e5%bc%ba%e8%bf%9e%e9%80%9a%e5%88%86%e9%87%8f/7448759?fr=aladdin)
