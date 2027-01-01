---
title: 伪随机数
author: ctf
blog_name: 书鱼
blog_url: https://ctf.org.cn/
source_url: https://ctf.org.cn/2019/12/03/%E4%B9%8B%E5%89%8D%E7%9A%84/%E4%BC%AA%E9%9A%8F%E6%9C%BA%E6%95%B0
published_at: '2019-12-03'
archived_at: '2027-01-02'
category: 01-web-security
tags: []
summary: 在web安恒测试决赛的题目 参考几篇博客 <http://wonderkun.cc/index.html/?p=585> <https://www.anquanke.com/post/id/168308> 思路就很明显了 <https://www.openwall.com/phpmtseed/>随便下载一个版本，放到l...
license: 版权归原作者所有
content_hash: sha256:c251822793b089fad67710d07d28f33ff0246ed6710eecb751e9d892053ef2f9
---

> **原文标题**：伪随机数
> **作者 / 博客**：ctf（[书鱼](https://ctf.org.cn/)）
> **原文链接**：<https://ctf.org.cn/2019/12/03/%E4%B9%8B%E5%89%8D%E7%9A%84/%E4%BC%AA%E9%9A%8F%E6%9C%BA%E6%95%B0>
> **发布日期**：2019-12-03 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

#### 在比赛中多次遇到了伪随机数的问题-总结一下

在web安恒测试决赛的题目

```php
 <?php
#这不是抽奖程序的源代码！不许看！
header("Content-Type: textml;charset=utf-8");
session_start();
if(!isset($_SESSION['seed'])){
$_SESSION['seed']=rand(0,999999999);
}

mt_srand($_SESSION['seed']);
$str_long1 = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
$str='';
$len1=20;
for ( $i = 0; $i < $len1; $i++ ){
    $str.=substr($str_long1, mt_rand(0, strlen($str_long1) - 1), 1);
}
$str_show = substr($str, 0, 10);
echo "<p id='p1'>".$str_show."</p>";

if(isset($_POST['num'])){
    if($_POST['num']===$str){
        echo "<p id=flag>抽奖，就是那么枯燥且无味，给你flag{xxxxxxxxx}</p>";
    }
    else{
        echo "<p id=flag>没抽中哦，再试试吧</p>";
    }
}
show_source("check.php");
```

参考几篇博客
<http://wonderkun.cc/index.html/?p=585>
<https://www.anquanke.com/post/id/168308>
思路就很明显了

### Hack

#### 1、安装php_mt_seed

<https://www.openwall.com/php_mt_seed/>随便下载一个版本，放到linux下make就行了
使用的话直接

```
root@kali:~/桌面/php_mt_seed-3.4# ./php_mt_seed 42 42 0 61 48 48 0 61 0 0 0 61 37 37 0 61 2 2 0 61 11 11 0 61 54 54 0 61 1 1 0 61 37 37 0 61 2 2 0 61
```

#### 2、整理本题数据

我们先访问一下拿到前10位

![](./images/01.webp)

从博客参考中我们能看到，还需要整理

```php
<?php
$str = "GMaBclSbBc";
$randStr = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";

for($i=0;$i<strlen($str);$i++){
   $pos = strpos($randStr,$str[$i]);
   echo $pos." ".$pos." "."0 ".(strlen($randStr)-1)." ";
   //整理成方便 php_mt_seed 测试的格式
  //php_mt_seed VALUE_OR_MATCH_MIN [MATCH_MAX [RANGE_MIN RANGE_MAX]]
}
echo "\n";
?>
```

生成了

```
42 42 0 61 48 48 0 61 0 0 0 61 37 37 0 61 2 2 0 61 11 11 0 61 54 54 0 61 1 1 0 61 37 37 0 61 2 2 0 61
```

#### 3、使用php_mt_seed

```
root@kali:~/桌面/php_mt_seed-3.4# ./php_mt_seed 42 42 0 61 48 48 0 61 0 0 0 61 37 37 0 61 2 2 0 61 11 11 0 61 54 54 0 61 1 1 0 61 37 37 0 61 2 2 0 61
Pattern: EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62 EXACT-FROM-62
Found 0, trying 536870912 - 570425343, speed 115704937 seeds per second
seed = 552481257
Found 1, trying 4261412864 - 4294967295, speed 109971944 seeds per second
Found 1
```

拿到种子552481257
一般而言是会返回你php版本号的，一定要使用特定的版本才能得到正确下一步

#### 4、还原数据

```
<?php
mt_srand(552481257);
$str_long1 = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
$str='';
$len1=20;
for ( $i = 0; $i < $len1; $i++ ){
    $str.=substr($str_long1, mt_rand(0, strlen($str_long1) - 1), 1);
}

echo $str;
?>
```

`输出GMaBclSbBcDfVku346h4`

![](./images/02.webp)
