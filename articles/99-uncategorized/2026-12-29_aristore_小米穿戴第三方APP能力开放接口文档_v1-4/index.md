---
title: 小米穿戴第三方APP能力开放接口文档_v1.4
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/mi_band_app_dev
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 小米穿戴第三方APP开放接口文档v1.4详解，涵盖设备连接查询、权限管理、状态订阅（连接/电量/充电/佩戴/睡眠）、消息通信与通知、服务连接管理等关键API及Java代码示例。
license: 版权归原作者所有
content_hash: sha256:994758c65f75487330a075bcc674becf5073a588832234eda0de5b12d3af914c
---

> **原文标题**：小米穿戴第三方APP能力开放接口文档_v1.4
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/mi_band_app_dev>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

整理自[小米穿戴第三方APP能力开放接口文档](https://vela-docs.cnbj1.mi-fds.com/vela-docs/files/%E5%B0%8F%E7%B1%B3%E7%A9%BF%E6%88%B4%E7%AC%AC%E4%B8%89%E6%96%B9APP%E8%83%BD%E5%8A%9B%E5%BC%80%E6%94%BE%E6%8E%A5%E5%8F%A3%E6%96%87%E6%A1%A3_1.4.pdf)

手环小程序[开放接口文档](https://iot.mi.com/vela/quickapp/zh/content/features/network/interconnect.html)

**1.4版本更新日志**

兼容Android R

**1.3版本更新日志**

兼容未来小米穿戴和小米健康合并项目，api无变化，直接替换sdk即可

**1.2版本更新日志：**

兼容jdk1.7版本，api没有变化

**1.1版本更新日志：**

1. 修改状态订阅和状态查询相关接口返回值，详情请查看文档3.2和3.3部分
2. 增加消息通知api，详情请看文档第 5 部分

## 1.查询已连接的可穿戴设备（不需要权限）

java

```java
1// 获取 NodeApi 对象
2NodeApi api = Wearable.getNodeApi(context);
3
4// 调用 getConnectedNodes 方法来获取所有已连接的设备
5api.getConnectedNodes()
6    .addOnSuccessListener(new OnSuccessListener<List<Node>>() {
7        @Override
8        public void onSuccess(List<Node> nodes) {
9            // 处理已连接设备列表，注意：目前一次只能连接一个设备
10            // 可以在这里添加逻辑处理，例如遍历 nodes 列表
11        }
12    })
13    .addOnFailureListener(new OnFailureListener() {
14        @Override
15        public void onFailure(@NonNull Exception e) {
16            // 处理获取已连接设备失败的情况
17            // 通常这里可以记录错误日志或向用户提示错误信息
18        }
19    });
```

## 2.权限查询与申请

### 2.1查询授权状态

第一次调用授权会默认授予Permission.DEVICE_MANAGER和Permission.Notify权限

java

```java
1// 获取 AuthApi 对象
2AuthApi authApi = Wearable.getAuthApi(context);
3
4// 调用 checkPermission 方法获取某个权限的授权状态
5authApi.checkPermission("nodeId", Permission.DEVICE_MANAGER)
6    .addOnSuccessListener(new OnSuccessListener<Boolean>() {
7        @Override
8        public void onSuccess(Boolean result) {
9            // 如果已授权，result 为 true；未授权，result 为 false
10            // 可以在这里添加相应的逻辑处理
11        }
12    })
13    .addOnFailureListener(new OnFailureListener() {
14        @Override
15        public void onFailure(@NonNull Exception e) {
16            // 获取授权状态失败
17            // 通常这里可以记录错误日志或向用户提示错误信息
18        }
19    });
20
21// 定义一组权限
22Permission[] permissions = new Permission[]{
23    Permission.DEVICE_MANAGER,
24    Permission.NOTIFY
25};
26
27// 调用 checkPermissions 接口查询一组权限的授权状态
28authApi.checkPermissions("nodeId", permissions)
29    .addOnSuccessListener(new OnSuccessListener<Boolean[]>() {
30        @Override
31        public void onSuccess(Boolean[] results) {
32            // 如果已授权，results 中对应位置的值为 true；未授权，为 false
33            // 按照请求顺序返回结果
34            // 可以在这里添加相应的逻辑处理
35        }
36    })
37    .addOnFailureListener(new OnFailureListener() {
38        @Override
39        public void onFailure(@NonNull Exception e) {
40            // 获取授权状态失败
41            // 通常这里可以记录错误日志或向用户提示错误信息
42        }
43    });
```

### 2.2申请权限

java

```java
1// 获取 AuthApi 对象
2AuthApi authApi = Wearable.getAuthApi(context);
3
4// 发起授权申请
5authApi.requestPermission("nodeId", Permission.DEVICE_MANAGER, Permission.NOTIFY)
6    .addOnSuccessListener(new OnSuccessListener<Permission[]>() {
7        @Override
8        public void onSuccess(Permission[] permissions) {
9            // 申请权限成功，返回授权成功的权限
10            // 可以在这里添加相应的逻辑处理
11        }
12    })
13    .addOnFailureListener(new OnFailureListener() {
14        @Override
15        public void onFailure(@NonNull Exception e) {
16            // 申请权限失败
17            // 通常这里可以记录错误日志或向用户提示错误信息
18        }
19    });
```

## 3.设备管理与状态订阅

### 3.1支持查询与订阅的设备状态

| 设备管理与状态订阅 | 查询结果 | 订阅事件触发条件 | 订阅结果 |
| --- | --- | --- | --- |
| 连接状态 | 1.连接  2.未连接 | 1.手机与设备连接成功 2.手机与设备断开连接 | 1.连接成功 2.连接断开 3.连接失败 4.设备被删除 |
| 电量状态 | 电量值（0~100，比如 98 ） | N/A | N/A |
| 充电状态 | 1.正在充电 2.非充电状态 | 1.给设备充电 2.充满电 3.停止充电 | 1.开始充电 2.充电完成 3.停止充电 |
| 佩戴状态 | 1.佩戴中 2.未佩戴 | 1.手表戴在手腕上 2.摘下手表 | 1.佩戴 2.未佩戴 |
| 睡眠状态 | 1.睡眠中 2.清醒 | 1.佩戴手表入睡 2.从入睡状态清醒过来 | 1.入睡 2.出睡 |

### 3.2状态查询（需要申请Permission.DEVICE_MANAGER权限）

java

```java
1// 获取 NodeApi 对象
2NodeApi api = Wearable.getNodeApi(context);
3
4// 调用 query 方法，查询不同状态，nodeId 通过查询已连接设备得到的设备 ID
5// 目前支持查询（连接状态，电量状态，充电状态，佩戴状态，睡眠状态）
6api.query("nodeId", DataItem.ITEM_CONNECTION)
7    .addOnSuccessListener(new OnSuccessListener<DataQueryResult>() {
8        @Override
9        public void onSuccess(DataQueryResult result) {
10            // 查询成功
11            boolean connectionStatus = result.isConnected(); // DataQueryResult 定义了各种状态的状态值，和 DataItem 一一对应
12            // 可以在这里添加相应的逻辑处理
13        }
14    })
15    .addOnFailureListener(new OnFailureListener() {
16        @Override
17        public void onFailure(@NonNull Exception e) {
18            // 查询失败
19            // 通常这里可以记录错误日志或向用户提示错误信息
20        }
21    });
22
23// 查询对应的穿戴设备端应用是否安装
24api.isWearAppInstalled("nodeId")
25    .addOnSuccessListener(new OnSuccessListener<Boolean>() {
26        @Override
27        public void onSuccess(Boolean result) {
28            // 查询成功，应用已安装返回 true，未安装返回 false
29            // 可以在这里添加相应的逻辑处理
30        }
31    })
32    .addOnFailureListener(new OnFailureListener() {
33        @Override
34        public void onFailure(@NonNull Exception e) {
35            // 查询失败
36            // 通常这里可以记录错误日志或向用户提示错误信息
37        }
38    });
39
40// 打开设备端应用
41// uri 由各个应用自定义，用于打开手表端 app 的指定页面
42api.launchWearApp("nodeId", "uri")
43    .addOnSuccessListener(new OnSuccessListener<Void>() {
44        @Override
45        public void onSuccess(Void aVoid) {
46            // 打开穿戴设备端应用成功
47            // 可以在这里添加相应的逻辑处理
48        }
49    })
50    .addOnFailureListener(new OnFailureListener() {
51        @Override
52        public void onFailure(@NonNull Exception e) {
53            // 打开穿戴设备端应用失败
54            // 通常这里可以记录错误日志或向用户提示错误信息
55        }
56    });
```

### 3.3状态订阅（需要申请Permission.DEVICE_MANAGER权限）

java

```java
1// 获取 NodeApi 对象
2NodeApi api = Wearable.getNodeApi(context);
3
4// 创建监听器
5OnDataChangedListener onDataChangedListener = new OnDataChangedListener() {
6    @Override
7    public void onDataChanged(@NonNull String nodeId, @NonNull DataItem dataItem, @NonNull DataSubscribeResult data) {
8        // 收到订阅状态变更通知
9        // 不同的 DataItem 对应 DataSubscribeResult 中不同的 status，一一对应
10        if (dataItem.getType() == DataItem.ITEM_CONNECTION.getType()) {
11            int connectionStatus = data.getConnectedStatus();
12            if (connectionStatus == DataSubscribeResult.RESULT_CONNECTION_CONNECTED) {
13                // 设备连接状态变更为已连接状态
14                // 可以在这里添加相应的逻辑处理
15            }
16        }
17    }
18};
19
20// 调用 subscribe 方法，订阅不同状态，nodeId 是通过查询已连接设备得到的设备 ID
21// 目前支持订阅（连接状态变化，充电状态变化，佩戴状态变化，睡眠状态变化）
22api.subscribe("nodeId", DataItem.ITEM_CONNECTION, onDataChangedListener)
23    .addOnSuccessListener(new OnSuccessListener<Void>() {
24        @Override
25        public void onSuccess(Void aVoid) {
26            // 添加订阅成功
27            // 可以在这里添加相应的逻辑处理
28        }
29    })
30    .addOnFailureListener(new OnFailureListener() {
31        @Override
32        public void onFailure(@NonNull Exception e) {
33            // 添加订阅失败
34            // 通常这里可以记录错误日志或向用户提示错误信息
35        }
36    });
37
38// 调用 unsubscribe 方法取消监听
39api.unsubscribe("nodeId", DataItem.ITEM_CONNECTION)
40    .addOnSuccessListener(new OnSuccessListener<Void>() {
41        @Override
42        public void onSuccess(Void aVoid) {
43            // 删除订阅成功
44            // 可以在这里添加相应的逻辑处理
45        }
46    })
47    .addOnFailureListener(new OnFailureListener() {
48        @Override
49        public void onFailure(@NonNull Exception e) {
50            // 删除订阅失败
51            // 通常这里可以记录错误日志或向用户提示错误信息
52        }
53    });
```

## 4.应用间消息通信（需要申请Permission.DEVICE_MANAGER权限）

java

```java
1// 模拟数据，应用可以自定义发送数据
2byte[] messageBytes = new byte[1024];
3
4// 获取 MessageApi 对象
5MessageApi messageApi = Wearable.getMessageApi(context);
6
7// 调用 sendMessage 方法用来发送数据给穿戴设备端应用
8messageApi.sendMessage("nodeId", messageBytes)
9    .addOnSuccessListener(new OnSuccessListener<Integer>() {
10        @Override
11        public void onSuccess(Integer result) {
12            // 发送数据成功
13            // 可以在这里添加相应的逻辑处理
14        }
15    })
16    .addOnFailureListener(new OnFailureListener() {
17        @Override
18        public void onFailure(@NonNull Exception e) {
19            // 发送数据失败
20            // 通常这里可以记录错误日志或向用户提示错误信息
21        }
22    });
23
24// 创建监听器用于监听穿戴设备端发送来的消息
25OnMessageReceivedListener onMessageReceivedListener = new OnMessageReceivedListener() {
26    @Override
27    public void onMessageReceived(@NotNull String nodeId, @NotNull byte[] message) {
28        // 收到手表端应用发来的消息
29        // 可以在这里添加相应的逻辑处理
30    }
31};
32
33// 监听穿戴设备端应用发来的消息
34messageApi.addListener("nodeId", onMessageReceivedListener)
35    .addOnSuccessListener(new OnSuccessListener<Void>() {
36        @Override
37        public void onSuccess(Void aVoid) {
38            // 添加消息监听成功
39            // 可以在这里添加相应的逻辑处理
40        }
41    })
42    .addOnFailureListener(new OnFailureListener() {
43        @Override
44        public void onFailure(@NonNull Exception e) {
45            // 添加消息监听失败
46            // 通常这里可以记录错误日志或向用户提示错误信息
47        }
48    });
49
50// 取消监听
51messageApi.removeListener("nodeId", onMessageReceivedListener)
52    .addOnSuccessListener(new OnSuccessListener<Void>() {
53        @Override
54        public void onSuccess(Void aVoid) {
55            // 取消消息监听成功
56            // 可以在这里添加相应的逻辑处理
57        }
58    })
59    .addOnFailureListener(new OnFailureListener() {
60        @Override
61        public void onFailure(@NonNull Exception e) {
62            // 取消消息监听失败
63            // 通常这里可以记录错误日志或向用户提示错误信息
64        }
65    });
```

## 5.消息通知（需要Permission.NOTIFY权限）

java

```java
1// 获取 NotifyApi 对象
2NotifyApi notifyApi = Wearable.getNotifyApi(context);
3
4// 发送消息通知，需要提前判断是否有 Permission.NOTIFY 权限
5notifyApi.sendNotify("nodeId", "title", "message")
6    .addOnSuccessListener(new OnSuccessListener<Status>() {
7        @Override
8        public void onSuccess(Status status) {
9            if (status.isSuccess()) {
10                // 发送通知成功，手表上会看到消息通知内容，表端应用无感知
11                // 可以在这里添加相应的逻辑处理
12            }
13        }
14    })
15    .addOnFailureListener(new OnFailureListener() {
16        @Override
17        public void onFailure(@NonNull Exception e) {
18            // 发送通知失败
19            // 通常这里可以记录错误日志或向用户提示错误信息
20        }
21    });
```

## 6.管理服务连接状态（不需要权限）

java

```java
1//获取ServiceApi
2ServiceApi serviceApi = Wearable.getServiceApi(context);
3//第三方应用与小米穿戴App连接状态可以通过这个监听器来监听
4OnServiceConnectionListener onServiceConnectionListener = new
5OnServiceConnectionListener() {
6@Override
7public void onServiceConnected() {
8//服务连接成功
9}
10@Override
11public void onServiceDisconnected() {
12//服务断开
13}
14};
15//注册监听器
16serviceApi.registerServiceConnectionListener(onServiceConnectionListener);
17//取消监听器
18serviceApi.unregisterServiceConnectionListener(onServiceConnectionListener);
```
