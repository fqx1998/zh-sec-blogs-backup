---
title: Python-Flask框架
author: MooSe
blog_name: MooSe的小窝
blog_url: https://mooseqaq.github.io/
source_url: https://mooseqaq.github.io/2024/04/20/Python-Flask%E6%A1%86%E6%9E%B6
published_at: '2024-04-20'
archived_at: '2027-01-02'
category: 80-dev-ops
tags:
- CTF-Web 1
- Docker复现 1
- Linux 1
- Web-SSRF 1
- Web-awd 1
- Web-文件包含 1
- ctfshow 2
- 前端 2
- 数据库 1
- 文件包含 1
- 比赛 1
summary: Web开发入门篇初识Flask框架Flask的作用从博客应用到克隆一个facebook或者twitter，理论上你可以用Flask做任何事情。 有很多库可以直接使用，例如flask-sockets，flask-google-maps等
  而且Flask框架支持MySQL、Postgresql、Mon
license: 版权归原作者所有
content_hash: sha256:fd478c3794b828d27ce4094080ee66e7412f216d4dcae7ab7325160e9f44c625
---

> **原文标题**：Python-Flask框架
> **作者 / 博客**：MooSe（[MooSe的小窝](https://mooseqaq.github.io/)）
> **原文链接**：<https://mooseqaq.github.io/2024/04/20/Python-Flask%E6%A1%86%E6%9E%B6>
> **发布日期**：2024-04-20 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

MooSe2024-04-202024-07-08

# Web开发入门篇

## 初识Flask框架

### Flask的作用

从博客应用到克隆一个facebook或者twitter，理论上你可以用Flask做任何事情。

- 有很多库可以直接使用，例如flask-sockets，flask-google-maps等
- 而且Flask框架支持MySQL、Postgresql、MongoDB等诸多数据库。

可以用Flask框架实现的web应用类型：

1. 博客应用
2. 聊天应用
3. 仪表盘应用
4. RESTAPI
5. 管理页面
6. 邮件服务等

### 安装Flask

使用pip安装Flask：

- 在Pycharm打开终端

![image-20240402152235103](./images/01.webp)

- 输入指令,即可安装Flask库

```
pip install flask
```

![image-20240402152326886](./images/02.webp)

注：或者在setting中下载也可以

### Hello,World

创建一个文件**app.py**，只需简单的代码，即可写出Flask版本的Hello World

- 源代码：

```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello, World!'

if __name__ =="__main__":
    app.run(debug=True,port=8080)
```

- 在Pycharm中运行
- 显示如下：

```gams
* Serving Flask app "app" (lazy loading)
* Environment: production
* Debug mode: on
* Running on http://127.0.0.1:8080/ (Press CTRL+C to quit)
* Restarting with stat
* Debugger is active!
* Debugger PIN: 770-937-705
```

- 打开浏览器访问`http://127.0.0.1:8080/`就可以了

---

下面对该代码进行解析：

1. 导入 Flask 模块：

   - `from flask import Flask` 表示从 Flask 模块中导入 Flask 类，用于创建 Web 应用程序。
2. 创建 Flask 应用程序实例：

   - `app = Flask(__name__)` 创建了一个名为 `app` 的 Flask 应用程序实例。
   - `__name__` 是一个特殊变量，表示当前模块（即这个脚本文件）的名称。
3. 定义路由和视图函数：

   - `@app.route('/')` 是一个装饰器，用于将 URL 路径 `/` 映射到下面定义的视图函数 `hello_world()`。
   - `def hello_world():` 是一个视图函数，当用户访问根路径 `/` 时，会执行该函数。
   - `return 'Hello, World!'` 表示在用户访问根路径时，返回字符串 `'Hello, World!'` 作为响应内容。
4. 启动应用程序：

   - `if __name__ == "__main__":` 是一个条件语句，判断当前模块是否作为主程序运行。
   - ````
     app.run(debug=True, port=8080)
          是启动应用程序的代码。

          - `debug=True` 表示启用调试模式，当代码发生变化时，自动重新加载应用程序。
          - `port=8080` 指定应用程序监听的端口号为 8080。

     ### 运用HTML模板

     Flask使用**Jinja 2**模板引擎来分离数据逻辑和展示层。

     因此我们将模板文件按如下路径放置：

     ```bash
     Apps folder
     /app.py
     templates
        |-/index.html
     ````

即路径如下：

![image-20240404105820626](./images/03.webp)

![image-20240404105821893](./images/04.webp)

##### 文件一：**`app.py`**:

​ 使用模板时，视图函数应当返回`render_template()`的调用结果。例如下面的代码片段渲染模板`index.html`，并将渲染结果作为视图函数的返回值：

```
from flask import Flask, render_template
app = Flask(__name__)

@app.route('/hello')
def hello():
    return render_template('index.html', name="Alex")

if __name__ == '__main__':
    app.run(debug = True,port=8080)
```

##### 文件二：**`index.html`**:

在上面的代码中，模板文件`index.html`依赖于变量`name`，其内容如下：

```
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>
        {% if name %}
            Hello {{ name }}
        {% else %}
            Hello
        {% endif %}
    </title>
</head>
<body>
    <h2>
        {% if name %}
            Hello {{ name }}.
        {% else %}
            Hello.
        {% endif %}
    </h2>
</body>
</html>
```

### 使用表单

每个web应用都需要使用表单来采集用户数据。现在让我们使用Flask框架创建一个简单的表单来收集用户的基本信息，例如名称、年龄、邮件、兴趣爱好等

#### 创建

- 创建三个文件
- 一个app.py和两个模板html

![image-20240404110342367](./images/05.webp)

##### 文件一 `app_2.py`

```
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/form', methods=['POST', 'GET'])
def bio_data_form():
    if request.method == "POST":
        username = request.form['username']
        email = request.form['email']
        hobbies = request.form['hobbies']
        return redirect(url_for('showbio',
                                username=username,
                                email=email,
                                hobbies=hobbies))
    return render_template("bio_form.html")

@app.route('/showbio', methods=['POST', 'GET'])
def showbio():
    username = request.args.get('username')
    email = request.args.get('email')
    hobbies = request.args.get('hobbies')
    return render_template("show_bio.html",
                           username=username,
                           email=email,
                           hobbies=hobbies)

if __name__ == '__main__':
    app.run(debug=True)
```

##### 文件二 **`bio_form.html`**

```
<!DOCTYPE html>
<html>
<head>
    <title>Bio Data Form</title>
</head>
<body>
    <h1>Bio Data Form</h1>
    <form action="/showbio" method="post">
        <label>Username</label>
        <input type="text" name="username"><br>
        <label>Email</label>
        <input type="email" name="email"><br>
        <label>Hobbies</label>
        <input type="text" name="hobbies"><br>
        <input type="submit" value="Submit">
    </form>
</body>
</html>
```

##### 文件三 **`show_bio.html`**:

```
<!DOCTYPE html>
<html>
<head>
    <title>Bio-Data Details</title>
</head>
<body>
    <h1>Bio-Data Details</h1>
    <hr>
    <h2>Username: {{ username }}</h2>
    <h2>Email: {{ email }}</h2>
    <h2>Hobbies: {{ hobbies }}</h2>
</body>
</html>
```

#### 实现过程

- 访问 `http://127.0.0.1:5000`

![image-20240404110748604](./images/06.webp)

- 在浏览器中打开

![image-20240404110909983](./images/07.webp)

- 注意要输入查看的具体路径
- 这样子就能实现表单啦

![image-20240404110931596](./images/08.webp)

**注：**

文件必须处于运行状态才能正常访问噢
