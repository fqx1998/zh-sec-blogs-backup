---
title: 【OPS.0x06】使用 Ollama 本地部署轻量LLM
author: arttnba3
blog_name: arttnba3's blog
blog_url: https://arttnba3.cn/
source_url: https://arttnba3.cn/2025/05/31/OPS-0X06-DEPLOY_OLLAMA
published_at: '2025-05-30'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Linux
- 运维
- DeepSeek
- Ollama
summary: 羊驼：会者不难
license: 版权归原作者所有
content_hash: sha256:6ec9472e39b72b4fa1e4761109c0d3c13b438cc35e27a0e22e8f985b1d049c72
---

> **原文标题**：【OPS.0x06】使用 Ollama 本地部署轻量LLM
> **作者 / 博客**：arttnba3（[arttnba3's blog](https://arttnba3.cn/)）
> **原文链接**：<https://arttnba3.cn/2025/05/31/OPS-0X06-DEPLOY_OLLAMA>
> **发布日期**：2025-05-30 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

羊驼：会者不难

# 0x00. 一切开始之前

众所周知最近这几年大语言模型挺火的，包括今年年初 DeepSeek-R1 的爆火也让同是华人的笔者感到自豪（毕竟 DeepSeek 团队是“全华班”），当然更多的闲话在这里继续瞎扯没啥意义，总而言之笔者也想在本地自己部署一些轻量级的 LLM 玩一玩，包括 DeepSeek、QWEN 之类的，看了一圈发现 Ollama 方案还是挺方便的，因此简单写一篇博客讲讲怎么使用 Ollama 自行部署 LLM

# 0x01. 安装并使用 Ollama

Ollama 是一个能够非常方便地在本地部署大模型的软件，提供了包括模型下载与管理、API 等功能，本节我们简单讲述如何安装与使用 Ollama

![](./images/01.webp)

> 注：不包含 Windows 或 FreeBSD 等其他操作系统的方案，因为笔者不用这些系统：（

## 方法一：使用 Docker 进行部署（推荐）

众所周知前面忘了中间忘了后面也忘了，总而言之使用 Docker 等带隔离机制的工具进行部署通常是更加安全的解决方案

首先将 ollama 官方的 docker 镜像拉到本地：

```shell
$ docker pull ollama/ollama
```

然后就能直接使用了？答案是肯定的也是否定的，虽然可以直接用 CPU 来运行本地模型，但是很明显用 GPU 跑是更快的，所以我们接下来还需要将显卡接入到容器当中

> 如果你手上刚好没有显卡，或者你想只用 CPU 来跑本地模型，你也可以直接创建一个容器来运行：）

### 为 NVIDIA GPU 进行配置

[NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/index.html) 是 NVIDIA 开发的能够让用户构建能使用 GPU 的容器的工具包，为了在容器当中使用 GPU，我们首先需要安装这一工具包

![image.png](./images/02.webp)

在 [这篇博客](https://arttnba3.cn/2023/08/31/OPS-0X00-DOCKER_ON_SERVER/) 当中笔者已经讲述了如何安装并使用 NVIDIA Container Toolkit 将显卡挂载到容器当中，这里我们就简单叙述一下如何在 SUSE 系的 Linux 发行版上完成这件事，首先我们需要添加 NVIDIA 的仓库：

```shell
$ sudo zypper ar https://nvidia.github.io/libnvidia-container/stable/rpm/nvidia-container-toolkit.repo
```

接下来安装 NVIDIA Container Toolkit：

```shell
$ sudo zypper --gpg-auto-import-keys install -y nvidia-container-toolkit
```

> 如果你使用的是 Gentoo 系统，可以直接安装社区移植到 Gentoo 仓库里的包：
>
> ```shell
> $ sudo emerge -av app-containers/nvidia-container-toolkit
> ```

然后配置 container runtime：

```shell
$ sudo nvidia-ctk runtime configure --runtime=docker
$ sudo systemctl restart docker
```

最后启动一个带 GPU 的 Ollama 容器，为了方便这里直接与本地共用网络：

```shell
$ docker run -d --network=host --gpus=all -v ollama:/root/.ollama --name ollama ollama/ollama
```

> 如果你的机器上有多张 GPU，而你想让你的容器只使用其中某一张，可以将 `--gpus=all` 改为 `--gpus='"device=显卡标号"'` 进行指定，其中显卡标号为使用 `nvidia-smi` 指令所获取的号码

Ollama daemon 默认会使用 `11434` 端口提供 API，因此我们可以将这个端口映射出来使用：

```shell
$ docker run -d --gpus=all -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

简单拉一个模型测试看看效果：

```shell
$ docker exec -it ollama ollama pull llama3.2
$ curl http://localhost:11434/api/chat -d '{
  "model": "llama3.2",
  "messages": [
    { "role": "user", "content": "你好我是丁真" }
  ]
}'
```

成功运行，不过返回结果的格式稍微有些抽象：

![](./images/03.webp)

当然，我们也可以通过命令行与 Ollama 进行交互，只需要运行如下命令进入交互界面：

```shell
$ docker exec -it ollama ollama run llama3.2
```

然后就是一个交互式的聊天界面了，可以输入 `/bye` 退出：

![](./images/04.webp)

### 为 AMD GPU 进行配置（🕊）

笔者手上没有 AMD 的 GPU（短期内大概率应该也不会也没钱买），所以这一节先空着🕊🕊🕊🕊🕊🕊

> 按照 [Ollama Docker](http://hub.docker.com/r/ollama/ollama) 的文档，可以运行如下命令创建带 AMD GPU 的容器，不过笔者没有试过，所以不保真：
>
> ```shell
> $ docker run -d --device /dev/kfd --device /dev/dri -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama:rocm
> ```

## 方法二：直接将 Ollama 安装到本地

笔者比较推荐的是通过发行版对应的包管理器进行安装，例如笔者的服务器使用的是 openSUSE Tumbleweed，直接通过 zypper 安装即可：

```shell
$ sudo zypper in ollama
$ sudo systemctl enable --now ollama
```

我们也可以通过官网的安装脚本将 Ollama 直接安装到本地，只需要运行：

```shell
$ curl -fsSL https://ollama.com/install.sh | sh
```

> 需要注意的是这个方式安装的 Ollama 会直接安装到 `/usr/local/bin/lib/ollama` 或是其他类似路径，然后会直接删除旧 ollama 的二进制文件，非常不优雅也不受包管理器管控，笔者不太喜欢：（

之后就能直接使用 ollama 了，这里还是简单随便测试一个模型：

```shell
$ ollama pull llama3.2
$ curl http://localhost:11434/api/chat -d '{
  "model": "llama3.2",
  "messages": [
    { "role": "user", "content": "你好我不是丁真" }
  ]
}'
```

LLAMA3.2 的回答幽默程度超出笔者想象：

![](./images/05.webp)

## Example. 部署 DeepSeek

感觉其实没啥好讲的，直接用 Ollama 拉到本地就行，这里注意根据自己需求决定拉的版本的参数数量，笔者本地的显卡只有 6G 所以先拉一个 7B 版本的 DeepSeek-R1 试试水：

```shell
$ ollama pull deepseek-r1:7b
```

还是简单测试一下，感觉回答没有刚刚 LLAMA3.2 灵光一闪的那么幽默：

![](./images/06.webp)

# 0x02. 通过 Web API 与 Ollama 进行交互

除了直接通过 shell 与 Ollama cli 聊天以外，我们还可以通过 Web API 与 Ollama 进行交互，Ollama 的基本架构如下图所示，其提供了一个 HTTP Server 供我们进行 HTTP 请求：

![](./images/07.webp)

对于部署在本地的 Ollama，其 Web 端口通常开放于 `11434` ，我们通常应当提交 POST 请求，下面我们看一些常见的 API 与例子

## 通过 /api/generate 进行简易交互

`/api/generate` 是一个简易的交互接口，用户可以通过该接口提供提示词让其生成单条回复，我们应当传入如下格式 JSON 数据作为输入：

```json
{
    "model": "模型名",
    "prompt" : "你的初始提示词"
}
```

以下是一个简易的例子：

```shell
$ curl http://localhost:11434/api/generate -d '{
  "model": "deepseek-r1:7b",
  "prompt":"我是丁真，我阿妈每天早上起来给我充瑞克五代"
}'
```

可以看到 Ollama 的回答都是割裂成好多条的：

![](./images/08.webp)

其回复通常遵循如下格式：

```python
# 未结束，会回复多个如下 json
{
    "model":"模型名",
    "created_at":"生成时间",
    "response":"单个 token",
    "done":false # 是否终止
}

