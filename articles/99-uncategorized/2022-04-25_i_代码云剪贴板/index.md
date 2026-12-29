---
title: 代码云剪贴板
author: i
blog_name: Zoee
blog_url: https://i.cauchy.top/
source_url: https://i.cauchy.top/2022/04/%E4%BB%A3%E7%A0%81%E4%BA%91%E5%89%AA%E8%B4%B4%E6%9D%BF
published_at: '2022-04-25'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- 云剪贴板
summary: 代码进入查看 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39
  40 41 42 43 44 45 46 47 48 49 50 51 52 53 54...
license: 版权归原作者所有
content_hash: sha256:201e66db83a2099838c567f9e9e48fcbdf0f53bf50638ab839c324b0e1f4fcda
---

> **原文标题**：代码云剪贴板
> **作者 / 博客**：i（[Zoee](https://i.cauchy.top/)）
> **原文链接**：<https://i.cauchy.top/2022/04/%E4%BB%A3%E7%A0%81%E4%BA%91%E5%89%AA%E8%B4%B4%E6%9D%BF>
> **发布日期**：2022-04-25 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

April 25, 2022

[#云剪贴板](/tags/%E4%BA%91%E5%89%AA%E8%B4%B4%E6%9D%BF/)

2 min read

代码进入查看

```
import java.util.Random;
import java.util.Scanner;

public class Main {
    static  Scanner sc=new Scanner(System.in);

    public static void main(String[] args) {
        System.out.println("---欢迎---");
        String[]arr=new String[100];
        System.out.println("请输入班级人数");
        int people= sc.nextInt();

        System.out.println("请输入学期课程数");
        int course=sc.nextInt();
        for (int i=1;i<=course;i++){
            System.out.println("请输入第" + i + "门课程");
            Scanner sr=new Scanner(System.in);
            String course1=sr.nextLine();
            arr[i]=course1;
        }

        System.out.print("学号");
        for(int i=0;i<=people;i++){
            System.out.print(arr[i]+" ");
        }
        System.out.print("总分"+"平均分");
        student(people,course);
    }
    public  static  void student(int a,int b){
        // int a = people;int b = course;
        int [][] arr = new int[9][9];
        int z=0;
        int f=0;
        for (int i=0;i<a;i++){
            arr[i][0]=i+1;
        }
        for (int i=1;i<a;i++){
            for (int j=0;j<b;j++){
                Random r=new Random();
                int grade= r.nextInt(100)+1;
                arr[i][j]=grade;
            }
        }
        // TODO 计算行平均分和总分
        for (int i=0;i<a;i++){
            for (int j=0;j<b;j++){
                z=z+arr[i][j];
            }
            f = z/b;
            //arr[i][b+1]=f;
            z=0;
        }
//        for (int i=0;i<a;i++){
//            // 行
//            for (int j=1;j<b;j++){
//                // 列
//                z+=arr[i][j];
//                // 总分
//            }
//            f=z/b;
//            // 平均分
//
//            arr[i][b+1]=z;
//            arr[i][b+2]=f;
//            z=0;
//        }
        for (int i=0;i<a;i++){
            // 行
            for (int j=0;j<b+3;j++){
                // 列

                System.out.print(" "+arr[i][j]+" "+" \t");
            }
            System.out.println();
        }
    }
}
```

[#云剪贴板](/tags/%E4%BA%91%E5%89%AA%E8%B4%B4%E6%9D%BF/)
