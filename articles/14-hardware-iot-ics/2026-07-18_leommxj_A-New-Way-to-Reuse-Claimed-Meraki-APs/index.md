---
title: A New Way to Reuse Claimed Meraki APs
author: leommxj
blog_name: Stop Here
blog_url: https://www.leommxj.com/
source_url: http://www.leommxj.com/2026/07/19/A-New-Way-to-Reuse-Claimed-Meraki-APs
published_at: '2026-07-18'
archived_at: '2027-01-01'
category: 14-hardware-iot-ics
tags:
- WiFi
- AP
- Network
- Consumer Rights
summary: A while ago, I bought two second-hand Meraki MR42 at a really low price (38 RMB each). Flashing OpenWrt, as a wireless
  bridge in a really noisy RF environment....
license: 版权归原作者所有
content_hash: sha256:d7b89a6b3189b85269b4fa2d459fcff41379c5d24890001a5dba6e2d48e80b1f
---

> **原文标题**：A New Way to Reuse Claimed Meraki APs
> **作者 / 博客**：leommxj（[Stop Here](https://www.leommxj.com/)）
> **原文链接**：<http://www.leommxj.com/2026/07/19/A-New-Way-to-Reuse-Claimed-Meraki-APs>
> **发布日期**：2026-07-18 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

A while ago, I bought two second-hand Meraki MR42 at a really low price (38 RMB each). Flashing OpenWrt, as a wireless bridge in a really noisy RF environment. It works very well, stable and smooth.

This raises my interest about `Meraki`, a **cloud-only** AP brand. I was quite shocked when I saw AP that support **ONLY** cloud management. Customers have to buy a time-based subscription (e.g., 1 year) after they buy the device. If you buy some second-hand Meraki device, and the former owner didn’t unclaim this device in the Meraki dashboard -> You will not be able to unclaim/use it even if you buy a subscription, unless you flash OpenWrt, of course.

From [Cisco Meraki - Consumer Rights Wiki](https://consumerrights.wiki/w/Cisco_Meraki), The new(not that new) model have secure boot, making it hard to flash OpenWrt. And even if you bypass secure boot as Hal Martin showed in [Securing devices or profits?](https://orangecon.nl/legacy/2024/assets/slides/2024/OrangeCon2024%20-%20Securing%20Devices%20or%20Profits.pdf), The “infamous” Qualcomm closed-source driver definitely requires a lot of work to adapt and test.

So, why not try to reuse its own system? I bought three [MR56](https://documentation.meraki.com/Wireless/Product_Information/Overviews_and_Datasheets/MR56_Datasheet)(looks like it’s at the same level as [Ruckus R850](https://webresources.ruckuswireless.com/datasheets/r850/ds-commscope-r850-zh-cn.html), with even better at RX Sensitivity in datasheet. But I’m not a wireless expert), it has 4x4:4 (2.4GHz) and 8x8:8 (5GHz) MU-MIMO 802.11ax . The price is 150 RMB each, It is: claimed, with no way to reach the former owner to unclaim it; intact on the outside, but something rattles inside when shaken.

Now, Let’s bring new life to this MR56. (This post took way too long, and I got a bit lazy with parts of it. Again.)

*The following content is provided for educational and research purposes only. The author does not encourage or endorse any unauthorized use of the information presented. Proceed at your own risk.*

## the local config file

Out of curiosity, I dumped the old flash partition data when I flashed the MR42 with OpenWrt. Notice that we can execute commands in u-boot (which is how we flash it to OpenWrt). But cannot execute any command via UART after the Linux system is up and running; typing a command and pressing Enter will only result in a warning: `UNRECOGNIZED COMMAND LOGGED TO CLOUD SERVERS.`. From the partial partitions we dumped, there is an interesting vol in the ubi partition called `storage`. This particular partition contains many config and log files, as you’d expect, it most likely doesn’t have a signature.

```
.
├── BOOTLOOP_COUNTDOWN
├── BOOTLOOP_COUNTDOWN.tmp_2105
├── BOOT_COUNT
├── BOOT_COUNT.reserve
├── bigacl
├── config
├── config.local
├── dropbear
│   ├── dropbear_dss_host_key
│   └── dropbear_rsa_host_key
├── last_good_uplink_config
├── last_good_uplink_config_json
├── lists
├── odm_test.log
├── random_seed
├── syslogs
...
├── unique_config_secret
└── upgrade.log
```

The `config.local` and `config` caught my eye right away, rather than breaking the secure boot, can we reuse those APs by simply modifying the config?

## inside MR56

Now to the real MR56, the firmware is hard to find on the internet, so on a lovely normal day, we open the device.

![back](./images/01.webp)

![shield](./images/02.webp)

![front](./images/03.webp)

The UART pins are there, but still cannot execute any commands, and the u-boot CLI is also sealed this time. I had to dump the flash by desoldering the chip (`W29N02GZBJBF` on my board). There are many MTD partitions (19) on the flash, which include `sbl1`(Qualcomm’s first boot loader),`bootconfig`,`appsbl`(u-boot),`appsblenv`,`ART`(for WiFi calibration data), etc. And an ubi partition, the important filesystem is `part.safe` vol in the ubi partition, which contains the rootfs of the running system.

### RE

Now it’s time to find out how the `/storage/config` and other config files work. And some other interesting services. All the reversing was done by AI, so I’ll just explain each binary’s main task in real human’s word. The main versions being analyzed are `MERAKI_BUILD=29-202305102255-G37027122-rel-greek` & `axe-30-202410102043-Gf49fc3fd-rel-axe1-drive` (yes, it’s old)

Part of boot flow: BusyBox init -> `rcS` -> `early_init` (mount `/storage`) -> S10boot -> S80meraki(bring up the `brain` & `config_updater`) and other S scripts.

#### brain & libmeraki.so

daemon. Just like the name `brain`, this process read and apply config. Both `/storage/config`(from the cloud) and `/storage/config.local`(local override config). It does not actively fetch config update, that’s the `config_updater`‘s job.

There are three config file locations, besides `/storage/config` and `/storage/config.local`, there is also a `/tmp/config.new`. `brain` will read the config in the following order: 1. `/storage/config` 2. `/storage/config.local` 3. `/tmp/config.new` . And if there is a config item with the same name in different files or the same file, the later one will overwrite the previous one (both scenarios). Which makes the override priority: `/tmp/config.new` > `/storage/config.local` > `/storage/config`. Good news for us, we can overwrite the config items in the cloud-fetched config via the local config.

#### config_updater

daemon. The process polls for config updates at `https://config-2037.meraki.com:7734/config/node?` or `config-s.meraki.com:7734`. If the config is fetched successfully and has `valid_config true` set, it will write `/tmp/config.new` -> replace `/storage/config`(atomic) -> touch `/tmp/brain_force_init`(which will trigger `brain` to reload and apply new config). We can change the config URL by changing the following config:

```
secure_config_url http://x.x.x.x:9999/config/node?
secure_config_direct_443_url http://x.x.x.x:9999/config/node?
secure_config_direct_443_hostname x.x.x.x
secure_config_server_ip x.x.x.x
direct_443_endpoints_enabled true
```

The interval between fetches depends on two config items: `update_config_interval` and `update_interval_fuzzer_range`, the real delay will be:
`next_delay = update_config_interval + random.randint(0, update_interval_fuzzer_range)` .

The default values for those two are 600 and 1801. Ten to forty minutes.

All three of mine have an `update_config_interval 3600` config in their cloud configs, meaning the config_updater only fetches config update about once an hour, so the config updates are slow.

#### serial_logincheck

The gatekeeper of serial port, rejects any command by sending `UNRECOGNIZED COMMAND LOGGED TO CLOUD SERVERS.` back. In `/etc/inittab`: `ttyMSM0::respawn:/usr/bin/serial_logincheck --login`

When `serial_access_enabled true` is set, it will give us a root shell directly.

There are some more functions like `odm` prefix command (but needs RMA mode) or serial_access_check (seems to be dead code), but I got no luck here.

#### nextunnel_client

This is the telemetry service, which is started by `brain` -> `start_nextunnel_client`. It reports AP’s status to cloud, establishes a tunnel, and exposes some RPC functions. The endpoint addresses are controlled by the following config items (including other related items), which will make `brain` start the `nextunnel_client` with different arguments:

```
nextunnel_enabled true
nextunnel_server_addresses
nextunnel_server_names nextunnel.mock.meraki.com
nextunnel_backend_name nextunnel.mock.meraki.com
nextunnel_backend_ipv6 fd0a:9b09:1f7:1::3
```

`nextunnel_client` uses a SUDI certificate and mutual (two-way) certificate authentication.

Note that older models or versions (like my MR42) use `mtunnel_client` instead.

#### evhttpd

This is a debug/diag HTTP service, listens on 81/tcp and 7749/tcp, but has a whitelist ACL. Only `6.0.0.x` / `fd0a:9b09:1f7::600:*` / `fd0a:9b09:1f7:1::/64` can access, these address ranges are only created and used by nextunnel’s tunnel(cloud side).

It supports 66 URIs, including:
`/ps,/top,/df,/dmesg,/netstat,/tcpdump,/pcap_dump,/ping,/traceroute,/curl,/dns_lookup,/iwconfig,/click_read,/click_mtr,/snmpwalk,/stream_json,/repair_database,/wipe_disk` .

## Flash & Test

The most important and straightforward test will be writing `serial_access_enabled true` to `/storage/config.local`. Also an **important** config item is `leave_config_local_alone true`, if not set, `brain` will compare local config with the cloud one, and try to remove the local one’s item if they are similar or can be merged.

We need to make sure other partitions are not modified, otherwise the secure boot will not be happy.

After editing the config, repack filesystem, write back to flash. No surprise, we got a root shell. In order to close the case and retain serial port access, as you can see from the picture in `inside MR56`, 3 wires were routed out through the case.

Furthermore, we can enable dropbear on the AP and inject public keys with the following config:

```
more_keys ssh-ed25519 AAAA... user@example
root_access_list user@example
```

To bring up the hotspot — broadcast the beacon, let clients connect and get online — handcraft a config.local containing vap entries like:

```
vap0:enabled true
vap0:enabled_wifi0 true
vap0:enabled_wifi1 true
vap0:local_ssid MR56-Open
vap0:local_ssid_5ghz MR56-Open
vap0:wpa_psk_enabled true
vap0:wpa_wpa1_allowed false
vap0:wpa_psk_passphrase ChangeMe123!
vap0:no_nat_enabled true
vap0:lan_isolation_enabled false
vap0:hidden_ssid false
vap0:vlan_tagging_enabled false
```

## mock the dashboard

After the basic access/control ability has been verified, we need to solve some problems to make the AP work more like a normal AP.

- make `config_updater` fetch cloud config from our server
- make `nextunnel_client` and syslog connect and report status to our server
- make sure none of the processes reach the real cloud server
- make a decent “cloud management page”

I will keep it super brief. By setting some config items, playing with some command injection and injecting the certificate, all targets are fulfilled. I can update config in the “private cloud” and get status including WIPS, connected clients, boot time and other information, also the ability to call diag/debug interface provided by evhttpd services.

![wireless](./images/04.webp)

This can be found here: <https://github.com/leommxj/meraki_mock> (including the script for the first-time modification, and the mock cloud server)

## Some notes

Here are some pitfalls that I have encountered.

### 80MHz/160MHz

MR56 seems to have a very weird behavior: it broadcasts beacons with 80MHz width, but can actually connect and works in `ax/160MHz` with no problem at all.

### config/nextunnel watchdog

This is very annoying, after the devices fetched the config I want it to use, I thought it would be fine without the mock server, so I stopped the server. Then I noticed that it would reboot after about 8 hours, and try to get an address via DHCP as if it had just joined the network for the first time.

It turns out that both `config_updater` and `nextunnel_client` have a failsafe mechanism, which will cause reboot or even reset after the AP fails to reach the server for a while. In order to disable this behavior, we need to touch `/tmp/reboot_dangerous`.

### client_bcast_enabled true

The `vap0:lan_isolation_enabled false` shown earlier works. But devices that connect to network by cable and devices that connect to this AP cannot see each other’s ARP request/reply. That’s what `client_bcast_enabled` is for, and it is surprisingly disabled by default.

## Wrapping up

Here is the code: <https://github.com/leommxj/meraki_mock>

As I write this, AP has already been running smoothly for 2900 hours. That should give you an idea of how long I’ve been dragging my feet on this article.

Meraki’s newer models have largely converged with Cisco’s AP lineup, with models like the CW9179F. These APs can now run without relying on the cloud, so this MR56 project might be a last hurrah—we probably won’t need workarounds like this anymore.
