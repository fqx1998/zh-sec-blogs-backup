---
title: 电热毯 AB 分区控制：Home Assistant 自定义集成开发记录
author: 张洪Heo
blog_name: 张洪Heo
blog_url: https://blog.zhheo.com/
source_url: https://blog.zhheo.com/p/jkx4qfj2.html
published_at: '2026-12-02'
archived_at: '2027-01-02'
category: 81-essays-life
tags:
- 教程
- 智能家居
- 开发
- HomeAssistant
summary: 我的电热毯接进 Home Assistant 之后，一直只能整体调档。官方集成给了开关和 0-6 档的选择器，睡觉时左半边嫌热、右半边嫌冷，调高一档两边都热，调低一档两边都凉。 设备本身支持左右分区，米家 App 里就能分开调，只是官方集成没把这些做成实体。
  先看 MIoT 规格查 MIoT 规格发现，这台电热毯的 c...
license: 版权归原作者所有
content_hash: sha256:df36dd9799660770ed9d1ccd1707abef6354519b40996440865a116456d2a7e0
---

> **原文标题**：电热毯 AB 分区控制：Home Assistant 自定义集成开发记录
> **作者 / 博客**：张洪Heo（[张洪Heo](https://blog.zhheo.com/)）
> **原文链接**：<https://blog.zhheo.com/p/jkx4qfj2.html>
> **发布日期**：2026-12-02 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

我的电热毯接进 Home Assistant 之后，一直只能整体调档。官方集成给了开关和 0-6 档的选择器，睡觉时左半边嫌热、右半边嫌冷，调高一档两边都热，调低一档两边都凉。

设备本身支持左右分区，米家 App 里就能分开调，只是官方集成没把这些做成实体。

## 先看 MIoT 规格

查 MIoT 规格发现，这台电热毯的 `custom` 服务里有分区能力：`siid=6 / piid=2` 是 `a-b-gears`，字符串格式 `A-B`，比如 `2-3` 表示 A 区 2 档、B 区 3 档。`custom` 服务里还有 A/B 区各自的延时关机。

官方集成只翻译规格表里认识的属性和服务。`a-b-gears` 不在属性映射表里，`custom` 不在服务映射表里。集成也没提供通用的 set_property 服务，这个属性在 HA 里就碰不到。

有两条路可走：抓包模拟设备，或者换 `hass-xiaomi-miot` 这类能自定义属性的集成。我两条都没选。抓包要自己维护一套连接和设备状态，换集成要再登一次小米账号，而这里已经有一个登录好的官方集成，不用白不用。

## 直接借用官方集成的连接

`xiaomi_home` 登录之后，会把设备对象放进 `hass.data['xiaomi_home']['devices']`。每个设备对象带着一个 `miot_client`，能直接读写 MIoT 属性。我要做的只是把对象拿出来，不建新连接，也不重复登录。

集成目录：

```
custom_components/blanket_zones/
├── __init__.py
├── manifest.json
└── number.py
```

`manifest.json` 里声明依赖：

```json
{
  "domain": "blanket_zones",
  "name": "Blanket Zones",
  "version": "0.1.0",
  "documentation": "local",
  "dependencies": ["xiaomi_home"],
  "codeowners": [],
  "iot_class": "cloud_polling",
  "requirements": []
}
```

`dependencies` 只保证 `xiaomi_home` 先加载。它的设备对象要等登录完成才写进 `hass.data`。`__init__.py` 只建个字典等着：

```python
DOMAIN = "blanket_zones"

async def async_setup(hass, config):
    hass.data.setdefault(DOMAIN, {})
    return True
```

干活的是 `number.py`。里面两个类：`ZoneGroup` 管一台设备，存 A/B 两个档位；`ZoneNumber` 是实体，A 区、B 区各一个。两个实体共享一个 group，档位状态只有一份。

### 等设备对象进 `hass.data`

我这边 setup 的时候通常还没有设备对象，所以加了个轮询等待，最多三分钟：

```python
async def async_wait_for_device(self, timeout: int = 180):
    for _ in range(timeout):
        devices = self.hass.data.get("xiaomi_home", {}).get("devices", {})
        for entry_devices in devices.values():
            for device in entry_devices:
                if getattr(device, "did", None) == self.did:
                    self.device = device
                    return device
        await asyncio.sleep(1)
    return None
```

没用事件监听，官方集成没有发出设备就绪的信号，只能轮询。三分钟是拍的，实际几秒就拿到了。

### 读写 a-b-gears

读属性拿到的是字符串，先拆成两个整数：

```python
def _parse(raw) -> tuple[int | None, int | None]:
    if not isinstance(raw, str):
        return None, None
    parts = raw.strip().split("-")
    if len(parts) != 2:
        return None, None
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        return None, None
```

写的时候必须把另一区的值带上。属性是一整串 `A-B`，只改一边等于把另一边覆盖掉：

```python
async def async_write(self, zone: str, level: int) -> None:
    async with self._lock:
        a, b = await self.async_read()
        if a is None:
            raise RuntimeError("无法读取当前 A/B 档位，已取消写入")
        if zone == "a":
            a = level
        else:
            b = level
        value = f"{a}-{b}"
        ok = await self.device.miot_client.set_prop_async(
            did=self.did, siid=self.siid, piid=self.piid, value=value)
        if not ok:
            raise RuntimeError(f"设备拒绝写入 {value}")
        self.a, self.b = a, b
        self._notify()
```

`asyncio.Lock` 不能省。两个实体可能几乎同时收到设置请求，不排队的话两次读会拿到同一个旧值，后写的覆盖先写的。

还有个细节：在米家 App 或物理控制器上改档位，HA 这边收不到推送。挂了个 120 秒的回读：

```python
async_track_time_interval(self.hass, self._async_poll, timedelta(seconds=120))
```

### 把两个实体挂到原设备上

两个 number 实体的 `unique_id` 分别是 `blanket_zone_<did>_a` 和 `blanket_zone_<did>_b`。`DeviceInfo` 用官方集成的标识符，实体就出现在原来那台电热毯下面，不会多出一个孤立的设备：

```python
self._attr_device_info = DeviceInfo(
    identifiers={("xiaomi_home", f"cn_{self._group.did}")})
```

YAML 里加两段，`did` 换成自己设备的：

```yaml
number:
  - platform: blanket_zones
    did: "你的设备did"
    zone: a
    name: 电热毯 A区档位
  - platform: blanket_zones
    did: "你的设备did"
    zone: b
    name: 电热毯 B区档位
```

验证很简单：启动时回读到 `0-0`，分别写 A=2、B=3，再从设备读回来还是 `2-3`，重启 HA 后状态没丢。

## Apple 家庭桥接

number 域在 HomeKit 里不被桥接。两个实体在 HA 里能用，苹果家庭 App 里根本看不到。

解决办法是用 template fan 包一层。档位映射沿用我 2025 年那个旧模板风扇的方案，0-6 档对应 0/17/33/50/67/83/100%，`speed_count: 6`：

```yaml
template:
  - fan:
      - unique_id: blanket_zone_a_fan
        name: 电热毯 A区
        state: >-
          {{ is_state('switch.你的总开关实体', 'on') and (states('number.dian_re_tan_aqu_dang_wei') | int(0) > 0) }}
        percentage: >-
          {{ [0, 17, 33, 50, 67, 83, 100][states('number.dian_re_tan_aqu_dang_wei') | int(0)] }}
        speed_count: 6
        turn_on:
          - action: switch.turn_on
            target:
              entity_id: switch.你的总开关实体
          - if:
              - condition: numeric_state
                entity_id: number.dian_re_tan_aqu_dang_wei
                below: 1
            then:
              - action: number.set_value
                target:
                  entity_id: number.dian_re_tan_aqu_dang_wei
                data:
                  value: 1
        turn_off:
          - action: number.set_value
            target:
              entity_id: number.dian_re_tan_aqu_dang_wei
            data:
              value: 0
```

B 区那段把实体名换掉。开风扇时先开总开关，本区档位是 0 就保底设成 1；关风扇只把本区档位归 0，不动总开关，另一区还在用。

`set_percentage` 负责把百分比折算回 0-6 档：

```yaml
set_percentage:
  - action: number.set_value
    target:
      entity_id: number.dian_re_tan_aqu_dang_wei
    data:
      value: >-
        {% set p = percentage | int(0) %}
        {%- if p >= 92 -%}6
        {%- elif p >= 75 -%}5
        {%- elif p >= 58 -%}4
        {%- elif p >= 42 -%}3
        {%- elif p >= 25 -%}2
        {%- elif p > 0 -%}1
        {%- else -%}0{%- endif -%}
```

HomeKit 桥接用的是 include_entities 白名单，两个新 fan 得手动加进去。这里有个坑：改 `.storage/core.config_entries` 必须先停掉 HA 容器。运行中改，内存里的配置会在退出时把文件覆盖回去。我是停掉容器之后用 HA 镜像里的 python 改的 JSON，重启才分配到 accessory id。

![homekit](./images/01.webp)

## 已知问题

方案依赖 `xiaomi_home` 内部的数据结构。集成升级如果改了 `hass.data` 的键名或者 `miot_client` 的方法签名，`number.py` 就得跟着改。

没有 config entry 的自定义集成会触发弃用警告，HA 自己在警告里写明 2027.8 之后不再支持这种加载方式。现在能用，迟早得补 config flow。

另外设备不开本地 miIO 端口，读写都走小米云，写档位到设备响应有一两秒延迟，自动化的节奏不能排太紧。

我现在睡前在苹果家庭里把 A 区调 3、B 区调 2，早上起来两边都是 0。
