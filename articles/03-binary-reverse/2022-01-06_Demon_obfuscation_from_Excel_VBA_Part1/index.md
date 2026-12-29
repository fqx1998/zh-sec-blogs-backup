---
title: obfuscation_from_Excel_VBA_Part1
author: Demon
blog_name: Demon
blog_url: https://www.ggsec.cn/
source_url: https://www.ggsec.cn/obfuscation-from-Excel-VBA.html
published_at: '2022-01-06'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Windows
- 恶意样本分析
summary: 查看文档，看到有禁用宏的警告 使用oletools剥离出宏代码 简单的可以看出多个十六进制拼接后转为字符串后执行。 简单的整理拼接后 输出十六进制 转char字符串，将十六进制解码为字符串后，我们现在发现我们面临一个 PowerShell
  脚本，该脚本是 Invoke Dosfuscation ，经过混淆。 可参考以下...
license: 版权归原作者所有
content_hash: sha256:1aa219f6d3d6d3e49006baa76dfcd78cb53d5256f890f39df6e7731020352b55
---

> **原文标题**：obfuscation_from_Excel_VBA_Part1
> **作者 / 博客**：Demon（[Demon](https://www.ggsec.cn/)）
> **原文链接**：<https://www.ggsec.cn/obfuscation-from-Excel-VBA.html>
> **发布日期**：2022-01-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/python-bundle-can-teach-you-everything-you-need-know.1280x600.jpg)

查看文档，看到有禁用宏的警告

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/doc-1_thumb.png)

使用oletools剥离出宏代码

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641473629299.png)

简单的可以看出多个十六进制拼接后转为字符串后执行。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641473666508.png)

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/doc-6-b.png)

简单的整理拼接后

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641474311645.png)

输出十六进制

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641474498666.png)

转char字符串，将十六进制解码为字符串后，我们现在发现我们面临一个 PowerShell 脚本，该脚本是 Invoke Dosfuscation ，经过混淆。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641474595093.png)

可参考以下原理和链接

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641475928987.png)

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641477148175.png)

<https://www.fireeye.com/content/dam/fireeye-www/blog/pdfs/dosfuscation-report.pdf>

<https://i.blackhat.com/briefings/asia/2018/asia-18-bohannon-invoke_dosfuscation_techniques_for_fin_style_dos_level_cmd_obfuscation.pdf>

参考以上把call改为echo

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641477516560.png)

输出以下红框处。

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641477695198.png)

代码整理后如下：

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641477805668.png)

还有一层混淆，将其修改为以下powershell代码将其base64代入：

```powershell
$base64data = "insert compressed and base64 data here"
$data = [System.Convert]::FromBase64String($base64data)
$ms = New-Object System.IO.MemoryStream
$ms.Write($data, 0, $data.Length)
$ms.Seek(0,0) | Out-Null

$sr = New-Object System.IO.StreamReader(New-Object System.IO.Compression.DeflateStream($ms, [System.IO.Compression.CompressionMode]::Decompress))

while ($line = $sr.ReadLine()) {
    $line
}
```

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641478185560.png)

执行后再次得到dos混淆

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641478230228.png)

大体可以看到下载文件进行执行解密等操作

![](https://demonsec666.oss-cn-qingdao.aliyuncs.com/1641478328293.png)

<https://pcsxcetrasupport3.wordpress.com/2021/12/07/peeling-away-the-layers-of-obfuscation-from-excel-vba-to-dll/>

<https://www.fireeye.com/content/dam/fireeye-www/blog/pdfs/dosfuscation-report.pdf>

<https://i.blackhat.com/briefings/asia/2018/asia-18-bohannon-invoke_dosfuscation_techniques_for_fin_style_dos_level_cmd_obfuscation.pdf>

<https://www.filescan.io/uploads/61a2d7a9effcae2254f2cacb/reports/b584f955-81c0-49b3-9c10-c371712e2b0a/overview>
