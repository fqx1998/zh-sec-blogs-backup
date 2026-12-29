---
title: FIC取证初赛复现
author: Lwwww
blog_name: Lwwww's Blog
blog_url: https://lwwww.top/
source_url: https://lwwww.top/2025/03/18/FIC%E5%8F%96%E8%AF%81%E5%88%9D%E8%B5%9B%E5%A4%8D%E7%8E%B0
published_at: '2025-03-18'
archived_at: '2026-12-29'
category: 07-blueteam-defense
tags:
- Hexo Theme Keep
summary: Hexo Theme Keep
license: 版权归原作者所有
content_hash: sha256:0030e07bf5988c51a7c58e08a9942e8461b0ebb93f45b3961e8bf7bb85d8c261
---

> **原文标题**：FIC取证初赛复现
> **作者 / 博客**：Lwwww（[Lwwww's Blog](https://lwwww.top/)）
> **原文链接**：<https://lwwww.top/2025/03/18/FIC%E5%8F%96%E8%AF%81%E5%88%9D%E8%B5%9B%E5%A4%8D%E7%8E%B0>
> **发布日期**：2025-03-18 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

y

一上来就遇到问题了 想要复现取证的题目一定要准备一个大硬盘 保守估计500G+ 才能够用然后需要一个百兆的网络和百度网盘的会员 （你怎么知道我给学校校园网破了现在是千兆网 只不过百度网盘限速到百兆） 趁着刚打完痛苦的ciscn暨长城杯之后我决心继续猛猛学习~~主要是手里面还有弘连的火眼想爽一把取证梭哈的感觉不是~~

第一步就是这个该死的挂载 一开始懵懵的不知道是啥文件还傻乎乎问C3 C3说用file查一下 我电脑还没装wsl（有空一定装备）然后想起来vc了就胡乱搞结果还真是vc直接挂载了好神奇

![image](http://images.lwwww.top/images/20250318000708033.png)

![image](http://images.lwwww.top/images/20250318000904026.png)

然后就是熟悉的镜像文件了

![image](http://images.lwwww.top/images/20250318000943579.png)

## 手机检材

#### 题目描述

2024年4月，卢某报案至警方，声称自己疑似遭受了“杀猪盘”诈骗，大量钱财被骗走。卢某透露，在与某公司交流过程中结识了员工李某。李某私下诱导卢某参与赌博游戏，起初资金出入均属正常。但随后，李某称赌博平台为提升安全性，更换了地址和玩法，转为通过群聊抢红包形式进行赌博。随着赌资不断增加，卢某投入巨额资金后，发现无法再访问该网站，同时李某也失去联系，卢某遂意识到自己被骗。
 在经济压力下，卢某选择报警，并承认参与赌博活动，愿意承担相应法律后果。警方依据卢某提供的线索和手机数据，迅速锁定犯罪团伙，并在一藏匿地点成功抓获犯罪嫌疑人李某和赵某。警方对嫌疑人持有的物品进行了证据固定：李某手机被标记为检材1，窝点内服务器为检材2，赵某使用的计算机为检材3。
 接下来，请取证工作者根据案情和这些检材进行深入分析，并解答后续问题。

#### 手机部分1

嫌疑人李某的手机型号是？

- A. Xiaomi MI 2s
- B. Xiaomi MI 4
- C. Xiaomi MI 6
- D. Xiaomi MI 8

![image](http://images.lwwww.top/images/20250320123252241.png)

思路是型号肯定在很多配置文件里面存在 存在的情况下我们全局里面搜索看看有没有泄露出来的 很顺利在文件内容里面就搜索出来了

不过我一开始是在文件里面看 发现找不到

#### 手机部分2

嫌疑人李某是否可能有平板电脑设备，如有该设备型号是？

- A. iPad Pro 11
- B. Vivo Pad 2
- C. MatePad Pro
- D. Xiaomi Pad 6s

  ![image](http://images.lwwww.top/images/20250320123256168.png)

  直接就能找到

#### 手机部分3

嫌疑人李某手机开启热点设置的密码是?

![image](http://images.lwwww.top/images/20250320133032864.png)

`5aada11bc1b5`

#### 手机部分4

嫌疑人李某的微信内部ID是？

![image](http://images.lwwww.top/images/20250320133216830.png)

`wxid_wnigmud8aj6j12`

#### 手机部分5

嫌疑人李某发送给技术人员的网站源码下载地址是什么？

去微信里面一个个翻聊天记录能找到这个

然后扫二维码得到新佛曰 解码即可

![image](http://images.lwwww.top/images/20250320133603748.png)

![image](http://images.lwwww.top/images/20250320200806340.png)

`http://www.honglian7001.com/down`

#### 手机部分6

翻聊天记录的时候就已经找到了受害人 但是一开始以为让提交vx号结果不对 然后就是提交受害者的id

![image](http://images.lwwww.top/images/20250320200801748.png)

`limoon890`

#### 手机部分7

嫌疑人李某第一次连接WIFI的时间是？

进去后搜索wifi 有一个wificonfig的xml文件

- A. 03-14 15:55:57
- **B. 03-14 16:55:57**
- C. 03-14 17:55:57
- D. 03-14 18:55:57

![image](http://images.lwwww.top/images/20250320200758571.png)

#### 手机部分8

8、分析嫌疑人李某的社交习惯，哪一个时间段消息收发最活跃？

- A. 12:00-14:00
- B. 14:00-16:00
- C. 16:00-18:00
- D. 18:00-20:00

![image](http://images.lwwww.top/images/20250320200755378.png)

这题纯白给

#### 手机部分9

请分析嫌疑人手机，该案件团伙中，还有一名重要参与者警方未抓获，该嫌疑人所使用的微信账号ID为？

老苏的vxid

![image](http://images.lwwww.top/images/20250320200750566.png)

#### 手机部分10

请分析嫌疑人手机，嫌疑人老板组织人员参与赌博活动，所使用的国内访问入口地址为？[格式：127.0.0.1:8080/admin]

![image](http://images.lwwww.top/images/20250320200747555.png)

## windows部分

#### window1

分析技术员赵某的windows镜像，并计算赵某计算机的原始镜像的SHA1值为？

![image](http://images.lwwww.top/images/20250320212549964.png)

#### windows2

分析技术员赵某的windows镜像，疑似VeraCrypt加密容器的文件的SHA1值为？

```
B25E2804B586394778C800D410ED7BCDC05A19C8
```

![image](http://images.lwwww.top/images/20250325214046975.png)

执行火眼耗时任务中的特征分析寻找加密文件，识别得到加密容器2024.ifc，计算其SHA1值即可。 就是要等很久很久 才能找到比较烦人 一开始我还以为我的火眼坏掉了

#### window3

据赵某供述，他会将常用的密码放置在一个文档内，分析技术员赵某的windows镜像，找到技术员赵某的密码字典，并计算该文件的SHA1值?

![image](http://images.lwwww.top/images/20250326151731149.png)

#### window4

据赵某供述，他将加密容器的密码隐写在一张图片内，隐写在图片中的容器密码是？

```
qwerasdfzxcv
```

![image](http://images.lwwww.top/images/20250326152332717.png)

在Documents目录下，有一张名为pswd.jpg图片疑似嫌疑人供述的密码图片，使用该密码及上述容器发现挂载失败。查看该图片十六进制试图，在尾部找到密码qwerasdfzxcv。

#### window5

分析技术员赵某的windows镜像，bitlocker的恢复密钥是什么？

![image](http://images.lwwww.top/images/20250326161851625.png)

VC挂载 密码是第四题找到的

#### window6

![image](http://images.lwwww.top/images/20250326162254683.png)

#### window7

![image](http://images.lwwww.top/images/20250326182743841.png)

分析技术员赵某的windows镜像，默认的浏览器是？

显而易见

这里需要仿真一下 进去比较容易做出来

#### window8

分析技术员赵某的windows镜像，私有聊天服务器的密码为：

![image](D:/lwwblog/source/images/202502/image-20250326183052824.png)

#### window9

分析技术员赵某的windows镜像，嫌疑人计算机中有疑似使用AI技术生成的进行赌博宣传的图片，该图片中，宣传的赌博网站地址为？

一翻就有

![image](http://images.lwwww.top/images/20250326183748064.png)

#### window10

分析技术员赵某的windows镜像，赵某使用的AI换脸工具名称为？

- A. stable diffusion
- B. ROOP
- C. Midjourney
- D. DiffusionDraw

![image](http://images.lwwww.top/images/20250326185123813.png)

这个是对着wp做的 不太理解，但是也微微能懂 属于微解😎

#### window11

分析技术员赵某的Windows镜像，使用AI换脸功能生成了一张图片，该图片的名称为：

![image](D:/lwwblog/source/images/202502/image-20250326185930979.png)

```
db.jpg
```

![image](http://images.lwwww.top/images/20250326190131132.png)

#### window12

分析技术员赵某的Windows镜像，ai换脸生成图片的参数中–similar-face-distance值为：

![image](http://images.lwwww.top/images/20250326193734830.png)

但是我的火眼真没找到这个地方 不知道为什么

#### window13

分析技术员赵某的Windows镜像，嫌疑人使用AI换脸功能所使用的原始图片名称为

跟上面的解法一样 但是我还是找不到

![image](http://images.lwwww.top/images/20250326193857904.png)

#### window14

分析技术员赵某的Windows镜像，赵某与李某沟通中提到的“二维码”解密所用的网站url地址为？

![image](http://images.lwwww.top/images/20250326194145803.png)

```
http://hi.pcmoe.net/buddha.html
```

#### window15

15、分析技术员赵某的Windows镜像，赵某架设聊天服务器的原始IP地址为？

![image](http://images.lwwww.top/images/20250326195228197.png)

```
192.168.8.17
```

#### window16

16、分析技术员赵某的Windows镜像，据赵某交代，其在窝点中直接操作服务器进行部署，环境搭建好了之后，使用个人计算机登录聊天室进行沟通，请分析赵某第一次访问聊天室的时间为？

- A. 2024-03-14 20:30:08
- B. 2024-03-14 20:31:08
- **C. 2024-03-14 20:32:08**
- D. 2024-03-14 20:33:08

#### window17

分析技术员赵某的Windows镜像，openwrt的后台管理密码是：

![image](D:/lwwblog/source/images/202502/image-20250326195938062.png)

在谷歌浏览器里面的保存的密码可以直接找到

#### window18

18、分析技术员赵某的Windows镜像，嫌疑人可能使用什么云来进行文件存储？

![image](http://images.lwwww.top/images/20250326200103547.png)

```
易有云
```

#### window19

![image](http://images.lwwww.top/images/20250326200151593.png)

#### window20

![image](http://images.lwwww.top/images/20250326200303852.png)

最后几个基本上都在加密的挂载里面 很好找
