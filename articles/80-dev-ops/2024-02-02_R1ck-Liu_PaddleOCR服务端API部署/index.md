---
title: PaddleOCR服务端API部署
author: R1ck Liu
blog_name: R1ck's Portal
blog_url: https://rickliu.com/
source_url: https://rickliu.com/posts/ae013fcef565
published_at: '2024-02-02'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- API
- OCR
- PaddleOCR
- Python
- 服务部署
summary: PaddleOCR 服务端 API 部署记录，整理 PaddlePaddle、PaddleOCR 和 PaddleServing 的安装配置与接口调用流程。
license: 版权归原作者所有
content_hash: sha256:b9a719a047ac6c0efa64d54495c5469b7d2ac3bb9d6bc738f9247e0c2552681f
---

> **原文标题**：PaddleOCR服务端API部署
> **作者 / 博客**：R1ck Liu（[R1ck's Portal](https://rickliu.com/)）
> **原文链接**：<https://rickliu.com/posts/ae013fcef565>
> **发布日期**：2024-02-02 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

参加竞赛的软件需要使用服务端-客户端模型，前几天把内网穿透搭好之后，现在就可以着手服务端API的部署

软件中除了一些论文模型，我们还计划使用一些大厂的OCR推理模型，当然其中就包括PaddleOCR，所以这篇文章就用于记录PaddleOCR的搭建过程

## Paddle环境搭建

### 安装PaddlePaddle

首先访问PaddlePadlle的官网：<https://www.paddlepaddle.org.cn/>

和Pytorch官网十分类似，我们选择服务端平台的相应配置即可

需要注意的是，`paddle_serving_client`库需要用到`paddle.fluid`模块，而新版PaddlePaddle已经将其删除，所以我们需要安装一个旧一些的版本

选择旧版本安装

![](./images/01.webp)

这里我选择2.4.2版本

```shell
# CUDA 11.2
python3 -m pip install paddlepaddle-gpu==2.4.2.post112 -f https://www.paddlepaddle.org.cn/whl/linux/mkl/avx/stable.html
```

### 安装PaddleOCR

这里我们直接安装官方发布的最新版本

```shell
pip install paddleocr==2.7.0.3
```

除了安装pip包，我们还需要将PaddleOCR的github库克隆下来，由于该项目较大，我们选择下载为压缩包后到本地解压

### 准备PaddleServing的运行环境

进入pdserving的工作目录

```shell
cd PaddleOCR/deploy/pdserving/
```

安装serving，用于启动服务

```shell
wget https://paddle-serving.bj.bcebos.com/test-dev/whl/paddle_serving_server_gpu-0.8.3.post112-py3-none-any.whl
pip3 install paddle_serving_server_gpu-0.8.3.post112-py3-none-any.whl
```

安装client，用于转换模型

```shell
wget https://paddle-serving.bj.bcebos.com/test-dev/whl/paddle_serving_client-0.8.3-cp38-none-any.whl
pip3 install paddle_serving_client-0.8.3-cp38-none-any.whl
```

安装serving-app

```shell
wget https://paddle-serving.bj.bcebos.com/test-dev/whl/paddle_serving_app-0.8.3-py3-none-any.whl
pip install paddle_serving_app-0.8.3-py3-none-any.whl
```

## 模型转换

下载PP-OCR的推理模型

```shell
# 下载并解压 OCR 文本检测模型
wget https://paddleocr.bj.bcebos.com/PP-OCRv3/chinese/ch_PP-OCRv3_det_infer.tar -O ch_PP-OCRv3_det_infer.tar && tar -xf ch_PP-OCRv3_det_infer.tar
# 下载并解压 OCR 文本识别模型
wget https://paddleocr.bj.bcebos.com/PP-OCRv3/chinese/ch_PP-OCRv3_rec_infer.tar -O ch_PP-OCRv3_rec_infer.tar &&  tar -xf ch_PP-OCRv3_rec_infer.tar
```

用安装的paddle_serving_client把下载的inference模型转换成易于server部署的模型格式

```shell
# 转换检测模型
python3 -m paddle_serving_client.convert --dirname ./ch_PP-OCRv3_det_infer/ \
                                         --model_filename inference.pdmodel          \
                                         --params_filename inference.pdiparams       \
                                         --serving_server ./ppocr_det_v3_serving/ \
                                         --serving_client ./ppocr_det_v3_client/

# 转换识别模型
python3 -m paddle_serving_client.convert --dirname ./ch_PP-OCRv3_rec_infer/ \
                                         --model_filename inference.pdmodel          \
                                         --params_filename inference.pdiparams       \
                                         --serving_server ./ppocr_rec_v3_serving/  \
                                         --serving_client ./ppocr_rec_v3_client/
```

转换后可以得到下面四个新文件夹

![](./images/02.webp)

## 启动服务

在pdserver目录下执行如下指令

```shell
python3 web_service.py --config=config.yml &>log.txt &
```

此时，paddleocr服务进程会在后台部署，并将日志记录在log.txt中
