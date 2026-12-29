---
title: PHP反序列化 | Blog of AyaN0
author: AyaN0
blog_name: Blog of AyaN0
blog_url: https://ayan0.top/
source_url: https://ayan0.top/blog/php%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96
published_at: '2025-03-09'
archived_at: '2026-12-29'
category: 01-web-security
tags: []
summary: 首先要知道PHP是一门面向对象的语言 所以会碰到类，对象之类的概念 稍微补充一点罢，不然会听不懂的() 类 − 定义了一件事物的抽象特点。类的定义包含了数据的形式以及对数据的操作。 对象 − 是类的实例。 成员变量 − 定义在类内部的变量。该变量的值对外是不可见的，但是可以...
license: 版权归原作者所有
content_hash: sha256:50e33ff173872ea628e9a814a48492341ce9a8ceb85a732b68e45f91beff8bbc
---

> **原文标题**：PHP反序列化 | Blog of AyaN0
> **作者 / 博客**：AyaN0（[Blog of AyaN0](https://ayan0.top/)）
> **原文链接**：<https://ayan0.top/blog/php%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96>
> **发布日期**：2025-03-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# PHP反序列化学习

## 入门之前

首先要知道PHP是一门面向对象的语言

所以会碰到类，对象之类的概念

稍微补充一点罢，不然会听不懂的()

- **类** − 定义了一件事物的抽象特点。类的定义包含了数据的形式以及对数据的操作。
- **对象** − 是类的实例。
- **成员变量** − 定义在类内部的变量。该变量的值对外是不可见的，但是可以通过成员函数访问，在类被实例化为对象后，该变量即可成为对象的**属性**。
- **成员函数** − 定义在类的内部，可用于访问对象的数据。
- **继承** − 继承性是子类自动共享父类数据结构和方法的机制，这是类之间的一种关系。在定义和实现一个类的时候，可以在一个已经存在的类的基础之上来进行，把这个已经存在的类所定义的内容作为自己的内容，并加入若干新的内容。
- **父类** − 一个类被其他类继承，可将该类称为父类，或基类，或超类。
- **子类** − 一个类继承其他类称为子类，也可称为派生类。
- **多态** − 多态性是指相同的函数或方法可作用于多种类型的对象上并获得不同的结果。不同的对象，收到同一消息可以产生不同的结果，这种现象称为多态性。
- **重载** − 简单说，就是函数或者方法有同样的名称，但是参数列表不相同的情形，这样的同名不同参数的函数或者方法之间，互相称之为重载函数或者方法。
- **抽象性** − 抽象性是指将具有一致的数据结构（属性）和行为（操作）的对象抽象成类。一个类就是这样一种抽象，它反映了与应用有关的重要性质，而忽略其他一些无关内容。任何类的划分都是主观的，但必须与具体的应用有关。
- **封装** − 封装是指将现实世界中存在的某个客体的属性与行为绑定在一起，并放置在一个逻辑单元内。
- **构造函数** − 主要用来在创建对象时初始化对象， 即为对象成员变量赋初始值，总与new运算符一起使用在创建对象的语句中。
- **析构函数** − 析构函数(destructor) 与构造函数相反，当对象结束其生命周期时（例如对象所在的函数已调用完毕），系统自动执行析构函数。析构函数往往用来做"清理善后" 的工作（例如在建立对象时用new开辟了一片内存空间，应在退出前在析构函数中用delete释放）。

```php
<?php
class Site {//类
  /* 成员变量 */
  var $url;
  var $title;

  /* 成员函数 */
  function setUrl($par){
     $this->url = $par;
  }

  function getUrl(){
     echo $this->url . PHP_EOL;
  }

  function setTitle($par){
     $this->title = $par;
  }

  function getTitle(){
     echo $this->title . PHP_EOL;
  }
}
$a=new Site();//创建对象
$a->setTitle('AyaN0');//调用成员方法
//或者$a->setTitle='AyaN0';

?>
```

## pop链构造

### `__construct()` 和 `__destruct()`

`__construct`：当对象**创建**时会自动调用，注意是创建的时候，也就是说有`new`的时候就会调用，在`unserialize`时是不会被自动调用的

```
__destruct()`：当对象被销毁时会自动调用；当新对象创建后，它后面一定会被自动销毁，也就是调用`__construct`后一定会调用`__destruct`；或者我们直接传入一个对象，它后面被销毁时也会调用`__destruct
```

可以看到，创建对象e时调用了`__construct`，然后输出序列化后的对象`t`，最后在销毁对象`t`时调用了`__destruct`

- 实例

  ```php
  <?php
  class User{

      public $username;

      public function __construct($username)
      {
          $this->username = $username;
          echo "__construct test";
      }

  }
  $test = new User("F0rmat");
  $ser = serialize($test);
  unserialize($ser);
  ?>
  //__construct test
  ```

  ```php
  <?php
  class User{

      public function __destruct()
      {
          echo "__destruct test</br>";
      }

  }
  $test = new User();
  $ser = serialize($test);
  unserialize($ser);
  ?>
  //__destruct test
  //__destruct test
  ```

### `__sleep()` 和 `__wakeup()`

`__sleep()` ：在对象被序列化**之前**被调用，就是说看到`serialize`时就会被调用，而且是先调用后再执行序列化

`__wakeup()`: 将在**字符串被反序列化之后被立即调用**，就是说**看到**`unserialize`**后就会被立即调用**

在看到`serialize($b)`后，它是先调用了`__sleep()`魔法函数，然后才执行了`echo`，输出了字符串

直接输入了**字符串**，当它执行了`unserialize`转换成对象后，就会最先调用`__wakeup()`，它的优先级最高

```php
<?php
class User{
    const SITE = 'uusama';

    public $username;
    public $nickname;
    private $password;

    public function __construct($username, $nickname, $password)
    {
        $this->username = $username;
        $this->nickname = $nickname;
        $this->password = $password;
    }

    // 重载序列化调用的方法
    public function __sleep()
    {
        // 返回需要序列化的变量名，过滤掉password变量
        return array('username', 'nickname');
    }

}
$user = new User('a', 'b', 'c');
echo serialize($user);
//O:4:"User":2:{s:8:"username";s:1:"a";s:8:"nickname";s:1:"b";}结果就是过滤掉了password的值
```

```php
<?php
class User{
    const SITE = 'uusama';

    public $username;
    public $nickname;
    private $password;
    private $order;

    public function __construct($username, $nickname, $password)
    {
        $this->username = $username;
        $this->nickname = $nickname;
        $this->password = $password;
    }

    // 定义反序列化后调用的方法
    public function __wakeup()
    {
        $this->password = $this->username;
    }
}
$user_ser = 'O:4:"User":2:{s:8:"username";s:1:"a";s:8:"nickname";s:1:"b";}';
var_dump(unserialize($user_ser));
/*
class User#1 (4) {
  public $username =>
  string(1) "a"
  public $nickname =>
  string(1) "b"
  private $password =>
  string(1) "a"
  private $order =>
  NULL
}
上面wakeup的函数作用是将username的变量值赋值给password变量。*/
```

### `__toString()`

`__toString()`魔术方法是最为最要的，在构造pop链中它往往是很关键的一环，在很多种情况下都会被调用，主要是下面这些：

1. `echo($obj)`或`print($obj)`**打印对象**时会触发
2. **反序列化对象**与字符串连接时
3. **反序列化对象**参与格式化字符串时
4. **反序列化对象**与**字符串**进行`preg_match`正则匹配)，因为php进行弱比较时会转换参数类型，相当于都转换成字符串进行比较
5. **反序列化对象**参与**格式化sql语句**时，绑定参数时(用的少)
6. **反序列化对象**经过**php字符串函数**时，如`strlen()`，`addslashes()`时(用的少)
7. 在`in_array()`方法中，第一个参数是**反序列化对象**，第二个参数的数组中有`tostring`返回的字符串的时候`tostring`会被调用
8. **反序列化对象**作为`class_exists()`的参数的时候(用的少)

