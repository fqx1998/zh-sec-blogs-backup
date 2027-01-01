---
title: ⑨BIE » Activiti/Workflow/bpmn 引擎代码执行问题
author: 9bie
blog_name: ⑨BIE
blog_url: https://9bie.org/
source_url: https://9bie.org/index.php/archives/954
published_at: '2027-01-01'
archived_at: '2027-01-01'
category: 01-web-security
tags:
- rce
- activiti
- workflow
- bpmn
summary: 前言正好实战遇到几次了，发出来记录一下直接先上参考文献：Activiti BPMN流程引擎使用不当导致的相关RCE问题代码也直接参考这个就行。一般我们只需要留意后台中是否有关键字，比如流程图。w...
license: 版权归原作者所有
content_hash: sha256:2588583d17e8ebacd7ff9d5a3f72d83b53b105e1a94fd56df9a344fbc2683066
---

> **原文标题**：⑨BIE » Activiti/Workflow/bpmn 引擎代码执行问题
> **作者 / 博客**：9bie（[⑨BIE](https://9bie.org/)）
> **原文链接**：<https://9bie.org/index.php/archives/954>
> **发布日期**：2027-01-01 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 前言

正好实战遇到几次了，发出来记录一下
直接先上参考文献：[Activiti BPMN流程引擎使用不当导致的相关RCE问题](https://moonsec.top/articles/82)

代码也直接参考这个就行。

一般我们只需要留意后台中是否有关键字，比如流程图。workflow之类的，或者查看返回包中的json

比如：

![1.jpg](./images/01.webp)

再比如：

![2.jpg](./images/02.webp)

我们只要确定我们能修改模型和部署模型的权限就成。

或者留意前端请求，长得像这样

![3.jpg](./images/03.webp)

落实到前端就是长得像这样：

![4.png](./images/04.webp)

只要这套站是java，并且我们有权限修改模型。

一般模型形式都是长得像这样

```json
{
    "resourceId": "eb39ae1e2dd14910a165323fdcfd807e",
    "properties": {
        "process_id": "test",
        "name": "rwar",
        "documentation": "",
        "process_author": "",
        "process_version": "2",
        "process_namespace": "archive_od",
        "executionlisteners": [],
        .....
}
```

或者是 在前端直接传输bpmn

![4.jpg](./images/05.webp)

这种的我们都能直接打。xml的话可以直接传xml，json的话可以用以下代码，转换为json

```java
byte[] b = "bpmn xml bytes";
InputStream bpmnStream = new ByteArrayInputStream(b);// 获取bpmn2.0规范的xml
XMLInputFactory xif = XMLInputFactory.newInstance();
InputStreamReader in = new InputStreamReader(bpmnStream, "UTF-8");
XMLStreamReader xtr = xif.createXMLStreamReader(in);
// 然后转为bpmnModel
BpmnModel bpmnModel = new BpmnXMLConverter().convertToBpmnModel(xtr);
// bpmnModel转json
BpmnJsonConverter converter = new BpmnJsonConverter();
com.fasterxml.jackson.databind.node.ObjectNode editorJsonNode = converter.convertToJson(bpmnModel);
System.out.println(editorJsonNode);
```

然后就可以调用class或者是EL代码直接执行了

# 后端审计

如果我们拿到的是一套代码如何快速发现利用点呢？

我们只需要三个条件

三个却一不可，少一个都跑不起来，落实到代码就是，`this.repositoryService.saveModel`的参数是否可控，能否获取到`processDefinitionId`的值，或者不用这个值，取决于代码运行时候要求的内容，还有就是最后的`this.runtimeService`能否运行我们的模型

对于[Activiti BPMN流程引擎使用不当导致的相关RCE问题](https://moonsec.top/articles/82)中给了个例子。

```c
runtimeService.startProcessInstanceByKey("hireProcessWithJpa", vars);
```

其中的`hireProcessWithJpa`key就是对应的bpmn的key，但是实际情况可能并不会使用startProcessInstanceByKey。
一个比较经典的情况就是

```java
ProcessInstanceBuilder processInstanceBuilder = this.runtimeService.createProcessInstanceBuilder();
if (processDefinitionId != null) {
processInstanceBuilder.processDefinitionId(processDefinitionId);
}
if (startVariables != null) {
processInstanceBuilder.variables(startVariables);
}
ProcessInstance instance = processInstanceBuilder.start();
```

这段代码就是根据`processDefinitionId`来启动流程，所以对于不通的代码我们要落实不同的方法，但是一般只要盯着`this.runtimeService`看就行

然后下次遇到这些，就能愉快的日下来辣
