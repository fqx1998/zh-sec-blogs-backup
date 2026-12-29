---
title: Web入门-Java相关
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/10/08/Web%E5%85%A5%E9%97%A8-Java%E7%9B%B8%E5%85%B3
published_at: '2024-10-08'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- Web
summary: Web入门-Java相关[NUSTCTF 2022 新生赛]Ezjava1丢IDEA，HelloController.java主代码： 12345678910111213141516171819202122232425262728293031323334353637383940414243444546474849505...
license: 版权归原作者所有
content_hash: sha256:17db42c7b42d8e679071f849e267fb037af1b010804f86c69a116cf86424f23e
---

> **原文标题**：Web入门-Java相关
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/10/08/Web%E5%85%A5%E9%97%A8-Java%E7%9B%B8%E5%85%B3>
> **发布日期**：2024-10-08 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [NUSTCTF 2022 新生赛]Ezjava1

丢IDEA，HelloController.java主代码：

```java
package com.joe1sn.controller;

import com.joe1sn.module.EvalBean;
import java.io.File;
import java.io.IOException;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.ModelAttribute;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.ResponseBody;
import org.springframework.web.servlet.ModelAndView;

@Controller
public class HelloController {
    public HelloController() {
    }

    @RequestMapping({"/hello"})
    public ModelAndView handleRequest(HttpServletRequest httpServletRequest, HttpServletResponse httpServletResponse) throws Exception {
        ModelAndView mav = new ModelAndView("index");
        mav.addObject("message", "Do you know \"beans\"?");
        return mav;
    }

    @PostMapping({"/index"})
    public void postIndex(@ModelAttribute EvalBean evalBean, Model model) {
        System.out.println("@POST Called");
    }

    @GetMapping({"/index"})
    public void getIndex(@ModelAttribute EvalBean evalBean, Model model) {
        System.out.println("@GET Called");
    }

    @RequestMapping({"/addUser1"})
    @ResponseBody
    public String addUser(User user) throws IOException {
        System.out.println(user.getDepartment().getName1());
        if (user.getDepartment().getName1().contains("njust") && user.getName().contains("2022")) {
            return "flag{1}";
        } else {
            String var10002 = user.getDepartment().getName1();
            File f = new File("../webapps/ROOT/" + var10002 + user.getName() + ".njust.jsp");
            return f.exists() ? "flag{2}" : user.getName();
        }
    }
}
```

User类：

```java
package com.joe1sn.controller;

public class User {
    private String name;
    private Department department;

    public User() {
    }

    public String getName() {
        return this.name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public Department getDepartment() {
        return this.department;
    }

    public void setDepartment(Department department) {
        this.department = department;
    }
}
```

Department类：

```java
package com.joe1sn.controller;

public class Department {
    private String name1;

    public Department() {
    }

    public String getName1() {
        return this.name1;
    }

    public void setName1(String name1) {
        this.name1 = name1;
    }
}
```

Java可以直接GET传参传一个类的成员，Payload：

```
http://node4.anna.nssctf.cn:28940/addUser1?department.name1=njust&name=2022
```
