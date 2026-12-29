---
title: Python-多进程与多线程
author: Kingkk
blog_name: Kingkk's Blog
blog_url: https://www.kingkk.com/
source_url: https://www.kingkk.com/2018/02/python%E5%A4%9A%E8%BF%9B%E7%A8%8B%E4%B8%8E%E5%A4%9A%E7%BA%BF%E7%A8%8B
published_at: '2018-02-11'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags: []
summary: 对于一些扫描器、爬虫之类的，要实现高并发是很重要的，这就涉及到多进程与多线程了。 不得不说之前写的那篇多进程又臭又长，自己都懒得看，重写一遍，一切从简 利用多核cpu的优势，充分利用每个核心的功能 使用方法（默认开启的进程数为）
  from multiprocessing import Pool p = Pool() f...
license: 版权归原作者所有
content_hash: sha256:5eb616b32c4b8690850da28d8c491ba39e0179549f93b9ebc1231d15de746b40
---

> **原文标题**：Python-多进程与多线程
> **作者 / 博客**：Kingkk（[Kingkk's Blog](https://www.kingkk.com/)）
> **原文链接**：<https://www.kingkk.com/2018/02/python%E5%A4%9A%E8%BF%9B%E7%A8%8B%E4%B8%8E%E5%A4%9A%E7%BA%BF%E7%A8%8B>
> **发布日期**：2018-02-11 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### 前言

对于一些扫描器、爬虫之类的，要实现高并发是很重要的，这就涉及到多进程与多线程了。 不得不说之前写的那篇多进程又臭又长，自己都懒得看，重写一遍，一切从简

### 正文

##### 多进程

利用多核cpu的优势，充分利用每个核心的功能 使用方法（默认开启的进程数为）

from multiprocessing import Pool
p = Pool()
for i in task:
 p.apply_async(func-i,args=(…,…)) #加入进程
p.close() #关闭进程池才可以开始运行进程
p.join() #等待进程运行完毕

##### 多进程

一个进程下分配多线程执行任务，适合I/O密集型操作 使用方法

import threading
t = threading.Thread(target=func, args=(…,)) #创建线程
t.start() #启动进程
t.join() #等待进程结束

### 示例

如下是写的几个爬取wooyun镜像标题的脚本，分别用了几种方式实现 **初始脚本**

#encoding=utf8
import requests,re,time

url = ‘<http://localhost/wooyun/bugs.php'>
header = {‘User-Agent’:’Mozilla/5.0(compatible;MSIE9.0;WindowsNT6.1;Trident/5.0’}
all_page = 295

def search_wybug():
 start_time = time.time()
 for i in range(1,all_page):
 with open(‘d:/bugs.txt’,’a+’) as f:
 r = requests.get(url, params = {‘page’:i},headers=header)
 r.encoding = ‘utf8’
 bugs = re.findall(r’(.*?)’,r.text)
 for bug in bugs:
 f.write(bug.rstrip()+’\n’)
 print(‘done %d page’ % i)
 end_time = time.time()
 print(‘All consume %0.2f second’ % (end_time - start_time))

if __name__ == ‘__main__‘:
 search_wybug()

运行结果：耗时139.7s

![](http://blog.kingkk.com/wp-content/uploads/2018/02/search.png)

 **多线程**

#encoding=utf8
import os ,time,requests ,re,threading

url = ‘<http://localhost/wooyun/bugs.php'>
header = {‘User-Agent’:’Mozilla/5.0(compatible;MSIE9.0;WindowsNT6.1;Trident/5.0’}
thread_list = []
thread_num = 4
all_page = 295

def search_wybug(start ,end):
 start_time = time.time()
 print(‘task thread (%s)…’ % (threading.current_thread()))
 for i in range(start, end):
 with open(‘d:/bugs.txt’,’a+’) as f:
 r = requests.get(url, params = {‘page’:i},headers=header)
 r.encoding = ‘utf8’
 bugs = re.findall(r’(.*?)’,r.text)
 for bug in bugs:
 f.write(bug.rstrip()+’\n’)
 print(‘done %d page’ % i)
 end_time = time.time()
 print(‘Task %s runs %0.2f seconds.’ % (threading.current_thread(), (end_time - start_time)))

def main():
 start_time = time.time()
 for i in range(thread_num):
 start = i*(all_page//thread_num)
 end = (i+1)*((all_page//thread_num)-1)
 t = threading.Thread(target=search_wybug, args=(start,end))
 thread_list.append(t)
 for t in thread_list:
 t.start()
 for t in thread_list:
 t.join()
 end_time = time.time()
 print(“all consume %0.2f seconds” % (end_time - start_time))

if __name__ == ‘__main__‘:
 main()

运行结果：耗时57.84s

![](http://blog.kingkk.com/wp-content/uploads/2018/02/thread.png)

 **多进程**

#encoding=utf8
from multiprocessing import Pool
import os ,time,requests ,re

url = ‘<http://localhost/wooyun/bugs.php'>
header = {‘User-Agent’:’Mozilla/5.0(compatible;MSIE9.0;WindowsNT6.1;Trident/5.0’}
core_num = 4
all_page = 295

def search_wybug(start ,end):
 start_time = time.time()
 print(‘task pid (%s)…’ % (os.getpid()))
 for i in range(start, end):
 with open(‘d:/bugs.txt’,’a+’) as f:
 r = requests.get(url, params = {‘page’:i},headers=header)
 r.encoding = ‘utf8’
 bugs = re.findall(r’[(.*?)](bug_detail.*?)‘,r.text)
 for bug in bugs:
 f.write(bug.rstrip()+’\n’)
 print(‘done %d page’ % i)
 end_time = time.time()
 print(‘Task %s runs %0.2f seconds.’ % (os.getpid(), (end_time - start_time)))

def main():
 print(‘parent process %s’ % os.getpid())
 start_time = time.time()
 p = Pool()
 for i in range(core_num):
 start = i*(all_page//core_num)
 end = (i+1)*((all_page//core_num)-1)
 p.apply_async(search_wybug,args=(start,end))
 print(‘waiting for all subprocesses done……’)
 p.close()
 p.join()
 end_time = time.time()
 print(‘All consume %0.2f second’ % (end_time - start_time))

if __name__ == ‘__main__‘:
 main()

运行结果：耗时53.52s

![](http://blog.kingkk.com/wp-content/uploads/2018/02/process.png)

 **多线程+多进程**

#encoding=utf8
from multiprocessing import Pool
import os ,time,requests ,re,threading

url = ‘<http://localhost/wooyun/bugs.php'>
header = {‘User-Agent’:’Mozilla/5.0(compatible;MSIE9.0;WindowsNT6.1;Trident/5.0’}
thread_list = []
core_num = 4
thread_num = 5
all_page = 295

def search_wybug(start ,end):
 start_time = time.time()
 print(‘task thread (%s)…’ % (threading.current_thread()))
 for i in range(start, end):
 with open(‘d:/bugs.txt’,’a+’) as f:
 r = requests.get(url, params = {‘page’:i},headers=header)
 r.encoding = ‘utf8’
 bugs = re.findall(r’(.*?)’,r.text)
 for bug in bugs:
 f.write(bug.rstrip()+’\n’)
 print(‘done %d page’ % i)
 end_time = time.time()
 print(‘Task %s runs %0.2f seconds.’ % (threading.current_thread(), (end_time - start_time)))

def sw_thread(start ,end):
 print(‘task pid (%s)…’ % (os.getpid()))
 for i in range(thread_num):
 thread_start = start+i*((end-start)//thread_num)
 thread_end = start+(i+1)*((end-start)//thread_num)
 t = threading.Thread(target=search_wybug, args=(thread_start,thread_end))
 thread_list.append(t)
 for t in thread_list:
 t.start()
 for t in thread_list:
 t.join()

def main():
 print(‘parent process %s’ % os.getpid())
 start_time = time.time()
 p = Pool()
 for i in range(core_num):
 start = i*(all_page//core_num)
 end = (i+1)*((all_page//core_num)-1)
 p.apply_async(sw_thread,args=(start,end))
 print(‘waiting for all subprocesses done……’)
 p.close()
 p.join()
 end_time = time.time()
 print(‘All consume %0.2f second’ % (end_time - start_time))

if __name__ == ‘__main__‘:
 main()

运行结果：耗时105.78s

![](http://blog.kingkk.com/wp-content/uploads/2018/02/mixed.png)

### 总结：

单独使用多进程、多线程明显提升了程序运行的速度 然而使用多线程+多进程反而增加了cpu的开销，使得运行速度不如单独执行的快 **多进程**可以更好的利用cpu的多核，而且程序稳定性强，一个进程出错，其余进程可以继续运行 **多线程**更适合I/O密集型的操作，但是当一个线程出错时，操作系统就会强制停止整个进程，从而影响其他线程

---

补充一下，之前写的脚本有个小bug，原因是在取每个线程开始和结束范围的地方，当线程数或者进程数大了之后，就会漏掉几页，改进了下，start和end的取法如下

start = i*round(port_num/thread_num)
 end = (i+1)*(round(port_num/thread_num))

测试过了，可以取到所有范围内的值

---

- [← Previous Post](/2018/02/python-smtp发送邮箱/ "Python-smtp发送邮箱")
- [Next Post →](/2018/02/python闭包与装饰器/ "Python-闭包与装饰器")

##### [FEATURED TAGS](/tags/)

---

##### FRIENDS

- [mt](//98587329.github.io)
- [FAtwAER](//www.cflowerth.com)
- [lufei](//lufe1.cn)
- [gd](//0x3f97.github.io)
- [4dmin$5](http://www.lsafe.org)
- [theKingOfNight](http://www.thekingofnight.com/)
- [Hpdoger](http://www.thekingofnight.com/)
- [七月火](//mochazz.github.io/)
- [蒙尘](https://mengsec.com/)
- [Patrilic](https://patrilic.top/)
- [threedr3am](https://threedr3am.github.io/)
- [Ruilin](http://rui0.cn/)
- [zgao](https://zgao.top/)
- [zfjsec](https://www.zfjsec.com/)