通过看它被调用的情况，不难总结出，当对象被当成了字符串的时候，`__toString()`就会被调用，无论是将对象打印出来，还是将对象去与字符串进行比较，它都会被调用；这里要注意的是，必须要操作的是**对象**的时候，才会被调用

新建了对象`t`就直接打印它，照理说肯定是不会有任何回显的，因为只有字符串能被打印，对象肯定是不能被直接打印的，需要先将它序列化成字符串后才可以打印；但我们这直接打印发现它居然有输出，就是因为它按照操作字符串的方法去操作了对象，所以说调用了`__toString()`，然后将它的返回值输出了出来

```php
<?php
class User{

    public function __toString()
    {
       return '__toString test';
    }

}

$test = new User();
echo $test;
//__toString
```

### `__invoke()`

`__invoke`：当尝试以调用**函数**的方式调用一个**对象**时，`__invoke()`方法会被自动调用，而调用函数的方式就是在后面加上`()`，当我们看到像`return $function();`这种语句时，就应该意识到后面可能会调用`__invoke()`，下图是直接在对象后面加`()`调用

需要注意的是，这个魔术方法只在**PHP 5.3.0 及以上版本**有效

```php
<?php
class User{

    public function __invoke()
    {
       echo '__invoke test';
    }

}

$test = new User();
$test();
//__invoke test
```

