---
title: Java Web安全入门——S2漏洞测试环境搭建
author: John Doe
blog_name: MengChen's Blog
blog_url: https://mengsec.com/
source_url: https://mengsec.com/2019/10/29/Java-Web-Struts2-Env-Build
published_at: '2019-10-29'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- Java-Web
- 折腾
summary: 最近准备入坑Java安全，先从最经典的Struts2漏洞开始吧 第一步，创建一个Maven项目，如图所示，勾选Create from archetype，并且选择下面的webapp。 点击Next。 在这里，GroupId和ArtifactId自定义就好，剩下的一路Next。
  项目创建完毕后，选择右下角的Enable...
license: 版权归原作者所有
content_hash: sha256:a03bdc083c2306135141bb2909cf6755f6fcc96d29cbd5755579dcf0960a9d1d
---

> **原文标题**：Java Web安全入门——S2漏洞测试环境搭建
> **作者 / 博客**：John Doe（[MengChen's Blog](https://mengsec.com/)）
> **原文链接**：<https://mengsec.com/2019/10/29/Java-Web-Struts2-Env-Build>
> **发布日期**：2019-10-29 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近准备入坑Java安全，先从最经典的Struts2漏洞开始吧

## 1. 测试环境简介

```apache
MacOS 10.15
Java 1.8.0_191
IDEA 2019.2.3
Tomcat 9.0.27
```

## 2. 具体操作步骤

第一步，创建一个Maven项目，如图所示，勾选`Create from archetype`，并且选择下面的`webapp`。

![image-20191028204945920](./images/01.webp)

点击`Next`。

![image-20191028205104917](./images/02.webp)

在这里，`GroupId`和`ArtifactId`自定义就好，剩下的一路`Next`。

![image-20191028205254286](./images/03.webp)

项目创建完毕后，选择右下角的`Enable Auto-Import`，然后等待`Maven`构建完毕。

我们刚刚创建完毕的项目如图所示。

![image-20191028205534771](./images/04.webp)

接下来我们分别添加并配置Maven的`pom.xml`，Tomcat的`web.xml`，Struts2的`struts.xml`。

在main目录下创建一个java文件夹，里面放置我们自定义的java类文件，如果IDEA没有将java文件夹标识为资源文件夹的话，可以在文件夹上右键，将其标识为资源文件夹。

![image-20191028210132922](./images/05.webp)

在里面我们创建自定义的Java Package。

![image-20191028210415377](./images/06.webp)

然后在其中创建一个名为`LoginAction`的Java类，内容为

```java
package com.mengsec.s2001.action;

import com.opensymphony.xwork2.ActionSupport;

public class LoginAction extends ActionSupport {
    private String username = null;
    private String password = null;

    public String getUsername() {
        return this.username;
    }

    public String getPassword() {
        return this.password;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public String execute() throws Exception {
        if ((this.username.isEmpty()) || (this.password.isEmpty())) {
            return "error";
        }
        if ((this.username.equalsIgnoreCase("admin"))
                && (this.password.equals("admin"))) {
            return "success";
        }
        return "error";
    }
}
```

接下来修改`pom.xml`，添加

```xml
<dependency>
	<groupId>org.apache.struts</groupId>
	<artifactId>struts2-core</artifactId>
	<version>2.0.8</version>
</dependency>
```

添加这个配置之后，Maven会自动将对应版本的Jar包下载导入，不需要手工配置了，但是这里有个小坑。

IDEA默认不会自动编译发布Java文件夹中的资源文件，可以在`pom.xml`的`build`标签中添加以下配置。

```xml
<resources>
	<resource>
		<directory>main/java</directory>
		<includes>
			<include>**/*.xml</include>
		</includes>
	</resource>
</resources>
```

再修改`web.xml`，在这里主要是配置`struts2`的过滤器。

```xml
<web-app>
  <display-name>S2-001 Example</display-name>
  <filter>
    <filter-name>struts2</filter-name>
    <filter-class>org.apache.struts2.dispatcher.FilterDispatcher</filter-class>
  </filter>
  <filter-mapping>
    <filter-name>struts2</filter-name>
    <url-pattern>/*</url-pattern>
  </filter-mapping>
  <welcome-file-list>
    <welcome-file>index.jsp</welcome-file>
  </welcome-file-list>
</web-app>
```

在`webapp`目录下创建&修改两个文件——`index.jsp`&`welcome.jsp`，内容如下。

**index.jsp**

```
<%@ page language="java" contentType="text/html; charset=UTF-8"
         pageEncoding="UTF-8"%>
<%@ taglib prefix="s" uri="/struts-tags" %>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
    <title>S2-001</title>
</head>
<body>
<h2>S2-001 Demo</h2>
<p>link: <a href="https://cwiki.apache.org/confluence/display/WW/S2-001">https://cwiki.apache.org/confluence/display/WW/S2-001</a></p>
<s:form action="login">
    <s:textfield name="username" label="username" />
    <s:textfield name="password" label="password" />
    <s:submit></s:submit>
</s:form>
</body>
</html>
```

**welcome.jsp**

```jsp
<%@ page language="java" contentType="text/html; charset=UTF-8"
         pageEncoding="UTF-8"%>
<%@ taglib prefix="s" uri="/struts-tags" %>
<!DOCTYPE html PUBLIC "-//W3C//DTD HTML 4.01 Transitional//EN" "http://www.w3.org/TR/html4/loose.dtd">
<html>
<head>
    <meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
    <title>S2-001</title>
</head>
<body>
<p>Hello <s:property value="username"></s:property></p>
</body>
</html>
```

然后在`main`文件夹下创建一个`resources`文件夹，内部添加一个`struts.xml`，内容为：

```xml
<struts>
    <package name="S2-001" extends="struts-default">
        <action name="login" class="com.mengsec.s2001.action.LoginAction">
            <result name="success">welcome.jsp</result>
            <result name="error">index.jsp</result>
        </action>
    </package>
</struts>
```

创建完毕的目录如图所示：

![image-20191028212239345](./images/07.webp)

接下来配置Tomcat服务器，在Mac上的话，直接`brew install tomcat`即可安装`tomcat9`，安装的路径为`/usr/local/Cellar/tomcat/9.0.27`。

添加一个本地的Tomcat服务器。

![image-20191028212557928](./images/08.webp)

配置好Tomcat服务器的路径。

![image-20191028212649942](./images/09.webp)

在这里，默认的`8080`端口与`burp`的`8080`端口冲突了，我修改为`8008`端口了。

![image-20191028212837833](./images/10.webp)

然后再点击`Deployment`，添加一个`artifacts`。

![image-20191028212937692](./images/11.webp)

创建完毕后保存配置即可。

然后点击左上角的绿色三角就可以运行了。

![image-20191028213137196](./images/12.webp)

测试一下Payload，在username中输入

```haml
%{1+1}
```

![image-20191028213237824](./images/13.webp)

至此我们的测试环境就搭建完毕了。
