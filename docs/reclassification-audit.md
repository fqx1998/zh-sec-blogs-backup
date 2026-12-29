# 17-Category Taxonomy Upgrade & Reclassification Audit Report

**Repository**: `zh-sec-blogs-backup`  
**Baseline Commit**: `origin/main` @ `76200e94`  
**Total Archived Articles**: **8,006** Page Bundles (`articles/<category>/<YYYY-MM-DD>_<author>_<slug>/`)  
**Audit Date**: 2026-12-29

---

## 1. Executive Summary & Methodology

### 1.1 Background & Root Causes Fixed
Prior to this migration, the repository used a 12-category taxonomy (`01`–`11`, `99`) and a substring-based classifier (`guess_category()` in `scripts/common.py`) that matched raw keywords (`kw_low in haystack`) without word boundaries, zone weighting, negative exclusions, security context gates, or boilerplate-tag suppression. This caused systemic misclassifications:
- Short ASCII keywords triggered false positives inside unrelated words (e.g., `rag`/`agent` matching `Rage4`, `DoubleAgent`, `User-Agent`; `ai` matching `DllMain`; `llm`/`diff` edge cases on `Diffie-Hellman`).
- Non-security articles (Hexo/Hugo blogging, Alibaba Cloud OSS / PicGo image hosting, Cloudflare/EdgeOne CDN, Electron/OJ algorithm solutions, annual reflections, travelogues) were pulled into `06-cloud-container`, `09-ai-llm-security`, or `04-vuln-research`.
- Per-author site-wide `<meta name="keywords">` boilerplate tags inflated false matches across unrelated posts.
- `08-mobile-iot` conflated mobile application security (Android/iOS/Frida/Xposed) with hardware/RF/IoT/ICS security (routers, SDR/USRP/4G/5G, Wi-Fi/BLE, Modbus).
- `99-uncategorized` accumulated **2,411** articles (**30.11%** of the archive).

### 1.2 Architecture & Classification Engine Upgrade
1. **12 -> 17 Taxonomy Expansion** (`config/categories.yml`, `articles/`):
   - Security technology (`01`–`14`): split `08-mobile-iot` into `08-mobile-security` and `14-hardware-iot-ics`; added `12-cryptography` (non-CTF crypto theory/algorithms) and `13-network-system` (network protocols & OS internals); removed empty legacy `articles/08-mobile-iot/`.
   - Non-security general tech & essays (`80`–`81`): added `80-dev-ops` (programming, DSA/OJ, dev/ops, Hexo/OSS/图床) and `81-essays-life` (annual reviews, study roadmaps, reading notes, travel/life, smart home tinkering).
   - Fallback (`99`): retained `99-uncategorized` with minimum-confidence and minimum-margin thresholds (`~5%–10%` target band).
   - Every one of the 17 directories includes `.gitkeep`.
2. **Boundary-Aware Multi-Feature Engine** (`scripts/common.py`, `classify_article()` & `guess_category()`):
   - ASCII word-boundary regex (`(?<![A-Za-z0-9_])...(?![A-Za-z0-9_])`) and hyphen-aware boundaries (`(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])`) for sensitive short AI tokens (`ai`, `llm`, `rag`, `mcp`, `agent`, `prompt`).
   - Zone-weighted scoring across `title` (4.0 / strong 6.0), `non_boilerplate_tags` (2.5), `headings` (2.0), `summary` (1.5), and `leading_body` (~2,000 chars outside fenced code blocks and after stripping the standard attribution blockquote, 1.0).
3. **Boilerplate Author Tag Suppression** (`compute_author_boilerplate_tags()` / `load_author_boilerplate_map()`):
   - Across **153** independent authors, **60 authors** (**164** author-tag pairs) had tags with `>= 60%` co-occurrence across `>= 3` articles (e.g., `LoRexxar`: `hexo-blog`/`lorexxar`, `inkss`: `智能家居`/`技术博客`/`hexo`, `zsm`: 8 site-wide tags at 100%).
   - Boilerplate tags and generic meta tags are suppressed during classification scoring while keeping every article's original Frontmatter `tags:` list **100% unmodified**.
