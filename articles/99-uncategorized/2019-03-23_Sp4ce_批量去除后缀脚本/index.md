---
title: 批量去除后缀脚本
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/a483.html
published_at: '2019-03-23'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Python
summary: 批量去除一个文件夹目录下的文件后缀的脚本
license: 版权归原作者所有
content_hash: sha256:1b45356d4d058a6edbcf8c720e214c63af6560b7bccdf375d9ba67dd18736c0f
---

> **原文标题**：批量去除后缀脚本
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/a483.html>
> **发布日期**：2019-03-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

批量去除一个文件夹目录下的文件后缀的脚本

```python
'''
@Description:
@Author: Sp4ce
@Github: https://github.com/NS-Sp4ce
@LastEditors: Sp4ce
@Date: 2019-03-23 23:37:27
@LastEditTime: 2019-03-23 23:58:22
'''

import os
def getFileExt(path):
    ''' 获取指定目录下的所有指定后缀的文件名 '''

    f_list = os.listdir(path)
    for file in f_list:
        fileName=file
        #print(fileName)
        file_ext=os.path.splitext(file)[-1]
        #print(file_ext)
        #print(os.path.splitext(file)[0])
        if file_ext == '.下载': #指定后缀
            reNameFileExt(fileName)

def reNameFileExt(fileName):
    ''' 去除后缀'''
    newFileName = os.path.splitext(fileName)[0]
    oldFileName=path +'\\' +fileName
    changeFileName= path +'\\' +newFileName
    os.rename(oldFileName,changeFileName)

if __name__ == '__main__':

    path = ''
    getFileExt(path)
```