### `__get()` 和 `__set()`

`__get()`：从**不可访问的属性中**读取值，或者说是**调用一个类及其父类方法中未定义属性时**，需要一个参数，代表不存在的属性值

`__set()`：当给一个未定义的属性赋值时，或者修改一个不能被修改的属性时(`private` `protected`)(用的不多)

`echo`语句调用了`__toString()`，然后它返回的是当前对象的`t`属性，但我们是没有定义`t`这个属性的，所以说会调用`__get()`，然后将返回值打印出来

```php
<?php
class User{
    public $var1;
    public  function __get($arg1)
    {
        echo $arg1;
    }

}
$test = new User();
$test->var2;
?>
    //var2
```

```php
<?php
class User{
    public $var1;
    public  function __set($arg1,$arg2)
    {
        echo $arg1.','.$arg2;
    }

}
$test = new User();
$test->var2=1;
?>
```

### `__call()` 和 `__callStatic()`

`__call`：在对象中调用类中不存在的方法时，或者是不可访问方法时被调用

`__callStatic`：在静态上下文中调用一个不可访问静态方法时被调用(用的不多)

比如说像这段代码，我们调用对象`t`中的方法`t2`，但因为类中没有方法`t2`，所以说就调用了`__call()`

```php
<?php
class User{

    public function __call($arg1,$arg2)
    {
        echo "$arg1,$arg2[0]";
    }

}
$test = new User();
$test->callxxx('a');
?>
//callxxx,a
```

```php
<?php
class User{

    public static function __callStatic($arg1,$arg2)
    {
        echo "$arg1,$arg2[0]";
    }

}
$test = new User();
$test::callxxx('a');
?>
//callxxx,a
```

这里先来学习一下双冒号的用法，双冒号也叫做范围解析操作符（也可称作 Paamayim Nekudotayim）或者更简单地说是一对冒号，可以用于访问静态成员，类常量，还可以用于覆盖类中的属性和方法。自 PHP 5.3.0 起，可以通过变量来引用类，该变量的值不能是关键字（如 self，parent 和 static）。与**__call**不同的是需要添加**static**，只有访问不存在的静态方法才会触发。

### `__clone()`

`__clone()`:当使用clone关键字拷贝完成一个对象后，新对象就会调用定义的魔术方法(如果存在)

```php
<?php
class User{

    public function __clone()
    {
        echo "__clone test";
    }

}
$test = new User();
$newclass = clone($test);
?>
//__clone test
```

### `__isset()`和`__unset`

`__isset()`:对不可访问属性调用`isset()`或者`empty()`时，`__isset()`会被调用

`__unset()`:对不可访问属性调用`unset()`时，`__unset()`会被触发

```php
<?php
class User{
    private $var;
    public  function __isset($arg1)
    {
        echo $arg1;
    }

}
$test = new User();
isset($test->var1);
?>
    //var1
```

```php
<?php
class User{
    public  function __unset($arg1)
    {
        echo $arg1;
    }

}
$test = new User();
unset($test->var1);
?>
    //var1
```