4. **Security Context Gates & Cross-Domain Arbitration**:
   - **Hard Gate `06-cloud-container`**: Requires explicit cloud/container/supply-chain security evidence (`容器逃逸`, `k8s`, `IAM/AK`, `供应链投毒`, etc.) and rejects non-security blogging/OSS/CDN/Hexo posts.
   - **Hard Gate `09-ai-llm-security`**: Requires explicit AI/LLM security context and blocks bare `prompt` or hyphenated compounds (`User-Agent`, `DoubleAgent`, `Rage4`, `DllMain`).
   - **Precedence Rules A–F**: CTF/lab writeups -> `10-ctf-writeups` (excluding OJ algo contests & explicit `non-ctf` tutorials); specific CVE/Nday/fuzzing -> `04-vuln-research`, full CMS/framework audit -> `05-code-audit`, general Web chains -> `01-web-security`; Red vs Blue vs Network/OS internals (`02` / `07` / `13`); Crypto vs Mobile vs Hardware/RF (`12` / `08` / `14`); low-security general/essays (`80` / `81`); low-confidence/margin fallback (`99`).
5. **Two-Phase Reclassification & Semantic Review** (`scripts/reclassify.py`):
   - **Phase 1 (Deterministic)**: Proposed **3,680** moves and **4,326** unchanged (`99-uncategorized`: 759 / 9.48%).
   - **Phase 2 (Rule Refinement + 34 Verified Semantic Overrides)**: Refined rules and applied **34** manually verified `source_url -> category` overrides (`tmp/semantic_overrides.json`, cleaned after migration) for context-dependent edge cases, yielding **3,700** physical moves, **4,306** unchanged, **0** locked skips (`category_locked: true` supported for future runs), and **678** articles in `99-uncategorized` (**8.47%**).

---

## 2. Before / After Category Distribution (8,006 Articles)

### 2.1 Legacy 12 Categories (Before) vs. Target 17 Categories (After)

| Group | Category ID | Category Name | Before Count | Before % | After Count | After % | Net Delta |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `security` | `01-web-security` | Web 安全 | 1,249 | 15.60% | 1,105 | 13.80% | -144 |
| `security` | `02-redteam-intranet` | 红队与内网渗透 | 464 | 5.80% | 655 | 8.18% | +191 |
| `security` | `03-binary-reverse` | 二进制与逆向工程 | 910 | 11.37% | 729 | 9.11% | -181 |
| `security` | `04-vuln-research` | 漏洞挖掘与分析 | 266 | 3.32% | 353 | 4.41% | +87 |
| `security` | `05-code-audit` | 代码审计 | 97 | 1.21% | 82 | 1.02% | -15 |
| `security` | `06-cloud-container` | 云原生与基础设施 | 160 | 2.00% | 21 | 0.26% | -139 |
| `security` | `07-blueteam-defense` | 蓝队防守与应急响应 | 67 | 0.84% | 55 | 0.69% | -12 |
| `security` | `08-mobile-iot` *(legacy)* | 移动与物联网安全 *(已拆分)* | 137 | 1.71% | — | — | -137 |
| `security` | `08-mobile-security` | 移动安全 | — | — | 132 | 1.65% | +132 |
| `security` | `09-ai-llm-security` | AI 与大模型安全 | 82 | 1.02% | 11 | 0.14% | -71 |
| `security` | `10-ctf-writeups` | CTF 与靶场实战 | 2,129 | 26.59% | 2,665 | 33.29% | +536 |
| `security` | `11-tools-engineering` | 安全开发与工具 | 34 | 0.42% | 27 | 0.34% | -7 |
| `security` | `12-cryptography` | 密码学与安全算法 | — | — | 133 | 1.66% | +133 |
| `security` | `13-network-system` | 网络协议与系统底层 | — | — | 151 | 1.89% | +151 |
| `security` | `14-hardware-iot-ics` | 硬件、IoT 与无线/工控安全 | — | — | 52 | 0.65% | +52 |
| `general` | `80-dev-ops` | 通用开发与运维 | — | — | 876 | 10.94% | +876 |
| `general` | `81-essays-life` | 随笔总结与行业思考 | — | — | 281 | 3.51% | +281 |
| `fallback` | `99-uncategorized` | 待整理 / 跨领域兜底 | 2,411 | 30.11% | 678 | 8.47% | -1,733 |
| **Total** | **12 -> 17** | **All Archived Articles** | **8,006** | **100.00%** | **8,006** | **100.00%** | **0** |

