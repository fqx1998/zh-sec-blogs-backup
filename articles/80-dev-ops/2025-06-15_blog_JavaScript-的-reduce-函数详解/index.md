---
title: JavaScript 的 reduce() 函数详解
author: blog
blog_name: 袁志蒙个人博客_YzmCMS博客
blog_url: http://blog.yzmcms.com/
source_url: https://blog.yzmcms.com/js/302.html
published_at: '2025-06-15'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- JavaScript
- reduce
- 函数
- 详解
summary: reduce() 是 JavaScript 数组方法中最强大但也最常被误解的方法之一。它能够将数组元素"缩减"为单个值，这个值可以是数字、字符串、对象甚至另一个数组。本文将深入探讨 r...
license: 版权归原作者所有
content_hash: sha256:566a0d6e711db9fc2c71ebcde56b63ae99cc05ddd9a734ddcc1d94d3d7c3ccbd
---

> **原文标题**：JavaScript 的 reduce() 函数详解
> **作者 / 博客**：blog（[袁志蒙个人博客_YzmCMS博客](http://blog.yzmcms.com/)）
> **原文链接**：<https://blog.yzmcms.com/js/302.html>
> **发布日期**：2025-06-15 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> **摘要：**reduce() 是 JavaScript 数组方法中最强大但也最常被误解的方法之一。它能够将数组元素"缩减"为单个值，这个值可以是数字、字符串、对象甚至另一个数组。本文将深入探讨 r...

reduce() 是 JavaScript 数组方法中最强大但也最常被误解的方法之一。它能够将数组元素"缩减"为单个值，这个值可以是数字、字符串、对象甚至另一个数组。本文将深入探讨 reduce() 的工作原理、使用场景和最佳实践。

## 1. reduce() 基础语法

reduce() 方法的基本语法如下：

```
array.reduce(callback(accumulator, currentValue[, index[, array]])[, initialValue])
```

**参数说明：**

callback：执行数组中每个值的函数，包含四个参数：

accumulator：累计器，累积回调的返回值

currentValue：数组中正在处理的当前元素

index（可选）：当前元素的索引

array（可选）：调用reduce的数组

initialValue（可选）：作为第一次调用callback时的第一个参数的值

## 2. 工作原理

reduce() 方法对数组中的每个元素按顺序执行一个"reducer"函数，每一次调用都将上一次调用的结果作为下一次调用的第一个参数传入，最终汇总为单个返回值。

执行过程示例

```
const numbers = [1, 2, 3, 4];
const sum = numbers.reduce((acc, curr) => acc + curr, 0);

// 执行步骤：
// 第一次调用: acc = 0, curr = 1 => 返回 1
// 第二次调用: acc = 1, curr = 2 => 返回 3
// 第三次调用: acc = 3, curr = 3 => 返回 6
// 第四次调用: acc = 6, curr = 4 => 返回 10
// 最终结果: 10
```

## 3. 常见使用场景

### 3.1 数组求和

```
const numbers = [1, 2, 3, 4];
const sum = numbers.reduce((acc, num) => acc + num, 0);
console.log(sum); // 10
```

### 3.2 计算平均值

```
const numbers = [1, 2, 3, 4];
const average = numbers.reduce((acc, num, index, arr) => {
  acc += num;
  if (index === arr.length - 1) {
    return acc / arr.length;
  }
  return acc;
}, 0);
console.log(average); // 2.5
```

### 3.3 数组元素计数

```
const fruits = ['apple', 'banana', 'apple', 'orange', 'banana', 'apple'];
const count = fruits.reduce((acc, fruit) => {
  acc[fruit] = (acc[fruit] || 0) + 1;
  return acc;
}, {});
console.log(count); // { apple: 3, banana: 2, orange: 1 }
```

### 3.4 数组扁平化

```
const nestedArrays = [[1, 2], [3, 4], [5, 6]];
const flattened = nestedArrays.reduce((acc, arr) => acc.concat(arr), []);
console.log(flattened); // [1, 2, 3, 4, 5, 6]
```

### 3.5 对象属性求和

```
const products = [
  { name: 'Laptop', price: 1000 },
  { name: 'Phone', price: 500 },
  { name: 'Tablet', price: 300 }
];
const totalPrice = products.reduce((acc, product) => acc + product.price, 0);
console.log(totalPrice); // 1800
```

## 4. 高级用法

### 4.1 管道函数组合

```
const pipe = (...functions) => input =>
  functions.reduce((acc, fn) => fn(acc), input);

const add5 = x => x + 5;
const multiply2 = x => x * 2;
const subtract3 = x => x - 3;

const transform = pipe(add5, multiply2, subtract3);
console.log(transform(10)); // ((10 + 5) * 2) - 3 = 27
```

### 4.2 实现数组的map和filter

```
// 实现map
const map = (arr, fn) => arr.reduce((acc, val) => [...acc, fn(val)], []);

// 实现filter
const filter = (arr, fn) => arr.reduce(
  (acc, val) => fn(val) ? [...acc, val] : acc,
  []
);
```

### 4.3 按属性分组

```
const people = [
  { name: 'Alice', age: 21 },
  { name: 'Bob', age: 21 },
  { name: 'Charlie', age: 22 }
];

const groupedByAge = people.reduce((acc, person) => {
  const age = person.age;
  if (!acc[age]) {
    acc[age] = [];
  }
  acc[age].push(person);
  return acc;
}, {});

console.log(groupedByAge);
/*
{
  21: [{ name: 'Alice', age: 21 }, { name: 'Bob', age: 21 }],
  22: [{ name: 'Charlie', age: 22 }]
}
*/
```

## 5. 注意事项

1.初始值的重要性：如果不提供初始值，reduce会使用数组的第一个元素作为初始值并从第二个元素开始迭代。这在空数组上调用时会出错误。

```
[].reduce((acc, val) => acc + val); // TypeError
[].reduce((acc, val) => acc + val, 0); // 0
```

2.性能考虑：在大型数组上，频繁使用展开运算符(...)或concat创建新数组可能会影响性能。在这种情况下，考虑使用push修改现有数组。

3.可读性：复杂的reduce操作可能会降低代码可读性。如果逻辑变得复杂，考虑使用传统的循环或其他数组方法。

###### 随机内容

:   [![YzmCMS文件管理插件V2.0](./images/01.webp)

    YzmCMS文件管理插件V2.0](https://blog.yzmcms.com/php/217.html "YzmCMS文件管理插件V2.0")
:   [![vue脚手架是什么？](./images/02.webp)

    vue脚手架是什么？](https://blog.yzmcms.com/js/257.html "vue脚手架是什么？")
:   [![为什么现在人都玩微信不玩QQ了](./images/03.webp)

    为什么现在人都玩微信不玩QQ了](https://blog.yzmcms.com/shenghuo/38.html "为什么现在人都玩微信不玩QQ了")
:   [![ajax实现跨域的三种方法](./images/04.webp)

    ajax实现跨域的三种方法](https://blog.yzmcms.com/js/92.html "ajax实现跨域的三种方法")
:   [![PHP 8.6 更新详解：新特性、废弃项与升级注意事项](./images/05.webp)

    PHP 8.6 更新详解：新特性、废弃项与升级注意事项](https://blog.yzmcms.com/php/313.html "PHP 8.6 更新详解：新特性、废弃项与升级注意事项")
