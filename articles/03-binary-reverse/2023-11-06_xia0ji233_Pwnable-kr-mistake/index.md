---
title: Pwnable.kr-mistake
author: xia0ji233
blog_name: xia0ji233's blog
blog_url: https://xia0ji233.pro/
source_url: https://xia0ji233.pro/2023/11/06/pwnable_mistake
published_at: '2023-11-06'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags: []
summary: 运算符优先级所产生的漏洞
license: 版权归原作者所有
content_hash: sha256:a8fa44c848b1bf1835fabb1cad8a729ad9f8b8eef4db216cc9bf3f71caa791d1
---

> **原文标题**：Pwnable.kr-mistake
> **作者 / 博客**：xia0ji233（[xia0ji233's blog](https://xia0ji233.pro/)）
> **原文链接**：<https://xia0ji233.pro/2023/11/06/pwnable_mistake>
> **发布日期**：2023-11-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Pwnable.kr-mistake 这一关HINT已经给了，但是光看C真的很难分析出来

## 题目分析

根据所给信息

> We all make mistakes, let’s move on.
> (don’t take this too seriously, no fancy hacking skill is required at all)
>
> This task is based on real event
> Thanks to dhmonkey
>
> hint : operator priority
>
> ssh [mistake@pwnable.kr](mailto:mistake@pwnable.kr) -p2222 (pw:guest)

连接远程环境，下载 C 文件和二进制文件。

```c
#include <stdio.h>
#include <fcntl.h>

#define PW_LEN 10
#define XORKEY 1

void xor(char* s, int len){
    int i;
    for(i=0; i<len; i++){
        s[i] ^= XORKEY;
    }
}

int main(int argc, char* argv[]){

    int fd;
    if(fd=open("/home/mistake/password",O_RDONLY,0400) < 0){
        printf("can't open password %d\n", fd);
        return 0;
    }

    printf("do not bruteforce...\n");
    sleep(time(0)%20);

    char pw_buf[PW_LEN+1];
    int len;
    if(!(len=read(fd,pw_buf,PW_LEN) > 0)){
        printf("read error\n");
        close(fd);
        return 0;
    }

    char pw_buf2[PW_LEN+1];
    printf("input password : ");
    scanf("%10s", pw_buf2);

    // xor your input
    xor(pw_buf2, 10);

    if(!strncmp(pw_buf, pw_buf2, PW_LEN)){
        printf("Password OK\n");
        system("/bin/cat flag\n");
    }
    else{
        printf("Wrong Password\n");
    }

    close(fd);
    return 0;
}
```

可以看出来逻辑还是比较清楚的，就是会读取 password 文件的十个字节，异或 1 之后和你的输入比较，如果相等给 flag，在外面，它权限设置是没有问题的，二进制文件给了 s 权限位，password 对于普通用户也是不可读的。

但是问题是在这个运算

```c
fd=open("/home/mistake/password",O_RDONLY,0400) < 0
```

因为 = 的优先级比较低，因此它先一步算出来 `fd<0` 为假，值为 0，因此我们的 fd=0 就会在打开文件成功的时候恒成立。fd=0 使用 read 读取将读取标准输入的字符，也就是我们的输入。

因此我们随便给两串异或起来结果为 1 的即可。

## 题解

连接远程环境，输入 `0000000000` 和 `1111111111` 即可获得 flag。

![](./images/01.webp)

flag:`Mommy, the operator priority always confuses me :(`