### 2.2 Notable Migration Flows
- **`99-uncategorized` (2,411 -> 678, -71.9%)**: 1,840 previously uncategorized articles were accurately routed to `80-dev-ops` (579), `02-redteam-intranet` (235), `10-ctf-writeups` (229), `81-essays-life` (207), `01-web-security` (206), `03-binary-reverse` (133), `13-network-system` (100), `12-cryptography` (49), `04-vuln-research` (29), `14-hardware-iot-ics` (18), `07-blueteam-defense` (17), `08-mobile-security` (14), `05-code-audit` (11), `11-tools-engineering` (9), `06-cloud-container` (2), and `09-ai-llm-security` (2), while 107 low-confidence/ambiguous items from legacy categories moved into `99-uncategorized`.
- **`06-cloud-container` (160 -> 21)**: 80 non-security Hexo/OSS/CDN/Docker-ops posts moved to `80-dev-ops`, 4 to `81-essays-life`, and 57 security posts moved to more specific domains (`10-ctf-writeups`: 18, `01-web-security`: 15, `02-redteam-intranet`: 5, `04-vuln-research`: 5, etc.), leaving 19 retained + 2 newly identified genuine cloud/supply-chain security articles.
- **`09-ai-llm-security` (82 -> 11)**: 78 false-positive substring matches (`DoubleAgent`, `Rage4`, `Diffie-Hellman`, `DllMain`, `洛谷`, etc.) were cleared out (`80-dev-ops`: 20, `99-uncategorized`: 16, `10-ctf-writeups`: 10, `01-web-security`: 7, `81-essays-life`: 6, `03-binary-reverse`: 5, `02-redteam-intranet`: 3, `12-cryptography`: 3, `13-network-system`: 3, etc.), retaining 4 + adding 7 genuine AI/LLM security posts (11 total).
- **`08-mobile-iot` (137 -> 0, directory removed)**: Split cleanly into `08-mobile-security` (60), `14-hardware-iot-ics` (27), `80-dev-ops` (20), `10-ctf-writeups` (11), `81-essays-life` (7), `03-binary-reverse` (6), `04-vuln-research` (2), `13-network-system` (2), `01-web-security` (1), and `12-cryptography` (1).

---

## 3. Known Misclassified Cases Verification (`22 / 22` Passed)

Every mandatory case from `SPEC.md` §4.3 was verified directly on disk (both directory placement and YAML Frontmatter `category:` match; `tags:` and `content_hash` untouched):

