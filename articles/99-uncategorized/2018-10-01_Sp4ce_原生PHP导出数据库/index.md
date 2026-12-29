---
title: 原生PHP导出数据库
author: Sp4ce
blog_name: Sp4ce's Blog
blog_url: https://0x20h.com/
source_url: https://0x20h.com/p/c371.html
published_at: '2018-10-01'
archived_at: '2026-12-29'
category: 99-uncategorized
tags:
- PHP
summary: 网上找了下相关代码基本都是有语法错误的，挑了个错误少的改了改
license: 版权归原作者所有
content_hash: sha256:15b9089c9849459043e8f933ab48ec9e5387a4e0b20cd8187d170764bc799dab
---

> **原文标题**：原生PHP导出数据库
> **作者 / 博客**：Sp4ce（[Sp4ce's Blog](https://0x20h.com/)）
> **原文链接**：<https://0x20h.com/p/c371.html>
> **发布日期**：2018-10-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

网上找了下相关代码基本都是有语法错误的，挑了个错误少的改了改

通过测试的环境

> CentOS7.1
> PHP7.2.10
> MySQL5.7.23
> Apache 2.4.34

代码如下

```php
<?php
set_time_limit(0);
header("Content-type:text/html;charset=utf-8");
//配置信息
$cfg_dbhost      = 'localhost';
$cfg_dbname      = '';//数据库名
$cfg_dbuser      = '';//数据库用户
$cfg_dbpwd       = '';//数据库密码
$cfg_db_language = 'utf8';
$to_file_name    = "dbname.sql"; //你即将导出的数据库命名
// END 配置
//链接数据库
$link = mysqli_connect($cfg_dbhost, $cfg_dbuser, $cfg_dbpwd);
mysqli_select_db($link, $cfg_dbname);

//选择编码
mysqli_query($link, "set names " . $cfg_db_language);

//数据库中有哪些表
$tables = mysqli_query($link, "SHOW TABLES FROM " . $cfg_dbname);
//将这些表记录到一个数组
$tabList = array();
while ($row = mysqli_fetch_row($tables)) {

    $tabList[] = $row[0];

}

echo "运行中，请耐心等待...<br/>";

$info = "-- ----------------------------\r\n";
$info .= "-- 日期：" . date("Y-m-d H:i:s", time()) . "\r\n";
$info .= "-- ----------------------------\r\n\r\n";
file_put_contents('./db_backup/'. $to_file_name, $info, FILE_APPEND);

//将每个表的表结构导出到文件
foreach ($tabList as $val) {
    $sql  = "show create table " . $val . ";";
    $res  = mysqli_query($link, $sql);
    $row  = mysqli_fetch_array($res);
    $info = "-- ----------------------------\r\n";
    $info .= "-- Table structure for `" . $val . "`\r\n";
    $info .= "-- ----------------------------\r\n";
    $info .= "DROP TABLE IF EXISTS `" . $val . "`;\r\n";
    $sqlStr = $info . $row[1] . ";\r\n\r\n";

    //追加到文件
    file_put_contents('./db_backup/'. $to_file_name, $sqlStr, FILE_APPEND);

    //释放资源

    mysqli_free_result($res);

}

//将每个表的数据导出到文件
foreach ($tabList as $val) {
    $sql = "select * from " . $val . ";";
    $res = mysqli_query($link, $sql);
    //如果表中没有数据，则继续下一张表
    if (mysqli_num_rows($res) < 1) {
        continue;
    }

    //
    $info = "-- ----------------------------\r\n";
    $info .= "-- Records for `" . $val . "`\r\n";
    $info .= "-- ----------------------------\r\n";
    file_put_contents('./db_backup/'. $to_file_name, $info, FILE_APPEND);

    //读取数据
    while ($row = mysqli_fetch_row($res)) {
        $sqlStr = "INSERT INTO `" . $val . "` VALUES (";
        foreach ($row as $zd) {
            $sqlStr .= "'" . $zd . "', ";
        }

        //去掉最后一个逗号和空格
        $sqlStr = substr($sqlStr, 0, strlen($sqlStr) - 2);
        $sqlStr .= ");\r\n";
        file_put_contents('./db_backup/'. $to_file_name, $sqlStr, FILE_APPEND);

    }

    //释放资源
    mysqli_free_result($res);

    file_put_contents('./db_backup/'. $to_file_name, "\r\n", FILE_APPEND);

}

echo "导出成功，文件路径:./db_backup/". $to_file_name;
?>
```
