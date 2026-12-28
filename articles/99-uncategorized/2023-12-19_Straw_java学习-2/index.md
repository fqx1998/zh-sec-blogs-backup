---
title: java学习（2）
author: Straw
blog_name: Straw
blog_url: https://straw-233.github.io/
source_url: https://straw-233.github.io/2023/12/19/java%E5%AD%A6%E4%B9%A0%EF%BC%882%EF%BC%89
published_at: '2023-12-19'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- hexo
- hexo-theme
- hexo-blog
- Straw
summary: Straw_blog
license: 版权归原作者所有
content_hash: sha256:cf78b72f4f3e06f29d6cf44664aa2153bf4213afedd9b1c355b02f45edb08ae9
---

> **原文标题**：java学习（2）
> **作者 / 博客**：Straw（[Straw](https://straw-233.github.io/)）
> **原文链接**：<https://straw-233.github.io/2023/12/19/java%E5%AD%A6%E4%B9%A0%EF%BC%882%EF%BC%89>
> **发布日期**：2023-12-19 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

##### 外置类

```java
public class StudentTest {
    public static void main(String[] args)
    {
    Student s=new Student("straw",20);
    System.out.println(s.getAge());
    System.out.println(s.getName());

    }
}
class Student{
    private String name;
    private int age;
    public Student()
    {
        System.out.println(name);
        System.out.println(age);
    }
    public Student(String name,int age)
    {
        this.name=name;
        this.age=age;
    }
    public void setName(String name)
    {
        this.name=name;
    }
    public int getAge()
    {
        return age;
    }
    public String getName()
    {
        return name;
    }
}
```

输出

```
20
straw
```

##### 字符串拼接

```java
public class Demo {
    public static void main(String[] args)
    {
        int[] arr={1,2,3};
        String str=arrToString(arr);
        System.out.println(str);
    }
    public static String arrToString(int[] arr)
    {
        if(arr==null)
        {
            return "";
        }
        if(arr.length==0)
        {
            return "[]";
        }
        String result= "[";
        for (int i = 0; i < arr.length-1; i++)
        {
            result+=arr[i]+",";
        }
        result=result+arr[arr.length-1]+"]";
        return result;
    }
}
```

输出

```
[1,2,3]
```
