---
title: Typecho 反序列化漏洞导致前台getshell
author: Tuuu Nya
blog_name: Tuuu Nya's blog
blog_url: http://www.hackersb.cn/
source_url: http://www.hackersb.cn/shenji/239.html
published_at: '2017-10-26'
archived_at: '2026-12-29'
category: 01-web-security
tags:
- hexo
- hexo-theme
- hexo-blog
- typecho
- 反序列化
summary: Security researcher
license: 版权归原作者所有
content_hash: sha256:bff0e5956d9cc2b21f6c3f25b91daad42cbcf64aa7cc2ad2256db9b21d58036d
---

> **原文标题**：Typecho 反序列化漏洞导致前台getshell
> **作者 / 博客**：Tuuu Nya（[Tuuu Nya's blog](http://www.hackersb.cn/)）
> **原文链接**：<http://www.hackersb.cn/shenji/239.html>
> **发布日期**：2017-10-26 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最早知道这个漏洞是在一个微信群里，说是`install.php`文件里面有个后门，看到别人给的截图一看就知道是个PHP反序列化漏洞，赶紧上服务器看了看自己的博客，发现自己也中招了，相关代码如下：

![](./images/01.webp)

然后果断在文件第一行加上了die:

今天下午刚好空闲下来，就赶紧拿出来代码看看。

## 漏洞分析

先从`install.php`开始跟，229~235行：

要让代码执行到这里需要满足一些条件：

```
//判断是否已经安装
if (!isset($_GET['finish']) && file_exists(__TYPECHO_ROOT_DIR__ . '/config.inc.php') && empty($_SESSION['typecho'])) {
    exit;
}

// 挡掉可能的跨站请求
if (!empty($_GET) || !empty($_POST)) {
    if (empty($_SERVER['HTTP_REFERER'])) {
        exit;
    }

    $parts = parse_url($_SERVER['HTTP_REFERER']);
    if (!empty($parts['port']) && $parts['port'] != 80 && !Typecho_Common::isAppEngine()) {
        $parts['host'] = "{$parts['host']}:{$parts['port']}";
    }

    if (empty($parts['host']) || $_SERVER['HTTP_HOST'] != $parts['host']) {
        exit;
    }
}
```

首先是`$_GET['finish']`不为空，其次是`referer`需要是本站，比较容易实现。

继续跟反序列化的地方：

```
$config = unserialize(base64_decode(Typecho_Cookie::get('__typecho_config')));
```

首先使用`Typecho_Cookie`的`get`方法获取`__typecho_config`，`get`方法如下：

```
public static function get($key, $default = NULL)
{
    $key = self::$_prefix . $key;
    $value = isset($_COOKIE[$key]) ? $_COOKIE[$key] : (isset($_POST[$key]) ? $_POST[$key] : $default);
    return is_array($value) ? $default : $value;
}
```

可以看到给`$value`赋值这一行，如果`$_COOKIE`里面没有就从`$_POST`里面获取，所以我们测试漏洞的时候直接POST也是可以的，不用每次设置Cookie了。

反序列化漏洞要利用势必离不开魔术方法，我之前收集了一些和PHP反序列化有关的PHP函数：

```
__wakeup() //使用unserialize时触发
__sleep() //使用serialize时触发
__destruct() //对象被销毁时触发
__call() //在对象上下文中调用不可访问的方法时触发
__callStatic() //在静态上下文中调用不可访问的方法时触发
__get() //用于从不可访问的属性读取数据
__set() //用于将数据写入不可访问的属性
__isset() //在不可访问的属性上调用isset()或empty()触发
__unset() //在不可访问的属性上使用unset()时触发
__toString() //把类当作字符串使用时触发
__invoke() //当脚本尝试将对象调用为函数时触发
```

`install.php`中有一行：

```
$db = new Typecho_Db($config['adapter'], $config['prefix']);
```

其中Typecho_Db的构造函数如下，如果我们反序列化构造一个数组，其中`adapter`设置为一个类，那么就可以触发这个类的`__toString()`方法。

```
    /**
     * 数据库类构造函数
     *
     * @param mixed $adapterName 适配器名称
     * @param string $prefix 前缀
     * @throws Typecho_Db_Exception
     */
    public function __construct($adapterName, $prefix = 'typecho_')
    {
        /** 获取适配器名称 */
        $this->_adapterName = $adapterName;
        /** 数据库适配器 */
        $adapterName = 'Typecho_Db_Adapter_' . $adapterName;
```

然后我们全局搜索`__toString()`方法，发现两个有搞头的文件：

```
/var/Typecho/Feed.php
/var/Typecho/Db/Query.php
```

我这里跟一下`Feed.php`，查看`Feed.php`的`__toString（）`方法，其中第290行：

```
foreach ($this->_items as $item) {
    $content .= '' . self::EOL;
    $content .= '' . htmlspecialchars($item['title']) . '' . self::EOL;
    $content .= '' . $item['link'] . '' . self::EOL;
    $content .= '' . $item['link'] . '' . self::EOL;
    $content .= '' . $this->dateFormat($item['date']) . '' . self::EOL;
    $content .= '' . htmlspecialchars($item['author']->screenName) . '' . self::EOL;
    //省略........
}
```

其中调用了`$item['author']->screenName`，`$item`是`$this->_items`的foreach循环出来的，并且`$this->_items`是`Typecho_Feed`类的一个`private`属性。

我们可以利用这个`$item`来调用某个类的`__get()`方法，上面说过`__get()`方法是用于从不可访问的属性读取数据，实际执行中这里会获取该类的`screenName`属性，如果我们给`$item['author']`设置的类中没有`screenName`就会执行该类的`__get()`方法，我们继续来全局搜索一下`__get()`方法。

发现`/var/Typecho/Request.php`中的`__get()`方法如下：

```
public function __get($key)
{
    return $this->get($key);
}
```

跟进`$this->get()`方法如下：

```
public function get($key, $default = NULL)
{
    switch (true) {
        case isset($this->_params[$key]):
            $value = $this->_params[$key];
            break;
        case isset(self::$_httpParams[$key]):
            $value = self::$_httpParams[$key];
            break;
        default:
            $value = $default;
            break;
    }

    $value = !is_array($value) && strlen($value) > 0 ? $value : $default;
    return $this->_applyFilter($value);
}
```

这里没什么问题，但最后一行：

```
return $this->_applyFilter($value);
```

跟进一下发现：

```
private function _applyFilter($value)
{
    if ($this->_filter) {
        foreach ($this->_filter as $filter) {
            $value = is_array($value) ? array_map($filter, $value) :
            call_user_func($filter, $value);
        }

        $this->_filter = array();
    }

    return $value;
}
```

这个`foreach`里面判断如果`$value`是数组就执行`array_map`否则调用`call_user_func`，这俩函数都是执行代码的关键方法。而这里`$filter`和`$value`我们几乎都是可以间接控制的，所以就可以利用`call_user_func`或者`array_map`来执行代码，比如我们设置`$filter`为数组，第一个数组键值是`assert`，`$value`设置php代码，即可执行。

然后我们来完成Exploit如下：
