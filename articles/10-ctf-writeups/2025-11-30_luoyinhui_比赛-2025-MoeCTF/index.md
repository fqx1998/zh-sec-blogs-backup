---
title: 【比赛】2025-MoeCTF
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/871a9d6b
published_at: '2025-11-30'
archived_at: '2027-01-02'
category: 10-ctf-writeups
tags:
- 完结
summary: 由于一部分题目很久之前做的没有记笔记so拜谢sq大佬直接截图只记录较为重要部分嘿嘿 致谢 感谢sq大佬的wp 感谢 https://blog.csdn.net/2303_76585504/article/details/152668659
  不补了，仅记录笔记 补记笔记 Enchantment 标准银河字母 ez_锟斤拷...
license: 版权归原作者所有
content_hash: sha256:667f05172f5192d79c6f0715a1a8489a5926a156eb72b1ba9de7ac4a7fd8aa36
---

> **原文标题**：【比赛】2025-MoeCTF
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/871a9d6b>
> **发布日期**：2025-11-30 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

> 由于一部分题目很久之前做的没有记笔记so拜谢sq大佬直接截图只记录较为重要部分嘿嘿

## 致谢

- 感谢sq大佬的wp
- 感谢
  - <https://blog.csdn.net/2303_76585504/article/details/152668659>
- 不补了，仅记录笔记

## 补记笔记

### Enchantment

- 标准银河字母

  ![871a9d6b-1.png](./images/01.webp)

### ez_锟斤拷???

- 乱码恢复
- <http://www.mytju.com/classCode/tools/messyCodeRecover.asp>

## ez_ssl

![871a9d6b-2.png](./images/02.webp)

- http过滤找到ssl.log文件

  ![871a9d6b-3.png](./images/03.webp)
- tls首选项导入1.log
- 再搜http
- 追踪tls流可以看到文件和提示

  ![871a9d6b-4.png](./images/04.webp)

  ![871a9d6b-5.png](./images/05.webp)
- 爆破解压得到flag

## 万里挑一

- 脚本解压拿字典

```python
import zipfile,os
def unzip(path,zfile):
    file_path=path+os.sep+zfile
    desdir=path+os.sep+zfile[:zfile.index('.zip')]
    srcfile=zipfile.ZipFile(file_path)
    for filename in srcfile.namelist():
        srcfile.extract(filename,desdir)
        if filename.endswith('.zip'):
        #if zipfile.is_zipfile(filename):
            path=desdir
            zfile=filename
            unzip(path,zfile)
path=r'E:\\Downloads\\attachment\\1'
zfile=r'password.zip'
unzip(path,zfile)
```

```python
import os
#设置基础路径
base_path = r"E:\\Downloads\\attachment\\1\\password"
#创建输出文件
output_file= "all_passwords.txt"
with open(output_file,'w') as out_f:
#四层嵌套循环遍历e-9的所有组合
    for i in range(10):#第一级目录0-9
        for j in range(10):#第二级目录0-9
            for k in range(10):#第三级目录0-9
                for l in range(10):#第四级目录0-9
#构建当前文件路径
                    file_path=os.path.join(base_path,str(i),str(j),str(k),str(l),"pwd.txt")
                    try:
#读取文件内容
                        with open(file_path,'r') as in_f:
                            content = in_f.read().strip()
#提取冒号后的密码内容
                            if ':' in content:
                                password = content.split(':',1)[1].strip()
                                #写入到输出文件
                                out_f.write(password+'\n')
                            else:
                                print(f"格式错误：{file_path}")
                    except FileNotFoundError:
                        print(f"文件不存在：{file_path}")
                    except Exception as e:
                        print(f"处理错误{file_path}:{str(e)}")
print(f"所有密码已提取到{output_file}")
```

- 爆破后还有一层明文

> ![871a9d6b-6.png](./images/06.webp)

- 震惊，不愧是misc大手子
- `4D5A90000300000004000000`
- `bkcrack.exe -C 1.zip -c "明文.exe" -p 1.bin`
- `bkcrack -C 1.zip -k eec878a3 6808e48f 3aa41bd8 -U new.zip easy`
- 太搞笑了我原来还想偷懒不改密码，结果和我说密码错误。。。迷茫

## weird_photo

- 一把梭

## WebRepo

![871a9d6b-7.png](./images/07.webp)

- 随波逐流能看到有7-zip文件但
- 7-ZIP文件头：

```
37 7A BC AF 27 1C
```

- 学习了这篇[git泄露](/posts/3448eeda)做出来了，但文章还没学习完，后面有空再看

![871a9d6b-8.png](./images/08.webp)

- 也可以

> sq学长版本：
> git reset --hard 249ff41401736165cd4514cee7afcd31ecfe7d09回退到该版本

## Encrypted volume

![871a9d6b-9.png](./images/09.webp)

- `:@(s<"A3F:89x541Ux[<`
- vc解开

![871a9d6b-10.png](./images/10.webp)

## 哈基米难没露躲

![871a9d6b-11.png](./images/11.webp)

- 好有意思
- 服了，要学会去记事本粘贴下看看

![871a9d6b-12.png](./images/12.webp)

## 2048_master

![871a9d6b-13.png](./images/13.webp)

- 奇怪的是提示到16384有惊喜但不管是16384还是16384/2=8192都没有用，2048再上下左右几次就成功了嘻嘻

## MoeCTF指导版

![871a9d6b-14.png](./images/14.webp)

> 来自<https://zhuanlan.zhihu.com/p/1938149602994921660>
> 查阅 ProveYourLove 的题面可知七夕节会多一个 flag（七夕限定），因此第一题的答案是24

- 原来如此

![871a9d6b-15.png](./images/15.webp)

![871a9d6b-16.png](./images/16.webp)

![871a9d6b-17.png](./images/17.webp)

- 231410173

![871a9d6b-18.png](./images/18.webp)

![871a9d6b-19.png](./images/19.webp)

- 我服了。。。

![871a9d6b-20.png](./images/20.webp)

- 玩脑筋急转弯呢，incorrect后面那个！也要
- 我去太好玩了

![871a9d6b-21.png](./images/21.webp)

- 全选可以直接得到欸

![871a9d6b-22.png](./images/22.webp)

- 设置按钮翻转就可以了
- 好玩好玩哈哈哈哈哈
