---
title: 禅道最新版漏洞挖掘之前台漏洞(密文保护)
author: Mochazz
blog_name: 七月火 | Mochazz's blog
blog_url: https://mochazz.github.io/
source_url: https://mochazz.github.io/2020/04/06/%E7%A6%85%E9%81%93%E6%9C%80%E6%96%B0%E7%89%88%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E4%B9%8B%E5%89%8D%E5%8F%B0%E6%BC%8F%E6%B4%9E
published_at: '2020-04-06'
archived_at: '2027-01-01'
category: 04-vuln-research
tags:
- 禅道PMS
summary: 禅道最新版漏洞挖掘之前台漏洞(密文保护)
license: 版权归原作者所有
content_hash: sha256:7a3505cf785294bd2e48b557c056af8f313a28bc8526bad39d10f3d63343e381
---

> **原文标题**：禅道最新版漏洞挖掘之前台漏洞(密文保护)
> **作者 / 博客**：Mochazz（[七月火 | Mochazz's blog](https://mochazz.github.io/)）
> **原文链接**：<https://mochazz.github.io/2020/04/06/%E7%A6%85%E9%81%93%E6%9C%80%E6%96%B0%E7%89%88%E6%BC%8F%E6%B4%9E%E6%8C%96%E6%8E%98%E4%B9%8B%E5%89%8D%E5%8F%B0%E6%BC%8F%E6%B4%9E>
> **发布日期**：2020-04-06 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

This post is encryped.

Incorrect Password!

No content to display!

U2FsdGVkX18xP27UvIOxlEBo2CK1FINpu9MMHRkA57GqTDHs0TVpQqfyzFokq1xyiaA2Gwpua4NMzUF2QFrM+XYv4GddP+dq0sqhNnej2aAZqBqZNODca/fSR7gPDIBFqTF+y3u5YElI02uHgtIcvV86prfP421L4/ber2AzUYplAeNXrTmpTmZSj/KgeED+m+j0ro8kDt/nTLOOzj8mCUBgr0C8DHrV6t6ZZG2su/9Q83Dx6oe9kNPxvRlQ7LxzRmiHEe0njQ8Y/Nui8RLSqow5p/D7ozt32pgQqiQrmplADij54m7LHuVRoMF8HLbcfEQgIjBFEKm8smfG1OxjG2j00iQdSQAlQuAz4vrnYPhio8YjfZXWv+dOXZj2uJo21FziewLMlA8DyjEupBJUNhOBxjvy5ImimWqC2xPj1EpukXxoNBiEplWe/9h7aiHP23xiEUnh7vOaJ7CVYWVpYkUJd0Bhy2Rj17BErkGfKvbj47LIRJFWOyrF1RojX2Lhv8ongFc7bJGCFNvQx7UKZV1KavOt1fmXW7fWBQbKk04p3KtNHpzu0v8nbzt+y2vRd1/QYAWxttGaJF0G+uBepjUI2i5NQnJbe+fUfe433tJqzAKfVtbdIelO31/HCMYnJukvjEqVECJVwsndm+9A4trq51e4LApmsYUBXtmXTYlBNasssNGTQNa9zKNqUvMTDLJsRM8HD/5hYvhXXaQwT/E6ZcGZv0S7CsAlsB0sbX8jUPc3L6Vuny3Eq+fnBeSEaNJ0wnhjJTtis7qlWC0XyyYenszQq5ebTlgkOSJ8r/RbJxPFtfOKHC1guPiKdzhqKPpdnHfm538Hi4Qb+stZYd+50vHeijtjgDtw1crqtg+L6oNNVZMDCewleymH/ufCsZm2UexALAC0hwLvh7/PWFqmsG5Sq+bE+s6gdQqJFhvWYFkIERoFXUEg25qnqF7oEqWdCcH8LgOuJnguwurKiDT3RJorBlC+TTEmTGJxR/XAAfXWprZveR6zK4hcXonufGKXTRfNDAhgLhsdx9Nx/rcrECF7wajpomX9cu+Je+Q1PYfTVwOFlNim6l65LUfE5RBacUaNk9dYM0h1U8T/O4m+eLo68L5htUrqLbBnRhdt6UJvsyG5yw8rkXzsY5YJy8iFaNUm8TeawdMwvKg5zRMMLnnB8CGoEmitMtYYUtcyi6Bp1B5ZqLeHCPmAsdQaU9ZQRQ1tEkTxKkTq1VxGJ3F3Cp4uUqNtvaZa01CzT+sREzAYcdNSM1yw2HVN5I8f+YJ75wl2m1YdYGqpUt7frOLlb33T0KTnBp8ktiSiTglNOEgnvQpUS59SATwAlafmM99GjMOC0pbPBN1UwWXzYsP7cSnhE/EI2zPfvfjoi3jRYubtUcMrbS2h5kUX11sWa7+911vWdPnx5RzhhRxd6gqVjt9sRuhcLU/s24Vb50aDDYkWHx6IR2YSSVlXocI22fSicixSOS5xZjK1ds3nXiFKFMvLfsV/oSVYr2267rqnMC6OrCdy/B+3JLzF18rE1DJOuEAwnCqapTuCb7+lfJMIP7VIYhhNv2cZLInm2USHu8FqX1AvSFGQQETAY1KdEJbPGwNvhwwVmQIXjAx2RaH3bsfwGib2t/Zi+ilSroQDLX4nligXxr1FExXZ0TnTRz5T+MN8DDk6434tf7Ig2bDeF/To85OF3KGaaBJF/KzUOSICOAj6D9bhTBJbaFwZu34ern4xCo9R2yhjCZysGud2kJLxu39BiBAXn8iGJc+mMd0MLkXwP4RFng9LcfBS3XKKZxtUChtNaVQhXGtI1unXvkd9re/H5GpHw/JvK5II+jvy9y1BWwvWA+G9CrJZlYmjSyfWIPNxonDF2BWh+7LxaGEIHOyO1qWQ3+47MwJn2ublMSrloNT3bD9KAuvOk/1RUHUnIJJ56kiB/ZmJj/BkDbZzZO7TvComy6+vtiBHj0g89yrqhTRL1cLCNN/IyT7hmRRvGr9ZD5Y8oWWTcDjjlm3Z/JpV0aOiR0sCaY23h7zZ/SOl/d69YmOGnNljuS+rlPicDMcVM1mUj0dEMPEMLS++nYsiVXVsGKh+CxG1bOAPucnTLvE5vYVmhSrRLenoej7up2EKUvsGHe7qHuYBCJEckBB1ffp2nN8rYEO/07gUS6vjlwwsybCXJlEdrYO1mZUn/fANTa7r4LqJ7irH3pL2FhKkh5Mr6WKELnn0tFApop91mvEp164l23WPoYduBfy/Qvmsw1Hb8dllkZu2kJZCBgaG2/QUlPnqavPQXipgD2VwaSjp39Sjlc/kdX2v0TKwalFawSWzvqfhp/YWBuEBO2g1NfklrG+DICmiX0Vu+Oe66BipA69F99uwzQlO6wsW008WgO4eXe7H0rrgAaMNYlEuHPM+0G968gKzzzonlSXTvjevAoEr/dxKCdYf3JmuJg4ZhrNOezUmeGL46P1sqKtXQfy4XH7fRp0=
