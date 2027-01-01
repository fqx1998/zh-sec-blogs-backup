---
title: CSharp中实现一个可继承的Singleton基类
author: blog
blog_name: '0xBACB'
blog_url: https://blog.binklac.com/
source_url: https://blog.binklac.com/f72f727a78aa
published_at: '2022-06-09'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- 科普
- 信息安全
- Minecraft
- 安卓
- CSharp
summary: 威尔的博客
license: 版权归原作者所有
content_hash: sha256:1e00b0f209341281d8f1151459883dea11c812adef22b9caaafbdd67496b9177
---

> **原文标题**：CSharp中实现一个可继承的Singleton基类
> **作者 / 博客**：blog（[0xBACB](https://blog.binklac.com/)）
> **原文链接**：<https://blog.binklac.com/f72f727a78aa>
> **发布日期**：2022-06-09 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

网上大部分的单例实现都要求在类里添加一个”GetInstance()”并且声明私有的构造函数,额外多了几行没啥用且重复的代码,一不小心还会忘记把构造函数搞成私有的,非常不爽,所以就搞了个这东西

不多说,上代码,使用的时候只需要`public class ClassName : Singleton<ClassName>`即可,获取实例直接`ClassName.Instance`,无需额外的更改

```
using System;
using System.Collections.Generic;

namespace InstanceHelper.Singleton {
    public class Singleton<T> {
        private static Dictionary<Type, Object> TypeObjectMap = new Dictionary<Type, Object>();
        private static List<Type> TypeLoadList = new List<Type>();

        static public T Instance { get => GetInstance(typeof(T)); }

        public Singleton() {
            lock (TypeLoadList) {
                if (!TypeLoadList.Contains(this.GetType())) {
                    throw new NewSingletonClassException(String.Format("Class {0} is Singleton, Use \"{1}.Instance;\" but \"new {1}();\"", this.GetType().FullName, this.GetType().Name));
                }
            }
        }

        private static void LockUnregisterTypeLoadStatus(Type _Type) {
            lock (TypeLoadList) {
                if (TypeLoadList.Contains(_Type)) {
                    TypeLoadList.Remove(_Type);
                }
            }
        }

        private static void LockRegisterTypeLoadStatus(Type _Type) {
            lock (TypeLoadList) {
                if (!TypeLoadList.Contains(_Type)) {
                    TypeLoadList.Add(_Type);
                }
            }
        }

        protected static T GetInstance(Type _Type) {
            if (!TypeObjectMap.ContainsKey(_Type)) {
                lock (TypeObjectMap) {
                    if (!TypeObjectMap.ContainsKey(_Type)) {
                        LockRegisterTypeLoadStatus(_Type);
                        var Instance = Activator.CreateInstance(_Type);
                        LockUnregisterTypeLoadStatus(_Type);
                        TypeObjectMap.Add(_Type, Instance);
                    }
                }
            }
            return (T)TypeObjectMap[_Type];
        }
    }
}
```