| Bundle Directory | Title | Old Category | Target Category | Verified On Disk |
| :--- | :--- | :--- | :--- | :---: |
| `2025-01-25_Bi0x_2021-to-2025` | 2021 to 2025 | `06-cloud-container` | `81-essays-life` | PASS |
| `2023-02-23_i_Diffie-Hellman` | Diffie-Hellman | `09-ai-llm-security` | `12-cryptography` | PASS |
| `2023-10-19_Tover-L_可证明安全学习笔记-Diffie-Hellman的被动攻击` | 可证明安全学习笔记——Diffie-Hellman的被动攻击 | `09-ai-llm-security` | `12-cryptography` | PASS |
| `2023-12-11_Crypto0_基于Diffie-Hellman的公钥加密` | 基于Diffie-Hellman的公钥加密 | `09-ai-llm-security` | `12-cryptography` | PASS |
| `2022-04-01_shenghuo2_使用picGO-阿里云OSS实现私人图床` | 使用picGO+阿里云OSS实现私人图床 | `06-cloud-container` | `80-dev-ops` | PASS |
| `2022-04-09_shenghuo2_使用picGo-阿里云OSS搭建个人图床` | 使用picGo+阿里云OSS搭建个人图床 | `06-cloud-container` | `80-dev-ops` | PASS |
| `2026-02-16_snk0xheart_个人博客图床-and-批量换URL教程-阿里云对象存储oss-CDN-含ESA-and-Edge` | 个人博客图床 and 批量换URL教程——阿里云对象存储oss+CDN... | `06-cloud-container` | `80-dev-ops` | PASS |
| `2023-10-14_Monoceros406_Hexo博客搭建` | Hexo博客搭建 | `06-cloud-container` | `80-dev-ops` | PASS |
| `2018-09-15_inkss_Hexo-博客搭建` | Hexo 博客搭建 | `06-cloud-container` | `80-dev-ops` | PASS |
| `2023-06-30_lazy_forever_使用hexo框架搭建github静态博客` | 使用hexo框架搭建github静态博客 | `06-cloud-container` | `80-dev-ops` | PASS |
| `2024-03-17_Monoceros406_Electron入门` | Electron入门 | `06-cloud-container` | `80-dev-ops` | PASS |
| `2021-01-21_nvme0n1p_洛谷P2357题解` | 洛谷P2357题解 | `09-ai-llm-security` | `80-dev-ops` | PASS |
| `2017-03-28_3gstudent_渗透测试中的Application-Verifier-DoubleAgent利用介绍` | 渗透测试中的Application Verifier(DoubleAgent利用介绍) | `09-ai-llm-security` | `02-redteam-intranet` | PASS |
| `2020-08-19_Demon_Metasploit后渗透模块编写ATT-CK-T1118` | Metasploit后渗透模块编写ATT&CK-T1118 | `02-redteam-intranet` | `02-redteam-intranet` | PASS |
| `2022-05-21_y1ng_MITRE-ATT-CK实践入门` | MITRE ATT&CK实践入门 | `07-blueteam-defense` | `07-blueteam-defense` | PASS |
| `2017-06-18_imlonghao_NameSilo-配合-Rage4-DNS-部署-DNSSEC-功能` | NameSilo 配合 Rage4 DNS 部署 DNSSEC 功能 | `09-ai-llm-security` | `13-network-system` | PASS |
| `2017-06-18_imlonghao_我所理解的-DNSSEC` | 我所理解的 DNSSEC | `99-uncategorized` | `13-network-system` | PASS |
| `2019-10-02_Rvn0xsy_DllMain与rundll32详解` | DllMain与rundll32详解 | `09-ai-llm-security` | `13-network-system` | PASS |
| `2026-05-20_Lunatic_使用-USRP-设备搭建-5G-NR-基站` | 使用 USRP 设备搭建 5G-NR 基站 | `99-uncategorized` | `14-hardware-iot-ics` | PASS |
| `2025-08-03_Lunatic_使用-USRP-设备搭建-4G-LTE-基站` | 使用 USRP 设备搭建 4G-LTE 基站 | `99-uncategorized` | `14-hardware-iot-ics` | PASS |
| `2026-05-26_Lunatic_使用Kali-Linux和外置网卡捕获并爆破WPA2握手包` | 使用Kali-Linux和外置网卡捕获并爆破WPA2握手包 | `10-ctf-writeups` | `14-hardware-iot-ics` | PASS |
| `2026-12-29_leavesongs_2022年欧洲游记` | 2022年欧洲游记 | `04-vuln-research` | `81-essays-life` | PASS |

---

## 4. Stratified Sampling Review Results (170 Articles Across 17 Categories)

Using deterministic `random.Random(42)`, **10 articles per category** (**170 total**, `2.12%` of the 8,006-article corpus; `10/11` for `09-ai-llm-security`) were sampled and manually inspected by title, non-boilerplate tags, summary, and leading prose excerpt:

