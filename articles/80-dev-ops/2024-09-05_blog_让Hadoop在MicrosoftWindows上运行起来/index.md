---
title: 让Hadoop在MicrosoftWindows上运行起来
author: blog
blog_name: 依凌的手册
blog_url: https://blog.hanahime.online/
source_url: https://blog.hanahime.online/post/hadoop-340-on-windows-guide
published_at: '2024-09-05'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- Click Me
- Go!
summary: 'Windows 上的 Hadoop 安装指北: 本文提供了有关如何在 Windows 环境中运行 Hadoop 的详细指南，无需在 Linux 和 Windows 之间切换。 准备工作：列出必要的材料和工具，包括 Apache
  Hadoop、Windows Native Libraries、OpenJDK 11 和 W...'
license: 版权归原作者所有
content_hash: sha256:4507a4959f21f0b9399de72398c819a14c832ea5ff8dc8b8136ffdbc7a6b49e7
---

> **原文标题**：让Hadoop在MicrosoftWindows上运行起来
> **作者 / 博客**：blog（[依凌的手册](https://blog.hanahime.online/)）
> **原文链接**：<https://blog.hanahime.online/post/hadoop-340-on-windows-guide>
> **发布日期**：2024-09-05 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# 笨猫のHadoop~~调教~~手册

仅供参考, 谨慎使用

---

啊咧, 今儿有作业叫本喵去Linux部署Hadoop和Hive ~~本喵肯定是会的~~ 由于不想Linux和Windows环境随意切换, 于是有了让Hadoop直接在Win上运行的念头 ~~(水博客喜加一)~~

首先准备原材料如下:

| 名称 | 描述/用途 | 下载链接 |
| --- | --- | --- |
| 阿帕奇Hadoop | 本篇主角 | [Nyan~](https://www.apache.org/dyn/closer.cgi/hadoop/common/hadoop-3.4.0/hadoop-3.4.0.tar.gz) |
| WindowsNativeLibs | 类Unix命令兼容层 | [Click Me](https://github.com/notepass/hadoop-native-win-libs/releases/tag/rel%2Frelease-3.4.0) |
| MS Build Of OpenJDK 11 (当然, 其它家的也行, 比如 Amazon Corretto) | OpenJDK 11 (待会玩高版本炸了别怪本喵没提醒过拟) | [Here](https://learn.microsoft.com/ja-jp/java/openjdk/download) |
| MS Winfile | 用于图形化创建文件(夹)硬链接 [命令行大佬可忽略] | [Go!](https://github.com/microsoft/winfile/releases/tag/v10.3.0.0) |

首先提醒一下: 本次部署过程中任何路径都只能包含英文字母或数字, 非ASCII字符、非法路径字符 和 空格 都是不允许的

原材料要是都准备好的话, 开干!!!

I. 下载原料清单中的文件

II. 解压缩 Hadoop.tar.gz 到  <任何你喜欢的盘符>\Application\hadoop

例如本喵解压到 C:

![Unzip-hadoop-3.4.0.tar.gz-to-C-drive.png](./images/01.webp)

|||. 解压 WindowsNativeLibs 到 <任何你喜欢的盘符>\Application\win-native

例如本喵解压到 C:

![Unzip-windows-native-libs-to-C-drive.png](./images/02.webp)

此时还需要额外做一步: 复制 winutils.exe 到 hadoop\bin 不要漏做了哦~

IV: 解压 OpenJDK <任何你喜欢的盘符>\Application\OpenJDK11 (已安装过OpenJDK11可以跳过)

例如本喵解压到 C:

![Unzip-OpenJDK11-to-C-drive.png](./images/03.webp)

V: 解压 Winfile.EXE 出来, 并设置永远使用管理员权限运行 (任意一个地方)

![Set-WinFile-Running-Permission.png](./images/04.webp)

VII: 如果已经安装过OpenJDK11的小伙伴, 肯定就会问: 那我现在Java运行环境有空格的呀, 怎么解决捏?

接下来揭晓答案: 文件夹硬链接

首先打开 Winfile程序 找到你的OpenJDK11安装路径，然后右键 -> 创建硬链接, 最后填入目标后点击确定就好了哦

就像这样: (在Winfile里你是看不见这个硬链接的, 如果你能在Windows资源管理器看到并能打开它, 那就说明操作无误)

![Create-OpenJDK11x64-hardlink.png](./images/05.webp)

![Create-OpenJDK11x64-hardlink-notice.png](./images/06.webp)

VIII: 创建文件&&修改必要的配置文件

创建 <任何你喜欢的盘符>\Application\hadoop-data\AsyncProfileHome 和 <任何你喜欢的盘符>\Application\hadoop-data\dfs\data 以及 <任何你喜欢的盘符>\Application\hadoop-data\dfs\namespace_logs

分别修改 Application\hadoop\etc\hadoop 里面的配置文件

core-site.xml

```
<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/xsl" href="configuration.xsl"?>
<!--
  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License. See accompanying LICENSE file.
-->

<!-- Put site-specific property overrides in this file. -->

<configuration>

   <property>
     <name>fs.default.name</name>
     <value>hdfs://0.0.0.0:10721</value>
   </property>

</configuration>
```

hdfs-site.xml (这里的路径, 如果你的和本喵的不一样, 请不要照抄)

```
<?xml version="1.0" encoding="UTF-8"?>
<?xml-stylesheet type="text/xsl" href="configuration.xsl"?>
<!--
  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License. See accompanying LICENSE file.
-->

<!-- Put site-specific property overrides in this file. -->

<configuration>

   <property>
     <name>dfs.replication</name>
     <value>1</value>
   </property>

   <property>
     <name>dfs.namenode.name.dir</name>
     <value>file:///C:/Application/hadoop-data/dfs/namespace_logs</value>
   </property>

   <property>
     <name>dfs.datanode.data.dir</name>
     <value>file:///C:/Application/hadoop-data/dfs/data</value>
   </property>

</configuration>
```

mapred-site.xml

```
<?xml version="1.0"?>
<?xml-stylesheet type="text/xsl" href="configuration.xsl"?>
<!--
  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License. See accompanying LICENSE file.
-->

<!-- Put site-specific property overrides in this file. -->

<configuration>

    <property>
        <name>mapreduce.framework.name</name>
        <value>yarn</value>
    </property>

    <property>
        <name>mapreduce.application.classpath</name>
        <value>%HADOOP_HOME%/share/hadoop/mapreduce/*,%HADOOP_HOME%/share/hadoop/mapreduce/lib/*,%HADOOP_HOME%/share/hadoop/common/*,%HADOOP_HOME%/share/hadoop/common/lib/*,%HADOOP_HOME%/share/hadoop/yarn/*,%HADOOP_HOME%/share/hadoop/yarn/lib/*,%HADOOP_HOME%/share/hadoop/hdfs/*,%HADOOP_HOME%/share/hadoop/hdfs/lib/*</value>
    </property>

</configuration>
```

yarn-site.xml

```
<?xml version="1.0"?>
<!--
  Licensed under the Apache License, Version 2.0 (the "License");
  you may not use this file except in compliance with the License.
  You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an "AS IS" BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License. See accompanying LICENSE file.
-->
<configuration>

<!-- Site specific YARN configuration properties -->

    <property>
        <name>yarn.nodemanager.aux-services</name>
        <value>mapreduce_shuffle</value>
    </property>

    <property>
        <name>yarn.nodemanager.env-whitelist</name>
        <value>JAVA_HOME,HADOOP_COMMON_HOME,HADOOP_HDFS_HOME,HADOOP_CONF_DIR,CLASSPATH_PREPEND_DISTCACHE,HADOOP_YARN_HOME,HADOOP_MAPRED_HOME</value>
    </property>

</configuration>
```

IX: 手动执行命令:

打开具有管理员权限的控制台窗口, 输入 CD /D <任何你喜欢的盘符>\Application

例如:

```
cd /d C:\Application
set HADOOP_HOME=%CD%\hadoop
set JAVA_HOME=%CD%\java_OpenJDK11x64
set WIN_NATIVE_LIB=%CD%\win-native
set PATH=%HADOOP_HOME%\bin;%HADOOP_HOME%\sbin;%JAVA_HOME%\bin;%WIN_NATIVE_LIB%;%PATH%
hdfs namenode -format
start-all.cmd
```

本喵这里执行是没问题的, 如果炸惹就劳烦各位大大到网上搜解决方案吧, 笨猫无能为力呢 wv

如果需要关闭它们, 请使用stop-all.cmd 而不是硬生生叉掉窗口

---

X: 脚本运行 (无用的附加篇目)

保存一个 `!!Start.bat` 到 <任何你喜欢的盘符>\Application

```
@ECHO OFF
CHCP 65001&CLS
if exist "%SystemRoot%\SysWOW64" path %path%;%windir%\SysNative;%SystemRoot%\SysWOW64;%~dp0
bcdedit >nul
if '%errorlevel%' NEQ '0' (goto UACPrompt) else (goto UACAdmin)
:UACPrompt
TITLE Requesting administrator privileges...
ECHO.&ECHO.Please review the UAC prompt^, and if everything is correct^, click ^"Yes^"
%1 start "" mshta vbscript:createobject("shell.application").shellexecute("""%~0""","::",,"runas",1)(window.close)&exit
exit /B
:UACAdmin
TITLE Windows Command Prompt
CD /D %~dp0
ECHO.当前目录为^: %CD%&ECHO.  准备环境中...&ECHO.
set HADOOP_HOME=%CD%\hadoop
ECHO.HADOOP_HOME 已经设置为^: %HADOOP_HOME%
set WIN_NATIVE_LIB=%CD%\win-native
set JAVA_HOME=%CD%\java_OpenJDK11x64
ECHO.JAVA_HOME 已经设置为^: %JAVA_HOME%
set PATH=%HADOOP_HOME%\bin;%HADOOP_HOME%\sbin;%JAVA_HOME%\bin;%WIN_NATIVE_LIB%;%PATH%
ECHO.当前默认的 java 可执行文件是^:
where java
ECHO.  环境初始化完成^!&ECHO.
Cmd
```

这样就能双击脚本打开初始化好环境的Windows命令控制台窗口了呢

本文参考:  [在Windows10安装Hadoop](https://kontext.tech/article/377/latest-hadoop-321-installation-on-windows-10-step-by-step-guide)

推荐继续阅读: [hive的安装与配置&mysql安装启动 - 博客园](https://www.cnblogs.com/mryangbo/p/8655881.html)
