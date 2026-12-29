---
title: 【Vue3】Vue3的系统性学习
author: woodwhale
blog_name: WoodWhale's Blog
blog_url: https://www.woodwhale.cn/
source_url: https://www.woodwhale.cn/vue3-learning
published_at: '2022-07-20'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 这下不得不用Vue3了...
license: 版权归原作者所有
content_hash: sha256:dc4c4a13a253ae2861961b2cc365a26bcde8a04537bbc1e60caf062dead3b475
---

> **原文标题**：【Vue3】Vue3的系统性学习
> **作者 / 博客**：woodwhale（[WoodWhale's Blog](https://www.woodwhale.cn/)）
> **原文链接**：<https://www.woodwhale.cn/vue3-learning>
> **发布日期**：2022-07-20 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 【Vue】Vue3的系统性学习

## 1、前言

之前在做一个springboot前后端分离项目的时候，前端使用的是Vue3。并不是说我会Vue3或者Vue2，而是Vue这东西是一个`渐进式`的框架，所有用啥可以学啥，随便学学就实现了一个功能了。但是在使用Vue3写前端的时候，遇到了非常多的麻烦，比如根本不会`typescript`，也不会使用最新的`setup`，同时语法还是使用老旧的Vue2，这就导致了虽然看起来我的前端功能完成了，但实际上其中的代码是一坨shit山的情况。

通过某个契机，准备进行Vue3的系统性学习。目前对于Vue的了解仅仅只有Vue2的一些语法格式，但是在本篇文章中，会进行Vue3的各种系统性学习。

## 2、Vue3介绍

由Vue2重构而来，使用MVVM架构编写。

- View
- ViewModel
- Model

系统的介绍就看看Vue的官方文档吧

对比Vue2，Vue3有何改进？

- 重写数据的双向绑定（Vue2使用`Object.defineProperty()`，Vue3使用`Proxy`）
- 优化了Vdom渲染
- 允许有多个根节点
- 智能导入，仅仅导入需要使用到的功能

## 3、开发环境

首先安装`nodejs`，前往官网下载，需求的版本 >= 12

再构建`vite`项目

为了快速访问npm中的资源，先安装一个`cnpm`或者给npm换源

```bash
npm install -g cnpm
```

到工作文件夹中输入如下代码进行构建

```bash
cnpm init vite@latest
```

选择构建`vue`项目

![image-20220708222508046](./images/01.webp)

我这里选择的是`vue-ts`版本

![image-20220708222640960](./images/02.webp)

构建成功如下：

![image-20220708222621537](./images/03.webp)

进入到创建好的init文件夹，进行install

![image-20220708222840027](./images/04.webp)

输入 `cnpm run dev` 进行启动项目

![image-20220708222920623](./images/05.webp)

进入本地，构建成功

![image-20220708222956403](./images/06.webp)

如果使用vscode进行开发，那么有很多的插件可以使用

![image-20220708223456041](./images/07.webp)

## 4、认识文件 & 文件夹

- `public`文件夹用于存放静态资源，例如图片
- `src`中是会被编译的源文件

  - `assets`虽然也是资源文件夹，但是其中的文件是会被编译的，例如图片可以编译成base64
  - `components`是用于存放公共组件，例如 页头 页尾
  - `App.vue`文件是应用于全局的vue文件
  - `main.ts`文件也是公共全局的ts文件
- `index.html`是首页文件，比较重要
- `package.json`是依赖管理配置
- `tsconfig.json`是typescript的配置文件
- `vite.config.ts`是vite的配置文件

在一个vue文件中，由三部分组成`template、script、style`

template在一个vue文件中只能有一个，scripte如果是setup模式，也只能有一个

## 5、模板语法 & Vue指令

在Vue3中，模板语法是非常快速进行数据解析的一种方式，例如我在script中得到的变量需要渲染到dom中，使用`{{ }}`的方式就可以套入

```ts
<template>
    <div>
        {{ msg }}
    </div>
</template>

<script setup lang='ts'>

let msg = "woodwhale"

</script>
```

同理，不仅仅支持字符串，还可以支持script语法，例如判断、api调用、计算等等

```ts
<template>
    <div>
        {{ msg.split("oo") }}
    </div>
</template>

<script setup lang='ts'>

let msg = "woodwhale"

</script>
```

接下来就是Vue常用的指令，`v-` 开头的，都是vue的指令

- v-text（用来显示文本）
- v-html（用来显示富文本）
- `v-if（判断）`
- `v-else-if`
- `v-else`
- v-show（用来控制元素的显示和隐藏）
- `v-on`（简写是`@`，表示给元素添加事件绑定，例如`@click`）
- `v-bind`（简写是`:`，用来绑定元素的属性Attr）
- `v-model`（表示数据的双向绑定）
- `v-for`（遍历）

## 6、Ref全家桶

到这里就是Vue3的用处非常多的`Ref`的出现了，这里介绍其全家桶套餐，分别是：

- ref
- Ref
- isRef
- shallowRef
- triggerRef
- customRef

分别由什么用呢？我们都来看一下：

### 6.1 ref与Ref

首先是`ref`和`Ref`，ref是一个方法，而Ref是一个类型

ref，其用法就是将一个数据进行双向绑定，可以通过交互达到改变数据的作用

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">{{ msg }}</div>
   </div>
</template>

<script setup lang='ts'>
import { Ref, ref } from "vue"

let msg: Ref<string> = ref("hello world")

const changeMsg = () => {
   msg.value = "changed msg"
}

</script>

<style>
</style>
```

在如上的例子中，使用`ref`绑定一个`msg`的变量（数据类型是`Ref`类，同时绑定泛型为`string`），在绑定完之后，给一个button绑定一个点击方法，点击之后就会将`msg.value`进行改变，注意需要使用`.value`的属性对其数值进行改变

看效果:

![chrome-202207101810523](./images/08.gif)

### 6.2 isRef

从名字就看得出来，是一个判断方法，其实就是`判断一个数据类型是否是Ref`

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">{{ msg }}</div>
   </div>
</template>

<script setup lang='ts'>
import { isRef, Ref, ref } from "vue"

let msg: Ref<string> = ref("hello world")

const changeMsg = () => {
   msg.value = "changed msg"
   console.log(isRef(msg))
}

</script>

<style>
</style>
```

运行后会在浏览器控制行log出`true`

![image-20220710142438181](./images/09.webp)

### 6.3 shallowRef

从名字看出来，shallo就是浅显的意思，也就是说，使用`shalloRef`是不会对深层属性进行双向绑定的

举个例子

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">{{ msg }}</div>
   </div>
</template>

<script setup lang='ts'>
import { shallowRef } from "vue"

let msg = shallowRef({ "woodwhale": "sheepbotany" })

const changeMsg = () => {
   console.log("尝试修改深层属性")
   msg.value.woodwhale = "another sheepbotany"
}

</script>

<style>
</style>
```

我们点击按钮时不会改变`msg.value.woodwhale`的

![chrome-202207103126865](./images/10.gif)

shalloRef只能对其value属性进行相应，所以上述代码可以改为

```ts
<script setup lang='ts'>
import { shallowRef } from "vue"

let msg = shallowRef({ "woodwhale": "sheepbotany" })

const changeMsg = () => {
   console.log("尝试修改深层属性")
   msg.value = { "woodwhale": "another sheepbotany" }
}
</script>
```

修改后运行效果如下：

![chrome-202207103402832](./images/11.gif)

### 6.4 triggerRef

从名字也可以看出，叫做`触发`，那么到底时什么意思呢？其实算一种强制刷新ref的绑定

例如在上述的`shallowRef`中，我们无法对`msg.value.woodwhale`这种深层属性进行修改，如果想要修改成功，就需要使用`triggerRef`来调用强制刷新

```ts
<script setup lang='ts'>
import { shallowRef, triggerRef } from "vue"

let msg = shallowRef({ "woodwhale": "sheepbotany" })

const changeMsg = () => {
   console.log("尝试修改深层属性")
   msg.value.woodwhale = "another sheepbotany"
   triggerRef(msg)
}
</script>
```

这样的也能达到实现修改shalloRef深层属性的效果

### 6.5 customRef

customRef是一个可以自定义相应式的ref，用法如下。如下的写法其实就是ref的原理

```typescript
<script setup lang='ts'>
import { customRef } from "vue"

function MyRef<T>(value:T) {
   return customRef((trank,trigger) => {
      return {
         get() {
            trank()  // 跟踪获取数据
            return value
         },
         set(newVal:T) {
            value = newVal
            trigger()   // 更新，刷新新数据
         }
      }
   })
}

let msg = MyRef<string>("woodwhale")
const changeMsg = () => {
   msg.value = "sheepbotany"
}
</script>
```

## 7、Reactive全家桶

### 7.1 reactive

最基本的`reactive`和`ref`的性质类似，但是一般使用`reactive`来修饰非基本类型，例如：数组、类与对象

而`ref`一般是用来进行修饰基本数据类型的，当然，非基本数据类型也可以修饰，但是其背后的底层逻辑还是会判断是否是基本数据类型，如果非基本数据类型，其会调用`toReactive`的方法，将其转换为`Reactive`类型

看一个基本的使用例子：

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">msg: {{ msg }}</div>
      <div style="margin-top: 10px;">obj: {{ obj }}</div>
   </div>
</template>

<script setup lang='ts'>
import { reactive } from 'vue';

let msg = reactive<number[]>([114,514])  // reactive只能传入非基本类型的数据，例如数组、object

let obj = reactive({
   name:"woodwhale"
})

const changeMsg = () => {
   msg.push(...[1,2,3])
   obj.name = "sheepbotany"
}

</script>

<style>
</style>
```

注意这里如果要给`msg`进行增删改，需要使用函数类型的增删改实现，例如`push`方法等，不能给其重新赋值

![chrome-202207130116193](./images/12.gif)

### 7.2 shallowReactive

和`shallowRef`类似，是浅层的数据绑定

在页面渲染完成之后，只能对浅层的数据进行修改

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">msg: {{ msg }}</div>
   </div>
</template>

<script setup lang='ts'>
import { shallowReactive } from 'vue';

let msg = shallowReactive({
   name: "woodwhale",
   deep: {
      deeper: {
         name: "sheepbotany"
      }
   }
})

const changeMsg = () => {
   msg.deep.deeper.name = "new sheepbotany"
}
</script>
```

上述代码就无法在web端实时渲染，虽然值确实是改变了，但是web端的显示渲染没有进行改变

![chrome-202207135421118](./images/13.gif)

但是如果在改变浅层数据的时候，一并改变深层数据，两者都会进行web端的渲染更新

```ts
<script setup lang='ts'>
import { shallowReactive } from 'vue';

let msg = shallowReactive({
   name: "woodwhale",
   deep: {
      deeper: {
         name: "sheepbotany"
      }
   }
})

const changeMsg = () => {
   msg.name = "new woodwhale"
   msg.deep.deeper.name = "new sheepbotany"
}
</script>
```

![chrome-202207135151618](./images/14.gif)

### 7.4 readonly

调用`readonly`方法进行一次数据的拷贝，copy的数据是无法进行修改的，只能读

```ts
<script setup lang='ts'>
import { reactive, readonly } from 'vue';

let msg = reactive({
   count: 1
})

let copy = readonly(msg)

copy.count++   // readonly无法修改

</script>
```

## 8、to全家桶

分别对如下几种`to`的方法进行举例讲解

### 8.1 toRef

使用`toRef`可以将数据类型转为`Ref`类型

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">state: {{ state }}</div>
   </div>
</template>

<script setup lang='ts'>
import { toRef } from 'vue';

const obj = {
   name: "woodwhale",
   sex: "man"
}

const state = toRef(obj, "name")

const changeMsg = () => {
   state.value = "new woodwhale"

   console.log("原始对象 --> ", obj)
   console.log("to后对象 --> ", state)
   // 会对自身数据进行更新，也会对原始数据进行更新，但是页面的视图是不会变化的（因为原始obj不是相应式的，如果原始obj是相应式的就会变化）
}

</script>

<style>
</style>
```

### 8.2 toRefs

将一个数据中的多个属性转为ref

```ts
<template>
   <div>
      <el-button @click="changeMsg">change</el-button>
      <div style="margin-top: 10px;">obj: {{ obj }}</div>
   </div>
</template>

<script setup lang='ts'>
import { reactive, toRefs } from 'vue';

const obj = reactive({
   name: "woodwhale",
   sex: "man"
})

let {name,sex} = toRefs(obj)

const changeMsg = () => {
   name.value = "sheepbotany"
   sex.value = "woman"
}

</script>
```

### 8.3 toRaw

`toRaw`就是将相应式的数据转为原始的数据类型

```ts
<script setup lang='ts'>
import { reactive, toRaw, toRefs } from 'vue';

const obj = reactive({
   name: "woodwhale",
   sex: "man"
})

const raw = toRaw(obj)

console.log("相应式 --> ", obj)
console.log("非相应式 --> ", raw)

</script>
```

![image-20220713233014245](./images/15.webp)

## 9、computed计算属性

所谓computed就是计算属性，也就是当依赖的属性发生变化的时候，才会触发其变更。如果依赖的值不发生改变，那么使用的就是缓存中的属性值。

```ts
<template>
   <div>
      <input v-model="first" type="text">
      <input v-model="second" type="text">
   </div>

   <div>{{name}}</div>
</template>

<script setup lang='ts'>
import { computed,ref } from 'vue';

let first = ref('woodwhale')
let second = ref('sheepbotany')

const name = computed(() => {
   return first.value + "----" + second.value
}) // 只要first或者second进行了改变，name就会进行改变，这就是computed

</script>

<style>
</style>
```

我们尝试进行first和second的修改：

![chrome-202207150101634](./images/16.gif)

发现name也是一个相应式，只不过进行了ref的组合计算

当然`computed`的使用方法还可以是对象的方式，使用`get`和`set`方法：

```ts
<template>
   <div>
      <input v-model="first" type="text">
      <input v-model="second" type="text">
   </div>

   <div>{{ name }}</div>
</template>

<script setup lang='ts'>
import { computed, ref } from 'vue';

let first = ref('woodwhale')
let second = ref('sheepbotany')

const name = computed({
   get() {
      return first.value + "----" + second.value   // 3. 触发get方法，页面获取真实的name
   },
   set(param) {
      second.value = param   // 2. 触发set方法
   }
})

setTimeout(() => {
   name.value = "new sheepbatany"
}, 1000)  // 1. 三秒后给 name 赋值

</script>

<style>
</style>
```

![chrome-202207151148039](./images/17.gif)

## 10、watch监听器

watch是vue3中的一个方法，可以监听数据的改变

### 10.1 ref浅监听

`watch`默认是浅监听，也就是如果一个`ref`对象有深层属性，是无法通过浅层监听而监听到的

```ts
<template>
   <div>
      <input v-model="msg" type="text">
   </div>

   <div>msg --> {{ msg }}</div>
   <div>old --> {{ o }}</div>
   <div>new --> {{ n }}</div>
</template>

<script setup lang='ts'>
import { ref, watch } from 'vue';

let msg = ref('woodwhale')
let n = ref("")
let o = ref("")

// 监听器，监听msg
watch(msg, (newVal, oldVal) => {
   n.value = newVal
   o.value = oldVal
})

</script>

<style>
</style>
```

![chrome-202207152817991](./images/18.gif)

我们可以观察到，每次改变`msg`的值，都会调用watch中的方法

### 10.2 ref深监听

在`watch`方法的第三个参数中设置`deep:true`就可以进行深层监听，这样就可以监听`ref`对象中的深层属性

```ts
<template>
   <div>
      <input v-model="msg.d.dd.ddd" type="text">
   </div>

   <div>msg --> {{ msg.d.dd.ddd }}</div>
   <div>old --> {{ o }}</div>
   <div>new --> {{ n }}</div>
</template>

<script setup lang='ts'>
import { ref, watch } from 'vue';

let msg = ref({
   d: {
      dd: {
         ddd: "woodwhale"
      }
   }
})
let n = ref("")
let o = ref("")

// 监听器，监听msg，使用deep功能，进行深度监听
watch(msg, (newVal, oldVal) => {
   n.value = newVal.d.dd.ddd
   o.value = oldVal.d.dd.ddd
}, { deep: true })

</script>

<style>
</style>
```

![chrome-202207151910127](./images/19.gif)

使用深层监听有一个缺点，那就是`newVal`和`oldVal`是一样的

### 10.3 默认执行

watch方法放在`setup`中是默认第一次不会执行的，也就是说，如果不改变监听的对象的属性，那么watch中的方法是不会进行调用的。

如果想让第一次执行就进行调用，那就需要使用到`immediate:true`了

```ts
<template>
   <div>
      <input v-model="msg.d.dd.ddd" type="text">
   </div>

   <div>msg --> {{ msg.d.dd.ddd }}</div>
   <div>old --> {{ o }}</div>
   <div>new --> {{ n }}</div>
</template>

<script setup lang='ts'>
import { ref, watch } from 'vue';

let msg = ref({
   d: {
      dd: {
         ddd: "woodwhale"
      }
   }
})
let n = ref()
let o = ref()

// 监听器，监听msg，使用deep功能，进行深度监听
watch(msg, (newVal, oldVal) => {
   n.value = newVal.d.dd.ddd
   if (oldVal === undefined) {
      o.value = "页面加载会调用"
   } else {
      o.value = oldVal.d.dd.ddd
   }
}, {
   deep: true,
   immediate: true
})

</script>

<style>
</style>
```

这里的watch中的方法就是页面已加载就进行调用了

![image-20220715113528073](./images/20.webp)

### 10.4 reactive监听

对于`reactive`的`watch`监听，无论是否加入`deep:true`，它都是深层监听，因为reactive定义的对象本来就是面向属性层次的。

加入一个reactive对象中有多个属性，但是我们仅仅想监听其中的某一个属性，可以将watch的第一个参数写成函数的形式，然后返回reactive对象的属性

```ts
<template>
   <div>
      <input v-model="msg.name" type="text">
   </div>
   <div>
      <input v-model="msg.name2" type="text">
   </div>

   <div>msg --> {{ msg }}</div>
</template>

<script setup lang='ts'>
import { reactive, watch } from 'vue';

let msg = reactive({
   name: "woodwhale",
   name2: "sheepbotany"
})

// 监听器，监听msg，使用deep功能，进行深度监听
watch(() => msg.name, (newVal, oldVal) => {
   console.log("new", newVal)
   console.log("old", oldVal)
})

</script>

<style>
</style>
```

![chrome-202207154532000](./images/21.gif)

这里我只对`name`属性进行了监听，而没有对`name2`进行监听

## 11、watchEffect监听器

watchEffect就是可以监听多个属性改变的监听器，其中存在的属性都会被监听

### 11.1 基本方法

```ts
<template>
   <div>
      <input v-model="msg" type="text">
   </div>
   <div>
      <input v-model="msg2" type="text">
   </div>

   <div>msg --> {{ msg }}</div>
   <div>msg2 --> {{ msg2 }}</div>
</template>

<script setup lang='ts'>
import { ref, watchEffect } from 'vue';

let msg = ref<string>("msg1")

let msg2 = ref<string>("msg2")

// 首次一定会调用
watchEffect(() => {
   console.log("msg --> ", msg.value)
   console.log("msg2 --> ", msg2.value)
})

</script>

<style>
</style>
```

### 11.2 预处理

如果我们需要在监听之前进行预处理呢？在匿名方法中传入一个参数就行了

```ts
<template>
   <div>
      <input v-model="msg" type="text">
   </div>
   <div>
      <input v-model="msg2" type="text">
   </div>

   <div>msg --> {{ msg }}</div>
   <div>msg2 --> {{ msg2 }}</div>
</template>

<script setup lang='ts'>
import { ref, watchEffect } from 'vue';

let msg = ref<string>("msg1")

let msg2 = ref<string>("msg2")

// 首次一定会调用
watchEffect((beforeMethod) => {
   console.log("msg --> ", msg.value)
   console.log("msg2 --> ", msg2.value)

   // 在调用上面两个log之前会调用beforeMethod中的匿名函数，页面首次调用除外
   beforeMethod(() => {
      console.log("before done!")
   })
})

</script>

<style>
</style>
```

### 11.3 关闭监听

如果我们想要关闭watchEffect的监听呢，也很简单调用`stop()`方法就可以了

```ts
<template>
   <div>
      <input v-model="msg" type="text">
   </div>
   <div>
      <input v-model="msg2" type="text">
   </div>

   <div>msg --> {{ msg }}</div>
   <div>msg2 --> {{ msg2 }}</div>

   <el-button @click="stopWatch">stop</el-button>
</template>

<script setup lang='ts'>
import { ref, watchEffect } from 'vue';

let msg = ref<string>("msg1")

let msg2 = ref<string>("msg2")

// 首次一定会调用
const watchVal = watchEffect((beforeMethod) => {
   console.log("msg --> ", msg.value)
   console.log("msg2 --> ", msg2.value)

   // 在调用上面两个log之前会调用beforeMethod中的匿名函数，页面首次调用除外
   beforeMethod(() => {
      console.log("before done!")
   })
})

// 关闭监听
const stopWatch = () => watchVal()

</script>

<style>
</style>
```

## 12、Vue3生命周期

在介绍了上述这么多的Vue3的语法糖，可以引入vue的声明周期函数来进行讲解了。

vue3中有一个`setup`的状态，对应vue2中的`beforeCreate`和`created`

这里先介绍六种生命周期函数:

- onBeforeMount
- onMounted
- onBeforeUpdate
- onUpdated
- onBeforeUnmount
- onUnmounted

```ts
<template>
   <div @click="countUpdate">{{ count }} 《-- 点击改变</div>
</template>

<script setup lang='ts'>
import { onBeforeMount, onBeforeUnmount, onBeforeUpdate, onMounted, onUnmounted, onUpdated, ref } from 'vue';

const count = ref<number>(0)
const countUpdate = () => {
   count.value++
}

console.log("setup")

onBeforeMount(() => {
   console.log("创建之前 --> onBeforeMount")
})

onMounted(() => {
   console.log("创建完成 --> onMounted")
})

onBeforeUpdate(() => {
   console.log("更新之前 --> onBeforeUpdate")
})

onUpdated(() => {
   console.log("更新完成 --> onUpdated")
})

onBeforeUnmount(() => {
   console.log("卸载之前 --> onBeforeUnmount")
})

onUnmounted(() => {
   console.log("卸载完成 --> onUnmounted")
})

</script>

<style>
</style>
```

一张图看如上的生命周期

![chrome-202207151613808](./images/22.gif)

这里的卸载按钮写在App.vue中

```ts
<template>

  <BaseViewVue v-if="flag"></BaseViewVue>

  <el-button @click="des">点击 {{ state }} baseView</el-button>

</template>

<script setup lang="ts">
import { ref } from 'vue';
import BaseViewVue from './layout/BaseView.vue'

let flag = ref(true)
let state = ref("销毁")
const des = () => {
  if (flag.value) {
    flag.value = false
    state.value = "挂载"
  } else {
    flag.value = true
    state.value = "销毁"
  }
}
</script>
```

## 13、父子组件传递参数

首先先编写一个父子组件

![image-20220716124749232](https://img-blog.csdnimg.cn/img_convert/1238de26b6fd45b03e0ec336d033f7f7.png)

 `BaseView`中引入`Content`、`Header`、`Menu`三块内容，其代码如下

```ts
<template>
   <div class="layout">
      <div>
         <Menu></Menu>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>
import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

</script>

<style lang="less" scoped>
.layout {
   display: flex;
}
</style>
```

### 13.1 父传子

将父组件的内容传递给子组件也很简单，例如在`BaseView`给`Menu`传递

```ts
<Menu :menuList="[1,1,4,5,1,4]" menuStr="114514"></Menu>
```

其中`menuStr`是普通类型的字符串，`menuList`是数组类型，需要使用`v-bind`，简写成`:`的形式

我们在`Menu`中进行接收父组件传递的两个参数

```ts
<template>
    <div>菜单</div>

    <div>{{ menuStr }}</div>

    <div>{{ menuList }}</div>
</template>

<script setup lang='ts'>
// 从父控件里传来的参数
type props = {
    menuStr: string
    menuList: number[]
}

defineProps<props>()
</script>

<style lang="less" scoped>
</style>
```

在`setup`和`ts`的情况下，使用`defineProps`接收传入的参数，应以一个`type`类型的`props`，其中存放的就是存入参数的申明

显示效果如下：

![image-20220716125310459](./images/23.webp)

当然，如果我们在子组件中想定义可有可无的参数，如何实现呢？

其实只要在type中加一个`?`表示可以省略就行了

```typescript
type props = {
    menuStr?: string,
    menuList?: number[]
}
```

但是这样就没有默认值了，如果需要默认值，在ts的环境下，使用`withDefaults`方法就可以了

子组件`Menu`的代码

```ts
<template>
    <div>菜单</div>

    <div>{{ menuStr }}</div>

    <div>{{ menuList }}</div>

</template>

<script setup lang='ts'>
type props = {
    menuStr?: string,
    menuList?: number[]
}
withDefaults(defineProps<props>(), {
    menuStr: "默认str",
    menuList: () => [1, 2, 3, 4]
})

</script>

<style lang="less" scoped>
</style>
```

父组件`BaseView`的代码

```ts
<template>
   <div class="layout">
      <div>
         <Menu></Menu>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>

import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

</script>

<style lang="less" scoped>
.layout {
   display: flex;
}
</style>
```

![image-20220716140223721](./images/24.webp)

### 13.2 子传父（事件）

使用`defineEmits`方法可以将子组件的事件传递给父组件

子组件`Menu`代码

```ts
<template>
    <div>菜单</div>

    <div>{{ menuStr }}</div>

    <div>{{ menuList }}</div>

    <div>
        <el-button @click="clickTap">派发</el-button>
    </div>
</template>

<script setup lang='ts'>
import { ref } from 'vue';

// 从父控件里传来的参数
type props = {
    menuStr: string
    menuList: number[]
}

defineProps<props>()

const list = ref("my list")
const emits = defineEmits(["my-click"])
const clickTap = () => {
    emits("my-click",list)  // 派发 my-click方法
}

</script>

<style lang="less" scoped>
</style>
```

可以看到暴露了一个`my-click`的事件

在父组件中`BaseView`的代码

```ts
<template>
   <div class="layout">
      <div>
         <Menu @my-click="getList" :menuList="[1, 1, 4, 5, 1, 4]" menuStr="114514"></Menu>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>
import { Ref } from 'vue';
import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

const getList = (list: Ref<string>) => {
   console.log("子组件传过来的ref --> " + list.value)
}

</script>

<style lang="less" scoped>
.layout {
   display: flex;
}
</style>
```

在`Menu`标签里写入`@my-click`定义好的事件，就可以进行触发，而在之前是传入了list的`Ref`对象，那么在父组件中就可以接收这个对象

![chrome-202207160249660](./images/25.gif)

### 13.3 子传父（属性）

通过`defineExpose`方法可以将自己这个组件的属性给暴露出来

我们先在`Menu`子组件中暴露一些属性出来

```ts
<template>
    <div>菜单</div>

    <div>{{ menuStr }}</div>

    <div>{{ menuList }}</div>

</template>

<script setup lang='ts'>
import { ref } from 'vue';

let menuStr = ref("menuStr")
let menuList = ref(["item1", "item2"])
// 将自己的属性暴露出去
defineExpose({
    menuStr,
    menuList
})

</script>

<style lang="less" scoped>
</style>
```

然后在父组件`BaseView`中读取

```ts
<template>
   <div class="layout">
      <div>
         <Menu ref="menuRef"></Menu>
         <el-button @click="logMenu">读取Menu的ref对象</el-button>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>
import { ref } from 'vue';
import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

let menuRef = ref({
   menuStr: "",
   menuList: []
})

const logMenu = () => {
   console.log(menuRef.value.menuStr)
   console.log(menuRef.value.menuList)
}

</script>

<style lang="less" scoped>
.layout {
   display: flex;
}
</style>
```

注意这里需要给`Menu`标签注入一个`ref`,即**<Menu ref="menuRef"></Menu>**

然后再ts中也要定义一个相对应的`menuRef`

## 14、动态组件

在vue3中，使用标签`<component>`来完成动态组件的使用

```ts
<template>
   <div class="layout">
      <div>
         <component :is="Menu" menu-str="1111" :menu-list="[1, 2, 3, 4, 4, 4, 4, 4]"></component>
         <!-- <Menu menu-str="1111" :menu-list="[1, 2, 3, 4, 4, 4, 4, 4]"></Menu> -->
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>

import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

</script>

<style lang="less" scoped>
.layout {
   display: flex;
}
</style>
```

这里使用`component`的作用和直接使用`<Menu>`的效果是一样的，但是动态组件之所以叫动态组件，是因为可以改变`is`的属性，从而做到切换组件的作用

## 15、插槽

使用`v-slot`或者简写成`#`来使用

现在`Menu`中申明两个插槽，第一个有name，第二个没有

```ts
<template>
    <div>菜单</div>

    <div>
        <slot name="top"></slot>
    </div>

    <div>
        <slot></slot>
    </div>

</template>

<script setup lang='ts'>

</script>

<style lang="less" scoped>
</style>
```

然后再`BaseView`中的组件中插入插槽

```ts
<template>
   <div class="layout">
      <div>
         <component :is="Menu">
            <template #top>
               <div>上部的插槽</div>
            </template>

            <template #default>
               <div>下部的插槽</div>
            </template>
         </component>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>

import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

</script>

<style lang="less" scoped>
.layout {
   display: flex;
}
</style>
```

注意，默认插槽使用`#default`，有名字的插槽例如这里的`#top`。效果如下：

![image-20220716184040290](./images/26.webp)

如果我想让申明插槽的子组件将一些属性传递给父组件，如何完成？使用`v-bind`即可

子组件代码，定义了`:data="item"`

```ts
<template>
    <div>菜单</div>

    <div>
        <div v-for="(item, index) in map" :key="index">
          <slot name="top" :data="item"></slot>
        </div>
    </div>

    <div>
        <slot></slot>
    </div>

</template>

<script setup lang='ts'>

type myMap = {
    key: string,
    value: string
}

let map: myMap[] = [
    {
        key: "name1",
        value: "woodwhale"
    },
    {
        key: "name2",
        value: "sheepbotany"
    }
]

</script>

<style lang="less" scoped>
</style>
```

父组件接收，使用`#top="{ data }"`接收`data`

```ts
<template>
   <div class="layout">
      <div>
         <component :is="Menu">
            <template #top="{ data }">
               <div>{{ data }}</div>
            </template>

            <template #default>
               <div>下部的插槽</div>
            </template>
         </component>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>
```

![image-20220716184839772](./images/27.webp)

如果我们想使用动态插槽呢？使用`变量`即可

```ts
<template>
   <div class="layout">
      <div>
         <component :is="Menu">
            <template #[slotVal.first]="{ data }">
               <div>{{ data }}</div>
            </template>

            <template #[slotVal.second]>
               <div>下部的插槽</div>
            </template>
         </component>
      </div>
      <div>
         <Header></Header>
         <Content></Content>
      </div>
   </div>
</template>

<script setup lang='ts'>
import Content from './Content/index.vue'
import Header from './Header/index.vue'
import Menu from './Menu/index.vue'

let slotVal = {
   first: "top",
   second: "default"
}
```

使用`#[slotVal.first]`和`#[slotVal.second]`来动态的申明插槽

## 16、异步组件

为了模拟后端接口请求，先在`public`文件夹下创建一个`data.json`文件

```json
[
  {
    "name": "woodwhale"
  },
  {
    "name": "sheepbotany"
  }
]
```

然后，在`compontents`文件夹下创建一个组件文件夹，我这里叫做`AsyCom`

在`AsyCom`中，创建一个`index.vue`和一个`server.ts`

在`server.ts`中，导出一个异步请求的方法`axios`

```typescript
type NameList = {
    name: string
}

export const axios = (url: string): Promise<NameList[]> => {
    return new Promise((resolve) => {
        let xhr = new XMLHttpRequest()

        xhr.open("GET", url)

        xhr.send(null)

        xhr.onreadystatechange = () => {
            if (xhr.status === 200 && xhr.readyState === 4) {
                setTimeout(() => {
                    resolve(JSON.parse(xhr.responseText))   // 返回
                }, 2000)

            }
        }
    })
}
```

这里模拟了2s的延迟

之后在`index.vue`中渲染json获取的name

```ts
<template>
    <div v-for="item in data">
        {{ item.name }}
    </div>
</template>

<script setup lang='ts'>
import { axios } from './server';

const data = await axios("./data.json")

</script>

<style>
</style>
```

现在问题就是，如何引入这样的一个异步组件？

我们回到`Menu`组件中，通过`defineAsyncComponent() + import()`的方法引入异步组件

```ts
<script setup lang='ts'>
import { defineAsyncComponent } from "vue";

const AsyCom = defineAsyncComponent(() => import("../../components/AsyCom/index.vue"))

</script>
```

引入完了还需要进行渲染，需要使用到`<Suspense>`标签，其中有两个插槽

- default（接收到异步消息后渲染）
- fallback（请求消息中的loading）

所以`Menu`的代码为

```ts
<template>
    <div>菜单</div>

    <Suspense>
        <template #default>
            <AsyCom>

            </AsyCom>
        </template>
        <template #fallback>
            loading...
        </template>
    </Suspense>

</template>

<script setup lang='ts'>
import { defineAsyncComponent } from "vue";

const AsyCom = defineAsyncComponent(() => import("../../components/AsyCom/index.vue"))

</script>

<style lang="less" scoped>
</style>
```

最终的效果如下：

![chrome-202207164043067](./images/28.gif)

## 17、Teleport

`Teleport`是vue3的新特性，叫做`传送组件`

它的功能就是为了防止样式的冲突的情况下可以进行组件引入

我们随意在一个组件中进行插入，使用`Teleport`插入不需要担心css渲染问题

```ts
<template>
    <div>菜单</div>
    <Teleport to="body">
        <div class="insert">我被插入到body中了</div>
    </Teleport>
</template>

<script setup lang='ts'>
</script>

<style lang="less" scoped>
.insert {
    font-size: 20px;
}
</style>
```

使用`to="body"`，这样其中的内容就被插入到了body中

![image-20220716194457303](./images/29.webp)

## 18、keep-active

`keep-active`组件是为了保存缓存而设置的

举个例子，假设我现在有`login`和`register`两个组件，需要通过点击一个`button`进行组件的切换

如果我们使用动态组件的形式，那么每一次输入的数据会被重新渲染（消失），所以为了保存缓存，需要使用`keep-active`

首先是login的代码

```ts
<template>
    <div style="margin:10px">
        用户名：<input v-model="form.username" type="text">
    </div>
    <div style="margin:10px">
        密码：<input v-model="form.password" type="password">
    </div>
    <el-button type="primary" @click="sub">提交登录</el-button>
</template>

<script setup lang='ts'>
import { reactive } from "vue"

type LoginForm = {
    username: string
    password: string
}

let form = reactive<LoginForm>({
    username: "",
    password: ""
})

const sub = () => {
    console.log(form)
}

</script>

<style>
</style>
```

然后是register的代码

```ts
<template>
    <div style="margin:10px">
        用户名：<input v-model="form.username" type="text">
    </div>
    <div style="margin:10px">
        密码：<input v-model="form.password" type="password">
    </div>
    <div style="margin:10px">
        验证码:<input v-model="form.code" type="text">
    </div>
    <el-button type="primary" @click="sub">提交注册</el-button>
</template>

<script setup lang='ts'>
import { reactive } from "vue"

type RegForm = {
    username: string
    password: string
    code:string
}

let form = reactive<RegForm>({
    username: "",
    password: "",
    code:""
})

const sub = () => {
    console.log(form)
}

</script>

<style>
</style>
```

最后在Menu组件上放置两个子组件

```ts
<template>
    <div>菜单</div>
    <el-button type="warning" @click="flag = !flag">切换</el-button>
    <keep-alive>
        <Login v-if="flag"></Login>
        <Register v-else></Register>
    </keep-alive>
</template>

<script setup lang='ts'>
import { Ref, ref } from "vue";
import Login from "../../components/Login/index.vue"
import Register from "../../components/Register/index.vue"

let flag: Ref<boolean> = ref(true)

</script>

<style lang="less" scoped>
</style>
```

效果如下：

![chrome-202207162912084](./images/30.gif)

可以看到两个组件的状态被保存了

当然，`keep-active`是有参数的，比如`include、exclude`，就是包含或者不包含某个组件

例如我这里只需要保存`Login`组件的状态

首先需要去`Login`组件中申明一个`name`属性

```ts
<script lang="ts">
export default {
    name: "Login"
}
</script>
```

然后在`Menu`中的`keep-active`设置`include = "Login"`

```ts
<template>
    <div>菜单</div>
    <el-button type="warning" @click="flag = !flag">切换</el-button>
    <keep-alive include="Login">
        <Login v-if="flag"></Login>
        <Register v-else></Register>
    </keep-alive>
</template>
```

当然`exclude`同理，这里就不演示了。

## 19、依赖注入

依赖注入这里值的是`provide`和`inject`

在深度嵌套的关系下，如果仅仅使用父子组件传参，是非常麻烦的。

这里引入的依赖注入技术就是为了解决这样的问题而实现的。

在父组件中提供`provide`就可以在任何子组件中使用`inject`获取

举个例子，首先在App.vue中引入A这个子组件

```ts
<template>
  <div class="root">
    我是root
    <A></A>
  </div>
</template>

<script setup lang="ts">
import { provide } from "vue";
import A from "./components/A.vue"

provide("str","这是root中注入的字符串")
</script>

<style lang="less" scoped>
.root {
  width: 250px;
  height: 250px;
  background-color: red;
}
</style>
```

在A中引入B

```ts
<template>
    <div class="a">
        我是A
        <B></B>
    </div>
</template>

<script setup lang='ts'>
import B from "./B.vue"
</script>

<style lang="less" scoped>
.a {
    width: 200px;
    height: 200px;
    background-color: yellow;
}
</style>
```

最后可以在B中通过`inject`获取root中的`str`

```ts
<template>
    <div class="b">
        我是B
        <div style="color:white">{{str}}</div>
    </div>
</template>

<script setup lang='ts'>
import { inject } from 'vue';

let str = inject("str")
</script>

<style lang="less" scoped>
.b {
    width: 150px;
    height: 150px;
    background-color: blue;
}
</style>
```

页面效果如下：

![image-20220719190436993](./images/31.webp)

但是我们上述提供的是非相应式的`str`

如果需要使用相应式，就是用`ref`或者`reactive`

两种方法：

- 强转
- 兜底

```ts
// 父组件
provide("str",ref("这是root中注入的字符串"))
// 1.子组件强转
let str = inject("str") as Ref<string>
str.value = "114514"
// 2.兜底逻辑
let str = inject("str",ref(""))
str.value = "1919810"
```

## 20、v-model

在Vue3中`v-model`是一个破坏性更新（相对于Vue2）

改变如下：

- prop --> modelValue
- event --> update:modelVale
- 支持多个v-model
- 支持自定义修饰符

因为`v-model`是双向绑定的，所以可以在子组件中更改父组件的值

父组件代码中，给子组件A一个`v-model="flag"`

```ts
<template>
  <div class="root">
    我是root
    <el-button type="success" @click="flag = !flag">flag --> {{flag}}</el-button>
    <A v-model="flag"></A>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue";
import A from "./components/A.vue"

let flag = ref(true)

</script>

<style lang="less" scoped>
.root {
  width: 250px;
  height: 250px;
  background-color: red;
}
</style>
```

子组件A代码，使用`defineProps`接收`modelValue`默认绑定值，同时通过`defineEmits`派发事件`update:modelValue`，将modelValue改为false

```ts
<template>
    <div v-if="modelValue" class="a">
        我是A
         <el-button type="default" @click="close">close</el-button>
    </div>
</template>

<script setup lang='ts'>
type props = {
   modelValue: boolean
}
defineProps<props>()

const emit = defineEmits(["update:modelValue"])

const close = () => {
    emit("update:modelValue",false) // 将modelValue改为false
}

</script>

<style lang="less" scoped>
.a {
    width: 200px;
    height: 200px;
    background-color: yellow;
}
</style>
```

效果如下，可以发现是父子之间双向绑定

![chrome-202207201348265](./images/32.gif)

还可以使用自定义的v-model

```ts
// 父组件
<A v-model="flag" v-model:woodwhale="woodwhale"></A>
// 父组件 setup ts
let flag = ref(true)
let woodwhale = ref("sheepbotany")

// 子组件 setup ts
type props = {
   modelValue: boolean
   woodwhale: string

}
defineProps<props>()
```

## 21、全局变量

在Vue3中，使用`app.config.globalProperties`来定义全局的变量和方法。

因为Vue3删除了Vue2中的`filters`，所以我们可以在全局属性中自己写一个filters

```typescript
import { createApp } from 'vue'
import App from './App.vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import "./assets/reset.less"

const app = createApp(App)

type Filter = {
    format: <T>(str: T) => string
}

declare module "@vue/runtime-core" {
    export interface ComponentCustomProperties {
        $filters: Filter,
        $val: string
    }
}

// 全局变量
app.config.globalProperties.$val = "114514"

// 过滤器
app.config.globalProperties.$filters = {
    format<T>(str: T): string {
        return "formate之后的str --> " + str
    }
}

app.use(ElementPlus)
app.mount('#app')
```

因为我这里运行的是ts版本的vue，所以为了不让编译器报错，需要使用`declare`进行申明
