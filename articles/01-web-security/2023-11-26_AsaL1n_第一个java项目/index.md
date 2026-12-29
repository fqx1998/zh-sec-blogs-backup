---
title: 第一个java项目
author: AsaL1n
blog_name: A day in AsaL1n
blog_url: https://asal1n.github.io/
source_url: https://asal1n.github.io/2023/11/27/java%E9%A1%B9%E7%9B%AE1
published_at: '2023-11-26'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 第一个java项目 对着这个学的 02、项目实战：ATM系统架构搭建、欢迎页面设计_哔哩哔哩_bilibili 学java安全，还是稍微学一点点的java，这次是写了两个小时写的，这辈子第一个jama项目呜呜呜 main 123456789package
  org.example;import java.util.Arr...
license: 版权归原作者所有
content_hash: sha256:3687fad2e475bde60e0359fe4b1838f46842b8eaeb168a0d1168721fbad8e8ea
---

> **原文标题**：第一个java项目
> **作者 / 博客**：AsaL1n（[A day in AsaL1n](https://asal1n.github.io/)）
> **原文链接**：<https://asal1n.github.io/2023/11/27/java%E9%A1%B9%E7%9B%AE1>
> **发布日期**：2023-11-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 对着这个学的
>
> [02、项目实战：ATM系统架构搭建、欢迎页面设计_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1Cv411372m?p=85&vd_source=356874dc5ca3d7b64b3e1fa3c61a4c35)

学java安全，还是稍微学一点点的java，这次是写了两个小时写的，这辈子第一个jama项目呜呜呜

main

```java
package org.example;
import java.util.ArrayList;
import java.lang.*;
public class Main {
    public static void main(String[] args) {
        atm test=new atm();
        test.start();
    }
    }
```

atm

```java
package org.example;
import java.io.*;
import java.util.ArrayList;
import java.util.Objects;
import java.util.Scanner;

public class atm {
    ArrayList<account> total=new ArrayList<account>();
    private  int flag=-1;
    public void start(){
    while(true){
        System.out.println("======================请输入您的操作====================");
        System.out.println("1.登录  2.注册  3.查询  4.存钱  5，取钱  6.注销账号   7.退出登录   8.退出程序");
        Scanner put_in=new Scanner(System.in);
        String  options=put_in.next();
        switch (options){
            case "1":login();break;
            case "2":register();break;
            case "3":select_account();break;
            case "4":account_in();break;
            case "5":account_out();break;
            case "6":account_delete();break;
            case "7":flag=-1;
                System.out.println("成功退出登录");
                break;
            case "8":return;
        }
    }
    }
    public void login(){
        if (flag!=-1){
            System.out.println("您已经登录！");
            return;
        }
        System.out.println("请输入您的账号：");
        Scanner put_in=new Scanner(System.in);
        String  account_name=put_in.next();
        for(int i=0;i<=total.size();i++){
            if (i==total.size()){
                System.out.println("输入的账号不存在！");
                return;
            }
            if(Objects.equals(total.get(i).getAccount_name(), account_name)) {
                flag=i;
                break;
            }
        }
        System.out.println("请输入密码:");
        String secret=put_in.next();
         if(Objects.equals(total.get(flag).getAccount_secret(), secret)){
             System.out.println("登录成功！");
         }else System.out.println("密码错误！");
    }
    public void register(){
        System.out.println("请输入您的账号：");
        Scanner put_in=new Scanner(System.in);
        String  account_name=put_in.next();
        System.out.println("请输入您的密码：");
        String secret=put_in.next();
        double money=0;
        total.add(new account(account_name,secret,money));
        System.out.println("注册成功！");
    }
    public void select_account(){
        if (!status())return;
        System.out.println("您的账户如下");
        System.out.println("账户名字："+total.get(flag).getAccount_name());
        System.out.println("账户余额"+total.get(flag).getAccount_money());
    }
    public void account_in(){
        if (!status())return;
        System.out.println("请输入金额：");
        Scanner put_in=new Scanner(System.in);
        double money = put_in.nextDouble();
        if (money<0){
            System.out.println("金额不可以是负数");
            return;
        }
        total.get(flag).setAccount_money(total.get(flag).getAccount_money()+money);
        System.out.println("已经存入"+money+"元\n现在账户中存有"+total.get(flag).getAccount_money()+"元");
    }
    public void account_delete(){
        if (!status())return;
        System.out.println("你确定要注销当前账户"+total.get(flag).getAccount_name()+"吗");
        System.out.println("继续删除 Y/N");
        Scanner put_in=new Scanner(System.in);
        String choose=put_in.next();
        if (choose.equals("Y")){
            total.remove(flag);
        }else return;
    }
    public void account_out(){
        if (!status())return;
        System.out.println("您的账户中有"+total.get(flag).getAccount_money()+"元");
        System.out.println("请输入取出金额:");
        Scanner put_in=new Scanner(System.in);
        double money = put_in.nextDouble();
        if (money<0){
            System.out.println("金额不可以是负数");
            return;
        }
        if (total.get(flag).getAccount_money()-money<0){
            System.out.println("没钱你取牛魔酬宾");
            return;
        }
        total.get(flag).setAccount_money(total.get(flag).getAccount_money()-money);
        System.out.println("已经取出"+money+"元\n现在账户中存有"+total.get(flag).getAccount_money()+"元");
    }
    public boolean status(){
        if (flag==-1){
            System.out.println("您还没有登录！");
            return false;
        }
        return true;
    }

}
```

account

```java
package org.example;

public class account {
    private String account_name;
    private String account_secret;
    private double account_money;

    public account(String account_name, String account_secret, double account_money) {
        this.account_name = account_name;
        this.account_secret = account_secret;
        this.account_money = account_money;
    }

    public String getAccount_name() {
        return account_name;
    }

    public void setAccount_name(String account_name) {
        this.account_name = account_name;
    }

    public String getAccount_secret() {
        return account_secret;
    }

    public void setAccount_secret(String account_secret) {
        this.account_secret = account_secret;
    }

    public double getAccount_money() {
        return account_money;
    }

    public void setAccount_money(double account_money) {
        this.account_money = account_money;
    }
}
```

> java确实写开发很方便，拿c写我还真不知道怎么搞
