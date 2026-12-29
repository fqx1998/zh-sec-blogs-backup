---
title: Linux 常用操作命令 1
author: zeroqing
blog_name: ZeroQing's blog
blog_url: https://www.zeroqing.com/
source_url: https://www.zeroqing.com/?p=161
published_at: '2026-05-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- Linux
- 技术分享
- 电脑技巧
- 运维
summary: 4、cp 命令 （用于复制文件，有copy之意，它还可以把多个文件一次性地复制到一个目录下） 5、mv 命令 …
license: 版权归原作者所有
content_hash: sha256:eb883a0f626b141cdd70ac8249d19e55a1b0333ed64cbb1e3a4522b4b6ea3c2d
---

> **原文标题**：Linux 常用操作命令 1
> **作者 / 博客**：zeroqing（[ZeroQing's blog](https://www.zeroqing.com/)）
> **原文链接**：<https://www.zeroqing.com/?p=161>
> **发布日期**：2026-05-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 这是一篇存档文章
>
> ## 文件操作命令
>
> ### 1.cd 命令
>
> （它用于切换当前目录，它的参数是要切换到的目录的路径，可以是绝对路径，也可以是相对路径）
>
> ```
> cd /home 进入 ‘/ home’ 目录
>
> cd .. 返回上一级目录
>
> cd ../.. 返回上两级目录
>
> cd / 返回跟目录
>
> cd - 返回上次所在的目录
>
> rm -f file1 删除’file1’⽂件
>
> rmdir dir1 删除’dir1’⽬录
>
> rm -rf dir1 删除’dir1’⽬录和其内容
>
> -rm -rf dir1 dir2 同时删除两个⽬录及其内容
> ```
>
> ### 2、pwd 命令
>
> ```
> pwd 显示工作路径
> ```
>
> ### 3、ls 命令
>
> ```
> ls 查看目录中的文件
>
> ls -l 显示文件和目录的详细资料
>
> ls -a 列出全部文件，包含隐藏文件
> ls -lh 查看⽂件和⽬录的详情列表（增强⽂件⼤⼩易读性）
>
> ls -lSr 查看⽂件和⽬录列表（以⽂件⼤⼩升序查看）
>
> tree 查看⽂件和⽬录的树形结构 （如果没有需要先安装 yum install tree）
>
> ls -R 连同子目录的内容一起列出（递归列出），等于该目录下的所有文件都会显示出来
>
> ls -al /proc/pid/exe 通过pid查询程序正在运行的路径
> ```

### 4、cp 命令

（用于复制文件，有copy之意，它还可以把多个文件一次性地复制到一个目录下）

```
-a 将文件的特性一起复制

-p 连同文件的属性一起复制，而非使用默认方式，与-a相似，常用于备份

-i 若目标文件已经存在时，在覆盖时会先询问操作的进行

-r 递归持续复制，用于目录的复制行为

-u 目标文件与源文件有差异时才会复制

-cp dir/* . 复制某目录下的所有文件至当前目录

cp -a dir1 dir2 复制目录

cp -a /temp/dir1 . 复制一个目录至当前目录

ln -s file1 link1 创建指向⽂件/⽬录的软链接

ln file1 lnk1 创建指向⽂件/⽬录的物理链接

touch -t 0712250000 file1 修改一个文件或目录的时间戳 - (YYMMDDhhmm)
```

### 5、mv 命令

```
-f force强制的意思，如果目标文件已经存在，不会询问而直接覆盖

-i 若目标文件已经存在，就会询问是否覆盖

-u 若目标文件已经存在，且比目标文件新，才会更新

mv old_dir new_dir 重命名/移动⽬录
```

### 6、rm 命令

```
-f ：就是force的意思，忽略不存在的文件，不会出现警告消息

-i ：互动模式，在删除前会询问用户是否操作

-r ：递归删除，最常用于目录删除，它是一个非常危险的参数
```

## 二、查看文件内容

### 7、cat 命令

（用于查看文本文件的内容，后接要查看的文件名，通常可用管道与 more 和 less 一起使用）

```
cat file1 从第一个字节开始正向查看文件的内容

cat -n file1 标示文件的行数

cat xxx.txt awk ‘NR%2==1’

tac file1 从最后一行开始反向查看一个文件的内容

more file1 查看一个长文件的内容

less file1 类似 more 命令，但允许方向操作

head -n 2 file1 查看一个文件的前两行

tail -f /log/msg 实时查看添加到⽂件中的内容

tail -n 2 file1 查看一个文件的最后两行

tail -n +1000 file1 从1000行开始显示，显示1000行以后的

cat filename | head -n 3000 | tail -n +1000 显示1000行到3000行

cat filename | tail -n +3000 | head -n 1000 从第3000行开始，显示1000(即显示3000~3999行)

grep ss hello.txt 在⽂件hello.txt中查找关键词 ss

grep ^s hello.txt 在⽂件hello.txt中查找以 s 开头的内容

grep [0-9] hello.txt 选择hello.txt⽂件中所有包含数字的⾏

sed 's/ss/mm/g' hello.txt 将hello.txt⽂件中的 ss 替换成 mm

sed '/^$/d' hello.txt 从hello.txt⽂件中删除所有空⽩⾏

sed '/ *#/d; /^$/d' hello.txt 从hello.txt⽂件中删除所有注释和空⽩⾏

sed -e '1d' hello.txt 从⽂件hello.txt 中排除第⼀⾏

sed -n '/s1/p' hello.txt 查看只包含关键词"s1"的⾏

sed -e 's/ *$//' hello.txt 删除每⼀⾏最后的空⽩字符

sed -e 's/s1//g' hello.txt 从⽂档中只删除词汇s1并保留剩余全部

sed -n '1,5p;5q' hello.txt 查看从第⼀⾏到第5⾏内容

sed -n '5p;5q' hello.txt 查看第5⾏

paste file1 file2 合并两个⽂件或两栏的内容

paste -d '+' file1 file2 合并两个⽂件或两栏的内容，中间⽤"+"区分

sort file1 file2 排序两个⽂件的内容

sort file1 file2 uniq

sort file1 file2 uniq -u

sort file1 file2 uniq -d

comm -1 file1 file2 ⽐较两个⽂件的内容(去除’file1’所含内容)

comm -2 file1 file2 ⽐较两个⽂件的内容(去除’file2’所含内容)

comm -3 file1 file2 ⽐较两个⽂件的内容(去除两⽂件共有部分)
```