| Category | Sampled | Accurate / Appropriate | Borderline / Cross-Domain | Misclassified | Accuracy Notes & Observations |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `01-web-security` | 10 | 9 | 1 | 0 | 90% strict: Java deserialization, Fastjson, Django CSRF, DataEase JDBC bypass, Typora XSS-to-RCE. 1 competition WP (`第八届上海市大学生网络安全大赛`) lacked literal `CTF` in title. |
| `02-redteam-intranet` | 10 | 7 | 3 | 0 | 70% strict: AD/DOS, token降权, PowerShell shellcode, Net-NTLM, email spoofing. 2 lab/range WPs (`The Hackers Labs`, `春秋云境-Tsclient`) & 1 CS/ETW overlap (`etw机制分析` / `Network Traffic Analysis`) sit on `02`/`10`/`07` boundaries. |
| `03-binary-reverse` | 10 | 6 | 3 | 1 | 60% strict (90% incl. binary/mobile overlap): glibc `_IO_FILE`, Windows kernel drivers, Web3 bytecode, heap pwn. 2 Android reversing posts overlapped with `08`, 1 `Lua初探` overlapped `80`, 1 `GPT 面试官` (`malloc`/`free`) misclassified from `80`/`81`. |
| `04-vuln-research` | 10 | 9 | 0 | 1 | 90% strict: CVE-2021-35218, CVE-2020-14644, CVE-2022-22955, CVE-2018-8581, CVE-2022-22963, Weblogic, ThinkCMF 0day, Pwn2Own Netgear, fuzzing. 1 annual reflection (`The past year, the new year`) belonged in `81`. |
| `05-code-audit` | 10 | 8 | 2 | 0 | 80% strict: RuoYi/Thymeleaf, DeDeCMS, Oecms, zfaka, fail-open, Java audit. 1 DownUnderCTF Handlebars AST analysis (`10` vs `05`) and 1 `Sofixer源码分析` (`03` vs `05`) are borderline. |
| `06-cloud-container` | 10 | 8 | 2 | 0 | 80% strict: Docker escape, K8s unauthorized access, Apifox CDN & Polymarket supply-chain poisoning. Zero Hexo/OSS/PicGo false positives; 2 borderline (`白帽访谈录` cloud security, `阿里云云安全竞赛` cloud challenge). |
| `07-blueteam-defense` | 10 | 8 | 1 | 1 | 80% strict: Volatility/Linux memory forensics, WannaMine cleanup, Elastic Security, threat intel, NTFS forensics. 1 `2025运维初赛` forensics WP (`10` vs `07`), 1 `新生Lab-7 基本服务器使用` (`sudo` triggered `07`, belongs in `80`). |
| `08-mobile-security` | 10 | 10 | 0 | 0 | 100%: Frida API/RPC, Objection source, Unity IL2CPP, iOS IPA, Android root/Magisk, clipboard privacy, APK reversing. |
| `09-ai-llm-security` | 10 | 10 | 0 | 0 | 100%: Prompt injection RCE (BrowserOS), pentest agents, federated unlearning privacy, LLM architecture attack surface, MCP/RAG/model poisoning. Zero substring false positives. |
| `10-ctf-writeups` | 10 | 8 | 1 | 1 | 80% strict: CISCN, RWCTF, 强网杯, SHCTF, BeginCTF, CTFshow, TPCTF, 龙信杯. 1 short diary (`你在说什么啊`) mentioning KalmarCTF and 1 `2025年中总结` (`年中总结` vs `年终总结`) belonged in `81`. |
| `11-tools-engineering` | 10 | 9 | 1 | 0 | 90% strict: Burp obfuscation/plugins, Nmap NSE, NextAssets ASM, XSStrike/scanner architecture, Violent Python, Playwright automation. 1 `AutoIt笔录1` (`80` vs `11`) is borderline. |
| `12-cryptography` | 10 | 7 | 3 | 0 | 70% strict: SM2/OpenSSL, PEM/ASN.1, AES Square Attack, Lattice CVP-to-SVP, RSA proofs, Dan Boneh course. 3 CTF Crypto WPs (`ciscn2023`, `Crypto_WP`, `VNCTF`) landed here because `_` or concatenated year evaded `\b` CTF tokens. |
| `13-network-system` | 10 | 10 | 0 | 0 | 100%: Windows user-mode debug subsystem, `ShellExecute`, Linux `mmap`, eBPF kernel verifier, IPv6/tproxy, TCP/IP, SSL/HTTPS, campus HTTP hijacking, Wireshark filter. |
| `14-hardware-iot-ics` | 10 | 10 | 0 | 0 | 100%: OpenWrt boot/router SSH, Intel Galileo SoC, 4G-LTE/5G-NR SCAT, Mijia BLE, Wi-Fi WPA cracking / Pineapple Nano, ICS Modbus anomaly detection. |
| `80-dev-ops` | 10 | 9 | 0 | 1 | 90% strict: Stable Diffusion WebUI usage, JS/Rust+MySQL/Python/z3/ML/blockchain study notes. 1 `文件结构和数据分析专项` (CTF/DIE forensics practice) belonged in `10` or `03`. |
| `81-essays-life` | 10 | 9 | 1 | 0 | 90% strict (100% non-security): 2023–2026 annual summaries, reading notes, Europe travelogue, UM560 mini-PC review, home network setup, interview reflection. 1 Windows file-sharing tip sits on `80`/`81` border. |
| `99-uncategorized` | 10 | 6 | 4 | 0 | 100% appropriate conservative fallback (zero forced bad labels; ChatGPT fine-tuning properly rejected from `09`). 4 low-signal/short items (`汉化AWVS11`, `SA板子`, `2020年读书小结`, `Re400`) could fit specific categories with richer metadata. |
| **Total** | **170** | **143 (84.1%)** | **22 (12.9%)** | **5 (2.9%)** | **97.1% accurate or reasonable cross-domain/conservative fallback**; 0 catastrophic legacy misclassifications (`06`/`09`/`04`/`80`/`81`). |

