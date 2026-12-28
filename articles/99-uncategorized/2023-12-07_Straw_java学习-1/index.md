---
title: java学习（1）
author: Straw
blog_name: Straw
blog_url: https://straw-233.github.io/
source_url: https://straw-233.github.io/2023/12/07/java%E5%AD%A6%E4%B9%A0%EF%BC%881%EF%BC%89
published_at: '2023-12-07'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- Straw
summary: Straw_blog
license: 版权归原作者所有
content_hash: sha256:1c9af8a86b6657b0e5e2ecc45aeaf988312a154ce7e1d4f61ec80a90530e3a9c
---

> **原文标题**：java学习（1）
> **作者 / 博客**：Straw（[Straw](https://straw-233.github.io/)）
> **原文链接**：<https://straw-233.github.io/2023/12/07/java%E5%AD%A6%E4%B9%A0%EF%BC%881%EF%BC%89>
> **发布日期**：2023-12-07 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 随机数

```java
import java.util.Random;
public class Root1{
    public static void main(String[] args) {
        int[] arr={1,2,3,4,5};
        Random r=new Random();
        for(int i=0; i< arr.length ;i++)
        {
            int index=r.nextInt(arr.length);
            int temp= arr[i];
            arr[i]=arr[index];
            arr[index]=temp;
        }

        for(int i=0; i<arr.length;i++)
        {
           System.out.print(arr[i]+" ");
        }

    }
}
```

输出

```
1 3 5 2 4//随机
```

### scanf读入+方法

```java
import java.util.Scanner;

public class Root2 {
    public static void main(String[] args)
    {
        System.out.println(getSum1(1, 2));
        Scanner sc=new Scanner(System.in);
        int put=sc.nextInt();
        System.out.println(put);
        sc.close();
    }
    public static void getSum(int num1,int num2)
    {
        int result=num1+num2;
        System.out.println(result);
        return;
    }
    public static int getSum1(int num1,int num2)
    {
        int result=num1+num2;
        return result;
    }
}
```

输入

```
114514
```

输出

```
3
114514
```

### 类

```java
public class Root3 {
    public static void main(String[] args)
    {
        Girlfriend gf1=new Girlfriend();
        gf1.name="神里绫华";
        gf1.age=21;
        gf1.gender="神里家的大小姐";
        System.out.println(gf1.name+" "+gf1.age+" "+gf1.gender);
        gf1.eat();
        gf1.sleep();
    }
}
class Girlfriend {
    String name;
    int age;
    String gender;
    public void sleep()
    {
        System.out.println("女朋友在睡觉");
    }
    public void eat()
    {
        System.out.println("女朋友在吃饭");
    }
}
```

输出

```
神里绫华 21 神里家的大小姐
女朋友在吃饭
女朋友在睡觉
```

![玩原神](./images/01.webp)
