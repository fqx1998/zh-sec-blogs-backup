---
title: Qt与multithreading.Process模块使用中遇到的问题
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/qt%E4%B8%8Emultithreading-process%E6%A8%A1%E5%9D%97%E4%BD%BF%E7%94%A8%E4%B8%AD%E9%81%87%E5%88%B0%E7%9A%84%E9%97%AE%E9%A2%98
published_at: '2012-10-04'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 在改写cookiemonster时遇到了此问题，暂时通过将browser模块抽出来成为单独的py然后传参数execl解决，但仍不清楚为何Process中QApplication退出后开启新的event loop不可行…
license: 版权归原作者所有
content_hash: sha256:5891bea41de56b19986e3307e448e23d8f30084b93515088fa6087aef86c0b65
---

> **原文标题**：Qt与multithreading.Process模块使用中遇到的问题
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/qt%E4%B8%8Emultithreading-process%E6%A8%A1%E5%9D%97%E4%BD%BF%E7%94%A8%E4%B8%AD%E9%81%87%E5%88%B0%E7%9A%84%E9%97%AE%E9%A2%98>
> **发布日期**：2012-10-04 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

在改写cookiemonster时遇到了此问题，暂时通过将browser模块抽出来成为单独的py然后传参数execl解决，但仍不清楚为何Process中QApplication退出后开启新的event loop不可行

```python
from PyQt4.QtCore import *
from PyQt4.QtGui import *
from multiprocessing import Queue, Pipe, Process
import time
def test():
        print QApplication.instance()
        QApplication.quit()
        app = QApplication(sys.argv)
        win = QMainWindow()
        win.show()
        time.sleep(4)
        print app
        app.exec_()
def gao():
        p = Process(target=test,args=())
        p.start()
if __name__ == "__main__":
        app = QApplication(sys.argv)
        print app
        win = QMainWindow()
        win.show()
        QTimer.singleShot(2000,gao)
        app.exec_()
        print "quit"
```

这个运行的结果期待的是出现两个窗口，但实际上只出现一个窗口，输出

> <PyQt4.QtGui.QApplication object at 0xac44a2c>
> <PyQt4.QtGui.QApplication object at 0xac44a2c>
> <PyQt4.QtGui.QApplication object at 0xac44bec>
> QCoreApplication::exec: The event loop is already running

理论来说QApplication调用quit之后会结束当前运行的event loop，但实际上在这个例子中没有退出。而且父进程的event loop为何会影响子进程？还不明白，尚待研究

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/qt%e4%b8%8emultithreading-process%e6%a8%a1%e5%9d%97%e4%bd%bf%e7%94%a8%e4%b8%ad%e9%81%87%e5%88%b0%e7%9a%84%e9%97%ae%e9%a2%98/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/qt%e4%b8%8emultithreading-process%e6%a8%a1%e5%9d%97%e4%bd%bf%e7%94%a8%e4%b8%ad%e9%81%87%e5%88%b0%e7%9a%84%e9%97%ae%e9%a2%98/?share=facebook "Click to share on Facebook")
