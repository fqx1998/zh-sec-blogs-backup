---
title: python3 pyside6学习笔记及实践（五）
author: R1ck Liu
blog_name: R1ck's Portal
blog_url: https://rickliu.com/
source_url: https://rickliu.com/posts/2df062c9f4f0
published_at: '2024-02-17'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- GUI
- PySide6
- Python
- Qt
- 学习笔记
summary: PySide6 学习笔记第五篇，整理 QTabWidget 和 QStackedWidget 的使用方式，记录多页面桌面应用的组织思路。
license: 版权归原作者所有
content_hash: sha256:a26e278e69ce613688fc97df85e49737806b2183a4ab6da89dbdc8a73dbf7cbe
---

> **原文标题**：python3 pyside6学习笔记及实践（五）
> **作者 / 博客**：R1ck Liu（[R1ck's Portal](https://rickliu.com/)）
> **原文链接**：<https://rickliu.com/posts/2df062c9f4f0>
> **发布日期**：2024-02-17 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

本系列文章为b站PySide6教程以及官方文档的学习笔记

原视频传送门如下

[![【已完结】PySide6百炼成真，带你系统性入门Qt](https://r1ck-blog.oss-cn-shenzhen.aliyuncs.com/a0589121b678174899c451c1a47538260e1b6e70.jpg@320w_200h_1c_!web-space-favlist-video.webp)

【已完结】PySide6百炼成真，带你系统性入门Qt

祝大家百炼成真，早日做出自己心仪的界面](https://www.bilibili.com/video/BV1c84y1N7iL "【已完结】PySide6百炼成真，带你系统性入门Qt")

官方文档链接：[Qt for Python](https://doc.qt.io/qtforpython-6/)

## 选项卡(QTabWidget)

### 创建选项卡

`QTabWidget` 提供了一个管理多个页面的堆栈，每个页面都有自己的选项卡标签。这使得用户可以通过选择不同的选项卡来切换不同的内容页面。

首先我们可以多创建几个`QWidget`实例，将其作为选项卡中的不同页面

```python
self.tab1 = QWidget()
self.tab1Layout = QVBoxLayout()
self.tab1Layout.addWidget(QPushButton('Button1'))
self.tab1Layout.addWidget(QLabel('Label1'))
self.tab1.setLayout(self.tab1Layout)

self.tab2 = QWidget()
self.tab2Layout = QVBoxLayout()
self.tab2Layout.addWidget(QPushButton('Button2'))
self.tab2Layout.addWidget(QLabel('Label2'))
self.tab2.setLayout(self.tab2Layout)

self.tab3 = QWidget()
self.tab3Layout = QVBoxLayout()
self.tab3Layout.addWidget(QPushButton('Button3'))
self.tab3Layout.addWidget(QLabel('Label3'))
self.tab3.setLayout(self.tab3Layout)
```

接下来我们创建一个选项卡`QTabWidget`实例，并使用`addTab`方法向其中添加页面

```python
self.tab = QTabWidget()
self.tab.addTab(self.tab1, 'Tab1')
self.tab.addTab(self.tab2, 'Tab2')
self.tab.addTab(self.tab3, 'Tab3')
```

效果如下

![](./images/01.gif)

### 常用属性和方法

前面创建的选项卡离真实软件中的选项卡样式还有很大差距

以Vscode中的选项卡为例，它不仅有关闭按钮和上下文菜单，还可以进行拖动

这需要我们配置选项卡的高级属性和方法

![](./images/02.gif)

我们可以使用`setTabsClosable`方法为选项卡增加关闭按钮

```python
self.tab.setTabsClosable(True)
```

使用`setMovable`方法让选项卡能够被拖动

```python
self.tab.setMovable(True)
```

此时选项卡就拥有关闭按钮且可拖动了，当然关闭功能还需绑定信号和槽

![](./images/03.gif)

### 常用信号

`tabCloseRequested`信号会在我们点击关闭按钮时触发，并返回关闭的选项卡的信号

我们可以将其与`removeTab`方法绑定，实现关闭选项卡的功能

```python
self.tab.tabCloseRequested.connect(lambda index: self.tab.removeTab(index))
```

剩下的三个信号也比较常用，后续在实践中也会用到

## 堆叠页面(QStackedWidget)

`QStackedWidget` 是一个容器控件，它可以包含多个子控件，但在任何给定时间只显示其中一个子控件。这对于实现向导界面或在同一位置显示不同内容的应用程序非常有用。

### 创建堆叠容器

与 `QTabWidget` 类似，我们可以通过创建多个 `QWidget` 实例作为不同的页面

```python
self.stack1 = QWidget()
self.stack1Layout = QVBoxLayout()
self.stack1Layout.addWidget(QPushButton('Stack Button 1'))
self.stack1Layout.addWidget(QLabel('Stack Label 1'))
self.stack1.setLayout(self.stack1Layout)

self.stack2 = QWidget()
self.stack2Layout = QVBoxLayout()
self.stack2Layout.addWidget(QPushButton('Stack Button 2'))
self.stack2Layout.addWidget(QLabel('Stack Label 2'))
self.stack2.setLayout(self.stack2Layout)

self.stack3 = QWidget()
self.stack3Layout = QVBoxLayout()
self.stack3Layout.addWidget(QPushButton('Stack Button 3'))
self.stack3Layout.addWidget(QLabel('Stack Label 3'))
self.stack3.setLayout(self.stack3Layout)
```

使用`addWidget`方法将页面添加到堆叠容器中。初始情况下，`QStackedWidget`会显示第一个添加的页面

```python
self.stackedWidget = QStackedWidget()
self.stackedWidget.addWidget(self.stack1)
self.stackedWidget.addWidget(self.stack2)
self.stackedWidget.addWidget(self.stack3)
```

效果如下

![](./images/04.webp)

### 切换页面

可以使用 `setCurrentIndex` 或 `setCurrentWidget` 方法来切换 `QStackedWidget` 中当前显示的页面：

```python
self.stackedWidget.setCurrentIndex(1)  # 切换到第二个页面
# 或者
self.stackedWidget.setCurrentWidget(self.stack3)  # 切换到第三个页面
```

`setCurrentIndex`传入页面的序号，而`setCurrentWidget`传入页面的实例名称

`QStackedWidget` 本身没有提供动画切换页面的功能。但是，我们可以通过结合使用 `QPropertyAnimation`来实现页面之间的平滑过渡动画。

### 过渡动画

我们新建一个堆叠页面的类，在其中重写`setCurrentIndex`函数，并加入动画效果

```python
class AnimatedStackedWidget(QStackedWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.animation = QPropertyAnimation(self, b"geometry")
        self.animation.setDuration(300)  # 动画持续时间，单位为毫秒

    def setCurrentIndex(self, index):
        self.animation.stop()  # 停止当前动画
        current_widget = self.currentWidget()
        next_widget = self.widget(index)

        # 获取堆叠窗口的几何信息
        stacked_widget_geometry = self.geometry()

        # 新页面的起始位置在堆叠窗口的下方
        next_widget_start_geometry = QRect(stacked_widget_geometry.x(), stacked_widget_geometry.y() + stacked_widget_geometry.height()/4, stacked_widget_geometry.width(), stacked_widget_geometry.height())

        # 新页面的结束位置与当前页面相同
        next_widget_end_geometry = stacked_widget_geometry

        next_widget.setGeometry(next_widget_start_geometry)  # 设置新页面的起始位置

        self.animation.setTargetObject(next_widget)
        self.animation.setStartValue(next_widget_start_geometry)
        self.animation.setEndValue(next_widget_end_geometry)

        super().setCurrentIndex(index)  # 切换到新页面
        self.animation.start()
```

这里使用了`QtCore`中的动画类`QPropertyAnimation`，并设置为位置动画，即平移

切换到新页面时会从下往上平移加载

最后我们在页面中添加几个切换按钮

```python
for i in range(3):
    btn = QPushButton(f"Go to page {i+1}")
    btn.clicked.connect(self.make_switcher(i))
    self.mainLayout.addWidget(btn)

def make_switcher(self, index):
    def switch():
        self.stackedWidget.setCurrentIndex(index)
    return switch
```

效果如下

![](./images/05.gif)

当然我们也可以加一下判断条件，**让动画更丝滑**

比如当新的页面被切换时，动画还没播放完，则停止当前动画
