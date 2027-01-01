---
title: 将SIM卡插到Mac收短信：Air780EPM 上手，全网通的短信接收器
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/tz43sj06.html
published_at: '2026-12-21'
archived_at: '2027-01-01'
category: 80-dev-ops
tags:
- 评测
- 教程
- 开发
- Python
summary: 我手里有一张电信卡，平时就用来收验证码。为了收它的短信，我从挑型号一路折腾到刷固件。 选型最开始的要求很简单：能收电信短信，板子越素越好，SIM 卡槽、Type-C、天线座，别的一概不要。 合宙的 Air780E 便宜，口碑也不错，但它是
  EC618 平台，没有 IMS，电信卡插上只能上网，短信收不到。要电信短信，得找...
license: 版权归原作者所有
content_hash: sha256:ec667e567a7336c86b278c7bd697f2ce54d3eeb189e691ed44d2c4b62f5351f5
---

> **原文标题**：将SIM卡插到Mac收短信：Air780EPM 上手，全网通的短信接收器
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/tz43sj06.html>
> **发布日期**：2026-12-21 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

我手里有一张电信卡，平时就用来收验证码。为了收它的短信，我从挑型号一路折腾到刷固件。

## 选型

最开始的要求很简单：能收电信短信，板子越素越好，SIM 卡槽、Type-C、天线座，别的一概不要。

合宙的 Air780E 便宜，口碑也不错，但它是 EC618 平台，没有 IMS，电信卡插上只能上网，短信收不到。要电信短信，得找带 VoLTE 的型号。

Air780EPV 是当时看到的最合适的一块：EC718PV，电信短信默认支持，核心板只引出了卡槽、Type-C、天线座和排针，没有喇叭麦克风那些东西，二十五块。我还犹豫过要不要加个能打电话的，Air780EHV 带语音，可是它只支持 LuatOS，AT 版本换成了 Air780EVT，核心板上又多了一个音频座和喇叭。移远的 EC800M Audio 也看过，板子大，资料散，还要折腾 QuecPython。想到自己只是收短信，我又把念头收了回去。

最后下单的是一块标价 30.1、实付 27.6 元的 USB 4G 网卡：标题写着 Air780E 免驱、RNDIS/ECM、工控机医疗树莓派室外全网通，我选的规格是 Air780EPM、移动联通电信、配天线。到手是一块光板，SIM 卡槽和天线座都露在外面，天线得自己扣上去。它用的是 Air780EPM 模组。官方资料里写着 EPM 不支持 VoLTE 语音，但 106 号固件能收电信短信，我就当它行。

![下单截图：Air780EPM 规格，配天线](./images/01.webp)

## 到手

插上电脑，macOS 认出三个 `/dev/cu.usbmodem*`。我挨个试了 AT 指令，能回的只有几条：

```
AT+CGMM  → +CGMM: "Air780EPM"
AT+CSQ   → +CSQ: 0,99
AT+CGSN  → 86**********7306
AT+CPIN? → ERROR
```

`AT+CPIN?`、`AT+COPS?`、`AT+CEREG?` 全部报 ERROR。翻日志口，启动信息写着 `I/user.main Air780ER2 001.999.003`、`LuatOS-SoC_V2044_Air780EPM`，还有 `USB_RNDIS`、`AIRLINK_UART`。这块网卡跑的是 Air780ER2 的量产固件，内核是 109 号。

去翻合宙的 Air780EPM 固件表，sms 那一行只有 1、2、103、104、105、106 号是勾的，106 号后面还专门写了“支持电信”；109 号（Air780EPM_ER2/ER3）是空的。Air780ER2 的功能表里也只有 RNDIS、AirLink、部分 AT、网络灯、看门狗和 FOTA，压根没有短信。它收不了短信跟电信没关系，固件里就没有 sms 库。

## 刷 106

Air780EPM 只支持 LuatOS 二次开发，没有 AT 固件，收短信得刷 106 号内核再配一份自己的 Lua 脚本。

刷机用合宙的 `luatos-cli`。官网资源站的 zip 里只有 Windows 的 exe，macOS 要去 GitHub 的 releases 找 universal 包。内核我下的是最新的 `LuatOS-SoC_V2058_Air780EPM_106.soc`。

进下载模式这一步卡了我半天。直接跑：

```
luatos-cli flash run --soc LuatOS-SoC_V2058_Air780EPM_106.soc --port auto
```

工具在 macOS 上报 `USB interface number unavailable`，把三个口里的某一个当成了命令口，发完重启指令等了 30 秒没等到设备重枚举，自动流程失败了。我也试过 `luatos-cli device boot --chip ec718 --port …`，还有文档里写的 `AT+ECRST=delay,799` 加 DIAG 帧，都不行，这块固件的 AT 口只认自己那几条命令，不认 ECRST。

luatos-cli 的源码里，EC718 进下载模式用的是往 SOC 日志口打 DIAG 帧：先发 `7E 00 00 7E`，等三百毫秒，再发 `7E 00 02 7E`。设备会重新枚举成 VID 17D1、PID 0001 的 EGCom Pro，这时指定新出现的那个端口刷就行：

```
luatos-cli flash run --soc LuatOS-SoC_V2058_Air780EPM_106.soc \
  --script ./lua \
  --port /dev/cu.usbmodem0000000000011
```

发帧的那几行用 Python 也能做：