---

## 5. Verification & Git Hygiene Summary

### 5.1 Automated Verification Gates
- **`.\.venv\Scripts\python.exe -m unittest discover -s tests -v`**: **71 / 71 tests passed** (`OK`, `15.96s`) — covering classification boundaries, boilerplate tag suppression, security context gates, cross-domain arbitration, `reclassify.py` CLI (`--dry-run`, `--apply`, `--overrides`, `category_locked: true`), `validate.py` (`category_locked` & legacy category rejection), `build_index.py` two-table `README.md` generation, and existing collection/discovery tests.
- **`.\.venv\Scripts\python.exe scripts\validate.py --check-size`**: **Passed (exit 0)** — `8,006` archived articles checked, **0 errors**, 4 pre-existing orphan-image warnings.
- **`.\.venv\Scripts\python.exe scripts\build_index.py --check`**: **Passed (exit 0)** — `README.md` (two-table layout) and `indexes/by-{category,author,tag,year}.md` verified in sync.
- **`.\.venv\Scripts\python.exe scripts\reclassify.py --dry-run`**: **Passed (exit 0)** — confirms `8,006` articles scanned, `0` errors, `0` locked skips, and deterministic output matching expectations (`34` articles differ only by the applied semantic overrides).

### 5.2 Git Hygiene & Batched Local Commits (`main`, No Push)
- **Temporary Workspace Cleanliness**: `tmp/` cleaned completely; zero scratch or credential files staged or left untracked.
- **Total `.git` Size**: **2,496,576,134 bytes (2.497 GB / 2.325 GiB)** — well under `REPO_WARN_BYTES` (`3.6 GB`) and `REPO_ERROR_BYTES` (`4.0 GB`), because pairing deleted old paths and added new paths in each commit allowed Git to reuse all 66,922 existing `images/` blob SHA-1s (`0` duplicate image blobs).
- **Batched Local Commits on `main`** (all strictly `<= 45 MB` new-blob delta):

| Order | Commit Hash | Message | Scope | New Blobs | New Blob Bytes |
| :---: | :--- | :--- | :--- | ---: | ---: |
| 1 | `4023959b` | `feat(taxonomy): upgrade 17-category classifier, validation, and reclassify CLI` | `config/categories.yml`, `scripts/*`, `.github/ISSUE_TEMPLATE/collect-article.yml`, `CONTRIBUTING.md`, `tests/*` | 11 | 0.23 MB (236,185 B) |
| 2 | `beb946c6` | `refactor(articles): migrate reclassified articles batch 1/3` | 1,974 moved bundles + 7 `.gitkeep` updates | 1,974 | 19.48 MB (20,427,603 B) |
| 3 | `f52bde60` | `refactor(articles): migrate reclassified articles batch 2/3` | 1,056 moved bundles | 1,056 | 19.50 MB (20,449,890 B) |
| 4 | `1eb66a8d` | `refactor(articles): migrate reclassified articles batch 3/3` | 670 moved bundles | 670 | 12.03 MB (12,612,327 B) |
| 5 | *(final)* | `docs(indexes): rebuild multi-dimensional indexes, README, and audit report` | `README.md`, `indexes/*.md`, `docs/reclassification-audit.md` | 6 | < 10 MB |
