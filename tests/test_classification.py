"""Black-box acceptance and regression tests for the 17-category classification engine and reclassify CLI."""

from __future__ import annotations

import contextlib
import importlib
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import yaml

from scripts import common as common_mod
from scripts.common import (
    REPO_ROOT,
    ArticleRecord,
    dump_frontmatter,
    guess_category,
    load_categories,
    parse_frontmatter,
    sha256_text,
)
from scripts.issue_collect import parse_issue_form

EXPECTED_CATEGORIES_17 = (
    "01-web-security",
    "02-redteam-intranet",
    "03-binary-reverse",
    "04-vuln-research",
    "05-code-audit",
    "06-cloud-container",
    "07-blueteam-defense",
    "08-mobile-security",
    "09-ai-llm-security",
    "10-ctf-writeups",
    "11-tools-engineering",
    "12-cryptography",
    "13-network-system",
    "14-hardware-iot-ics",
    "80-dev-ops",
    "81-essays-life",
    "99-uncategorized",
)

EXPECTED_SECURITY_IDS = set(EXPECTED_CATEGORIES_17[:14])
EXPECTED_GENERAL_IDS = {"80-dev-ops", "81-essays-life"}
EXPECTED_FALLBACK_IDS = {"99-uncategorized"}


class TestTaxonomyAndTemplateConsistency(unittest.TestCase):
    def test_categories_yml_has_17_categories_and_valid_groups(self) -> None:
        categories = load_categories(REPO_ROOT / "config")
        ids = [str(c.get("id", "")) for c in categories]

        self.assertEqual(len(ids), 17, f"Expected 17 categories, got {ids}")
        self.assertEqual(set(ids), set(EXPECTED_CATEGORIES_17))
        self.assertNotIn("08-mobile-iot", ids)

        for cat in categories:
            cat_id = str(cat["id"])
            group = cat.get("group")
            with self.subTest(category=cat_id):
                self.assertIn(group, {"security", "general", "fallback"})
                if cat_id in EXPECTED_SECURITY_IDS:
                    self.assertEqual(group, "security")
                elif cat_id in EXPECTED_GENERAL_IDS:
                    self.assertEqual(group, "general")
                else:
                    self.assertEqual(group, "fallback")

    def test_issue_template_options_match_17_categories_and_issue_collect_parser(self) -> None:
        template_path = REPO_ROOT / ".github" / "ISSUE_TEMPLATE" / "collect-article.yml"
        data = yaml.safe_load(template_path.read_text(encoding="utf-8"))

        cat_field = next(
            (item for item in data.get("body", []) if item.get("id") == "category"),
            None,
        )
        self.assertIsNotNone(cat_field)
        options = list(cat_field["attributes"]["options"])

        self.assertTrue(options[0].lower().startswith("auto"))
        self.assertFalse(any("08-mobile-iot" in opt for opt in options))
        self.assertEqual(len(options), 18, f"Expected auto + 17 categories, got {options}")

        # Auto option resolves to None
        auto_body = (
            "### 原文链接 (URL)\n\nhttps://example.org/post/1\n\n"
            f"### 所属安全领域分类\n\n{options[0]}\n"
        )
        self.assertIsNone(parse_issue_form(auto_body)["category"])

        parsed_ids: list[str] = []
        for opt in options[1:]:
            with self.subTest(option=opt):
                issue_body = (
                    "### 原文链接 (URL)\n\nhttps://example.org/post/1\n\n"
                    f"### 所属安全领域分类\n\n{opt}\n"
                )
                parsed = parse_issue_form(issue_body)
                self.assertIsNotNone(parsed["category"])
                parsed_ids.append(parsed["category"])

        self.assertEqual(set(parsed_ids), set(EXPECTED_CATEGORIES_17))


class TestClassificationEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.categories = load_categories(REPO_ROOT / "config")

    def _classify(
        self,
        title: str,
        tags: list[str] | None = None,
        summary: str = "",
        body: str = "",
        *,
        author: str = "",
        boilerplate_tags: set[str] | None = None,
    ):
        return common_mod.classify_article(
            title,
            tags or [],
            summary,
            body=body,
            categories=self.categories,
            author=author,
            boilerplate_tags=boilerplate_tags,
        )

    def test_guess_category_backward_compatible_signatures(self) -> None:
        cat_3 = guess_category("Fastjson 反序列化漏洞分析", ["Java安全"], "分析 Fastjson 利用链")
        cat_4 = guess_category(
            "Fastjson 反序列化漏洞分析",
            ["Java安全"],
            "分析 Fastjson 利用链",
            self.categories,
        )
        self.assertIsInstance(cat_3, str)
        self.assertEqual(cat_3, "01-web-security")
        self.assertEqual(cat_4, "01-web-security")

    def test_classify_article_returns_structured_result(self) -> None:
        res = self._classify(
            "测试独立博客漏洞分析",
            ["Java安全"],
            "本文详细分析该独立组件反序列化链的触发流程与利用条件。",
            body="## 漏洞成因分析\n\n本文详细分析该独立组件反序列化链的触发流程与利用条件。\n",
        )
        self.assertEqual(res.category, "01-web-security")
        self.assertGreater(res.confidence, 0.0)
        self.assertIsInstance(res.margin, float)
        self.assertIsInstance(res.scores, dict)
        self.assertIsInstance(res.matched_features, dict)
        self.assertIsInstance(res.security_score, float)
        self.assertIsInstance(res.non_security_score, float)
        self.assertIsInstance(res.arbitration_reason, str)
        self.assertIsInstance(res.needs_review, bool)
        self.assertIsInstance(res.review_reasons, list)

    def test_word_boundary_and_hyphen_aware_matching_blocks_ai_false_positives(self) -> None:
        cases = [
            (
                "渗透测试中的Application-Verifier-DoubleAgent利用介绍",
                ["内网渗透", "权限维持"],
                "介绍 Application Verifier DoubleAgent 劫持与持久化利用。",
                "## DoubleAgent 原理\n\n利用 Application Verifier 实现 DLL 注入与权限维持。\n",
                "02-redteam-intranet",
            ),
            (
                "HTTP 请求头 User-Agent、Java-Agent 与 Transport-Agent 解析差异",
                ["Web安全"],
                "分析请求走私与 User-Agent、Java-Agent、Transport-Agent 在 WAF 绕过中的行为。",
                "## 请求头解析\n\n测试 User-Agent 与 Java-Agent 字段对后端路由的影响，并分析 SQL注入 绕过。\n",
                "01-web-security",
            ),
            (
                "NameSilo 配合 Rage4 DNS 部署 DNSSEC 功能",
                ["DNS", "DNSSEC"],
                "记录在 NameSilo 和 Rage4 上配置 DNSSEC 签名记录的完整步骤。",
                "## DNSSEC 原理\n\n配置 DS 记录并验证 DNS 解析链的 RRSIG 签名。\n",
                "13-network-system",
            ),
            (
                "DllMain与rundll32详解",
                ["Windows"],
                "深入分析 Windows DLL 加载过程中的 DllMain 入口函数与 rundll32 调用机制。",
                "## DllMain 入口\n\n分析 LoadLibrary 与 DLL_PROCESS_ATTACH 在 Windows 系统底层的执行流程。\n",
                "13-network-system",
            ),
            (
                "Diffie-Hellman",
                ["密码学"],
                "整理 Diffie-Hellman 密钥交换协议的数学推导与离散对数难题。",
                "## 密钥协商\n\n给定素数 p 与生成元 g，分析 Diffie-Hellman 协议安全性。\n",
                "12-cryptography",
            ),
            (
                "洛谷P2357题解",
                ["算法", "线段树"],
                "a tragic algorithm bug fixed with fenwick tree.",
                "## 题目描述\n\n洛谷 P2357 守墓人使用树状数组或线段树维护区间修改与单点查询。\n",
                "80-dev-ops",
            ),
            (
                "XSS 利用中的 prompt(1) 与 command prompt 绕过技巧",
                ["XSS"],
                "测试 WAF 拦截 alert(1) 时使用 prompt(1) 弹出窗口以及 command prompt 参数注入。",
                "## XSS 绕过\n\n利用 prompt(1) 代替 alert(1) 验证 XSS 漏洞触发，与大模型无关。\n",
                "01-web-security",
            ),
            (
                "fail安全机制与高可用架构设计",
                ["架构"],
                "讨论系统容错中的 fail安全（fail-safe）与熔断降级模式。",
                "## 容错设计\n\n探讨数据库主从切换与服务降级实践。\n",
                None,
            ),
        ]
        for title, tags, summary, body, expected in cases:
            with self.subTest(title=title):
                res = self._classify(title, tags, summary, body)
                self.assertNotEqual(res.category, "09-ai-llm-security", f"{title} falsely triggered 09-ai-llm-security")
                if expected is not None:
                    self.assertEqual(res.category, expected)

    def test_code_blocks_and_attribution_quote_do_not_pollute_scoring(self) -> None:
        # Attribution blockquote mentions 网络安全技术学习; fenced code block mentions User-Agent & import os
        body = (
            "> **原文标题**：周末成都游记\n"
            "> **原文作者**：Traveler\n"
            "> **版权声明**：仅作网络安全技术学习备份。\n\n"
            "---\n\n"
            "## 行程记录\n\n"
            "这次周末去成都逛了宽窄巷子、吃了火锅，还拍了很多风景照片。\n\n"
            "```python\n"
            "import os\n"
            "headers = {'User-Agent': 'RAG-Agent/1.0', 'Prompt': 'mcp'}\n"
            "```\n"
        )
        res = self._classify(
            "2025年成都周末游记",
            ["生活随笔", "游记"],
            "记录周末去成都旅行的美食与风景。",
            body=body,
        )
        self.assertEqual(res.category, "81-essays-life")
        self.assertNotEqual(res.category, "09-ai-llm-security")
        self.assertNotEqual(res.category, "13-network-system")

    def test_cloud_container_security_context_gate(self) -> None:
        accepted = [
            (
                "Docker 特权模式容器逃逸与 cgroup v1 复现",
                ["容器逃逸", "Docker"],
                "分析特权容器内通过 release_agent 实现宿主逃逸。",
                "## 逃逸原理\n\n利用挂载 cgroupfs 与 notify_on_release 在宿主机执行命令。\n",
            ),
            (
                "Kubernetes Kubelet 未授权访问与 RBAC 权限提升",
                ["K8s安全", "云原生"],
                "总结 K8s apiserver 与 kubelet 常见安全配置缺陷及集群接管手法。",
                "## 集群渗透\n\n通过 ServiceAccount Token 与 RBAC 权限突破节点隔离。\n",
            ),
            (
                "云上 IAM 权限提升与 IMDS 元数据 AK/SK 窃取利用",
                ["云安全", "IAM"],
                "利用 SSRF 访问云服务器元数据接口窃取临时 AK/SK 并接管云账号。",
                "## 云权限接管\n\n通过 IAM 策略配置错误完成横向权限提升。\n",
            ),
            (
                "PyPI 开源供应链投毒与依赖混淆攻击分析",
                ["供应链安全"],
                "拆解恶意 PyPI 包与 npm 依赖混淆在 CI/CD 流水线中的投毒手法。",
                "## 投毒机制\n\n分析 setup.py 恶意钩子与自动化构建环境凭据窃取。\n",
            ),
        ]
        for title, tags, summary, body in accepted:
            with self.subTest(accepted=title):
                res = self._classify(title, tags, summary, body)
                self.assertEqual(res.category, "06-cloud-container")

        rejected = [
            (
                "Hexo博客搭建与GitHub Pages自动部署教程",
                ["Hexo", "博客"],
                "使用 Hexo 框架与 GitHub Actions 搭建个人静态博客。",
                "## 环境安装\n\n安装 Node.js 与 hexo-cli，配置 _config.yml 推送到 GitHub。\n",
                "80-dev-ops",
            ),
            (
                "使用picGO-阿里云OSS实现私人图床",
                ["图床", "阿里云OSS"],
                "配置 PicGo 与阿里云 OSS 对象存储作为 Markdown 写作图床。",
                "## 配置步骤\n\n新建 Bucket 并填入 AccessKey 到 PicGo 客户端完成图床搭建。\n",
                "80-dev-ops",
            ),
            (
                "Cloudflare CDN 加速与免费 SSL 证书配置教程",
                ["CDN", "Cloudflare"],
                "使用 Cloudflare CDN 为个人网站开启全球加速与 HTTPS。",
                "## 解析配置\n\n修改域名 NS 记录至 Cloudflare 并开启 CDN 缓存规则。\n",
                "80-dev-ops",
            ),
            (
                "Electron入门：构建你的第一个跨平台桌面应用",
                ["Electron", "前端"],
                "介绍 Electron 主进程与渲染进程通信及打包发布流程。",
                "## 初始化项目\n\n使用 npm init 创建 Electron 窗口并加载 HTML 页面。\n",
                "80-dev-ops",
            ),
            (
                "2021 to 2025",
                ["年度总结"],
                "回顾 2021 到 2025 年的大学生活、学习成长与毕业感悟。",
                "## 四年回顾\n\n从大一入学到毕业工作，记录这四年的个人总结与心路历程。\n",
                "81-essays-life",
            ),
        ]
        for title, tags, summary, body, expected in rejected:
            with self.subTest(rejected=title):
                res = self._classify(title, tags, summary, body)
                self.assertNotEqual(res.category, "06-cloud-container")
                self.assertEqual(res.category, expected)

    def test_ai_llm_security_context_gate(self) -> None:
        accepted = [
            (
                "大模型 Prompt 注入攻击（Prompt Injection）与越狱绕过研究",
                ["LLM安全", "AI安全"],
                "分析间接 Prompt 注入与 System Prompt 泄漏的攻防对抗。",
                "## 攻击面\n\n测试 ChatGPT / Claude 在多轮对话中的 Jailbreak 与提示词注入。\n",
            ),
            (
                "LLM Agent 安全：工具调用劫持与间接提示词注入",
                ["Agent安全", "大模型"],
                "分析基于 LangChain 的智能体在外部网页读取时触发的 Agent 劫持风险。",
                "## Agent 工具链\n\n当大模型 Agent 调用外部插件时，恶意上下文可诱导执行未授权操作。\n",
            ),
            (
                "MCP 协议安全分析与大模型 RAG 知识库投毒",
                ["MCP", "RAG", "AI安全"],
                "探讨 Model Context Protocol 服务端权限校验缺失及 RAG 检索投毒攻击。",
                "## MCP 与 RAG 风险\n\n针对 LLM 接入本地 MCP Server 与向量数据库 RAG 的安全审计。\n",
            ),
        ]
        for title, tags, summary, body in accepted:
            with self.subTest(accepted=title):
                res = self._classify(title, tags, summary, body)
                self.assertEqual(res.category, "09-ai-llm-security")

        # Non-security AI deployment/usage tutorial should route to 80-dev-ops, not 09-ai-llm-security
        res_non_sec = self._classify(
            "本地部署 MOSS 语音合成与大模型对话环境教程",
            ["深度学习", "Python"],
            "记录使用 PyTorch 在本地显卡部署开源语音合成模型的操作步骤。",
            body="## 安装依赖\n\n创建 Conda 虚拟环境并下载模型权重启动本地 WebUI。\n",
        )
        self.assertNotEqual(res_non_sec.category, "09-ai-llm-security")
        self.assertEqual(res_non_sec.category, "80-dev-ops")

    def test_boilerplate_author_tag_suppression(self) -> None:
        def _rec(author: str, slug: str, tags: list[str]) -> ArticleRecord:
            p = Path("articles/99-uncategorized") / slug
            return ArticleRecord(
                article_dir=p,
                index_path=p / "index.md",
                category_dir="99-uncategorized",
                meta={"author": author, "tags": tags},
                body="",
            )

        records = [
            _rec("inkss", "p1", ["#CTF", "智能家居", "inkss", "Web"]),
            _rec("inkss", "p2", ["ctf", "智能家居", "inkss", "Java"]),
            _rec("inkss", "p3", ["CTF", "智能家居", "inkss"]),
            _rec("inkss", "p4", ["ctf", "智能家居", "游记"]),
            _rec("inkss", "p5", ["智能家居", "杂谈"]),
            # Author with only 2 articles (< min_articles=3) should not produce boilerplate tags
            _rec("NewBlogger", "n1", ["ctf", "pwn"]),
            _rec("NewBlogger", "n2", ["ctf", "pwn"]),
        ]
        bp_map = common_mod.compute_author_boilerplate_tags(records, min_articles=3, threshold=0.60)

        self.assertIn("inkss", bp_map)
        # ctf: 4/5 = 80% >= 60%; 智能家居: 5/5 = 100%; inkss: 3/5 = 60%
        self.assertTrue({"ctf", "智能家居", "inkss"}.issubset(bp_map["inkss"]))
        # web/java/游记/杂谈 appear only 1/5 = 20% < 60%
        for rare in ("web", "java", "游记", "杂谈"):
            self.assertNotIn(rare, bp_map["inkss"])
        self.assertNotIn("NewBlogger", bp_map)

        # Verify travel essay is NOT misclassified as CTF/IoT when boilerplate tags are suppressed
        res = self._classify(
            "2024年杭州西湖周末游记",
            ["ctf", "智能家居", "inkss", "游记"],
            "记录周末去杭州西湖散步喝茶的旅行随笔。",
            body="## 第一天\n\n坐高铁到杭州，沿着西湖苏堤散步，晚上吃了杭帮菜。\n",
            author="inkss",
            boilerplate_tags=bp_map["inkss"],
        )
        self.assertEqual(res.category, "81-essays-life")

    def test_load_author_boilerplate_map_reads_from_articles_dir(self) -> None:
        tmp_dir = Path(tempfile.mkdtemp(prefix="sec-blogs-bp-"))
        self.addCleanup(lambda: shutil.rmtree(tmp_dir, ignore_errors=True))

        for i in range(4):
            tags = ["ctf", "pwn", "RocketDev"] + (["ret2libc"] if i == 0 else [])
            art_dir = tmp_dir / "10-ctf-writeups" / f"2026-01-0{i+1}_RocketDev_post-{i}"
            art_dir.mkdir(parents=True, exist_ok=True)
            (art_dir / "index.md").write_text(
                dump_frontmatter(
                    {
                        "title": f"Post {i}",
                        "author": "RocketDev",
                        "source_url": f"https://rocket.example.org/{i}",
                        "published_at": f"2026-01-0{i+1}",
                        "archived_at": "2026-12-28",
                        "category": "10-ctf-writeups",
                        "tags": tags,
                    },
                    "Body content\n",
                ),
                encoding="utf-8",
            )

        bp_map = common_mod.load_author_boilerplate_map(tmp_dir, min_articles=3, threshold=0.60)
        self.assertIn("RocketDev", bp_map)
        self.assertTrue({"ctf", "pwn", "rocketdev"}.issubset(bp_map["RocketDev"]))
        self.assertNotIn("ret2libc", bp_map["RocketDev"])

    def test_cross_domain_arbitration_and_known_cases(self) -> None:
        cases = [
            # test_local_html_import regression pattern -> 01-web-security (not 04-vuln-research)
            (
                "测试独立博客漏洞分析",
                ["Java安全"],
                "",
                "## 漏洞成因分析\n\n本文详细分析该独立组件反序列化链的触发流程与利用条件。\n",
                "01-web-security",
            ),
            # Explicit CTF WP -> 10-ctf-writeups
            (
                "第九届强网杯 2025 Web & Crypto Writeup",
                ["CTF", "Writeup"],
                "记录本次强网杯竞赛几道 Web 与密码题目的解题过程。",
                "## Web 签到\n\n绕过过滤后读取 flag。\n",
                "10-ctf-writeups",
            ),
            # OJ / algorithm -> 80-dev-ops (never 10-ctf-writeups)
            (
                "洛谷P2357题解",
                ["算法", "数据结构"],
                "线段树与差分思想求解守墓人区间加和问题。",
                "## 题解思路\n\n使用树状数组支持区间修改与区间查询。\n",
                "80-dev-ops",
            ),
            # Standalone crypto theory -> 12-cryptography
            (
                "可证明安全学习笔记-Diffie-Hellman的被动攻击",
                ["密码学", "可证明安全"],
                "推导 Diffie-Hellman 协议在被动敌手模型下的安全性归约。",
                "## CDH 与 DDH 假设\n\n在有限循环群中讨论离散对数与椭圆曲线归约证明。\n",
                "12-cryptography",
            ),
            (
                "基于Diffie-Hellman的公钥加密",
                ["密码学"],
                "介绍 ElGamal 公钥加密体制与 Diffie-Hellman 密钥交换。",
                "## 加密与解密\n\n分析选择明文攻击下的语义安全性。\n",
                "12-cryptography",
            ),
            # Specific CVE reproduction -> 04-vuln-research
            (
                "CVE-2024-38077 Windows RRAS 堆溢出漏洞复现与根因分析",
                ["CVE", "漏洞复现"],
                "针对 CVE-2024-38077 漏洞补丁进行对比并分析触发栈回溯。",
                "## 补丁对比\n\n通过 BinDiff 分析修复前后的边界检查缺失点并编写 PoC 复现。\n",
                "04-vuln-research",
            ),
            # Full CMS/framework systematic audit -> 05-code-audit
            (
                "RuoYi 4.8.2 开源管理系统源码审计实战",
                ["代码审计", "Java"],
                "对 RuoYi 后台框架进行系统性源码审计，梳理多处权限绕过与定时任务利用链。",
                "## 审计思路\n\n从全局路由鉴权切入，结合 CodeQL 污点分析追踪危险方法调用。\n",
                "05-code-audit",
            ),
            # Red team / ATT&CK -> 02-redteam-intranet
            (
                "Metasploit后渗透模块编写ATT-CK-T1118",
                ["红队", "ATT&CK", "Metasploit"],
                "结合 ATT&CK T1118 编写 Metasploit 后渗透权限维持模块。",
                "## 后渗透利用\n\n实现内网横向移动与隐蔽权限维持。\n",
                "02-redteam-intranet",
            ),
            # Blue team / threat hunting -> 07-blueteam-defense
            (
                "MITRE ATT&CK 威胁狩猎与 SIEM 入侵排查实战",
                ["蓝队", "威胁狩猎", "应急响应"],
                "基于 MITRE ATT&CK 框架构建 Sigma 与 YARA 检测规则用于应急响应溯源。",
                "## 检测与溯源\n\n结合 HIDS 日志分析定位入侵路径并编写蓝队防守规则。\n",
                "07-blueteam-defense",
            ),
            # Hardware / RF / SDR -> 14-hardware-iot-ics
            (
                "使用 USRP 设备搭建 5G-NR 基站",
                ["SDR", "5G"],
                "介绍使用 USRP B210 与 srsRAN 搭建实验用 5G-NR 基站的过程。",
                "## 硬件准备\n\n连接 USRP 射频前端与天线并配置无线基站参数。\n",
                "14-hardware-iot-ics",
            ),
            (
                "使用Kali Linux和外置网卡捕获并爆破WPA2握手包",
                ["Wi-Fi安全", "无线安全"],
                "使用外置无线网卡进入监听模式捕获 WPA2 四次握手包并进行字典测试。",
                "## 无线抓包\n\n通过 airmon-ng 与 aircrack-ng 对 WPA2 无线网络进行安全测试。\n",
                "14-hardware-iot-ics",
            ),
            # Mobile security -> 08-mobile-security
            (
                "Android APK 脱壳与 Frida Hook 实战分析",
                ["Android", "Frida", "移动安全"],
                "分析某加固 APK 的 SO 层保护机制并使用 Frida 注入完成内存 Dump 脱壳。",
                "## Frida Hook\n\n编写 Frida JS 脚本绕过反调试并导出 dex 文件。\n",
                "08-mobile-security",
            ),
            # Travel essay -> 81-essays-life
            (
                "2022年欧洲游记",
                ["游记", "随笔"],
                "记录 2022 年在欧洲多国旅行的见闻与生活照片。",
                "## 巴黎与瑞士\n\n乘火车穿梭于阿尔卑斯山谷，感受沿途风景与人文美食。\n",
                "81-essays-life",
            ),
        ]
        for title, tags, summary, body, expected in cases:
            with self.subTest(title=title):
                res = self._classify(title, tags, summary, body)
                self.assertEqual(res.category, expected)

    def test_ambiguous_low_confidence_routes_to_uncategorized(self) -> None:
        res = self._classify(
            "杂记二三事",
            [],
            "随便记录一些零碎的片段与想法。",
            body="今天天气不错，整理了一下桌面上的资料与待办清单，过几天再继续补充内容。\n",
        )
        self.assertEqual(res.category, "99-uncategorized")
        self.assertTrue(res.needs_review)


