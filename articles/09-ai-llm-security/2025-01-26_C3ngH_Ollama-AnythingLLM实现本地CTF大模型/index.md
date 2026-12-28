---
title: Ollama+AnythingLLM实现本地CTF大模型
author: C3ngH
blog_name: C3ngH's B10g
blog_url: https://c3ngh.top/
source_url: https://c3ngh.top/post/ollama
published_at: '2025-01-26'
archived_at: '2026-12-29'
category: 09-ai-llm-security
tags:
- CTF-Misc
- DFIR
- Pentest
- Web Security
summary: '[!CAUTION] RAM小于16GB或只有老旧核显的电脑不推荐尝试 测试环境： R9-7945HX RTX4060 Laptop 8G 32G DDR5 5200MHz 模型推荐： llama3.1 - 8b：16GB
  RAM可用，可自定义prompt，较为全面 deepseek-'
license: 版权归原作者所有
content_hash: sha256:3a62606ccf562322d96d0c8dcc162ec675cd4d6d3abffd34e14145f018daa165
---

> **原文标题**：Ollama+AnythingLLM实现本地CTF大模型
> **作者 / 博客**：C3ngH（[C3ngH's B10g](https://c3ngh.top/)）
> **原文链接**：<https://c3ngh.top/post/ollama>
> **发布日期**：2025-01-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> [!CAUTION]
>
> RAM小于16GB或只有老旧核显的电脑不推荐尝试

测试环境：

- R9-7945HX
- RTX4060 Laptop 8G
- 32G DDR5 5200MHz

模型推荐：

- [llama3.1 - 8b](https://ollama.com/library/llama3.1)：16GB RAM可用，可自定义prompt，较为全面
- [deepseek-coder-v2 - 16b](https://ollama.com/library/deepseek-coder-v2)：32GB RAM可用，代码能力较强，可自定义prompt，安全限制较少
- [deepseek-r1 - 14b](https://ollama.com/library/deepseek-r1)：推理很强，但是生成答案速度比较慢，不太适合用于比赛，但很聪明

### 安装Ollama

在该链接中下载[Download Ollama](https://ollama.com/download)对应系统版本的Ollama，并将其安装在任意位置，Windows也可以在WSL2中进行安装。

![image-20250126144708535](./images/01.webp)

安装完成后双击快捷方式运行Ollama，然后在官网上查询想要部署的开源大模型 [Models - Ollama](https://ollama.com/search)，在Powershell中运行官网给出的命令即可进行安装并运行。

![image-20250126144914598](./images/02.webp)

#### 安装到其他盘

Ollama会默认安装到`C:\Users%username%\AppData\Local\Programs\Ollama`目录下，所有下载的模型都会安装到`C:\Users%username%.ollama\models`目录下，如有需求可以默认将下载的模型保存到其他盘。具体配置方法如下：

打开「系统环境变量」，新建一个系统变量OLLAMA_MODELS ，然后设置Ollama模型的存储路径。

变量名：OLLAMA_MODELS

变量值（路径）：D:\ZJNU\OLLAMA（修改为你需要的路径）

![image-20250126151645233](./images/03.webp)

然后再执行`ollama run`或`ollama pull`，模型将会默认安装到你设置的路径下

### 运行Ollama

现版本Ollama会默认添加环境变量，只需在命令行窗口中输入`ollama run 模型名称`即可使用大模型。

![image-20250126152218867](./images/04.webp)

### 安装AnythingLLM

该程序可为Ollama提供图形化界面，下载地址：[AnythingLLM | The all-in-one AI application for everyone](https://anythingllm.com/)，安装完成后进行如下配置：Provider选择Ollama，Model选择之前安装的，其余配置保持默认即可，如果修改过端口则需要修改对应端口。

![image-20250126153229712](./images/05.webp)

该配置日后也可以在设置中修改

![image-20250126153554445](./images/06.webp)

### 自定义Prompt和知识库

在AnythingLLM中设置工作区和Thread后可以设置自定义Prompt和自定义知识库

![image-20250126153925169](./images/07.webp)

![image-20250126154204838](./images/08.webp)

该过程花费时间可能较长，老版本AnythingLLM可能会出现假死机情况，可以少量多次进行移动，新版本有所改善。

完成后在AnythingLLM中提问大模型即可引用自定义上传的资料。

![image-20250126154350676](./images/09.webp)

### 配置端口（可选）

Ollama API 的默认访问地址和侦听端口是<http://localhost:11434，只能在装有> Ollama 的系统中直接调用。如果要在网络中提供服务，需在环境变量中修改 API 的侦听地址和端口为：

```
变量名：OLLAMA_HOST
变量值（端口）：:8000（注意前面有一个冒号）
```

只填写端口号可以同时侦听（所有） IPv4 和 IPv6 的:8000 端口。还需在Windows防火墙中开启远程访问。

### 允许浏览器跨域请求（可选）

Ollama 默认只允许来自127.0.0.1和0.0.0.0的跨域请求，如果你计划在其它前端面板中调用 Ollama API，比如Open WebUI，建议放开跨域限制：

```
变量名：OLLAMA_ORIGINS
变量值：*
```