## 绕过

### 绕过 __wakeup:

- PHP5 < 5.6.25
- PHP7 < 7.0.10

当序列化后对象的参数列表中成员个数和实际个数不符合时会绕过 __wakeup()

//详见[SWPUCTF 2021 新生赛]no_wakeup

当然，也可以通过赋值来绕过__wake下面将执行的字符串置空的情况

使另一个构造好的变量和被控制的变量公用一个内存如

```
$t->c="system('ls /');";
$t->b=&$t->a;
//a未被wakeup置空的变量，执行的也是a,前面还有一个c->b的过程
```

### 绕过 O

有时会对构造的payload进行正则匹配

此时需要绕过一些必须绕过的关键词，如O

```
检查O开头的话，可以尝试数组绕过
serialize(array(new Test()))
如果是在整个字符串中检查的话，那没得跑
尝试用一下O+的方法绕过
O:4:"Demo":1:{s:10:"Demofile";s:8:"fl4g.php";} =>O:+4:"Demo":1:{s:10:"Demofile";s:8:"fl4g.php";}
```

gc机制

## 魔术方法的相互制衡

### `__wakeup()&__unserialize()`

从7.4.0开始，如果类中同时定义了 `__unserialize() 和 __wakeup()` 两个魔术方法，则只有 `__unserialize()` 方法会生效，__wakeup() 方法会被忽略

## 构链经验:

首先，找到注入点，注入点一般 被包裹在最内部(因为第一个执行，通过各种魔术方法将结果成功传输到外部并成功销毁对象)，接着内层的魔术方法要在紧邻的外层得到触发，(也就是为什么他被称为pop链的缘故)，最后成功销毁就算pop链构造成功了

## phar反序列化

`文件上传+文件包含+php反序列化`的命运共同体(雾)

先了解一下`phar`文件

### phar文件结构

- **stub文件标识**

可以理解为一个标志，格式为xxx`<?php xxx; __HALT_COMPILER();?>`，前面内容不限，但必须以`__HALT_COMPILER();`来结尾，否则phar扩展将无法识别这个文件为phar文件

- **manifest**

Phar文件中被压缩的文件的一些信息，其中Meta-data部分的信息会以序列化的形式储存（当文件操作函数通过`phar://`伪协议解析`phar`文件时就会将数据反序列化(漏洞利用点)

![1937992-20200602115238195-49897280](./images/01.webp)

- **contents**

被压缩的文件内容，在没有特殊要求的情况下，这个被压缩的文件内容可以随便写的，因为我们利用这个漏洞主要是为了触发它的反序列化

- **signature**

如果修改文件内容，签名就会失效，需要更换一个新的签名，在文件系统函数(`file_exist(),is_dir()`等)参数可控的情况下，配合phar伪协议就可以不依赖`unserialiaze()`直接进行反序列化

![1937992-20200602115337297-1986136175](./images/02.webp)

> [!NOTE]
>
> 要将`php.ini`中的`phar.readonly`选项设置为OFF，否则无法生成

```php
<?php
    class TestObject {
    }

    //@unlink("phar.phar");
    $phar = new Phar("phar.phar"); //后缀名必须为phar
    $phar->startBuffering();
    $phar->setStub("<?php __HALT_COMPILER(); ?>"); //设置stub,有时+一个GIF89a头在前面绕过
    $o = new TestObject();
    $phar->setMetadata($o); //将自定义的meta-data存入manifest
    $phar->addFromString("test.txt", "test"); //添加要压缩的文件
    //签名自动计算
    $phar->stopBuffering();
?>
```

php一大部分的文件系统函数在通过`phar://`伪协议解析phar文件时，都会将meta-data进行反序列化，测试后受影响的函数如下

| 受影响函数的列表 |  |  |  |
| --- | --- | --- | --- |
| fileatime | filectime | file_exists | file_get_contents |
| file_put_contents | file | filegroup | fopen |
| fileinode | filemtime | fileowner | fileperms |
| is_dir | is_executable | is_file | is_link |
| is_readable | is_writable | is_writeab | parse_ini_file |
| copy | unlink | stat | readfile |

## 反序列化字符逃逸