class TestReclassifyCLI(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = Path(tempfile.mkdtemp(prefix="sec-blogs-reclass-"))
        shutil.copytree(REPO_ROOT / "config", self.tmp_dir / "config")
        (self.tmp_dir / "articles").mkdir()
        (self.tmp_dir / "indexes").mkdir()
        shutil.copy(REPO_ROOT / "README.md", self.tmp_dir / "README.md")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp_dir, ignore_errors=True)

    def _create_bundle(
        self,
        cat_dir: str,
        folder: str,
        meta: dict,
        body: str,
        *,
        with_image: bool = True,
    ) -> Path:
        bundle = self.tmp_dir / "articles" / cat_dir / folder
        bundle.mkdir(parents=True, exist_ok=True)
        if with_image:
            img_dir = bundle / "images"
            img_dir.mkdir(exist_ok=True)
            (img_dir / "01.webp").write_bytes(b"RIFF1234WEBP")
        index_path = bundle / "index.md"
        index_path.write_text(dump_frontmatter(meta, body), encoding="utf-8")
        return index_path

    def _run_reclassify(self, argv: list[str]) -> int:
        reclassify_mod = importlib.import_module("scripts.reclassify")
        with contextlib.ExitStack() as stack:
            stack.enter_context(mock.patch.object(reclassify_mod, "REPO_ROOT", self.tmp_dir))
            for attr, sub in (
                ("ARTICLES_DIR", "articles"),
                ("CONFIG_DIR", "config"),
                ("INDEXES_DIR", "indexes"),
            ):
                if hasattr(reclassify_mod, attr):
                    stack.enter_context(mock.patch.object(reclassify_mod, attr, self.tmp_dir / sub))
            return reclassify_mod.main(argv)

    def test_dry_run_makes_zero_filesystem_changes(self) -> None:
        legacy_dir = self.tmp_dir / "articles" / "08-mobile-iot"
        legacy_dir.mkdir(parents=True, exist_ok=True)
        (legacy_dir / ".gitkeep").write_text("", encoding="utf-8")

        body_text = "## 脱壳步骤\n\n使用 Frida Hook Android APK 导出 dex。\n"
        idx_path = self._create_bundle(
            "08-mobile-iot",
            "2026-01-01_Alice_frida-apk",
            {
                "title": "Android APK Frida 脱壳实战",
                "author": "Alice",
                "source_url": "https://alice.example.org/frida-apk",
                "published_at": "2026-01-01",
                "archived_at": "2026-12-28",
                "category": "08-mobile-iot",
                "tags": ["Android", "Frida"],
                "content_hash": sha256_text(body_text.strip()),
            },
            body_text,
        )
        before_bytes = idx_path.read_bytes()
        report_path = self.tmp_dir / "dry_report.json"

        rc = self._run_reclassify(["--dry-run", "--report", str(report_path)])
        self.assertEqual(rc, 0)

        self.assertTrue(idx_path.exists())
        self.assertEqual(idx_path.read_bytes(), before_bytes)
        self.assertTrue((legacy_dir / ".gitkeep").exists())
        self.assertFalse((self.tmp_dir / "articles" / "08-mobile-security" / "2026-01-01_Alice_frida-apk").exists())
        self.assertTrue(report_path.exists())

    def test_apply_moves_unlocked_preserves_tags_hash_body_respects_lock_and_overrides(self) -> None:
        # Legacy directory + empty non-bundle directory to verify cleanup
        legacy_dir = self.tmp_dir / "articles" / "08-mobile-iot"
        legacy_dir.mkdir(parents=True, exist_ok=True)
        (legacy_dir / ".gitkeep").write_text("", encoding="utf-8")
        empty_non_bundle = self.tmp_dir / "articles" / "04-vuln-research" / "2025-03-14_Empty_dir"
        empty_non_bundle.mkdir(parents=True, exist_ok=True)

        # 1. Unlocked article to be moved (06-cloud-container -> 80-dev-ops), preserving tags & content_hash & body
        body_hexo = "## Hexo 安装\n\n使用 Hexo 搭建静态博客并配置图床。\n"
        hash_hexo = sha256_text(body_hexo.strip())
        orig_tags = ["Hexo", "个人博客", "OSS"]
        self._create_bundle(
            "06-cloud-container",
            "2026-02-01_Bob_hexo-blog",
            {
                "title": "Hexo博客搭建指南",
                "author": "Bob",
                "source_url": "https://bob.example.org/hexo-blog",
                "published_at": "2026-02-01",
                "archived_at": "2026-12-28",
                "category": "06-cloud-container",
                "tags": list(orig_tags),
                "content_hash": hash_hexo,
            },
            body_hexo,
        )

        # 2. Locked article (category_locked: true) — must NOT be moved or modified unless --ignore-lock
        body_locked = "## Hexo 安装\n\n虽然是 Hexo 博客搭建教程，但博主已锁定分类。\n"
        locked_idx = self._create_bundle(
            "06-cloud-container",
            "2026-02-02_Carol_locked-post",
            {
                "title": "Hexo博客搭建（已锁定）",
                "author": "Carol",
                "source_url": "https://carol.example.org/locked-post",
                "published_at": "2026-02-02",
                "archived_at": "2026-12-28",
                "category": "06-cloud-container",
                "category_locked": True,
                "tags": ["Hexo"],
                "content_hash": sha256_text(body_locked.strip()),
            },
            body_locked,
        )
        locked_bytes_before = locked_idx.read_bytes()

        # 3. Override target article
        body_override = "## 随机笔记\n\n一段通用内容，测试 --overrides 强制指定目标分类。\n"
        self._create_bundle(
            "99-uncategorized",
            "2026-02-03_Dave_override-me",
            {
                "title": "待人工覆盖文章",
                "author": "Dave",
                "source_url": "https://dave.example.org/override-me",
                "published_at": "2026-02-03",
                "archived_at": "2026-12-28",
                "category": "99-uncategorized",
                "tags": ["杂谈"],
                "content_hash": sha256_text(body_override.strip()),
            },
            body_override,
            with_image=False,
        )

        # 4. Already correctly placed article -> must remain untouched byte-for-byte
        body_same = "## 反序列化分析\n\n详细分析 Fastjson 与 JNDI 反序列化链。\n"
        same_idx = self._create_bundle(
            "01-web-security",
            "2026-02-04_Eve_fastjson",
            {
                "title": "Fastjson 反序列化利用链分析",
                "author": "Eve",
                "source_url": "https://eve.example.org/fastjson",
                "published_at": "2026-02-04",
                "archived_at": "2026-12-28",
                "category": "01-web-security",
                "tags": ["Java安全"],
                "content_hash": sha256_text(body_same.strip()),
            },
            body_same,
            with_image=False,
        )
        same_bytes_before = same_idx.read_bytes()

        overrides_file = self.tmp_dir / "overrides.json"
        overrides_file.write_text(
            json.dumps({"https://dave.example.org/override-me": "12-cryptography"}),
            encoding="utf-8",
        )

        rc = self._run_reclassify(["--apply", "--overrides", str(overrides_file), "--skip-index"])
        self.assertEqual(rc, 0)

        # Moved bundle verification (tags, content_hash, body, and images preserved; category_locked NOT injected)
        moved_dir = self.tmp_dir / "articles" / "80-dev-ops" / "2026-02-01_Bob_hexo-blog"
        self.assertTrue((moved_dir / "index.md").exists())
        self.assertTrue((moved_dir / "images" / "01.webp").exists())
        self.assertFalse((self.tmp_dir / "articles" / "06-cloud-container" / "2026-02-01_Bob_hexo-blog").exists())

        moved_meta, moved_body = parse_frontmatter((moved_dir / "index.md").read_text(encoding="utf-8"))
        self.assertEqual(moved_meta["category"], "80-dev-ops")
        self.assertEqual(moved_meta["tags"], orig_tags)
        self.assertEqual(moved_meta["content_hash"], hash_hexo)
        self.assertEqual(moved_body.strip(), body_hexo.strip())
        self.assertNotIn("category_locked", moved_meta)

        # Locked article untouched
        self.assertTrue(locked_idx.exists())
        self.assertEqual(locked_idx.read_bytes(), locked_bytes_before)
        self.assertFalse((self.tmp_dir / "articles" / "80-dev-ops" / "2026-02-02_Carol_locked-post").exists())

        # Override respected
        overridden_idx = self.tmp_dir / "articles" / "12-cryptography" / "2026-02-03_Dave_override-me" / "index.md"
        self.assertTrue(overridden_idx.exists())
        overridden_meta, _ = parse_frontmatter(overridden_idx.read_text(encoding="utf-8"))
        self.assertEqual(overridden_meta["category"], "12-cryptography")

        # Unchanged article byte-identical
        self.assertEqual(same_idx.read_bytes(), same_bytes_before)

        # All 17 target directories have .gitkeep, legacy 08-mobile-iot/ & empty non-bundle removed
        for cat_id in EXPECTED_CATEGORIES_17:
            self.assertTrue((self.tmp_dir / "articles" / cat_id / ".gitkeep").is_file(), f"Missing .gitkeep in {cat_id}")
        self.assertFalse(legacy_dir.exists())
        self.assertFalse(empty_non_bundle.exists())

        # --ignore-lock moves the locked article
        rc_unlock = self._run_reclassify(["--apply", "--ignore-lock", "--skip-index"])
        self.assertEqual(rc_unlock, 0)
        self.assertFalse(locked_idx.exists())
        unlocked_moved = self.tmp_dir / "articles" / "80-dev-ops" / "2026-02-02_Carol_locked-post" / "index.md"
        self.assertTrue(unlocked_moved.exists())
        unlocked_meta, _ = parse_frontmatter(unlocked_moved.read_text(encoding="utf-8"))
        self.assertEqual(unlocked_meta["category"], "80-dev-ops")


if __name__ == "__main__":
    unittest.main()
