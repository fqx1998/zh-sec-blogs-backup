---
title: 江湖夜话之消失的蓝光
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/the-disappearing-bluelight
published_at: '2017-02-01'
archived_at: '2026-12-29'
category: 04-vuln-research
tags: []
summary: 这黑客的江湖，和古代的武林，似乎没什么两样。地铁上不起眼的一个胡子拉碴背包客，却可能掌握着屠龙倚天般的0day；在黑夜中行走的魔教众，暗暗操控着庞大的派系，靠着低微地伎俩却能吸噬着一个又一个受害人的血肉；名门正派林立，举旗匡扶正义，却往往陷于内斗之中而不可自拔，为了一两个微末的镖单自我吹捧或互相拆台，骂的你死我活，徒增...
license: 版权归原作者所有
content_hash: sha256:6fc18ef32d79fe9156348a1fb94a3dfee2d12f6e8e6a9e67f940bc69529e438d
---

> **原文标题**：江湖夜话之消失的蓝光
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/the-disappearing-bluelight>
> **发布日期**：2017-02-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这黑客的江湖，和古代的武林，似乎没什么两样。地铁上不起眼的一个胡子拉碴背包客，却可能掌握着屠龙倚天般的0day；在黑夜中行走的魔教众，暗暗操控着庞大的派系，靠着低微地伎俩却能吸噬着一个又一个受害人的血肉；名门正派林立，举旗匡扶正义，却往往陷于内斗之中而不可自拔，为了一两个微末的镖单自我吹捧或互相拆台，骂的你死我活，徒增笑柄。大辽往往技术了得，又有江湖修众做起了搬工的活计，从那大辽被墙掉的地方运来江湖内，当作自己的秘籍吹嘘，引来声声喝彩，讨几个赏钱。

处身于这纷乱的江湖，不少人却只想有一片静静的地方，修炼心法，领悟计算机科学的奥妙，与`Linus`同游，与`Gates`共悟，与`Rubin`(注：不是Robin)同赏。

修炼之法，不外乎阅读古代或者大辽传入的真经，以及实操真练。如`The art of software assessment`, `Understanding the Linux Kernel`, `Windows Internals`，`A Guide to kernel exploitation`, 抑或是一个叫`Phrack`的布经之地偶尔贴出的口诀，都是修众必读之经。自我感觉内力到达一定程度之后，便去练习地打小怪，比较出名的包括名为`pwnable.kr`的擂台，听说是上古神童`Lokihart`出道之地。大辽众喜分享，咕果修道院一名为`Project Zero`的修道团每每会放出真经注解，亦会万人空巷前去围观。修炼到一定程度之后，就会下山去打一个叫`CTF`的系列怪，最高级别叫`DEFCON CTF`，每年都有一批修众远渡重洋去那拉斯维加斯挑战，与卡耐基梅隆修院之PPP门派和宇宙棒子国之DEFKOR门派过招。

但这穷经皓首十数年，却发现年华老去，身体成了思维的桎梏。首当其冲地是心灵的窗户：眼睛。不少修炼之地灯光晦暗抑或闪烁，或反光严重，或照明不均，或蓝光肆虐。久而久之不少修众视力受损，酸涩、疲劳之症频发。

江湖一名为明基的手艺坊体恤修众之苦，穷数年之设计，推出一款名为WiT的台灯。在下不才，得空体验之，观感甚佳，用那东瀛佳能EOS 6D+85 1.4之镜头，摄图片若干。

[![](./images/01.webp)](https://i2.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1169.jpg?ssl=1)

100公分以上的照明宽度，将这大辽MacBook和时时参阅的真经尽数覆盖。弧形的灯头和三个全向可调的关节，如少女缠绵时般的柔顺，可以变换各种体位。

[![](./images/02.webp)](https://i0.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1167.jpg?ssl=1)

[![](./images/03.webp)](https://i0.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1154.jpg?ssl=1)

金属质感灯身，航空级铝合金、精密铸造锌合金铸造，手工打磨铭牌。电线与灯头配色一致，科技感十足，满足修众追求逼格的心。

[![](./images/04.webp)](https://i0.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1117.jpg?ssl=1)

厚重的底座，使台灯稳如磐石，让在下回忆起在健身房举铁的时候。

[![](./images/05.webp)](https://i2.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1112.jpg?ssl=1)

现代西医曰，黄光对护眼有利，蓝光对眼睛有害。君不见那大辽水果公司强推Night Shift，连macOS都有了Night shift。 与之对应，WiT的色温可调节（11段色温*11段亮度），满足冷暖双色温的不同情境需求，仅需轻旋头部按钮，即可变换光源。当在那PXN中辗转腾挪时，宜轻旋至冷峻白，祭出JOP方能使exploit稳定。当遨游内核代码时，宜下拨至镇定黄，静心沉着，方能穿透层层调用，捕捉Race condition之真相。2700k-5700k的色温和1800lux的调节，仅需按下按钮，即可自由切换。西洋欧盟IEC/EN62471认证，保证了WiT无蓝光危害，让害眼的蓝光从江湖中消失。

[![](./images/06.webp)](https://i2.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1131.jpg?ssl=1)

[![](./images/07.webp)](https://i1.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1127.jpg?ssl=1)

稳定而不频闪的光源，让修炼时代码审计之功，更加稳定，头昏眼花的惨剧不再发生。让某修众兴冲冲把大辽咕果机器人项目代码中unsigned short * 4看成会整数溢出漏洞报给咕果，却惨遭质疑的笑柄消失于江湖。

[![](./images/08.webp)](https://i2.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1120.jpg?ssl=1) [![](./images/09.webp)](https://i0.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1157.jpg?ssl=1)

修众们都知道，挖漏洞或者写exploit的时候，就跟做爱一样最讨厌人打扰。明基手艺坊将自动环境灯光适配植入WiT之中。触碰一下金属环，打开台灯。触碰金属圆环两秒钟，既可为长者续1s，也可激活自动感光模式，帮助调节灯光强度和色温强度，让修众能专注对洞洞的运动中。

[![](./images/10.webp)](https://i1.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1124.jpg?ssl=1)

本期江湖夜话，就到这里结束了，祝大家鸡年虫虫(bug)多，CVE多多，bounty多多，我们下期再会。

[![](./images/11.webp)](https://i2.wp.com/blog.flanker017.me/wp-content/uploads/2017/02/IMG_1159.jpg?ssl=1)

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/the-disappearing-bluelight/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/the-disappearing-bluelight/?share=facebook "Click to share on Facebook")