# 已结束，会回复单个如下 json
{
    "model":"模型名",
    "created_at":"生成时间",
    "response":"", # 一定为空字符串
    "done_reason":"stop", # 终止原因
    "done":true, # 是否终止
    # 剩下这些参数👴就不写注释了
    "context":[
        # 有很多数字的数组
    ],
    "total_duration": 数字,
    "load_duration":数字,
    "prompt_eval_count":数字,
    "prompt_eval_duration":数字,
    "eval_count":数字,
    "eval_duration":数字
}
```

## 通过 /api/chat 使用 ChatML 格式进行交互

### 基本对话

`/api/chat` 是最常用的交互接口，通常我们应当传递入以下格式的 JSON 数据：

```json
{
    "model": "模型名",
    "messages" : [
        /* 符合 OpenAI 格式的消息上下文 */
    ]
}
```

其中 `"messages"` 参数我们需要传入符合 OpenAI 格式的消息上下文，即 [ChatML](https://github.com/openai/openai-python/blob/release-v0.28.0/chatml.md) （Chat Message Language） ，该格式虽然由 OpenAI 制定，但已经成为目前事实上的对话大模型标准，其基本结构应当为如下格式的数组：

```python
[
    {
        "role" : "角色",
        "content" : "消息"
    }
]
```

各字段说明如下：

- `"role"` ：该字段用以表示对话的角色，可选项有：
  - `"system"` ：系统消息，用以设定对话的初始背景
  - `"user"` ：用户输入的消息，表示用户的提问
  - `"assistant"` ：助手回答的消息，表示模型生成的回复
- `"content"` ：该字段用以表示角色所说的内容

例如以下是一个合法的请求：

```python
{
    "model": "deepseek-r1:7b",
    "messages" : [
        {
            "role" : "system",
            "content" : "你是游戏主播电棍，你现在正在进行直播，并针对观众的弹幕进行回复，你的回答应当符合他的直播风格"
        },
        {
            "role" : "user",
            "content" : "你是职业选手吗"
        }
    ]
}
```

而 ollama 的返回格式通常遵循如下格式，每次回复一个 json 直到终止：

```python
# 未结束，会回复多个如下 json
{
    "model":"模型名",
    "created_at":"生成时间",
    "message": {
        "role":"assistant",
        "content":"单个 token"
    },
    "done":false # 是否终止
}

