---
title: 【比赛】2025-SPC-第三届实战应用大赛电子取证wp
author: luoyinhui
blog_name: 落殷回的博客
blog_url: https://luoyinhui.github.io/
source_url: https://luoyinhui.github.io/posts/4f51bb1a
published_at: '2025-12-18'
archived_at: '2027-01-02'
category: 07-blueteam-defense
tags:
- y2025
- 取证
- 完结
summary: dUhJey1fyGfDnVcc8OBQkgY93Vl5pU1d2wWGErAoEJOKMWkT33TCF2Dmopow1nvP exe 动调文件都不知道去哪里了，就当完结了吧（）hhh 也就那部分没搞懂（狡辩 ing） 计算机部分
  5、分析计算机镜像，查询计划任务【User_Feed_Synchronizatio】的...
license: 版权归原作者所有
content_hash: sha256:6c93a5f164803d47eec3d40366423c10a9d77403b3025250d8f2733535d7d2fa
---

> **原文标题**：【比赛】2025-SPC-第三届实战应用大赛电子取证wp
> **作者 / 博客**：luoyinhui（[落殷回的博客](https://luoyinhui.github.io/)）
> **原文链接**：<https://luoyinhui.github.io/posts/4f51bb1a>
> **发布日期**：2025-12-18 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

dUhJey1fyGfDnVcc8OBQkgY93Vl5pU1d2wWGErAoEJOKMWkT33TCF2Dmopow1nvP

> exe 动调文件都不知道去哪里了，就当完结了吧（）hhh
> 也就那部分没搞懂（狡辩 ing）

## 计算机部分

### 5、分析计算机镜像，查询计划任务【User_Feed_Synchronizatio】的每天触发时间？（答案格式（北京时间）：12:12）

- 忘记加8了呜呜呜呜呜不是为什么**火眼显示时间是UTC**啊
- 下回记得了呜呜呜

### 6、分析计算机镜像，涉案计算机中宝塔面板的远程桌面端口号为？（标准格式：123）

- 就一个字，蠢

![4f51bb1a-1.png](./images/01.webp)

![4f51bb1a-2.png](./images/02.webp)

![4f51bb1a-3.png](./images/03.webp)

### 7、分析计算机镜像，【微信】应用的版本号为？（标准格式1.1.0.0）

- 找错了
- 两个字，好蠢

![4f51bb1a-4.png](./images/04.webp)

### 10、分析计算机镜像，请确认涉案同伙【王一恒】所在的地址为（标准格式：杭州）

![4f51bb1a-5.png](./images/05.webp)

- DGbw2022
- 火眼huawei备份右键添加为新检材

![4f51bb1a-6.png](./images/06.webp)

- 温州

### 11、分析计算机镜像，确认涉案人员【傅楠青】的手机号码的后四位（标准格式：1234）

> 将回收站的“contact.db”文件复制出来查看即可
>
>
> ![4f51bb1a-7.png](./images/07.webp)

### 12、分析计算机镜像，确认涉案过期商品【兰蔻青春优氧精华】专柜价（标准格式：123）

> 解密的密码在图片中右下角有密码“102431#”
>
>
> ![4f51bb1a-8.png](./images/08.webp)

### 13、分析计算机镜像，确认涉案网站后台admin11账户登录的密码为（标准格式：adc123）

![4f51bb1a-9.png](./images/09.webp)

- 超级蠢。。。

### 17、分析计算机镜像，其中隐藏了一个VeraCrypt加密容器文件，该加密容器中存放的图片文件名为（标准格式：abc.txt）

> 火眼文件全显-然后根据文件大小排序，发现有一个文件异常

![4f51bb1a-10.png](./images/10.webp)

- zxcQWE321#

![4f51bb1a-11.png](./images/11.webp)

- 直接看是看不到的（挠头

![4f51bb1a-12.png](./images/12.webp)

### 18、分析计算机镜像，确认涉案公司的成立时间（标准格式：2022年01年01日）

![4f51bb1a-13.png](./images/13.webp)

- 修复文件头

## 服务器部分

### 5、分析服务器镜像，虚拟镜像文件挂载的路径是？（答案格式：/abc/abc）

- 服了当时光想着回忆命令回忆不起来了
- 历史命令

![4f51bb1a-14.png](./images/14.webp)

### 6、分析服务器磁盘镜像，Docker配置了阿里云专属加速地址，其ID是？（答案格式：90abcdef）

- Docker 配置文件中查看

![4f51bb1a-15.png](./images/15.webp)

- 下回知道是啥东西了呜呜

### 7、分析服务器磁盘镜像，服务器中MySQL容器的数据持久化目录是？（答案格式：/xxx）

- 所以docker还是得学前面偷懒了，新电脑搞上到时候呜呜
- 又是历史命令

> 意思就是docker运行了一个mysql容器，然后呢是把主机/data目录给挂载到了容器的/var/lib/mysql来确保数据持久化，容器删了之后数据也不会丢失
> 所以在服务器里是存储在主机的/data目录下的，所以答案是/data
> 同时在这边我们还能看到有趣的东西，比如说mysql的密码，明文存储在了历史命令里：Jsai8amKK23

![4f51bb1a-16.png](./images/16.webp)

### 8、分析服务器磁盘镜像，服务器中使用的MySQL镜像ID是（回答前五位）？（答案格式：xxxxx）

> 正常仿真服务器，在/root 目录下发现 mysql8.tar 的镜像文件。
> 使用命令 docker load -i mysql8.tar 加载镜像到 docker 中

- 不知道命令咋整，败北

```bash
docker load -i mysql8.tar
docker images
```

![4f51bb1a-17.png](./images/17.webp)

### 9、分析服务器磁盘镜像，店铺网站的备份数据库文件名是？（答案格式：xxx.sql）

> 5题提到的虚拟镜像文件的挂载

- 历史命令有cd home找到其下有img文件

![4f51bb1a-18.png](./images/18.webp)

> 在宝塔里直接包含子目录在根目录暴搜，能搜到这个sql文件
>
> - 搜.sql后缀

### 10、分析服务器磁盘镜像，店铺网站使用的数据库名称是？（答案格式：abc）

![4f51bb1a-19.png](./images/19.webp)

- 那我不懂我咋办
- 败北~

### 重构网站：

找到备份数据库文件“agfk.sql”，创建mysql容器，创建agfk数据库，运行sql文件还原数据库

```bash
docker load -i mysql8.tar  #导入docker镜像/root/mysql8.tar
docker tag  34178dbaefd0  mysql:8.0 #修改TAG标签
```

> Docker支持模糊匹配,Docker可以识别最短唯一前缀，通常：
> 前3-4个字符就可能足够识别
> 只要能唯一区分您系统中的所有镜像即可

```
docker run -d --name mysql8 -p 3060:3306 -e MYSQL_ROOT_PASSWORD=Jsai8amKK23 -v /data:/var/lib/mysql --restart=unless-stopped mysql:8.0
#创建mysql容器，历史命令中一致
```

![4f51bb1a-20.png](./images/20.webp)

- 上ai

```
找到关键证据了！ 看第一个ens33的租约记录：
lease {
  interface "ens33";
  fixed-address 192.168.50.5;
  option subnet-mask 255.255.255.0;
  option dhcp-lease-time 1800;
  # 注意：这里没有 routers 选项！
  option dhcp-message-type 5;
  option dhcp-server-identifier 192.168.50.254;
  option domain-name-servers 192.168.50.2;
  option broadcast-address 192.168.50.255;
  option domain-name "localdomain";
  renew 5 2025/12/19 07:01:42;  # 这是最早的租约！
  rebind 5 2025/12/19 07:13:33;
  expire 5 2025/12/19 07:17:18;
}

问题根源：

1. 第一个租约（07:01:42）：
   • option routers 在 option domain-name-servers 之后 ❌

   • 实际上没有网关配置！DHCP服务器可能没分配网关

2. 后续的租约：
   • 从10:39:22开始，option routers出现在正确位置 ✅

   • 都有了网关配置：option routers 192.168.50.2;

时间线还原：

# 时间线：
07:01:42 - ens33第一次获取DHCP，没有网关！网络不通
...
10:39:22 - 添加ens37时，网络服务重启
         - ens33重新获取DHCP，这次有了网关
         - 网络通了
11:10:28 - ens37获取DHCP，也有网关
         - 导致两个默认路由

为什么会这样？

DHCP服务器的问题：
• 第一次分配时，DHCP服务器可能：

  1. 配置错误
  2. 租约文件损坏
  3. 或者是ens33的MAC地址之前有旧的、无效的租约

添加ens37的作用：
1. 触发了网络服务重启
2. ens33重新发起DHCP请求
3. 这次DHCP服务器正确响应了（包含网关）
4. 但ens37也获取了网关，导致路由重复

问题的真正原因：DHCP服务器第一次没有给ens33分配网关，导致网络不通。添加ens37触发了网络重置，ens33重新获取DHCP时得到了正确的配置。
```

- 所以其实可以不加网卡试试这个

```
# 重启NetworkManager服务
systemctl restart NetworkManager
```

![4f51bb1a-21.png](./images/21.webp)

![4f51bb1a-22.png](./images/22.webp)

- 新建数据库后运行sql
- 嘶控制变量了下也不是名称的问题纯粹是要新建数据库（晕

![4f51bb1a-23.png](./images/23.webp)

![4f51bb1a-24.png](./images/24.webp)

- 服了前面404是数据库没还原的原因

> 加好静态映射了，接下来打开网址即可上去（这边必须关闭系统代理，否则会进入这个域名出售界面，他们接管了DNS解析使得我的本地hosts文件都没能生效）

- 我真服了

### 11、分析服务器磁盘镜像，店铺网站分配的白班营业账号是？（答案格式：`abc@abc.com`）

![4f51bb1a-25.png](./images/25.webp)

### 12、分析服务器磁盘镜像，店铺网站数据库中控制管理账号状态的字段是？（答案格式：xxx）

![4f51bb1a-26.png](./images/26.webp)

### 13、分析服务器磁盘镜像，店铺网站多次进行清理无效订单操作，最近一次删除的订单，其订单号是？（答案格式：123456789012345678）

> 清理无效订单操作，那基本上就是在更改数据库了
> 如果启用了二进制日志，那我们是可以通过分析binlog来找到这个删除订单的操作的
> 搜索一下binlog在哪里

- mysql8.0才有这工具

```cmd
mysqlbinlog --no-defaults -vv --base64-output=DECODE-ROWS binlog.000001 > 1.sql
mysqlbinlog --no-defaults -vv --base64-output=DECODE-ROWS binlog.000002 > 2.sql
mysqlbinlog --no-defaults -vv --base64-output=DECODE-ROWS binlog.000003 > 3.sql
```

![4f51bb1a-27.png](./images/27.webp)

### 14、分析服务器磁盘镜像，店铺网站的后台访问路径是？（答案格式：/xxx）

- /admin

![4f51bb1a-28.png](./images/28.webp)

![4f51bb1a-29.png](./images/29.webp)

![4f51bb1a-30.png](./images/30.webp)

### 15、分析服务器磁盘镜像，假设密码为123456ABCD，Salt为abcd，根据店铺网站的后台管理员密码加密算法计算，其密文为？（答案格式：7cadd4dce72ae04edfe582de6620980ce5b881ef）

![4f51bb1a-31.png](./images/31.webp)

![4f51bb1a-32.png](./images/32.webp)

![4f51bb1a-33.png](./images/33.webp)

![4f51bb1a-34.png](./images/34.webp)

- 7e65e46d5e1cf080c96ae315aabf37afe2fc714c4727ee9395f324cd2e7f331f
- 4cd2209c3377622f3dc35e56842f750d2e53cba5

### 16、分析服务器磁盘镜像，店铺网站曾使用过域名是？（答案格式：[baidu.com](http://baidu.com)）

![4f51bb1a-35.png](./images/35.webp)

### 绕密

- 根据15题

![4f51bb1a-36.png](./images/36.webp)

- 前面有提过白班账户那题能看到管理账户type=0
- e10adc3949ba59abbe56e057f20f883eece7d3c133711de297ac9219996c823d
- ba2cb05caa25f3798840a156e2794ff43485f39d

> ![4f51bb1a-37.png](./images/37.webp)

- 服了

![4f51bb1a-38.png](./images/38.webp)

### 17、分析服务器磁盘镜像，店铺网站控制台显示的交易金额是多少？【所有数据】（答案格式：1000）

![4f51bb1a-39.png](./images/39.webp)

### 18、分析服务器磁盘镜像，店铺网站上架的商品数量是？（答案格式：1）

![4f51bb1a-40.png](./images/40.webp)

## exe

- <https://blog.csdn.net/byxdaz/article/details/147640886>

### 3、分析该木马，解密hack.edata的代码是在哪个文件中？（答案格式：[xxx.so](http://xxx.so)）

![4f51bb1a-41.png](./images/41.webp)

### 4、接上题，解密hack.edata的代码所在的函数名称是什么？（答案格式：xxxxx）

- 前面两个偏移量看起来都像引用dll？？？

![4f51bb1a-42.png](./images/42.webp)

![4f51bb1a-43.png](./images/43.webp)

- cef_enable_highdpi_support

### 5、分析该木马，成功解密hack.edata文件后，该文件内有一个函数功能是从服务端接收指令，这个函数的名称是什么？（答案格式：xxxxx）

> 解密出来的还是个有函数的，很可能是dll动态链接库
> 根据上一题我们已经知道了解密函数是cef_enable_highdpi_support这个函数
> 我们先确认一下，hack.exe里有没有真的调用这玩意
> 确认函数调用

![4f51bb1a-44.png](./images/44.webp)

> 发现确实是调用这个了
> 我们明白，解密的入口并不在hack.exe，而是在第三题确定的libcef.dll中

![4f51bb1a-45.png](./images/45.webp)

> 发现这个dll的确导出了cef_enable_highdpi_support这个函数，但是同时也导出了很多奇奇怪怪的随机字符串，这说明了这个dll不是正常的CEF的libcef.dll，因为不是那般规整
> 明显是假装的啊，是个假装的木马DLL（其实刚刚解压就被火绒摁住杀掉了）

- 我的被window杀了。。可恶啊还没弹窗
- 找这里的cef_enable_highdpi_support函数
- 上ai
- 放弃静态看解密函数
- 动调
- 在内存中找到数据，直接拿到解密后的文件

> 这里我主要讲解动调的思路，然后我用的是x32dbg，应该ida也可以，但我还不会弄 1．首先理一下解密思路
> 主程序是hack.exe，动态连接加载了libcef.dll，然后读取了hack.edata文件进行解密
> 这里很重要的一点是，不论如何解密，**程序都需要读取密文**，因此可以**查找文件读写链**来寻找读写前后的代码
> 对读写打断点

- 放弃了，谢谢山学长笔记（）
