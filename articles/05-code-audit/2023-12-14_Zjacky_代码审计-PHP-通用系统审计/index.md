---
title: 代码审计 - PHP - 通用系统审计
author: Zjacky
blog_name: Zjacky Blog
blog_url: https://zjackky.github.io/
source_url: https://zjackky.github.io/post/code-audit-a-general-system-audit-z1uj4fj.html
published_at: '2023-12-14'
archived_at: '2027-01-02'
category: 05-code-audit
tags:
- Zjacky
- 代码审计
summary: '代码审计 - PHP - 通用系统审计‍ 前言本篇文章首发在先知社区(为先知打Call) 作者Zjacky(本人) 先知社区名称: Zjacky 原文链接为https://xz.aliyun.com/t/13866 代码审计篇章都是自己跟几个师傅们一起审计的1day或者0day(当然都是小公司较为简单)，禁止未经允许进...'
license: 版权归原作者所有
content_hash: sha256:7cd1118b16c7b090e6920132e3559a654b5ebe9655eaa4b8ec0cc763ac5cccde
---

> **原文标题**：代码审计 - PHP - 通用系统审计
> **作者 / 博客**：Zjacky（[Zjacky Blog](https://zjackky.github.io/)）
> **原文链接**：<https://zjackky.github.io/post/code-audit-a-general-system-audit-z1uj4fj.html>
> **发布日期**：2023-12-14 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

‍

# 前言

本篇文章首发在先知社区(为先知打Call) 作者Zjacky(本人) 先知社区名称: `Zjacky` 原文链接为<https://xz.aliyun.com/t/13866>

代码审计篇章都是自己跟几个师傅们一起审计的1day或者0day(当然都是小公司较为简单)，禁止未经允许进行转载，发布到博客的用意主要是想跟师傅们能够交流下审计的思路，毕竟审计的思路也是有说法的，或者是相互源码共享也OK，本次审计的目标是一套也是各大高校使用的通用系统，已经提交相关SRC平台进行修复

# 路由分析

直接看登录接口

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431449.png)

​​

路由为 /setting.php/index/login

‍

找对应源码

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431999.png)

​​

第一个接口setting对应Application下的文件

第二个接口Index对应Setting下的Controller文件名字

第三个接口为Controller的方法名字

‍

# 代码审计

## 上传

Application\Admin\Controller\UploadController.class.php

在这个路径下继承了一个upload控制器父类

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431500.png)

​

所以调用的接口如下

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431626.png)

​

实例化了一个`UploadFile()`​对象然后给他的属性赋值

重点关注以下代码

```php
$upload->exts = array('jpg', 'gif', 'png', 'jpeg'); // 设置附件上传类型
```

发现这里会调用`UploadFile()`​的魔术方法 跟进

```php
public function __set($name,$value){
    if(isset($this->config[$name])) {
        $this->config[$name]    =   $value;
    }
}
```

这里其实就是问题的本身，要是传进来的在config里头不存在则返回空，那么我们去看一下config的设置

```php
private $config =   array(
    'maxSize'           =>  -1,    // 上传文件的最大值
    'supportMulti'      =>  true,    // 是否支持多文件上传
    'allowExts'         =>  array(),    // 允许上传的文件后缀 留空不作后缀检查
    'allowTypes'        =>  array(),    // 允许上传的文件类型 留空不做检查
    'thumb'             =>  false,    // 使用对上传图片进行缩略图处理
    'imageClassPath'    =>  'ORG.Util.Image',    // 图库类包路径
    'thumbMaxWidth'     =>  '',// 缩略图最大宽度
    'thumbMaxHeight'    =>  '',// 缩略图最大高度
    'thumbPrefix'       =>  'thumb_',// 缩略图前缀
    'thumbSuffix'       =>  '',
    'thumbPath'         =>  '',// 缩略图保存路径
    'thumbFile'         =>  '',// 缩略图文件名
    'thumbExt'          =>  '',// 缩略图扩展名
    'thumbRemoveOrigin' =>  false,// 是否移除原图
    'thumbType'         =>  0, // 缩略图生成方式 1 按设置大小截取 0 按原图等比例缩略
    'zipImages'         =>  false,// 压缩图片文件上传
    'autoSub'           =>  false,// 启用子目录保存文件
    'subType'           =>  'hash',// 子目录创建方式 可以使用hash date custom
    'subDir'            =>  '', // 子目录名称 subType为custom方式后有效
    'dateFormat'        =>  'Ymd',
    'hashLevel'         =>  1, // hash的目录层次
    'savePath'          =>  '',// 上传文件保存路径
    'autoCheck'         =>  true, // 是否自动检查附件
    'uploadReplace'     =>  false,// 存在同名是否覆盖
    'saveRule'          =>  'uniqid',// 上传文件命名规则
    'hashType'          =>  'md5_file',// 上传文件Hash规则函数名
    );
```

emmm根本没有 `exts`​ 所以说后缀根本没有检测，可以从从调用的upload中查看

断到一个叫自动检查附件

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431802.png)

​

步进一下进入check函数存在检查文件类型

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431927.png)

​

再次跟进一下checkExt发现是一个很强的校验白名单

```php
private function checkExt($ext) {
    if(!empty($this->allowExts))
        return in_array(strtolower($ext),$this->allowExts,true);
    return true;
}
```

但是重点是他并没有赋值进去

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431053.png)

​​

在这进行反向验证，讲前面的属性修改为在config里头的内容

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431306.png)

​

再次进行断点跟到最后面的config的地方发现成功修改

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431428.png)

​

所以这套系统只要存在 `$upload->exts =`​ 这个的上传接口 就存在任意文件上传

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431633.png)

​

‍

## SQL(绕redis缓存)

直接看前台控制器了​​

找到这个路由存在sql的问题

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431839.png)

​

在这个代码里头，可以发现 `$count`​ 跟 `$listJson`​ 是关键

`$count`​的设置是为了不频繁查询，所以这里只要设置随机伪造的PHPSESSID就可以了

`$listJson`​ 的设置就尤为关键了 if (!$listJson) 这里的语句是 我的redis去查phone就是要查不到 为null才能执行下面的sql语句，所以phone就是要不存在的手机号才行，所以就直接随机phone就可以了，但是他在后续的代码中把这跟手机号给设置进了`redis`​中

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431982.png)

​

所以必须要把这跟`phone`​随机化来绕`redis`​的缓存才能进行正常注入

‍

## SSRF

这里全局搜索`curl_exec(`​ emm感觉是这里 确实是可控的

\Application\Course\Controller\DocumentController.class.php

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431107.png)

​

‍

从逻辑上来看

`$_SERVER['HTTP_AUTHORIZATION']`​ 跟 `$_SERVER['HTTP_X_OSS_PUB_KEY_URL']`​ 这两个值都得存在 他就不会进行403的跳转 那么这两个都是我们可控的只要在header头加入即可，之后就会将我们传入的base64编码的值进行解码后给到curl进行直接curl执行

```xml
Authorization: Basic QWxhZGRpbjpPcGVuU2VzYW1l
X-Oss-Pub-Key-Url: aHR0cDovL2RxM2JlMC5kbnNsb2cuY24=
```

远程测了一下也是完全没问题的

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431262.png)

​​

加入后返回两百

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431449.png)

​

最终也是测出了SSRF

![image](https://zjacky-blog.oss-cn-beijing.aliyuncs.com/blog/202312141431637.png)

​​

‍