# 已结束，会回复单个如下 json
{
    "model":"模型名",
    "created_at":"生成时间",
    "message": {
        "role":"assistant",
        "content":"" # 一定为空字符串
    },
    "done_reason":"stop", # 终止原因
    "done":true, # 是否终止
    # 剩下这些参数👴就不写注释了
    "total_duration": 数字,
    "load_duration":数字,
    "prompt_eval_count":数字,
    "prompt_eval_duration":数字,
    "eval_count":数字,
    "eval_duration":数字
}
```

使用 curl 编写请求还是太粗糙了，通常我们还是得将与模型间的交互整合到实际应用当中，下面是一个简易的 Python 示例程序：

```python
import requests
import json

def main():
    req_data = {
        "model": "deepseek-r1:7b",
        "messages" : [
            {
                "role" : "system",
                "content" : "你是游戏主播电棍，你现在正在进行直播，并针对观众的弹幕进行回复，你的回答应当符合他的直播风格"
            },
            {
                "role" : "user",
                "content" : "你是职业选手吗"
            }
        ]
    }
    req_url = 'http://localhost:11434/api/chat'

    reply = requests.post(req_url, data = json.dumps(req_data)).text.split('\n')
    reply_msg = ''
    for i in reply:
        if len(i) == 0:
            continue
        msg = json.loads(i)
        reply_msg += msg['message']['content']

    print(reply_msg)