```python
import fcntl, os, struct, termios, time, tty

port = "/dev/cu.usbmodem0000000000013"   # 当时的 SOC 日志口
fd = os.open(port, os.O_RDWR | os.O_NOCTTY | os.O_NONBLOCK)
tty.setraw(fd)
attrs = termios.tcgetattr(fd)
attrs[4] = attrs[5] = 115200
termios.tcsetattr(fd, termios.TCSANOW, attrs)
fcntl.ioctl(fd, termios.TIOCMBIS, struct.pack("I", 0x002 | 0x004))  # DTR + RTS

os.write(fd, b"\x7e\x00\x00\x7e")
time.sleep(0.3)
os.write(fd, b"\x7e\x00\x02\x7e")
time.sleep(0.5)
os.close(fd)
```

刷完的启动日志里有 `firmware[106] SMS` 和 `LuatOS V2058 106 64bit`。

![刷机成功后的启动日志](./images/02.webp)

## 模组脚本

刷完后再插上，三个串口的分工跟之前不一样了。日志口还在，另一个是二进制诊断口，剩下那个才是给脚本用的虚拟串口。LuatOS 里它叫 `uart.VUART_0`，115200，收发一行行 JSON：

```lua
local UART_ID = uart.VUART_0
uart.setup(UART_ID, 115200, 8, 1, uart.NONE)

uart.on(UART_ID, "receive", function(id, len)
    -- 收一行 {"cmd":"ping"} / {"cmd":"send","num":"...","text":"..."}
end)

sms.setNewSmsCb(function(num, txt, m)
    uart.write(UART_ID, json.encode({
        t = "sms", num = num, text = txt,
        time = string.format("%04d-%02d-%02d %02d:%02d:%02d",
            (m.year < 2000 and m.year + 2000 or m.year),
            m.mon, m.day, m.hour, m.min, m.sec),
    }) .. "\n")
end)

sys.subscribe("SMS_READY", function(simid)
    uart.write(UART_ID, '{"t":"ready"}\n')
end)
```

短信收发用的是 LuatOS 的 `sms` 库。收短信有现成的 `sms.setNewSmsCb`，长短信要不要合并它会处理；发短信调 `sms.send`，内容长了用 `sms.sendLong`，等 `SMS_SENT` 消息知道结果。脚本里的命令有四个：`ping` 回 `pong`，`status` 报 CSQ、ICCID、号码和是否就绪，`recent` 返回最近二十条，`send` 进发送队列。每 60 秒还有一个心跳。

整份脚本没有 socket、http 之类的调用，短信走信令，不会动流量。

![设备就绪后的状态](./images/03.webp)

## 电脑端脚本

电脑这头只需要一个串口循环：找到 VUART 对应的那个口，发 `ping` 等 `pong`，然后把收到的每条 JSON 处理掉。下面的电脑端示例用 `pyserial`，跑之前模组端得先把上面说的 `ping` 回 `pong` 补上：

```python
import glob, json, time
import serial
import urllib.request

# 收到短信后要不要推 Bark；不要就留空
BARK_URL = ""       # 例如 https://你的-bark-服务器/push
BARK_KEY = ""

def find_vuart():
    for path in sorted(glob.glob("/dev/cu.usbmodem*")):
        try:
            ser = serial.Serial(path, 115200, timeout=0.2)
            ser.write(b'{"cmd":"ping"}\n')
            deadline = time.time() + 1.2
            buf = b""
            while time.time() < deadline:
                buf += ser.read(512)
                if b'"pong"' in buf:
                    return ser
            ser.close()
        except (OSError, serial.SerialException):
            continue
    return None

def push_bark(num, text):
    if not BARK_URL or not BARK_KEY:
        return
    body = json.dumps({
        "device_key": BARK_KEY,
        "title": f"短信 · {num}",
        "body": text,
        "group": "短信",
    }).encode()
    req = urllib.request.Request(BARK_URL, data=body,
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=10).read()

def main():
    while True:
        ser = find_vuart()
        if ser is None:
            print("没找到 4G 短信模块，5 秒后重试")
            time.sleep(5)
            continue
        print("已连接", ser.port)
        ser.write(b'{"cmd":"status","id":"1"}\n')
        buf = b""
        try:
            while True:
                buf += ser.read(1024)
                while b"\n" in buf:
                    line, buf = buf.split(b"\n", 1)
                    line = line.decode(errors="replace").strip()
                    if not line:
                        continue
                    msg = json.loads(line)
                    if msg.get("t") == "sms":
                        print(f'[{msg.get("time","")}] {msg["num"]}: {msg["text"]}')
                        push_bark(msg["num"], msg["text"])
                    elif msg.get("t") == "ready":
                        print("短信功能就绪")
        except (OSError, serial.SerialException):
            print("连接断开，重连")
            ser.close()
            time.sleep(2)

if __name__ == "__main__":
    main()
```

发短信的话，往串口写一行就行：

```python
ser.write(json.dumps({"cmd": "send", "id": "1",
                      "num": "10086", "text": "你好"}).encode() + b"\n")
```

## 实测

插上电信卡，等一会儿，串口会收到 `ready`，这时 `status` 里 CSQ 是 27，号码和 ICCID 都有了。随后这个号码收到一条知乎验证码短信，电脑端脚本打印了这条短信：号码、时间、正文都有，验证码也认了出来。设了 Bark 的话，手机通知栏会同步响一声。

全程没发短信，也没让这张卡跑过流量。106 号固件表里写的“支持电信”，这次是真的。

## 其他问题

SIM 卡没插好时日志里一直是 `+CPIN: NOT READY`，`SMS_READY` 不会来，看状态就是“未就绪”。

官方固件页：<https://docs.openluat.com/air780epm/luatos/firmware/780epm_version/>
Air780ER2 资料：<https://docs.openluat.com/air780er2/product/>
luatos-cli：<https://github.com/wendal/luatos-cli/releases>
