---
title: kotlin备忘录速记
author: SGSG
blog_name: SGSG's Blog
blog_url: https://sgsgsama.github.io/
source_url: https://sgsgsama.github.io/development/kotlin_beginer
published_at: '2025-03-24'
archived_at: '2027-01-02'
category: 08-mobile-security
tags:
- Android
summary: 记录一些速查的kotlin高频函数和API，省的太久不写忘了
license: 版权归原作者所有
content_hash: sha256:a42098a6da08ca2aa29c4af94ffc2a9fade40e4e9454f4bd736ca3c80d44c564
---

> **原文标题**：kotlin备忘录速记
> **作者 / 博客**：SGSG（[SGSG's Blog](https://sgsgsama.github.io/)）
> **原文链接**：<https://sgsgsama.github.io/development/kotlin_beginer>
> **发布日期**：2025-03-24 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Posted 2025-03-24Updated 2025-12-09[Development](/categories/Development/)11 minutes read (About 1681 words)

记录一些速查的kotlin高频函数和API，省的太久不写忘了

#### 定义约定

##### 常量

```kotlin
val Name : Type = initVal
```

##### 变量

var Name : Type = initVal

##### 函数

```kotlin
(override... 修饰符) fun Name (para:paraType = deafultVal) : return Type{

}
```

##### 可为null

```kotlin
val Name : Type? = initVal/null
// 如果显式设置了类型,只有类型名后加?才可设为null

Name!!.member // !!后缀表示断言该量一定不为null
              // 条件表达式也可以智能推断是否为null
              //

val Name : Type = null?:deafultVal
// ?:是 Elvis运算符，当运算符左侧的值为null时返回运算符右侧设置的默认值
```

##### 类

```kotlin
// 主构造函数，参数前加val/var则无需在类主体中再次定义该成员
// open说明该类可被继承
// 父类的构造函数的调用接在主构造函数后
// 实现的接口接在父构造函数后，用逗号链接
(open) class Name(val member:Type,...) : FatherClassConstructor(para),interface{
    val member = initVal
    get()
    set()
    // get,set为内置关键字，可选，紧跟在对应成员后
    constructor(para):this(para)//重载构造函数，如果需要给主构造函数补参数
}
```

##### 修饰符

```kotlin
class ClassName(){
    public val member1 // 默认修饰符，可以任意访问
    private val member2 // 仅可在类内部访问
    protected val member3 // 只能被子类访问
    internal val member4 // 只能在同一文件中被访问
}
```

##### 定义委托

```kotlin
var Name by delegateObject
// 把变量的getter和setter委托给自定义类(即重载变量的getter和setter)
// 委托类需实现ReadWriteProperty<Any?, Type>或ReadOnlyProperty<Any?>接口
```

##### 储存函数

```kotlin
fun myFunc(){
    ...
}

fun main(){
    val FunctionVal = ::myFunc // 将函数作为变量存储须在函数名前加::
}
```

##### lambda

```kotlin
val Name:(paraType) -> returnType = {
    para -> body

// 后置lambda语法
// myFunc(Int,Int,(Int,Int)->Int)
// 当函数的最后一个参数是lambda时可以在调用函数时直接把lambda写在调用后面
myFunc(1,2){
    x,y -> x+y
}

}

val
```

##### 函数数据类型约定

```kotlin
(paraType1,ParaType2...) -> returnType
```

##### 泛型(模板类)约定

```kotlin
class tempClass<T>(val para:Type,val tempPara:T){

}
val Name = tempClass<Int>(para1,2)
```

##### 枚举类约定

```kotlin
enum class Name{
    enumName1,enumName2
}

val enumNum:Name = Name.enumName1
```

##### 数据类约定

```kotlin
data class Name(val value1:Type,val value2:Type...){
}
//专用于处理数据的类，没有任何执行操作的方法
//编译器会自动实现equals()，hashCode()，toString()，componentN()：component1()、component2() ... ，copy()这些方法
```

##### 单例对象约定

```kotlin
object Name{
}
和类相同，但是全局只存在一个实例，且无须自己创建，必须在定义时就初始化
```

##### 定义拓展属性

```kotlin
val typeName.extendPropertyName : dataType
get()//为拓展属性设置getter

fun typeName.extendFunctionName(para...) : returnType{

}
//拓展属性只能读取不能写入
```

##### 接口

```kotlin
interface InterfaceName{
    val member:Type
    fun function(para):return Type
    //接口只声明不实现，继承接口的类必须实现接口声明的所有内容(override)
}
```

#### 分支约定

##### if-else

```kotlin
if(condition){

}
else{

}
```

##### when

```kotlin
when(para){
    condition1 -> {body1}
    condition2 -> {body2}
    .....

}
```

#### 特殊约定

##### 分支，lambda返回值

分支,lambda的最后一个表达式的值会作为整个结构的返回值

```kotlin
x= if(true){
    "1"
}
else{
    "0"
}
// x="1"

x={2} // x=2
```

##### 字符串中嵌入表达式

```kotlin
"x= ${x.value}"
```

使用${}向字符串嵌入表达式

#### 帮手函数

##### repeat(times: Int, action: (Int) -> Unit)

重复执行某一操作，传入一个lambda，有一个从0开始的迭代器参数

```kotlin
repeat(5){
    it -> println(it)
}
// 0
// 1
// 2
// 3
// 4
```

##### let()

```kotlin
//before let
println(Obj.member1)
println(Obj.member2)
println(Obj.member3)

// after let
Obj.let{
    println(it.member1)
    println(it.member2)
    println(it.member3)
}
```

let后接一个lambda函数，可以把let前的对象用it关键字简写
lambda 最后一条语句的返回值会被作为let的返回值

##### apply()

```kotlin
Obj.apply{
    this.member= ....
    this.initFunc()
}
// tips : 可以实现链式调用
Obj.apply{
    member1 = ...
}.apply{
    member2 = ...
}.....
```

对目标对象做一系列操作，通过this访问目标对象，返回操作完的目标对象

##### forEach(action: (T) -> Unit)

forEach传入一个lambda，对目标集(List,set…)中的每一个元素执行该lambda

```kotlin
val test1=setOf(1,2,3,4,5)
   test1.forEach{
       println(it)
   }
// 1,2,3,4,5
```

##### map

对一个集合使用map，会返回一个数量相同的新集合，集合中的每个元素是原集合对应元素经过map中传入的lambda函数映射后所产生的

```kotlin
var aList=listOf(1,2,3,4,5,6,7,8)
var aAnotherList=aList.map{
    it*2
}
fun main() {
    println(aAnotherList)　// [2, 4, 6, 8, 10, 12, 14, 16]
}
```

##### filter

与map类似返回一个新集合，filter接受一个lambda，这个lambda以集合中的单个元素为参数，如果lambda返回值为true则在新集合中保留该元素，否则不保留

```kotlin
var aList=listOf(1,2,3,4,5,6,7,8)
var aAnotherList=aList.filter{
    it%2==0
}
fun main() {
    println(aAnotherList) // [2, 4, 6, 8]
}
```

##### fold()

累加器或叫求和函数，但并不局限于加法，这个函数的第一个参数是一个初始值，第二个参数是一个lambda表达式
需要确保lambda表达式的返回值和初始值的类型相同，lambda表达式接受两个参数，第一个参数被称作累加器，每次执行lambda初始值会被传进累加器，第二个参数是集合中的一个元素，用户可以自定义集合中的元素和累加器进行什么计算，最后fold会用lambda的返回值更新初始值，实现求和

```kotlin
var aList=listOf(1,2,3,4,5,6,7,8,9,10)
var sum=aList.fold(0){
    tot,cur->
    val tmp=cur*2
    tot+tmp
}

fun main() {
    println(aList) // [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    println(sum) // 110
}
```

##### sortedBy()

返回一个集合经过排序的结果，接受一个lambda作为参数，要求lambda的返回值是可排序的（字符串或数值），会把每个元素在lambda中计算出的返回值作为排序的依据

```kotlin
var aList=listOf(1,2,3,4,5,6,7,8,9,10)
var reversedList=aList.sortedBy{
    num -> -num
}

fun main() {
    println(aList) // [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    println(reversedList) // [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
}
```

#### 数据管理

##### 数组 array

```kotlin
val array = arrayOf<Type>(elem1,elem2,....) // 使用arrayOf初始化，单一类型，长度不可变
println(array[0]) // 使用下标访问
val arrry12 = array1+array2 //拼接两个数组
```

##### 列表(可变长数组) list

```kotlin
val aList=listOf(1,2,true,"123") // 使用listOf初始化，可以混合类型，不可修改元素，不可增减元素
println(aList.size) // 查询长度
println(aList[0]) // 下标访问
println(aList.indexOf("123))　// 3 ,若未找到返回-1
for (elem in aList) {
    // 使用 for 遍历
}
anotherList=mutableListOf(1,2,true,"123") // 可修改的列表
anotherList.add("4") // [1,2,true,"123","4"] //向末尾添加元素
anotherList.add(2,"4") // [1,2,"4",true,"123","4"]  // 向中间插入
anotherList.removeAt(0) // [2,"4",true,"123","4"]   // 按下标删除
anotherList.remove("123") // [2,"4",true,"4"] // 按值删除
anotherList.contains(2) //查询是否存在
2 in anotherList // 前者的另一写法
```

##### 集合 set

Set / mutableSet 同样 不可修/可修

```kotlin
val aSet=mutableSetOf("123",true,32)
// 有add，remove，contain，size，没有下标操作
// 基于每个类的hashCode()实现
```

##### 映射 map

Map / mutableMap 同样 不可修/可修

```kotlin
val aMap=mutableMapOf(
    "cake" to 10,
    "cookie" to 5,
	true to 22
)
println(aMap["cake"]) // 10 通过key访问value，不存在的key会返回null
// 有size属性
```

#####

#### Reference

<https://developer.android.com/courses/android-basics-compose/course>

kotlin备忘录速记

<https://sgsgsama.github.io/development/kotlin_beginer/>

###### Author

SGSG

###### Posted on

2025-03-24

###### Updated on

2025-12-09

###### Licensed under

#[Android](/tags/Android/)