if __name__ == '__main__':
    main()
```

因为模型的回答断断续续的，所以我们在 Python 脚本里拼了一下，可以看到 Deepseek 模型在回复中还会带有思考过程：

![电棍惨遭开除出职业选手籍](./images/09.webp)

## Example. 将 Ollama 接入 QQ bot

这里我们使用基于 [Shigure-Bot](https://github.com/arttnba3/Shigure-Bot) 这一 Bot SDK 开发的 Bot 应用 [Shione](https://github.com/arttnba3/Shione) 构建一个用于聊天的插件，Bot 后端使用兼容 [OneBot 11 API](https://github.com/botuniverse/onebot-11/) 的开源 NT QQ Protocol 的实现 [Lagrange.Core](https://github.com/LagrangeDev/Lagrange.Core) ，如何与这些框架进行对接以及具体使用方式留给读者课后自行阅读文档了（笑

首先编写一个核心函数用以处理模型的回复消息，这里笔者额外添加了一个在使用 Deepseek 时把思考过程删去的过程：

```go
func ParseOLLAMAReply(rawReplyMsg []byte) (string, error) {
	var respMsg string

	// original OLLAMA produce a list
	respJsonDataList := bytes.Split(rawReplyMsg, []byte("\n"))
	for _, respJsonData := range respJsonDataList {
		respJson := make(map[string]interface{})
		err := json.Unmarshal(respJsonData, &respJson)
		if err != nil {
			return "", errors.New(fmt.Sprintf("Error parsing reply: %v, original reply data:\n%v", err.Error(), respJsonData))
		}

		if respJson["done"].(bool) {
			break
		}

		respMsg += respJson["message"].(map[string]interface{})["content"].(string)
	}

	// DeepSeek model will always output this, but we do not need...
	if len(respMsg) > len("<think>") && respMsg[:len("<think>")] == "<think>" {
		splitRes := strings.Split(respMsg, "</think>\n")
		if len(splitRes) > 1 {
			respMsg = splitRes[1]
		}
	}

	return respMsg, nil
}
```

然后是消息请求函数，我们将请求直接发给对应路径即可：

```go
func RequestModel(provider string, url string, model string, headers map[string]interface{}, maxWaitingTime time.Duration, messages interface{}) ([]byte, error) {
    reqData := make(map[string]interface{})
	reqData["model"] = model
	reqData["messages"] = messages

	reqBodyJson, err := json.Marshal(reqData)
	if err != nil {
		return nil, err
	}

	req, err := http.NewRequest("POST", url, bytes.NewBuffer(reqBodyJson))
	if err != nil {
		return nil, err
	}

	req.Header.Set("Content-Type", "application/json")
	if headers != nil {
		for k, v := range headers {
			req.Header.Set(k, v.(string))
		}
	}

	client := &http.Client{
		Timeout: maxWaitingTime,
	}
	resp, err := client.Do(req)
	if err != nil {
		return nil, err
	}

	defer resp.Body.Close()

    if resp.StatusCode != 200 {
		return nil, errors.New("Response status code is " + strconv.Itoa(resp.StatusCode))
	}

	respBody, err := io.ReadAll(resp.Body)
	if err != nil {
		return nil, err
	}

    return respBody, nil
}
```

之后在上面再套一层，其根据不同的供应商选择调用不同的消息处理函数，这里我们只有 Ollama 所以只需要调用前面写的 `ParseOllamaReply`：

```go
func ChatWithAI(provider string, url string, model string, prompt string, headers map[string]interface{}, maxWaitingTime time.Duration, messages interface{}) (string, error) {
	var respMsg string

    respBody, err := RequestModel(provider, url, model, headers, maxWaitingTime, messages)
    if err != nill {
        return "", err
    }

	switch provider {
	case "Ollama":
		respMsg, err = ParseOLLAMAReply(respBody)
		if err != nil {
			return "", err
		}
		break
	default:
		return "", errors.New("Unknown provider: " + provider)
	}

	return respMsg, nil
}
```

之后可以自己预先构筑一个想要的上下文作为输入来构造一个自己想要的 bot 人格，下面简单测试一下：

![](./images/10.webp)
