---
title: SSTI
author: Potatowo
blog_name: Potatowo
blog_url: https://blog.potatowo.top/
source_url: https://blog.potatowo.top/2023/02/09/ssti
published_at: '2023-02-09'
archived_at: '2027-01-02'
category: 01-web-security
tags:
- WEB
summary: SSTI
license: 版权归原作者所有
content_hash: sha256:36f0aab4d94ef65eacd096c21c8e647b5dff4eb421091ced11b1aeb806850e94
---

> **原文标题**：SSTI
> **作者 / 博客**：Potatowo（[Potatowo](https://blog.potatowo.top/)）
> **原文链接**：<https://blog.potatowo.top/2023/02/09/ssti>
> **发布日期**：2023-02-09 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## sources:

<https://docs.jinkan.org/docs/jinja2/templates.html#builtin-filters>

<https://jinja.palletsprojects.com/en/3.1.x/templates/>

<https://dormousehole.readthedocs.io/en/latest/>

<https://xz.aliyun.com/t/9584>

## 2023FCTF热身赛filechecker_mini

打开题目，让我们上传一个文件：

![](./images/01.webp)

桌面上随便丢了个php文件进去提交看看会有啥情况：

![](./images/02.webp)

判断文件类型，(MIME绕过预定)

附件下载下来先看源码：

index.html：

![](./images/03.webp)

可以看出该网页使用模块渲染将result值渲染进index对应位置，那么就看下后端代码app.py：

```python
from flask import Flask, request, render_template, render_template_string
from waitress import serve
import os
import subprocess

app_dir = os.path.split(os.path.realpath(__file__))[0]
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = f'{app_dir}/upload/'

@app.route('/', methods=['GET','POST'])
def index():
    try:
        if request.method == 'GET':
            return render_template('index.html',result="ヽ(=^･ω･^=)丿 ヽ(=^･ω･^=)丿 ヽ(=^･ω･^=)丿")

        elif request.method == 'POST':
            f = request.files['file-upload']
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], f.filename)

            if os.path.exists(filepath) and ".." in filepath:
                return render_template('index.html', result="Don't (^=◕ᴥ◕=^) (^=◕ᴥ◕=^) (^=◕ᴥ◕=^)")
            else:
                f.save(filepath)
                file_check_res = subprocess.check_output(
                    ["/bin/file", "-b", filepath],
                    shell=False,
                    encoding='utf-8',
                    timeout=1
                )
                os.remove(filepath)
                if "empty" in file_check_res or "cannot open" in file_check_res:
                    file_check_res="wafxixi ฅ•ω•ฅ ฅ•ω•ฅ ฅ•ω•ฅ"
                return render_template_string(file_check_res)

    except:
        return render_template('index.html', result='Error ฅ(๑*д*๑)ฅ ฅ(๑*д*๑)ฅ ฅ(๑*д*๑)ฅ')

if __name__ == '__main__':
    serve(app, host="0.0.0.0", port=3000, threads=1000, cleanup_interval=30)
```

![](./images/04.webp)

上面大家都用`render_template()`就你爱用`render_template_string()`是吧（指指点点，一眼模板注入，那么我们就希望`file_check_res`里有我们能够执行的rce代码。`file_check_res`哪来的？倒退往上看。

```python
f.save(filepath)
file_check_res = subprocess.check_output(
	["/bin/file", "-b", filepath],
	shell=False,
	encoding='utf-8',
	imeout=1
	)
os.remove(filepath)
```

先保存filepath这样一个文件，`subprocess.check_output(command)`返回Linux命令行输出，然后再把filepath文件删除，那么这里的`file_check_res`就是`file -b {filepath}`的结果。往上看filepath其实就是将上传文件目录的绝对路径和该文件的文件名拼接起来来标定用户上传的这个文件在容器中的绝对位置。逻辑搞明白了，现在的重点就在于如何对一个文件使用`file -b` 命令后返回值中能回显我们所期望的值。动手操作下flie命令，发现其不会输出文件的内容只会输出其类型，

![](./images/05.webp)

代码中的-b参数作用：

```shell
-b 　#列出辨识结果时，不显示文件名称。
```

所以在文件名上动手脚的想法也破灭了（悲。

卡住了，向大佬博客寻求帮助，去guthub查找file命令源码。第一个仓库点开。

![](./images/06.webp)

点开tests里面是各种针对该`file`命令的[测试结果](https://github.com/file/file/tree/master/tests)

![](./images/07.webp)

这8个分别分别是在文本中写入bash脚本的4种情况和对应的用`file`命令执行的输出结果，可以看出如果文本内容为`#!/usr/bin`开头的那么输出结果中会显示文本中的其他内容。

![](./images/08.webp)

本地做测试：创建一个文本文件修改内容如下

![](./images/09.webp)

测试结果如下：

![](./images/10.webp)

显而易见，输出可控，可以进行模板渲染。新建一个文本文件内容如下，上传文件

![](./images/11.webp)

![](./images/12.webp)

存在ssti漏洞，开始利用，调用os模块

![](./images/13.webp)

![](./images/14.webp)

调用popen()方法。

![](./images/15.webp)

上传文件，获取flag。

---
