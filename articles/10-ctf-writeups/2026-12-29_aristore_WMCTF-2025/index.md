---
title: WMCTF 2025
author: aristore
blog_name: Home | Aristore
blog_url: https://www.aristore.top/
source_url: https://www.aristore.top/posts/WMCTF2025
published_at: '2026-12-29'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags: []
summary: WMCTF 2025 Misc挑战包括：分析SVG钓鱼邮件中多层混淆的JavaScript代码并利用字符映射解码获取flag；从RTP流量包提取G.711 μ-law音频后进行语音克隆上传；通过Git引用日志恢复历史提交并利用VeraCrypt加密卷头备份恢复技巧解密密文容器。
license: 版权归原作者所有
content_hash: sha256:6c71afddd7d4519cbf8f34d22be6d608624aa6501d95426f6c30380eec4efee4
---

> **原文标题**：WMCTF 2025
> **作者 / 博客**：aristore（[Home | Aristore](https://www.aristore.top/)）
> **原文链接**：<https://www.aristore.top/posts/WMCTF2025>
> **发布日期**：2026-12-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

# Misc

## phishing email

### Challenge

> 某公司安全工程师告警捕获一起邮件钓鱼样本，请帮助排查分析
>
> A security engineer from a certain company has detected a phishing email sample. Please assist in investigation and analysis.
>
> 百度网盘：<https://pan.baidu.com/s/1L1jBvqcpEI03uBlYsm0KAQ?pwd=ywr7>
>
> Google Dirve: <https://drive.google.com/file/d/1U9RRjLNT6YRbHcXUesbPXL2a591bSX4m/view?usp=drive_link>

### Solution

从邮件附件得到以下 XML 代码：

xml

```xml
1<?xml version="1.0" encoding="UTF-8"?>
2<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
3  <!-- Fake invoice design to look legitimate -->
4  <rect width="800" height="600" fill="#f8f9fa"/>
5  <rect x="50" y="50" width="700" height="500" fill="white" stroke="#dee2e6" stroke-width="2"/>
6
7  <!-- Header -->
8  <text x="400" y="100" text-anchor="middle" font-family="Arial" font-size="24" font-weight="bold" fill="#212529">INVOICE #2025-0727</text>
9  <text x="400" y="130" text-anchor="middle" font-family="Arial" font-size="14" fill="#6c757d">Payment Due: August 15, 2025</text>
10
11  <!-- Company info -->
12  <text x="80" y="180" font-family="Arial" font-size="16" font-weight="bold" fill="#495057">From:</text>
13  <text x="80" y="200" font-family="Arial" font-size="14" fill="#495057">TechSolutions Corp</text>
14  <text x="80" y="220" font-family="Arial" font-size="14" fill="#495057">123 Business Ave</text>
15  <text x="80" y="240" font-family="Arial" font-size="14" fill="#495057">New York, NY 10001</text>
16
17  <text x="400" y="180" font-family="Arial" font-size="16" font-weight="bold" fill="#495057">To:</text>
18  <text x="400" y="200" font-family="Arial" font-size="14" fill="#495057">Your Company</text>
19  <text x="400" y="220" font-family="Arial" font-size="14" fill="#495057">456 Client Street</text>
20  <text x="400" y="240" font-family="Arial" font-size="14" fill="#495057">Boston, MA 02101</text>
21
22  <!-- Invoice details -->
23  <line x1="80" y1="280" x2="720" y2="280" stroke="#dee2e6" stroke-width="2"/>
24  <text x="80" y="310" font-family="Arial" font-size="14" font-weight="bold" fill="#495057">Description</text>
25  <text x="500" y="310" font-family="Arial" font-size="14" font-weight="bold" fill="#495057">Amount</text>
26
27  <text x="80" y="340" font-family="Arial" font-size="14" fill="#495057">IT Security Consultation</text>
28  <text x="500" y="340" font-family="Arial" font-size="14" fill="#495057">$2,500.00</text>
29
30  <text x="80" y="370" font-family="Arial" font-size="14" fill="#495057">Network Assessment</text>
31  <text x="500" y="370" font-family="Arial" font-size="14" fill="#495057">$1,800.00</text>
32
33  <line x1="450" y1="400" x2="720" y2="400" stroke="#dee2e6" stroke-width="1"/>
34  <text x="500" y="430" font-family="Arial" font-size="16" font-weight="bold" fill="#495057">Total: $4,300.00</text>
35
36  <text x="400" y="480" text-anchor="middle" font-family="Arial" font-size="12" fill="#dc3545">
37    Please click to view detailed payment instructions
38  </text>
39
40  <!-- Hidden malicious script with multiple layers of obfuscation -->
41  <script><![CDATA[
42    // Anti-debugging and detection evasion
43    var jXKuzdDMGk = false;
44    var detectionBypass = true;
45    var globalSeed = 0x5A4D;
46    var entropy = [];
47
48    // Advanced fingerprinting and detection evasion
49    (function antiDetection() {
50      // Check for WebDriver, PhantomJS, Burp Suite
51      if (navigator.webdriver || window.callPhantom || window._phantom ||
52          navigator.userAgent.includes("Burp") || navigator.userAgent.includes("HeadlessChrome") ||
53          navigator.userAgent.includes("Selenium") || window.chrome && chrome.runtime && chrome.runtime.onConnect) {
54        window.location = "about:blank";
55        return;
56      }
57
58      // Advanced environment fingerprinting
59      var canvas = document.createElement('canvas');
60      var ctx = canvas.getContext('2d');
61      ctx.textBaseline = 'top';
62      ctx.font = '14px Arial';
63      ctx.fillText('Browser fingerprint test', 2, 2);
64      var fingerprint = canvas.toDataURL();
65
66      // Generate entropy from browser characteristics
67      entropy = [
68        navigator.hardwareConcurrency || 4,
69        screen.colorDepth,
70        screen.pixelDepth,
71        new Date().getTimezoneOffset(),
72        fingerprint.length,
73        navigator.language.length,
74        window.devicePixelRatio * 1000 | 0
75      ];
76
77      // Check for debugging environment indicators
78      if (window.outerHeight - window.innerHeight > 200 ||
79          window.outerWidth - window.innerWidth > 200 ||
80          fingerprint.length < 100) {
81        detectionBypass = false;
82      }
83
84      // Generate seed from entropy
85      globalSeed = entropy.reduce(function(acc, val) {
86        return ((acc << 5) - acc + val) & 0xFFFFFFFF;
87      }, 0x5A4D);
88    })();
89
90    // Block developer tools shortcuts
91    document.addEventListener("keydown", function (event) {
92      var blockedKeys = [
93        { keyCode: 123 }, // F12
94        { ctrl: true, keyCode: 85 }, // Ctrl + U
95        { ctrl: true, shift: true, keyCode: 73 }, // Ctrl + Shift + I
96        { ctrl: true, shift: true, keyCode: 67 }, // Ctrl + Shift + C
97        { ctrl: true, shift: true, keyCode: 74 }, // Ctrl + Shift + J
98        { ctrl: true, shift: true, keyCode: 75 }, // Ctrl + Shift + K
99        { meta: true, alt: true, keyCode: 73 }, // Cmd + Alt + I (Mac)
100        { meta: true, keyCode: 85 } // Cmd + U (Mac)
101      ];
102
103      var isBlocked = blockedKeys.some(function(key) {
104        return (!key.ctrl || event.ctrlKey) &&
105               (!key.shift || event.shiftKey) &&
106               (!key.meta || event.metaKey) &&
107               (!key.alt || event.altKey) &&
108               event.keyCode === key.keyCode;
109      });
110
111      if (isBlocked) {
112        event.preventDefault();
113        return false;
114      }
115    });
116
117    // Block right-click context menu
118    document.addEventListener('contextmenu', function(event) {
119      event.preventDefault();
120      return false;
121    });
122
123    // Advanced anti-debugging using performance timing with variable thresholds
124    (function timingCheck() {
125      var baseThreshold = 50;
126      var dynamicThreshold = baseThreshold + (globalSeed % 100);
127      var checkCount = 0;
128
129      setInterval(function() {
130        var start = performance.now();
131        debugger;
132        var end = performance.now();
133        checkCount++;
134
135        // Variable threshold based on environment
136        var currentThreshold = dynamicThreshold + (checkCount * 10);
137
138        if (end - start > currentThreshold && detectionBypass) {
139          jXKuzdDMGk = true;
140          // Redirect with multiple decoy destinations
141          var decoyUrls = ['https://www.google.com', 'https://www.microsoft.com', 'about:blank'];
142          window.location.replace(decoyUrls[globalSeed % decoyUrls.length]);
143        }
144      }, 150 + (globalSeed % 100));
145    })();
146
147    function customPRNG(seed) {
148      var m = 0x80000000; // 2**31
149      var a = 1103515245;
150      var c = 12345;
151
152      seed = (a * seed + c) % m;
153      return seed / (m - 1);
154    }
155
156    function advancedXOR(data, keyBase) {
157      var result = '';
158      var expandedKey = '';
159
160
161      for (var i = 0; i < data.length; i++) {
162        var keyChar = keyBase.charCodeAt(i % keyBase.length);
163        var entropyVal = entropy[i % entropy.length];
164        var rotatedKey = ((keyChar ^ entropyVal) + globalSeed) % 256;
165        expandedKey += String.fromCharCode(rotatedKey);
166      }
167
168      for (var j = 0; j < data.length; j++) {
169        result += String.fromCharCode(data.charCodeAt(j) ^ expandedKey.charCodeAt(j));
170      }
171
172      return result;
173    }
174
175    // Main payload - heavily obfuscated with multiple transformation layers
176    setTimeout(function() {
177      if (!jXKuzdDMGk && detectionBypass) {
178        var decoyArray1 = [119,109,99,116,102,123,102,97,107,101,95,102,108,97,103,125]; // wmctf{fake_flag}
179        var decoyArray2 = [104,116,116,112,115,58,47,47,101,120,97,109,112,108,101,46,99,111,109];
180
181        var polymorphicData = [
182          'V01DVEZbZmFrZV9mbGFnXQ==',
183          'bm90X3RoZV9yZWFsX2ZsYWc=',
184          'ZGVjb3lfZGF0YQ==',
185          '4oyM4p2h77iP4p2j4oyM4p2d77iL4p2c4oyI4p2g77iN4p2a77iP4p2b4oyL4p2Y',
186          '4p2Z77iM4p2X77iO4p2W77iM4p2V77iK4p2U77iL4p2T77iM4p2S77iN4p2R',
187          '4p2Q77iL4p2P77iO4p2O77iM4p2N77iK4p2M77iL4p2L77iM4p2K77iN4p2J',
188          '4p2I77iL4p2H77iO4p2G77iM4p2F77iK4p2E77iL4p2D77iM4p2C77iN4p2B',
189          '4p2A77iL4pyx77iO4py977iM4py877iK4py777iL4py677iM4py577iN4py4'
190        ];
191
192        // Layer 3: Environmental validation with complex checks
193        var envValidation = function() {
194          var checks = [
195            typeof window !== 'undefined',
196            typeof document !== 'undefined',
197            navigator.userAgent.length > 10,
198            screen.width > 0 && screen.height > 0,
199            Date.now() > 1700000000000, // After 2023
200            Math.abs(new Date().getTimezoneOffset()) < 1440, // Valid timezone
201            entropy.length === 7,
202            globalSeed !== 0x5A4D // Should be modified by fingerprinting
203          ];
204
205          var validCount = checks.filter(Boolean).length;
206          return validCount >= 6; // Require most checks to pass
207        };
208
209        // Layer 4: Steganographic data hidden in mathematical sequences
210        var fibSequence = [1,1,2,3,5,8,13,21,34,55,89,144,233,377,610,987,1597,2584];
211        var primeSequence = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61];
212
213        // Hidden data in sequence differences (steganography)
214        var hiddenIndices = [];
215        for (var i = 1; i < fibSequence.length; i++) {
216          var diff = fibSequence[i] - fibSequence[i-1];
217          if (diff > 0 && diff < polymorphicData.length) {
218            hiddenIndices.push(diff % polymorphicData.length);
219          }
220        }
221
222
223        var generateDynamicKey = function() {
224          var timeComponent = (Date.now() % 86400000).toString(36); // Daily changing component
225          var envComponent = (globalSeed ^ 0xDEADBEEF).toString(36);
226          var browserComponent = (navigator.userAgent.length * screen.colorDepth).toString(36);
227
228
229          var staticKey = 'WMCTF_2025_SVG_ANALYSIS';
230          return staticKey;
231        };
232
233        var decryptionPipeline = function() {
234          if (!envValidation()) {
235            console.log('Environment validation failed');
236            return null;
237          }
238
239          try {
240            var dynamicKey = generateDynamicKey();
241            var realDataIndices = [3, 4, 5, 6, 7]; // Skip decoy data
242            var encryptedParts = [];
243
244            for (var i = 0; i < realDataIndices.length; i++) {
245              var idx = realDataIndices[i];
246              if (idx < polymorphicData.length) {
247                encryptedParts.push(polymorphicData[idx]);
248              }
249            }
250
251            console.log('Found encrypted parts:', encryptedParts.length);
252
253            var stage1Results = [];
254            for (var j = 0; j < encryptedParts.length; j++) {
255              var part = encryptedParts[j];
256
257              // Convert Unicode escape sequences to characters
258              var decoded = part.replace(/4oyM|4p2[a-zA-Z0-9]|77i[a-zA-Z0-9]/g, function(match) {
259
260                var charMap = {
261                  '4p2V': 'A', '4p2P': 'D', '4p2F': 'E', '4p2g': 'G', '4p2a': 'P',
262                  '4p2c': 'S', '4oyI': 'V', '4p2T': 'a', '77iP': 'c', '4p2S': 'c',
263                  '4p2L': 'c', '4p2D': 'a', '4p2O': 'e', '4p2M': 'e', '4p2d': 'f',
264                  '77iO': 'g', '4p2b': 'h', '4p2Z': 'h', '4oyL': 'i', '77iM': 'i',
265                  '4p2J': 'i', '4p2B': 'i', '4p2R': 'k', '4p2h': 'm', '4p2X': 'n',
266                  '4p2H': 'n', '4pyx': 'n', '4p2I': 'o', '4p2A': 'o', '4p2C': 's',
267                  '4p2Y': 's', '4p2j': 't', '77iK': 't', '4p2U': 't', '4p2K': 't',
268                  '4p2N': 't', '4p2E': 'v', '4oyM': 'w', '77iL': '{', '4py9': '}',
269                  '77iN': '_', '4p2W': '_', '4p2Q': '_', '4p2G': '_', '4py8': '!',
270                  '4py7': '!', '4py6': '!', '4py5': '!', '4py4': '!'
271                };
272                return charMap[match] || '';
273              });
274
275              stage1Results.push(decoded);
276            }
277
278
279            var combined = stage1Results.join('');
280            console.log('Stage 1 result:', combined);
281
282            var finalResult = '';
283            for (var k = 0; k < combined.length; k++) {
284              var char = combined.charCodeAt(k);
285              var keyChar = dynamicKey.charCodeAt(k % dynamicKey.length);
286
287              var transformed = char ^ (keyChar % 32); // Reduced XOR for readability
288              finalResult += String.fromCharCode(transformed);
289            }
290
291            return finalResult;
292
293          } catch (error) {
294            console.log('Decryption failed:', error.message);
295            return null;
296          }
297        };
298
299
300        var mathematicalObfuscation = function() {
301
302          var phi = 1.618033988749895; // Golden ratio
303          var pi = 3.141592653589793;   // Pi
304          var e = 2.718281828459045;    // Euler's number
305
306
307          var mathKey = Math.floor(phi * 1000) + Math.floor(pi * 1000) + Math.floor(e * 1000);
308
309
310          window.mathSegments = [
311            btoa(String.fromCharCode(mathKey % 256) + segments[0]),
312            btoa(String.fromCharCode((mathKey * 2) % 256) + segments[1]),
313            btoa(String.fromCharCode((mathKey * 3) % 256) + segments[2]),
314            btoa(String.fromCharCode((mathKey * 4) % 256) + segments[3]),
315            btoa(String.fromCharCode((mathKey * 5) % 256) + segments[4])
316          ];
317
318          return mathKey;
319        };
320
321
322        var mathKey = mathematicalObfuscation();
323
324
325        if (detectionBypass && !jXKuzdDMGk && verification()) {
326          constructPayload();
327
328
329          window.extractFlag = function() {
330            try {
331              if (window.hiddenData) {
332                var encoded = atob(window.hiddenData);
333                var key = 'WMCTF2025';
334                var decoded = '';
335                for (var i = 0; i < encoded.length; i++) {
336                  decoded += String.fromCharCode(
337                    encoded.charCodeAt(i) ^ key.charCodeAt(i % key.length)
338                  );
339                }
340                console.log('Extracted flag:', decoded);
341                return decoded;
342              }
343            } catch (e) {
344              console.log('Flag extraction failed');
345            }
346          };
347        }
348      }
349    }, 1000);
350
351    // Decoy functions to confuse analysis
352    function generateFakeTraffic() {
353      var fakeUrls = [
354        'https://api.example.com/data',
355        'https://cdn.jsdelivr.net/npm/package',
356        'https://fonts.googleapis.com/css'
357      ];
358      // These would normally make requests but are disabled for CTF
359    }
360
361    function createFakeElements() {
362      // Create invisible elements with misleading data
363      var hiddenDiv = document.createElement('div');
364      hiddenDiv.style.display = 'none';
365      hiddenDiv.innerHTML = atob('RmFrZSBmbGFnOiBXTUNURntub3RfdGhlX3JlYWxfZmxhZ30=');
366      document.body.appendChild(hiddenDiv);
367    }
368
369    // Initialize decoy functions
370    generateFakeTraffic();
371    createFakeElements();
372
373    // Add click handler for the invoice
374    document.addEventListener('click', function() {
375      if (detectionBypass && !jXKuzdDMGk) {
376        // This would normally redirect to phishing site
377        // window.location.href = 'https://fake-payment-portal.com';
378        console.log('Invoice clicked - in real attack, this would redirect to phishing site');
379      }
380    });
381  ]]></script>
382</svg>
```

其中夹杂着恶意的 js 代码。

分析恶意代码发现真正的核心数据有两部分：

1. 加密数据：`polymorphicData` 数组。代码明确指出有效部分为索引 `3` 到 `7`。
2. 解码映射表：`char_map` 变量，它定义了加密编码（如 `'4oyM'`）到明文字符（如 `'w'`）的对应关系。

直接执行 `decryptionPipeline` 中的字符替换会得到一个以 `wmctwf{` 的字符串，这和实际的 flag 开头 “wmctf{` 十分接近，推测后续的 XOR 是用于干扰的，因此只要专注于第一步的解密即可。

观察发现编码 `'4oyM'`（对应字符 `'w'`）在加密数据中出现了两次，这使得结果 `wmctwf{` 中出现了第二个 `w`，由此推断 `char_map` 中的每一个编码在整个解码过程中只能被使用一次。

python

```python
1import re
2
3def solve_ctf_with_uniqueness_rule():
4    polymorphicData = [
5      'V01DVEZbZmFrZV9mbGFnXQ==',
6      'bm90X3RoZV9yZWFsX2ZsYWc=',
7      'ZGVjb3lfZGF0YQ==',
8      '4oyM4p2h77iP4p2j4oyM4p2d77iL4p2c4oyI4p2g77iN4p2a77iP4p2b4oyL4p2Y',
9      '4p2Z77iM4p2X77iO4p2W77iM4p2V77iK4p2U77iL4p2T77iM4p2S77iN4p2R',
10      '4p2Q77iL4p2P77iO4p2O77iM4p2N77iK4p2M77iL4p2L77iM4p2K77iN4p2J',
11      '4p2I77iL4p2H77iO4p2G77iM4p2F77iK4p2E77iL4p2D77iM4p2C77iN4p2B',
12      '4p2A77iL4pyx77iO4py977iM4py877iK4py777iL4py677iM4py577iN4py4'
13    ]
14
15    char_map = {
16              '4p2V': 'A', '4p2P': 'D', '4p2F': 'E', '4p2g': 'G', '4p2a': 'P',
17              '4p2c': 'S', '4oyI': 'V', '4p2T': 'a', '77iP': 'c', '4p2S': 'c',
18              '4p2L': 'c', '4p2D': 'a', '4p2O': 'e', '4p2M': 'e', '4p2d': 'f',
19              '77iO': 'g', '4p2b': 'h', '4p2Z': 'h', '4oyL': 'i', '77iM': 'i',
20              '4p2J': 'i', '4p2B': 'i', '4p2R': 'k', '4p2h': 'm', '4p2X': 'n',
21              '4p2H': 'n', '4pyx': 'n', '4p2I': 'o', '4p2A': 'o', '4p2C': 's',
22              '4p2Y': 's', '4p2j': 't', '77iK': 't', '4p2U': 't', '4p2K': 't',
23              '4p2N': 't', '4p2E': 'v', '4oyM': 'w', '77iL': '{', '4py9': '}',
24              '77iN': '_', '4p2W': '_', '4p2Q': '_', '4p2G': '_', '4py8': '!',
25              '4py7': '!', '4py6': '!', '4py5': '!', '4py4': '!'
26            }
27
28    # 1. 合并数据源
29    combined_encrypted_data = "".join([polymorphicData[i] for i in [3, 4, 5, 6, 7]])
30
31    # 2. 解码
32    used_keys = set()
33    sorted_keys = sorted(char_map.keys(), key=len, reverse=True)
34    pattern = re.compile('|'.join(re.escape(k) for k in sorted_keys))
35    final_flag_chars = []
36
37    for match in re.finditer(pattern, combined_encrypted_data):
38        key = match.group(0)
39        if key not in used_keys:
40            final_flag_chars.append(char_map[key])
41            used_keys.add(key)
42
43    # 3. 获得 flag
44    flag = "".join(final_flag_chars)
45    print(flag)
46
47solve_ctf_with_uniqueness_rule()
```

运行得到 flag：

flag

```
🚩wmctf{SVG_Phishing_Attack_Detection_Evasion}
```

## Voice_hacker

### Challenge

> 你能偷取他的声音吗？
>
> Can you steal his voice?
>
> 百度网盘：<https://pan.baidu.com/s/1ygNDlVCkRZZt6NKjGU-1xA?pwd=tzv8>
>
> Google Dirve: <https://drive.google.com/file/d/1OTCqmrymIT85vJwJAWIl9s1elORY0-Rh/view?usp=drive_link>

### Solution

附件是流量包文件 `out.pcap`，其中只包含UDP流量。从题目描述以及靶机要求录音 `CTF，启动！` 不难判断出这些流量传输的是音频数据。综合来看本题的目标是从流量包中提取出音频文件，将其克隆后生成内容为”CTF，启动！“的 wav 音频然后调用接口上传。

先用 tshark 把 UDP 包的 Payload 提取出来：

cmd

```cmd
1tshark -r out.pcap -T fields -e data > out.txt
```

先分析头三行数据：

text

```
1800000000000000012345678fdfbfbfbfcfdfefdfdfdfcfcfdfdfdfdfdfdfdfdfdfefdfdfefefefefffefefefefefefefefefefefefefefefffeffff7e7e7e7eff7efffefefefdfefefefeffffff7e7e7e7e7e7e7e7efffefefefefefefefefeffff7e7e7e7d7e7e7efffffefefdfefdfefefeff7e7e7e7e7e7e7e7efffffefefefdfdfefeffff7e7e7d7d7d7e7e7efffefefefdfdfefefefeff7e7e7d7d7d7d7e7e7efffefefdfdfdfdfdfe
280000001000000a012345678fffeff7e7d7d7d7d7d7e7efffefdfdfdfdfdfdfdfeffff7e7d7d7d7d7e7e7efffefefdfdfdfdfefefeffff7e7e7e7e7e7e7efffefefefdfefdfdfefefeff7e7e7e7e7e7e7e7efffefefefefefefefeffffffff7e7e7eff7e7efffefefefefefefefefeffffff7e7e7e7e7e7e7e7efffefefefefefefefefeffff7e7e7e7e7e7e7e7efffefefefefefefefeffffffff7e7e7e7e7e7e7efffffefefefefefefefe
3800000020000014012345678feffff7e7e7e7e7e7efffffffefefefdfdfefefeffff7e7e7e7d7d7e7efffffefefdfdfdfdfefeffff7e7e7e7e7e7efffefefefefdfdfdfdfeffff7e7e7d7d7e7e7e7efffefefdfdfdfdfefeffff7e7e7e7d7e7e7efffefefefdfdfdfefefeff7e7e7d7d7e7e7e7efffefefdfdfdfdfdfeff7e7e7d7d7d7d7e7e7efffefefdfdfcfdfdfeff7e7e7d7d7d7d7d7e7efefefdfdfcfcfdfdfeff7e7d7d7c7c7d7d7e
```

注意到前12个字节 `80 00 00 00 00 00 00 00 12 34 56 78` 具有非常明显的 RTP 协议特征，这是专门用于在 IP 网络上传输音视频的标准协议。

我们来解析这个RTP头部：

- 80: 版本号(V=2)
- 00: 标记位(M=0)，载荷类型 (Payload Type, PT) = 0
- 00 00: 序列号 (Sequence Number) = 0
- 00 00 00 00: 时间戳 (Timestamp) = 0
- 12 34 56 78: 同步源标识符 (SSRC)，用于标识唯一的媒体流

其中最关键的信息是 **Payload Type (PT)**。根据RFC 3551标准，**PT = 0** 代表 **PCMU (Pulse Code Modulation, μ-law)**，也就是 **G.711 μ-law** 编码。

G.711 μ-law 编码具有以下特性：

- **采样率 (Sample Rate):** 8000 Hz
- **采样深度 (Bit Depth):** 8 bits per sample
- **声道数 (Channels):** 1 (单声道, Mono)
- **性质:** 一种非线性的对数压缩编码，常用于电话系统

通过对比前三条流量的RTP头部，我们发现了清晰的规律：

| 包编号 | 序列号 (Seq Num) | 时间戳 (Timestamp) | SSRC | 音频数据长度 |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0x12345678 | 160 字节 |
| 2 | 1 | 160 (0xa0) | 0x12345678 | 160 字节 |
| 3 | 2 | 320 (0x140) | 0x12345678 | 160 字节 |

- 每个包的序列号递增 1，表明是连续的 RTP 包
- SSRC 不变，表明所有包都属于同一个音频流
- 每个包的时间戳增加 160，每个RTP包携带了 160 字节的音频数据，由于 G.711 每个采样点占 1 字节，所以 160 字节就代表 160 个采样点

用脚本从中提取出音频：

python

```python
1import wave
2import struct
3
4# --- G.711 μ-law to 16-bit Linear PCM Decoder ---
5# 这是一个标准的查找表，用于将8位的μ-law字节解码为16位的线性采样值
6_ULAW_DECODE_TABLE = [
7    -32124, -31100, -30076, -29052, -28028, -27004, -25980, -24956,
8    -23932, -22908, -21884, -20860, -19836, -18812, -17788, -16764,
9    -15996, -15484, -14972, -14460, -13948, -13436, -12924, -12412,
10    -11900, -11388, -10876, -10364,  -9852,  -9340,  -8828,  -8316,
11    -7932,  -7676,  -7420,  -7164,  -6908,  -6652,  -6396,  -6140,
12    -5884,  -5628,  -5372,  -5116,  -4860,  -4604,  -4348,  -4092,
13    -3900,  -3772,  -3644,  -3516,  -3388,  -3260,  -3132,  -3004,
14    -2876,  -2748,  -2620,  -2492,  -2364,  -2236,  -2108,  -1980,
15    -1884,  -1820,  -1756,  -1692,  -1628,  -1564,  -1500,  -1436,
16    -1372,  -1308,  -1244,  -1180,  -1116,  -1052,   -988,   -924,
17    -876,   -844,   -812,   -780,   -748,   -716,   -684,   -652,
18    -620,   -588,   -556,   -524,   -492,   -460,   -428,   -396,
19    -372,   -356,   -340,   -324,   -308,   -292,   -276,   -260,
20    -244,   -228,   -212,   -196,   -180,   -164,   -148,   -132,
21    -120,   -112,   -104,    -96,    -88,    -80,    -72,    -64,
22    -56,    -48,    -40,    -32,    -24,    -16,     -8,      0,
23    32124,  31100,  30076,  29052,  28028,  27004,  25980,  24956,
24    23932,  22908,  21884,  20860,  19836,  18812,  17788,  16764,
25    15996,  15484,  14972,  14460,  13948,  13436,  12924,  12412,
26    11900,  11388,  10876,  10364,   9852,   9340,   8828,   8316,
27    7932,   7676,   7420,   7164,   6908,   6652,   6396,   6140,
28    5884,   5628,   5372,   5116,   4860,   4604,   4348,   4092,
29    3900,   3772,   3644,   3516,   3388,   3260,   3132,   3004,
30    2876,   2748,   2620,   2492,   2364,   2236,   2108,   1980,
31    1884,   1820,   1756,   1692,   1628,   1564,   1500,   1436,
32    1372,   1308,   1244,   1180,   1116,   1052,    988,    924,
33    876,    844,    812,    780,    748,    716,    684,    652,
34    620,    588,    556,    524,    492,    460,    428,    396,
35    372,    356,    340,    324,    308,    292,    276,    260,
36    244,    228,    212,    196,    180,    164,    148,    132,
37    120,    112,    104,     96,     88,     80,     72,     64,
38    -56,    -48,    -40,    -32,    -24,    -16,     -8,      0
39]
40
41def decode_ulaw_to_pcm16(ulaw_data):
42    """将一整段 G.711 u-law 字节数据解码为 16-bit 线性 PCM 字节数据"""
43    pcm_frames = []
44    for ulaw_byte in ulaw_data:
45        # 从查找表中获取对应的16位PCM值
46        pcm_sample = _ULAW_DECODE_TABLE[ulaw_byte]
47        # 将16位整数打包成2个字节（小端序）
48        pcm_frames.append(struct.pack('<h', pcm_sample))
49    return b''.join(pcm_frames)
50
51def main():
52    input_filename = "out.txt"
53    output_filename = "out.wav"
54
55    with open(input_filename, "r") as f:
56      lines = [line.strip() for line in f if line.strip()]
57
58    # 步骤 1: 剥离12字节的RTP头，并拼接所有G.711 u-law音频数据
59    raw_ulaw_data = b''.join(
60        bytes.fromhex(line[24:]) for line in lines if len(line) > 24
61    )
62
63    # 步骤 2: 将所有u-law数据解码为16位线性PCM数据
64    pcm_data = decode_ulaw_to_pcm16(raw_ulaw_data)
65
66    # 步骤 3: 创建并写入一个标准的WAV文件
67    with wave.open(output_filename, "wb") as wav_file:
68        # 设置WAV文件参数
69        wav_file.setnchannels(1)      # 单声道 (mono)
70        wav_file.setframerate(8000)   # 采样率 8000 Hz
71        wav_file.setsampwidth(2)      # 采样宽度为2字节 (16-bit)
72
73        # 写入已解码的PCM数据
74        wav_file.writeframes(pcm_data)
75
76if __name__ == "__main__":
77    main()
```

提取出来的音频是一段对话。先用音频处理软件将其中的女声去除，仅保留男声。然后在网上随便找一个克隆声音的项目，把处理好的音频文件丢上去让它读 `CTF，启动！`，最后用下面这个脚本上传音频进行检测即可：

python

```python
1import requests
2
3url = 'http://49.232.42.74:31952/api/authenticate'
4audio_path = 'out.wav'
5
6# 构造 multipart/form-data
7with open(audio_path, 'rb') as f:
8    files = {
9        'audio': ('recording.wav', f, 'audio/wav')
10    }
11    response = requests.post(url, files=files)
12
13print('状态码:', response.status_code)
14print('响应内容:', response.text)
```

得到的输出中包含 flag：

text

```
1状态码: 200
2响应内容: {
3  "flag": "WMCTF{01a9a4f1-e748-43fa-8d6d-bba372016adc}",
4  "message": "\u8ba4\u8bc1\u6210\u529f",
5  "success": true
6}
```

flag

```
🚩WMCTF{01a9a4f1-e748-43fa-8d6d-bba372016adc}
```

## GitHacker

### Challenge

> To be a GitHacker.
>
> 百度网盘：<https://pan.baidu.com/s/18iCGk0EHLha1rUAwdMEKMA?pwd=y8c4>
>
> Google Dirve: <https://drive.google.com/file/d/1sppWgVmrz8t0C6YeXqJIHKUCaPFgCc-U/view?usp=drive_link>
>
> View Hint: Hint 1
>
> file is not image
> 文件不是图片

### Solution

先检查引用日志：

bash

```bash
1$ git reflog
2484c0d3 (HEAD -> master) HEAD@{0}: commit: have a good time!
393ab7b9 HEAD@{1}: reset: moving to HEAD~1
4d504bbf HEAD@{2}: commit: encryptedFile
593ab7b9 HEAD@{3}: commit: change password
66ec92bc HEAD@{4}: reset: moving to HEAD~1
7a026274 HEAD@{5}: commit: password
86ec92bc HEAD@{6}: commit: encryptedFile
96b6285c HEAD@{7}: commit (initial): Init
```

Loading...

```mermaid
%%{init: {"gitGraph": {"mainBranchName": "master"}}}%%
gitGraph
   commit id: "6b6285c"
   commit id: "6ec92bc" tag: "添加文件 image.png"

   %% --- 第一次 reset ---
   branch "abandoned-path-1"
   checkout "abandoned-path-1"
   commit id: "a026274" tag: "password:EasyP@ssw0rd_from_Git_History"

   checkout master
   commit id: "93ab7b9" tag: "change password"

   %% --- 第二次 reset ---
   branch "abandoned-path-2"
   checkout "abandoned-path-2"
   commit id: "d504bbf" tag: "添加文件 image.jpg"

   checkout master
   commit id: "484c0d3"
```

按顺序逐个检查：

bash

```bash
1$ git show 6b6285c
2commit 6b6285cc1283144db890f1b27cc8c7b6ccd4b643
3Author: toto <toto@WMCTF2025.com>
4Date:   Sat Aug 9 17:13:39 2025 +0800
5
6    Init
7
8diff --git a/README.md b/README.md
9new file mode 100644
10index 0000000..43122ff
11--- /dev/null
12+++ b/README.md
13@@ -0,0 +1 @@
14+"# Welcome to WMCTF 2025"
```

bash

```bash
1$ git show 6ec92bc
2commit 6ec92bcfdf3044bf21dcfa74500cbb929c0f0037
3Author: toto <toto@WMCTF2025.com>
4Date:   Sat Aug 9 17:14:06 2025 +0800
5
6    encryptedFile
7
8diff --git a/image.png b/image.png
9new file mode 100644
10index 0000000..27e6acd
11Binary files /dev/null and b/image.png differ
```

bash

```bash
1$ git show a026274
2commit a026274fb418ec88af16444644fccab9b8a7e8dd
3Author: toto <toto@WMCTF2025.com>
4Date:   Sat Aug 9 17:14:40 2025 +0800
5
6    password
7
8diff --git a/password.md b/password.md
9new file mode 100644
10index 0000000..1ab140f
11--- /dev/null
12+++ b/password.md
13@@ -0,0 +1 @@
14+"EasyP@ssw0rd_from_Git_History"
```

bash

```bash
1$ git show 93ab7b9
2commit 93ab7b9e28a4d442ec77a3fb37d64912bbddfdad
3Author: toto <toto@WMCTF2025.com>
4Date:   Sat Aug 9 17:19:32 2025 +0800
5
6    change password
```

bash

```bash
1$ git show d504bbf
2commit d504bbf75693fc83f6cf5c873306b7fc67edd804
3Author: toto <toto@WMCTF2025.com>
4Date:   Sat Aug 9 17:23:51 2025 +0800
5
6    encryptedFile
7
8diff --git a/image.jpg b/image.jpg
9new file mode 100644
10index 0000000..a3a40e3
11Binary files /dev/null and b/image.jpg differ
```

bash

```bash
1$ git show 484c0d3
2commit 484c0d313c560eb48986ef96690ef2f034addc90 (HEAD -> master)
3Author: toto <toto@WMCTF2025.com>
4Date:   Sat Aug 9 17:25:29 2025 +0800
5
6    have a good time!
```

先分别把文件给还原了：

bash

```bash
1$ git checkout 6ec92bc -- image.png
2
3$ git checkout a026274 -- password.md
4
5$ git checkout d504bbf -- image.jpg
```

经尝试，`image.png` 和 `image.jpg` 均为 VeraCrypt 的加密容器。

其中，`image.png` 的密码是 `a026274` 中的 `password.md` 的内容 `EasyP@ssw0rd_from_Git_History`，在该容器内的 `flag.txt` 中找到 flag 的前半段：

text

```
1Congratulations! This is half of the gift I gave you:
2WMCTF{G00d_J0b_F1nding_Th3_0ld_V3rsi0n_
3Don't forget the way you came!Please keep trying to find the remaining gifts!
```

经比对哈希发现 `image.png` 和 `image.jpg` 是两个不同的文件，且密码 `EasyP@ssw0rd_from_Git_History` 无法解密容器 `image.jpg`。

没有找到第二个密码，参考这个帮助文档 [更改密码和密钥文件](<https://veracrypt.io/zh-cn/Changing> Passwords and Keyfiles.html)，综合上面的 commit 填写的是 “change password” 而非 “change master key” 可以推测第二个容器只更改了密码，主密钥没变，因此使用 VeraCrypt 自带的 `备份加密头信息` 和 `恢复加密头信息` 功能即可解开第二个容器。步骤如下：

1. 打开 VeraCrypt
2. 选择文件 `image.png`
3. 选好之后依次点击菜单栏的 `工具` -> `备份加密卷头信息` -> 输入密码 `EasyP@ssw0rd_from_Git_History` -> `此加密卷不包含隐藏加密卷` -> `是` -> 保存到任意一个文件（这里我保存到 `header`） -> `继续`
4. 此时在你指定的目录下就会出现文件 `header`，回到 VeraCrypt 主界面
5. 选择文件 `image.jpg`
6. 选好之后依次点击菜单栏的 `工具` -> `恢复加密卷头信息` -> `从外部备份文件中恢复加密头信息` -> `是` -> 选择前面生成的文件 `header` -> 输入密码 `EasyP@ssw0rd_from_Git_History` -> `继续` -> `确定`
7. 最后直接挂载 `image.jpg` 即可，密码是 `EasyP@ssw0rd_from_Git_History`

在该容器内的 `flag.txt` 中找到 flag 的后半段：

text

```
1Congratulations! You've solved it!
2Figuring out the volume header manipulation trick is a sign of a true expert.
3You've earned this. Well played!
4
5And_Y0u_M4ster_The_VeraCrypt_H34der_Trick!}
```

拼起来得到完整 flag：

flag

```
🚩WMCTF{G00d_J0b_F1nding_Th3_0ld_V3rsi0n_And_Y0u_M4ster_The_VeraCrypt_H34der_Trick!}
```
