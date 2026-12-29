---
title: PHP 语言开发日志
author: LamentXU
blog_name: LamentXU
blog_url: https://lamentxu.top/
source_url: https://lamentxu.top/posts/2026-04-23-php
published_at: '2026-07-30'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- Web Security
- PHP
- Python
- Writeup
summary: 作为 php core developer，我从事 php 语言的内核维护和开发工作有一段时间了。一直有很多想法和经验总是忘记。遂写一篇类似与小记的博客记录一下。 请考虑赞助我！🙏
license: 版权归原作者所有
content_hash: sha256:cb56e24aeef2efb336b8888d4ffa63c059ff65ed6bafd0a14494547db0a12157
---

> **原文标题**：PHP 语言开发日志
> **作者 / 博客**：LamentXU（[LamentXU](https://lamentxu.top/)）
> **原文链接**：<https://lamentxu.top/posts/2026-04-23-php>
> **发布日期**：2026-07-30 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

作为 php core developer，我从事 php 语言的内核维护和开发工作有一段时间了。一直有很多想法和经验总是忘记。遂写一篇类似与小记的博客记录一下。

请考虑[赞助我](/sponsor/)！🙏

[php 内核](https://github.com/php/php-src)贡献代码统计

--
新增行数

--
删除行数

--
Commits

正在加载统计...

# DONE

对于我在 php-src（php 内核）里做的所有贡献，可以在 [commit list](https://github.com/php/php-src/commits?author=LamentXU123) 里找到。

以下是我对 PHP 做过或正在推进的**用户可见行为**变化（不包含重构）。（更新于 2026-12-28 02:28 CST）

## PHP 8.7.x

### RFC

- 使 `ini_get_all` 函数大小写不敏感 ([PR #25448](https://github.com/php/php-src/pull/25448), [RFC](https://wiki.php.net/rfc/case_insensitive_ini_get_all))
- 添加 `IntlRelativeDateTimeFormatter` 类，方便用户在 PHP 里用国际化的方式表示相对时间。([PR #23514](https://github.com/php/php-src/pull/23514), [RFC](https://wiki.php.net/rfc/reldateformatter))

### 新的函数/类/接口

- intl
  - `IntlRelativeDateTimeFormatter` ([PR #23514](https://github.com/php/php-src/pull/23514), [RFC](https://wiki.php.net/rfc/reldateformatter))
    - `IntlRelativeDateTimeFormatter::format()`
    - `IntlRelativeDateTimeFormatter::formatNumeric()`
    - `IntlRelativeDateTimeFormatter::combineDateAndTime()`
    - `IntlRelativeDateTimeFormatter::getErrorCode()`
    - `IntlRelativeDateTimeFormatter::getErrorMessage()`
    - `IntlRelativeDateTimeFormatterCapitalization()`
    - `IntlRelativeDateTimeFormatterStyle()`
  - `Transliterator::toRules()` ([PR #24384](https://github.com/php/php-src/pull/24384))
  - `Collator::getRules()` ([PR #25222](https://github.com/php/php-src/pull/25222))
  - `Spoofchecker::getRestrictionLevel()` ([PR #25422](https://github.com/php/php-src/pull/25422))
  - `Spoofchecker::getAllowedLocales()` ([PR #25995](https://github.com/php/php-src/pull/25995))
  - `Spoofchecker::getChecks()` ([PR #25995](https://github.com/php/php-src/pull/25995))
  - `Spoofchecker::getAllowedChars()` ([PR #26076](https://github.com/php/php-src/pull/26076))
  - `IntlNumberFormatter::toSkeleton()` ([PR #25965](https://github.com/php/php-src/pull/25965))
  - `IntlCalendar::getTemporalMonthCode()` ([PR #26191](https://github.com/php/php-src/pull/26191))
  - `Locale::getISO3Language()` ([PR #26237](https://github.com/php/php-src/pull/26237))
  - `Locale::getISO3Country()` ([PR #26237](https://github.com/php/php-src/pull/26237))
  - `Locale::getISOLanguages()` ([PR #26237](https://github.com/php/php-src/pull/26237))
  - `Locale::getISOCountries()` ([PR #26237](https://github.com/php/php-src/pull/26237))
  - `Locale::getName()` ([PR #26375](https://github.com/php/php-src/pull/26375))
  - `Locale::getBaseName()` ([PR #26375](https://github.com/php/php-src/pull/26375))
  - `Locale::getParent()` ([PR #26375](https://github.com/php/php-src/pull/26375))

### Bug 修复

- ext/intl 修复 `UConverter::setSubstChars()` 可能截断替换字符串长度的问题，现在会拒绝超过 127 字节的替换字符串。（[PR #25708](https://github.com/php/php-src/pull/25708)）
- ext/standard 修复 `quoted_printable_decode()` 在输入包含 NUL 字节时提前截断、无法继续解码后续内容的问题。（[commit ba8c7aa](https://github.com/php/php-src/commit/ba8c7aa4772fb9852c4b413cee55d30bc416c2c3)）
- ext/standard 修复 `version_compare()` 对含 NUL 字节的版本字符串的处理，将 NUL 视为分隔符，并继续比较后续版本组件。（[PR #25241](https://github.com/php/php-src/pull/25241)）
- ext/intl 让 `IntlChar::enumCharNames()` 在回调抛出异常时停止枚举并正确传播异常，之后仍可继续使用该 API。（[PR #23866](https://github.com/php/php-src/pull/23866), [commit 5dfd11b](https://github.com/php/php-src/commit/5dfd11b1b0de6d066868ea6384d42d1aacc3b93d)）
- Zend 修复 VM 生成器在关闭操作码特化时读取未定义变量的问题，并为 TAILCALL 模式下的未定义操作码生成正确的空处理器。（从 PHP 8.6 合并上来；[PR #25579](https://github.com/php/php-src/pull/25579)）
- ext/fileinfo 修复 TrueType 字体在 magic 数据库更新后丢失 `font/ttf` MIME 类型和 `ttf/tte` 扩展名识别的问题，并去除普通字体描述中错误的 FontKit 标记。（从 PHP 8.6 合并上来；[PR #25063](https://github.com/php/php-src/pull/25063)）
- ext/fileinfo 修复 HWPX 归档中包含 PNG 或 Markdown 文件名时被误判为 OOXML 的问题，使 MIME 类型正确返回 `application/x-hwp+zip`。（从 PHP 8.6 合并上来；[PR #25105](https://github.com/php/php-src/pull/25105)）
- ext/zip 修复 `ZipArchive::registerCancelCallback()` 的取消回调在 PHP 关闭阶段返回无效类型时可能导致的断言失败，并安全处理返回值转换和析构期间的 bailout。（从 PHP 8.6 合并上来；[PR #23914](https://github.com/php/php-src/pull/23914), [merge commit 85a8601](https://github.com/php/php-src/commit/85a8601e684aaac055298ddb0991ab61a280c8f6)）
- ext/curl 保持回调接收者和闭包在回调执行完成前存活，允许 cURL 回调替换或清除自身，避免过早释放对象。（从 PHP 8.6 合并上来；[PR #23863](https://github.com/php/php-src/pull/23863), [commit 9e7117f](https://github.com/php/php-src/commit/9e7117f20f506c4b1022561e4ddb3d2cb6b42d8d)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_stristr()` 在匹配位置之前包含补充平面字符时返回错误子串的问题，涵盖两种 `beforeNeedle` 模式。（从 PHP 8.6 合并上来；[PR #24012](https://github.com/php/php-src/pull/24012)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_strpos()` 漏掉 Unicode 规范等价匹配的问题，并避免字素搜索在空字符串中查找非空字符串时产生 ICU 错误。（从 PHP 8.6 合并上来；[PR #24029](https://github.com/php/php-src/pull/24029)）
- ext/intl 修复 `grapheme_strrpos()` 和 `grapheme_strripos()` 在使用负偏移量时漏掉重叠匹配的问题。（从 PHP 8.6 合并上来；[PR #24028](https://github.com/php/php-src/pull/24028)）
- ext/readline 修复 `readline_info()` 在 `completion_append_character` 含有非 ASCII 字节时可能崩溃的问题。（从 PHP 8.6 合并上来；[PR #24263](https://github.com/php/php-src/pull/24263)）
- ext/readline 修复 `readline_info()` 将非 ASCII 的 `pending_input` 字节解释为负数的问题，避免 `0xff` 被误认为 EOF 而使 `readline()` 提前返回 `false`。（从 PHP 8.6 合并上来；[PR #25285](https://github.com/php/php-src/pull/25285)）
- ext/opcache 修复 tracing JIT 比较时的整数范围上界推断，避免对最小整数减一造成溢出，并保留正确的操作数上界。（从 PHP 8.6 合并上来；[PR #24633](https://github.com/php/php-src/pull/24633)）
- ext/zip 在配置阶段排除 libzip 1.12 和 1.12.0，避免 TorrentZip 归档无法添加或替换文件的回归问题。（从 PHP 8.6 合并上来；[PR #24358](https://github.com/php/php-src/pull/24358)）
- ext/zip 在 Windows 配置阶段拒绝已知有问题的 libzip 1.3.1、1.7.0、1.12 和 1.12.0，与 Unix 的版本检查保持一致。（从 PHP 8.6 合并上来；[PR #24371](https://github.com/php/php-src/pull/24371)）
- ext/intl 修复 `Locale::lookup()` 和 `locale_lookup()` 在语言标签列表为空时忽略指定的默认 locale 并返回空字符串的问题。（从 PHP 8.6 合并上来；[PR #25462](https://github.com/php/php-src/pull/25462)）
- ext/opcache 修复 SCCP 在向编译期只能确定部分内容的数组解包时错误推断整数键，导致读取已有元素时可能得到错误值的问题。（从 PHP 8.6 合并上来；[PR #25508](https://github.com/php/php-src/pull/25508)）
- ext/intl 修复 `MessageFormatter::setPattern()` 拒绝无效模式后丢失原有模式的问题，使后续 `format()` 仍按原模式格式化。（从 PHP 8.6 合并上来，[PR #25642](https://github.com/php/php-src/pull/25642)）
- ext/intl 修复 `IntlTimeZone::fromDateTimeZone()` 和 `IntlCalendar::fromDateTime()` 丢弃固定时区偏移秒数的问题。（从 PHP 8.6 合并上来，[PR #26301](https://github.com/php/php-src/pull/26301)）

### 其他重大改动

- Zend 改进未知命名参数的报错。当传入的名称与唯一匹配的声明参数仅有 ASCII 字母大小写差异，且该参数尚未接收实参时，错误信息会提示正确的参数名。（[PR #25891](https://github.com/php/php-src/pull/25891)）
- ext/standard 修复 `pack()` 对数值参数的校验。使用整数或浮点格式时，若参数无法转换为对应的数值类型，会抛出 `TypeError`。浮点格式仍接受 `INF` 和 `NAN` 浮点值，但会拒绝同名字符串。（[PR #23590](https://github.com/php/php-src/pull/23590)）

### 其他微小改动

- Zend 在关闭 `zend.multibyte` 时静默忽略 `declare(encoding=...)` 中的 `UTF-8`、`UTF8`、`ASCII` 和 `US-ASCII` 声明，匹配编码名称时不区分大小写。（[PR #21585](https://github.com/php/php-src/pull/21585)）

### 性能优化

- ext/opcache 的 SCCP 优化 `array_key_exists()`，让布尔键和整数值浮点键在编译期折叠为常量结果，减少运行时计算。（[PR #25436](https://github.com/php/php-src/pull/25436), [merge commit 6fe61c8](https://github.com/php/php-src/commit/6fe61c8)）
- ext/standard `array_map()` 在 callback 为 `null` 的多数组 zip 场景中使用 packed array 填充结果行，并对空输入提前返回，减少哈希插入和中间数组构造开销。（[PR #23809](https://github.com/php/php-src/pull/23809), [merge commit 82d91d4](https://github.com/php/php-src/commit/82d91d49d839cf611f578df7d6ff013d10926cd8)）
- ext/standard `pack()` 在字符串格式字段中只填充实际需要的尾部填充区域，避免对整个字段重复写入，提升字符串打包场景的性能。（[PR #24133](https://github.com/php/php-src/pull/24133), [commit dc44321](https://github.com/php/php-src/commit/dc44321ccac662977604ef610f6d2eb7bfb3c356)）
- ext/standard `strcspn()` 和 `strpbrk()` 在单字符搜索且待搜索字符串较长时使用 `memchr()` 快速定位，减少逐字符扫描开销。（[PR #24087](https://github.com/php/php-src/pull/24087), [commit c33572a](https://github.com/php/php-src/commit/c33572a7eef54ad5abec3cf270a0d8734c0fb9ae)）
- ext/standard `str_replace()` 在查找字符串超过一个字节且与替换字符串长度不同时，复用计数阶段的首个匹配位置，跳过最后一个匹配之后的搜索，并在所有匹配连续相邻时直接定位后续匹配。（[PR #25851](https://github.com/php/php-src/pull/25851), [commit 423fd33](https://github.com/php/php-src/commit/423fd33be55fe3cb341ceef82f820b9ecbcf9974)）
- ext/standard `array_key_last()` 从数组尾部逆向查找，找到首个有效元素便直接返回其键，省去定位尾部后再单独取键的开销。（[PR #26257](https://github.com/php/php-src/pull/26257), [commit f7cc4e5](https://github.com/php/php-src/commit/f7cc4e55ff3e5f914e7ea6e1d7c72e4a57d410c2)）
- ext/standard `chunk_split()` 在分隔符为空时直接返回原字符串，在分块长度等于输入长度时跳过分割循环。（[PR #26379](https://github.com/php/php-src/pull/26379)）
- ext/standard `ucwords()` 在分隔符为空时只检查首字节是否需要转为大写。（[PR #26379](https://github.com/php/php-src/pull/26379)）
- ext/standard `similar_text()` 在任一字符串为空时立即返回，找到覆盖整个较短字符串的匹配后提前结束搜索。（[PR #26379](https://github.com/php/php-src/pull/26379)）
- ext/intl `grapheme_strrev()` 改为正向遍历字素簇边界，从结果末尾向前整段写入每个字素簇，减少反转长多字节字符串的开销。（[PR #26391](https://github.com/php/php-src/pull/26391)）
- ext/opcache 的函数 JIT 和追踪 JIT 为整数和浮点数的 `<=>` 比较生成专门的快速路径，直接计算三路比较结果。（[PR #26437](https://github.com/php/php-src/pull/26437)）

## PHP 8.6.x

### RFC

- `trim` / `ltrim` / `rtrim` / `chop` 支持换页符。([PR #20788](https://github.com/php/php-src/pull/20788), [RFC](https://wiki.php.net/rfc/trim_form_feed), [PHP.WATCH](https://php.watch/versions/8.6/trim-form-feed), [blog](https://lamentxu.top/posts/2026-08-17-trim-php/))
- 为 intl 添加 `Locale::getDisplayKeyword()`（别名 `locale_get_display_keyword()`） 和 `Locale::getDisplayKeywordValue()` （别名 `locale_get_display_keyword_value()`）。([PR #22264](https://github.com/php/php-src/pull/22264), [RFC](https://wiki.php.net/rfc/getdisplaykeyword_and_getdisplaykeywordvalue))
- 弃用 `metaphone` 函数。([PR #21889](https://github.com/php/php-src/pull/21889), [RFC](https://wiki.php.net/rfc/deprecations_php_8_6#deprecate_metaphone_function))

### 新的函数/类/接口

- gmp

  - `gmp_powm_sec` ([PR #22852](https://github.com/php/php-src/pull/22852), [blog](https://lamentxu.top/posts/2026-07-22-gmp-powm-sec/))
  - `gmp_prevprime` ([PR #22807](https://github.com/php/php-src/pull/22807))
- intl

  - `DateTimePatternGenerator::getSkeleton()` ([PR #23078](https://github.com/php/php-src/pull/23078))
  - `DateTimePatternGenerator::getBaseSkeleton()` ([PR #23078](https://github.com/php/php-src/pull/23078))
  - `Locale::getDisplayKeyword()` ([PR #22264](https://github.com/php/php-src/pull/22264), [RFC](https://wiki.php.net/rfc/getdisplaykeyword_and_getdisplaykeywordvalue))
  - `Locale::getDisplayKeywordValue()` ([PR #22264](https://github.com/php/php-src/pull/22264), [RFC](https://wiki.php.net/rfc/getdisplaykeyword_and_getdisplaykeywordvalue))
  - `SpoofChecker::getBidiSkeleton()` ([PR #23017](https://github.com/php/php-src/pull/23017))

### Bug 修复

- ext/fileinfo 修复 TrueType 字体在 magic 数据库更新后丢失 `font/ttf` MIME 类型和 `ttf/tte` 扩展名识别的问题，并去除普通字体描述中错误的 FontKit 标记。（[PR #25063](https://github.com/php/php-src/pull/25063)）
- ext/fileinfo 修复 HWPX 归档中包含 PNG 或 Markdown 文件名时被误判为 OOXML 的问题，使 MIME 类型正确返回 `application/x-hwp+zip`。（[PR #25105](https://github.com/php/php-src/pull/25105)）
- ext/zip 修复 `ZipArchive::registerCancelCallback()` 的取消回调在 PHP 关闭阶段返回无效类型时可能导致的断言失败，并安全处理返回值转换和析构期间的 bailout。（[PR #23914](https://github.com/php/php-src/pull/23914), [commit f3db5d6](https://github.com/php/php-src/commit/f3db5d60f3951eb880723f30bd8cb0d989d1d6a6)）
- Zend 修复 VM 生成器在关闭操作码特化时读取未定义变量的问题，并为 TAILCALL 模式下的未定义操作码生成正确的空处理器。（从 PHP 8.5 合并上来；[PR #25579](https://github.com/php/php-src/pull/25579)）
- ext/curl 保持回调接收者和闭包在回调执行完成前存活，允许 cURL 回调替换或清除自身，避免过早释放对象。（从 PHP 8.5 合并上来；[PR #23863](https://github.com/php/php-src/pull/23863), [commit 9e7117f](https://github.com/php/php-src/commit/9e7117f20f506c4b1022561e4ddb3d2cb6b42d8d)）
- Zend 修复数组重哈希或压缩空洞时未正确迁移内部指针与多个 `foreach` 迭代器，导致嵌套按引用遍历跳过元素的问题。（仅保留在 PHP 8.6，已从 PHP 8.4 和 PHP 8.5 回退；[PR #23607](https://github.com/php/php-src/pull/23607)）
- ext/intl 修复 `IntlNumberRangeFormatter::createFromSkeleton()` 和 `IntlNumberRangeFormatter::format()` 成功调用后仍保留旧 intl 错误状态的问题。([PR #23191](https://github.com/php/php-src/pull/23191))
- ext/intl 修复部分构建环境中 `std::numeric_limits` 未由传递包含提供而导致的编译失败。([PR #23072](https://github.com/php/php-src/pull/23072))
- ext/standard `phpcredits()` 修复 full-page HTML 输出中的页面标题错误。([PR #23007](https://github.com/php/php-src/pull/23007))
- ext/standard 修复 `Io\Poll` watcher registry 在 watcher 移除和注册失败时的状态同步。([PR #22760](https://github.com/php/php-src/pull/22760))
- ext/soap 修复 `xsd:hexBinary` 反序列化时对奇数长度十六进制字符串的误判崩溃。([PR #22698](https://github.com/php/php-src/pull/22698))
- ext/dom 修复 `Dom\DtdNamedNodeMap` 按维度访问时的索引溢出。([PR #22630](https://github.com/php/php-src/pull/22630))
- ext/intl 修复 `IntlIterator::current()` 在无效迭代器上返回 `UNKNOWN:0`，现返回 `NULL`。([PR #22495](https://github.com/php/php-src/pull/22495))
- ext/intl 修复 `IntlDateFormatter::parse()` / `datefmt_parse()` 和 `IntlDateFormatter::localtime()` / `datefmt_localtime()` 现在在偏移量参数不是 int 类型时抛出 TypeError。([PR #22533](https://github.com/php/php-src/pull/22533))
- ext/intl 修复 `NumberFormatter::parse()` 和 `NumberFormatter::parseCurrency()` 拒绝超出 32 位范围的偏移量值，而不是静默截断。([PR #22572](https://github.com/php/php-src/pull/22572))
- ext/intl 在 64 位平台上让 `MessageFormatter::parse()` 将 `PHP_INT_MIN` 作为 `int` 返回。([PR #22131](https://github.com/php/php-src/pull/22131))
- ext/soap 拒绝超出 XML Schema integer 范围的值。([PR #22178](https://github.com/php/php-src/pull/22178))
- ext/intl 修复 `UConverter::transcode()` 替换字符长度截断。([PR #22199](https://github.com/php/php-src/pull/22199))
- ext/intl 在 `IntlNumberRangeFormatter::format()` 中保留 64 位整数精度。([PR #22202](https://github.com/php/php-src/pull/22202))
- ext/intl 修复 `ResourceBundle` 禁用回退时的错误信息。([PR #22236](https://github.com/php/php-src/pull/22236))
- ext/standard `phpcredits()` 修复团队标题对齐问题。([PR #22501](https://github.com/php/php-src/pull/22501), [PR #22918](https://github.com/php/php-src/pull/22918))
- ext/dom 修复 `DOMException` 中 `INUSE_ATTRIBUTE_ERR` 的错误信息（[PR #23381](https://github.com/php/php-src/pull/23381)）
- ext/dom 修复 `DOMNode::isEqualNode()` 比较深层嵌套 DOM 树时可能触发栈溢出的问题。（从 PHP 8.5 合并上来；[PR #23140](https://github.com/php/php-src/pull/23140)）
- ext/hash 修复 `php_hash.h` 无法被 C++ 代码包含的问题。（从 PHP 8.5 合并上来；[PR #22940](https://github.com/php/php-src/pull/22940)）
- ext/zip 避免重置 `ZipArchive` 注释时发生崩溃。（从 PHP 8.5 合并上来；[PR #22652](https://github.com/php/php-src/pull/22652)）
- ext/sockets 修复 `socket_setopt()` / `socket_set_option()` 参数校验失败时的错误信息。（从 PHP 8.5 合并上来；[PR #22772](https://github.com/php/php-src/pull/22772)）
- ext/intl 修复 `IntlListFormatter` 在 `format()` 失败后的对象错误状态。（从 PHP 8.5 合并上来；[commit 946d687](https://github.com/php/php-src/commit/946d687d8d5a18c65a547a8fbb80b93dbe3abcce)）
- ext/intl 修复日历日期/时间 API 中越界的参数位置。（从 PHP 8.5 合并上来；[commit 10704f0](https://github.com/php/php-src/commit/10704f079f6087a51e3b579faca00d833141d889)）
- ext/intl 在 `IntlDateFormatter` 错误信息中使用 `PATTERN` 常量名。（从 PHP 8.5 合并上来；[commit 2d78489](https://github.com/php/php-src/commit/2d784891fff579eef86e326bf969e3cf41dc5244)）
- ext/intl 修复未初始化日历参数的参数位置。（从 PHP 8.5 合并上来；[commit 27d593e](https://github.com/php/php-src/commit/27d593e546c86a3aebe02b926d06f4e5dd7dd71f)）
- ext/soap 修复解码 SOAP 数组索引时的整数溢出。（从 PHP 8.5 合并上来；[PR #21963](https://github.com/php/php-src/pull/21963)）
- ext/phar 在 `Phar::addEmptyDir()` 中更正确地保留 `.phar` 魔术目录。（从 PHP 8.5 合并上来；[PR #22011](https://github.com/php/php-src/pull/22011)）
- ext/intl 为无效显示类型同步 `IntlTimeZone` 对象错误状态。（从 PHP 8.5 合并上来；[commit 9e68cf8](https://github.com/php/php-src/commit/9e68cf888ac8c8620349d684495c3c4ed52daabe)）
- ext/intl 保持 `Spoofchecker` 限制级别 API 的 ICU 53 版本保护。（从 PHP 8.5 合并上来；[commit edde169](https://github.com/php/php-src/commit/edde16948a8729886b9cab0de1f69a189823bac2)）
- ext/opcache 修复有类型按值返回时未解开引用包装的问题。（从 PHP 8.5 合并上来；[PR #21973](https://github.com/php/php-src/pull/21973)）
- ext/intl 修复 `transliterator_transliterate()` 错误信息中的参数位置。（从 PHP 8.5 合并上来；[commit d8e7418](https://github.com/php/php-src/commit/d8e741838a534d30e9e329c25d90592d988398a7)）
- ext/phar 拒绝格式错误的 ZIP 额外字段，避免剩余长度下溢。（从 PHP 8.5 合并上来；[commit 657f0d6](https://github.com/php/php-src/commit/657f0d6b21d1af9f1c0d80f890b42b09b04c9880), [PR #22330](https://github.com/php/php-src/pull/22330)）
- ext/intl 让 `Locale::lookup()` 和 `locale_lookup()` 在语言标签无效时返回 `null`，而不是回退到默认 locale。（从 PHP 8.5 合并上来；[PR #22306](https://github.com/php/php-src/pull/22306)）
- ext/intl 让 `Collator::__construct()` 和 `Spoofchecker::__construct()` 在重复构造已初始化对象时抛出 `Error`，避免覆盖 ICU 句柄造成内存泄漏。（从 PHP 8.5 合并上来；[PR #22386](https://github.com/php/php-src/pull/22386)）
- ext/intl 让 `IntlListFormatter::__construct()` 在重复构造已初始化对象时抛出 `Error`，避免覆盖 ICU 句柄造成内存泄漏。（从 PHP 8.5 合并上来；[PR #22394](https://github.com/php/php-src/pull/22394)）
- ext/phar 修复以 `.phar` 为前缀但不是魔术目录的目录处理。（从 PHP 8.5 合并上来；[PR #22372](https://github.com/php/php-src/pull/22372)）
- `base_convert()` 修复较小缓冲区长度下的转换结果错误。（从 PHP 8.5 合并上来；[PR #22406](https://github.com/php/php-src/pull/22406)）
- ext/zip 修复 `ZipArchive::getFromIndex()` 忽略已删除条目的 `FL_UNCHANGED` 标志。（从 PHP 8.5 合并上来；[PR #21706](https://github.com/php/php-src/pull/21706)）
- ext/intl 在 `IntlListFormatter` 被创建时重置错误状态。(从 PHP 8.5 合并上来；[PR #22931](https://github.com/php/php-src/pull/22931))
- ext/readline 修复交互式 Shell 不会等待分页器进程退出的问题。（从 PHP 8.5 合并上来；[PR #23047](https://github.com/php/php-src/pull/23047)）
- ext/readline 修复交互式 Shell 中的类常量自动补全功能。(从 PHP 8.5 合并上来；[PR #23218](https://github.com/php/php-src/pull/23218))
- ext/gd 修复 `imageaffinematrixget()` 和 `imageaffinematrixconcat` 报错信息中参数位置错位的问题。(从 PHP 8.5 合并上来；[PR #23356](https://github.com/php/php-src/pull/23356))
- ext/zip 修复当 `ZipArchive` 子类保存了它自身打开的流时，该子类对象无法被垃圾回收的问题。(从 PHP 8.5 合并上来；[PR #23282](https://github.com/php/php-src/pull/23282))
- ext/phar 修复访问已挂载 Phar 目录的子目录时可能触发的 use-after-free。（从 PHP 8.5 合并上来；[PR #23442](https://github.com/php/php-src/pull/23442)）
- ext/phar 修复原生 Phar manifest 含有重复文件名时泄漏文件名和元数据的问题。（从 PHP 8.5 合并上来；[PR #23479](https://github.com/php/php-src/pull/23479)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_stristr()` 在匹配位置之前包含补充平面字符时返回错误子串的问题，涵盖两种 `beforeNeedle` 模式。（从 PHP 8.5 合并上来；[PR #24012](https://github.com/php/php-src/pull/24012)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_strpos()` 漏掉 Unicode 规范等价匹配的问题，并避免字素搜索在空字符串中查找非空字符串时产生 ICU 错误。（从 PHP 8.5 合并上来；[PR #24029](https://github.com/php/php-src/pull/24029)）
- ext/intl 修复 `grapheme_strrpos()` 和 `grapheme_strripos()` 在使用负偏移量时漏掉重叠匹配的问题。（从 PHP 8.5 合并上来；[PR #24028](https://github.com/php/php-src/pull/24028)）
- ext/readline 修复 `readline_info()` 在 `completion_append_character` 含有非 ASCII 字节时可能崩溃的问题。（从 PHP 8.5 合并上来；[PR #24263](https://github.com/php/php-src/pull/24263)）
- ext/readline 修复 `readline_info()` 将非 ASCII 的 `pending_input` 字节解释为负数的问题，避免 `0xff` 被误认为 EOF 而使 `readline()` 提前返回 `false`。（从 PHP 8.5 合并上来；[PR #25285](https://github.com/php/php-src/pull/25285)）
- ext/opcache 修复 tracing JIT 比较时的整数范围上界推断，避免对最小整数减一造成溢出，并保留正确的操作数上界。（从 PHP 8.5 合并上来；[PR #24633](https://github.com/php/php-src/pull/24633)）
- ext/zip 在配置阶段排除 libzip 1.12 和 1.12.0，避免 TorrentZip 归档无法添加或替换文件的回归问题。（从 PHP 8.5 合并上来；[PR #24358](https://github.com/php/php-src/pull/24358)）
- ext/zip 在 Windows 配置阶段拒绝已知有问题的 libzip 1.3.1、1.7.0、1.12 和 1.12.0，与 Unix 的版本检查保持一致。（从 PHP 8.5 合并上来；[PR #24371](https://github.com/php/php-src/pull/24371)）
- ext/intl 修复 `Locale::lookup()` 和 `locale_lookup()` 在语言标签列表为空时忽略指定的默认 locale 并返回空字符串的问题。（从 PHP 8.5 合并上来；[PR #25462](https://github.com/php/php-src/pull/25462)）
- ext/opcache 修复 SCCP 在向编译期只能确定部分内容的数组解包时错误推断整数键，导致读取已有元素时可能得到错误值的问题。（从 PHP 8.5 合并上来；[PR #25508](https://github.com/php/php-src/pull/25508)）
- ext/intl 修复 `MessageFormatter::setPattern()` 拒绝无效模式后丢失原有模式的问题，使后续 `format()` 仍按原模式格式化。（从 PHP 8.5 合并上来，[PR #25642](https://github.com/php/php-src/pull/25642)）
- ext/intl 修复 `IntlTimeZone::fromDateTimeZone()` 和 `IntlCalendar::fromDateTime()` 丢弃固定时区偏移秒数的问题。（从 PHP 8.5 合并上来，[PR #26301](https://github.com/php/php-src/pull/26301)）

### 其他重大改动

- ext/phar 包含文件时，仅当包含文件的文件名部分含有以结尾或点号分隔的 `.phar` 标记时，才将其解释为 Phar 归档并触发反序列化。([PR #23260](https://github.com/php/php-src/pull/23260))
- ext/gmp 给 `gmp_prevprime` 函数添加可选的 `definitelyPrime` 参数。([PR #22907](https://github.com/php/php-src/pull/22907))
- ext/soap 改进 SOAP 标量解码失败时的错误信息，说明具体格式错误原因。([PR #22706](https://github.com/php/php-src/pull/22706))
- `linkinfo('')` 现在会抛出 `ValueError`。([PR #21793](https://github.com/php/php-src/pull/21793))
- `getenv()` 和 `putenv()` 拒绝包含 NUL 字节的参数。([PR #21817](https://github.com/php/php-src/pull/21817))
- `proc_open()` 拒绝 `$cwd` 中的 NUL 字节。([PR #21871](https://github.com/php/php-src/pull/21871))
- `parse_str()` 拒绝 `$string` 中的 NUL 字节。([PR #21942](https://github.com/php/php-src/pull/21942))
- `dl()` 拒绝 `$extension_filename` 中的 NUL 字节。([PR #22358](https://github.com/php/php-src/pull/22358))
- `openlog()` 拒绝 `$prefix` 中的 NUL 字节。([PR #22366](https://github.com/php/php-src/pull/22366))
- `setlocale()` 拒绝 `$locales` 中的 NUL 字节。同时，禁止在 `$locales` 参数后传入数组。若 `$locales` 本身为数组，则不允许在该数组参数后额外追加其他入参。([PR #22843](https://github.com/php/php-src/pull/22843))
- ext/gmp 对 `**`、`<<`、`>>` 中会损失精度的浮点数右操作数发出弃用警告。([PR #21945](https://github.com/php/php-src/pull/21945))

### 其他微小改动

- ext/soap 在 `classmap` 选项校验中一致拒绝包含整数键的数组。([PR #22884](https://github.com/php/php-src/pull/22884))
- ext/intl 通过 intl 国际化扩展的错误处理机制，上报 `Collator` 排序比对过程中出现的 UTF-8 与 UTF-16 互相转换失败问题。([PR #22893](https://github.com/php/php-src/pull/22893))
- ext/intl 移除对 ICU IO 库的依赖。([PR #22891](https://github.com/php/php-src/pull/22891))
- ext/intl 修正时区偏移量过大和 normalization form 校验相关的错误信息文本。([PR #22828](https://github.com/php/php-src/pull/22828))
- ext/phar 在错误信息文本中删除关于 `safe mode` 的描述。([PR #22858](https://github.com/php/php-src/pull/22858))
- ext/gmp 在解析整数字符串时拒绝含 NUL 字节的字符串。([PR #22798](https://github.com/php/php-src/pull/22798))
- ext/gmp 在 `**`、`<<`、`>>` 中拒绝不在 `unsigned long` 范围内的 `GMP` 对象右操作数，避免静默截断。([PR #22656](https://github.com/php/php-src/pull/22656))
- `shmop_open()` 拒绝超出 `key_t` 长度的值。([PR #22423](https://github.com/php/php-src/pull/22423))
- ext/zlib 在 `deflate_init()` 和 `inflate_init()` 中使用更严格的整数选项处理。([PR #21841](https://github.com/php/php-src/pull/21841), [PR #21860](https://github.com/php/php-src/pull/21860), [PR #21909](https://github.com/php/php-src/pull/21909))
- ext/intl 在所有受支持的 ICU 版本上暴露 `Spoofchecker` 限制级别 API。([PR #22055](https://github.com/php/php-src/pull/22055), [commit edde169](https://github.com/php/php-src/commit/edde16948a8729886b9cab0de1f69a189823bac2))
- `pcntl_exec()` 验证 `$args` 必须是列表数组。([PR #21951](https://github.com/php/php-src/pull/21951))
- ext/intl 对不可转为字符串的时区对象抛出 `TypeError`。([PR #21990](https://github.com/php/php-src/pull/21990))
- `IntlBreakIterator::getLocale()` 对无效 locale type 值抛出 `ValueError`。([PR #21997](https://github.com/php/php-src/pull/21997))。
- `shm_attach()` 拒绝超出 `key_t` 长度的值。([PR #22423](https://github.com/php/php-src/pull/22423))
- `number_format()` 拒绝过大的 `$decimals` 参数，避免 OOM。([PR #22435](https://github.com/php/php-src/pull/22435))
- `sleep()` 和 `usleep()` 现在拒绝超出平台上限的值，修复无符号整数溢出。([PR #22619](https://github.com/php/php-src/pull/22619))
- ext/gd 修复 `imageaffinematrixget()` 对 `$options` 参数强制校验文档声明的 `array|float` 类型，否则抛出 `TypeError`。（[PR #23384](https://github.com/php/php-src/pull/23384)）

### 性能优化

- ext/standard `array_column()` 对空输入提前返回，在未指定列和索引时直接使用 packed array 快速复制，并将数字字符串键的规范化移出主循环，提升常见列提取场景的性能。（[PR #23786](https://github.com/php/php-src/pull/23786), [merge commit 5d24c8b](https://github.com/php/php-src/commit/5d24c8bd60558bb41dbcdbe1fb3a8fb2799426f2)）
- ext/intl `IntlChar::enumCharTypes()` 优化字符类型枚举的回调处理，直接传递 `FCC`，减少不必要的回调上下文包装。（[PR #23748](https://github.com/php/php-src/pull/23748), [merge commit 305a60b](https://github.com/php/php-src/commit/305a60b0d2d3bbf2b2091e68199950c4d42b3739)）
- ext/standard `pathinfo()` 重用已生成的 basename，并共享 `PATHINFO_ALL` 中扩展名和文件名的末尾点查找，提升 `PATHINFO_BASENAME`、`PATHINFO_EXTENSION` 和 `PATHINFO_FILENAME` 的性能；对无扩展名文件的 `PATHINFO_FILENAME` 还可避免一次内存分配。（[PR #23726](https://github.com/php/php-src/pull/23726), [commit c9e2bc0](https://github.com/php/php-src/commit/c9e2bc0683306574c2c18d9f2055782918d5657e)）
- ext/standard `stat()`、`lstat()` 和 `fstat()` 预先分配返回结果数组，减少构造文件状态信息时的扩容和哈希检查开销。（[commit 9687652](https://github.com/php/php-src/commit/9687652b3f6b306feb9b26f1c99d810252c8e61b)）
- ext/standard `error_get_last()` 使用已知的新键构造错误信息数组，减少键更新时不必要的哈希检查。（[commit 6541e83](https://github.com/php/php-src/commit/6541e8331b592cee878fd2ad392653508b9409a6)）
- ext/standard `getopt()` 使用已知的新键插入选项结果，减少解析命令行选项时的哈希检查开销。（[commit f0ed2c5](https://github.com/php/php-src/commit/f0ed2c5890cc0c955c7a4ef99ba77ecd69584459)）
- ext/standard `fgetcsv()` 和 `str_getcsv()` 在解析 CSV 字段时使用追加新元素的插入路径，减少数组插入开销。（[commit a318ae8](https://github.com/php/php-src/commit/a318ae825185d17cd529fe0fe5a3f8159f910d3a)）
- ext/standard `array_change_key_case()` 复制整数键时使用已知的新键插入路径，提升数组键转换性能。（[commit 1849f03](https://github.com/php/php-src/commit/1849f03afc7d1c87d9f25000e8fa5f33b3f35faf)）
- ext/standard `str_repeat()` 在 multiplier 为 1 时直接复用输入字符串，避免不必要的字符串分配和拷贝，提升性能。（[PR #23681](https://github.com/php/php-src/pull/23681), [commit 93fd714](https://github.com/php/php-src/commit/93fd714daa6b32372d6b7c913433c386054455c7))
- ext/standard `addcslashes()` 在生成八进制转义时改为手动写入三位八进制字符，减少 `snprintf` 开销，提升性能。（[PR #23680](https://github.com/php/php-src/pull/23680), [commit 2101993](https://github.com/php/php-src/commit/2101993133e849f3e84da9c478126cc7cb791996))
- ext/mbstring `mb_str_pad()` 使用倍增拷贝策略拼接填充内容，降低重复拷贝次数提高性能。（[PR #23667](https://github.com/php/php-src/pull/23667), [commit ae62043](https://github.com/php/php-src/commit/ae62043aa340871abfeea8568565d23d8b42f35a))
- ext/standard `str_pad()` 在填充字符串时改用倍增拷贝（doubling copies），减少多次小拷贝开销，性能更优。（[PR #23661](https://github.com/php/php-src/pull/23661), [commit 74e3a6](https://github.com/php/php-src/commit/74e3a69df1a5e86b1874ec562831ed4db58f7a38))
- ext/intl 在 `Collator::sort()` 与 `Collator::asort()` 的比较回调路径（`collator_regular_compare_function()`）里减少了临时变量和栈使用，降低排序开销。（[PR #23627](https://github.com/php/php-src/pull/23627), [commit 0b548e8](https://github.com/php/php-src/commit/0b548e8f68cae3bad9690f6ffc5a170da912decf))
- ext/standard `explode()` 在负向 `limit` 分支上提升性能，内层用 `ZVAL_STRINGL_FAST()` 替代 `ZVAL_STRINGL`，减少一次 `emalloc + memcpy + free` 的成本。（[PR #23631](https://github.com/php/php-src/pull/23631), [commit ac53f14](https://github.com/php/php-src/commit/ac53f14223b4cda3199675878113f82de4d1717a))
- Zend 将所有对单元素数组的排序性能提升 50%。([PR #23550](https://github.com/php/php-src/pull/23550))
- ext/gd 将 `imagegrabscreen` 和 `imagegrabwindow` 的性能提升到原来的约 814 倍。([PR #23485](https://github.com/php/php-src/pull/23485))
- ext/intl `intlcal_get_available_locales()` 和 `IntlCalendar::getAvailableLocales()` 预先分配返回数组，减少获取可用 locale 列表时的扩容开销。（[PR #22069](https://github.com/php/php-src/pull/22069), [commit 900797e](https://github.com/php/php-src/commit/900797e54fb8d21a761205e5788b9275dc1c7c0e)）
- ext/intl `datefmt_localtime()` 和 `IntlDateFormatter::localtime()` 预先分配固定大小的返回数组，减少日期解析结果构造时的扩容开销。（[PR #22069](https://github.com/php/php-src/pull/22069), [commit 900797e](https://github.com/php/php-src/commit/900797e54fb8d21a761205e5788b9275dc1c7c0e)）
- ext/intl `locale_get_primary_language()`、`locale_get_script()`、`locale_get_region()` 和 `locale_canonicalize()` 复用 ICU 返回值的已知长度，减少重复的字符串长度计算。（[PR #22069](https://github.com/php/php-src/pull/22069), [commit 900797e](https://github.com/php/php-src/commit/900797e54fb8d21a761205e5788b9275dc1c7c0e)）
- ext/intl `locale_get_keywords()`、`locale_parse()` 和 `locale_filter_matches()` 复用已知的 locale 字符串长度，减少重复计算和不必要的内存分配。（[PR #22069](https://github.com/php/php-src/pull/22069), [commit 900797e](https://github.com/php/php-src/commit/900797e54fb8d21a761205e5788b9275dc1c7c0e)）
- ext/zip 在已知数组大小时预先初始化数组。([PR #21572](https://github.com/php/php-src/pull/21572))
- ext/uri 预先初始化错误数组。([PR #21560](https://github.com/php/php-src/pull/21560))
- ext/uri 优化 RFC3986 解析中的字符串分配。([PR #21550](https://github.com/php/php-src/pull/21550))
- ext/pgsql 追加换行时移除一次不必要的 NUL 字节复制。([PR #21597](https://github.com/php/php-src/pull/21597))
- ext/json 优化美化输出时的缩进逻辑。([PR #21474](https://github.com/php/php-src/pull/21474))
- ext/phar 优化 Phar 目录流中的临时字符串处理。([PR #22374](https://github.com/php/php-src/pull/22374))

## PHP 8.5.x

### Bug 修复

- Zend 修复 VM 生成器在关闭操作码特化时读取未定义变量的问题，并为 TAILCALL 模式下的未定义操作码生成正确的空处理器。（[PR #25579](https://github.com/php/php-src/pull/25579)）
- ext/intl 修复使用低于 58 的 ICU 版本并启用 `-Werror` 时，`Spoofchecker` 因未使用变量导致的构建失败。（从 PHP 8.4 合并上来；[PR #26464](https://github.com/php/php-src/pull/26464)）
- ext/curl 保持回调接收者和闭包在回调执行完成前存活，允许 cURL 回调替换或清除自身，避免过早释放对象。（从 PHP 8.4 合并上来；[PR #23863](https://github.com/php/php-src/pull/23863), [commit 9e7117f](https://github.com/php/php-src/commit/9e7117f20f506c4b1022561e4ddb3d2cb6b42d8d)）
- ext/sockets 修复 `socket_setopt()` / `socket_set_option()` 参数校验失败时的错误信息。([PR #22772](https://github.com/php/php-src/pull/22772))
- ext/intl 在 `IntlListFormatter` 被创建时重置错误状态。([PR #22931](https://github.com/php/php-src/pull/22931))
- ext/intl 修复 `IntlListFormatter` 在 `format()` 失败后的对象错误状态。([commit 946d687](https://github.com/php/php-src/commit/946d687d8d5a18c65a547a8fbb80b93dbe3abcce))
- ext/readline 修复交互式 Shell 不会等待分页器进程退出的问题。（[PR #23047](https://github.com/php/php-src/pull/23047)）
- ext/dom 修复 `DOMNode::isEqualNode()` 比较深层嵌套 DOM 树时可能触发栈溢出的问题。（从 PHP 8.4 合并上来；[PR #23140](https://github.com/php/php-src/pull/23140)）
- ext/hash 修复 `php_hash.h` 无法被 C++ 代码包含的问题。（从 PHP 8.4 合并上来；[PR #22940](https://github.com/php/php-src/pull/22940)）
- ext/intl 修复日历日期/时间 API 中越界的参数位置。（从 PHP 8.4 合并上来；[commit 10704f0](https://github.com/php/php-src/commit/10704f079f6087a51e3b579faca00d833141d889)）
- ext/intl 在 `IntlDateFormatter` 错误信息中使用 `PATTERN` 常量名。（从 PHP 8.4 合并上来；[commit 2d78489](https://github.com/php/php-src/commit/2d784891fff579eef86e326bf969e3cf41dc5244)）
- ext/intl 修复未初始化日历参数的参数位置。（从 PHP 8.4 合并上来；[commit 27d593e](https://github.com/php/php-src/commit/27d593e546c86a3aebe02b926d06f4e5dd7dd71f)）
- ext/soap 修复解码 SOAP 数组索引时的整数溢出。（从 PHP 8.4 合并上来；[PR #21963](https://github.com/php/php-src/pull/21963)）
- ext/phar 在 `Phar::addEmptyDir()` 中更正确地保留 `.phar` 魔术目录。（从 PHP 8.4 合并上来；[commit 3064540](https://github.com/php/php-src/commit/3064540134148ca469c4757ec658d690d8cd90b3)）
- ext/intl 为无效显示类型同步 `IntlTimeZone` 对象错误状态。（从 PHP 8.4 合并上来；[commit 9e68cf8](https://github.com/php/php-src/commit/9e68cf888ac8c8620349d684495c3c4ed52daabe)）
- ext/intl 保持 `Spoofchecker` 限制级别 API 的 ICU 53 版本保护。（从 PHP 8.4 合并上来；[commit edde169](https://github.com/php/php-src/commit/edde16948a8729886b9cab0de1f69a189823bac2)）
- ext/opcache 修复有类型按值返回时未解开引用包装的问题。（从 PHP 8.4 合并上来；[PR #21973](https://github.com/php/php-src/pull/21973)）
- ext/intl 修复 `transliterator_transliterate()` 错误信息中的参数位置。（从 PHP 8.4 合并上来；[commit d8e7418](https://github.com/php/php-src/commit/d8e741838a534d30e9e329c25d90592d988398a7)）
- ext/phar 拒绝格式错误的 ZIP 额外字段，避免剩余长度下溢。（从 PHP 8.4 合并上来；[commit 657f0d6](https://github.com/php/php-src/commit/657f0d6b21d1af9f1c0d80f890b42b09b04c9880), [PR #22330](https://github.com/php/php-src/pull/22330)）
- ext/intl 让 `Locale::lookup()` 和 `locale_lookup()` 在语言标签无效时返回 `null`，而不是回退到默认 locale。(从 PHP 8.4 合并上来；[PR #22306](https://github.com/php/php-src/pull/22306))
- ext/intl 让 `Collator::__construct()` 和 `Spoofchecker::__construct()` 在重复构造已初始化对象时抛出 `Error`，避免覆盖 ICU 句柄造成内存泄漏。（从 PHP 8.4 合并上来；[PR #22386](https://github.com/php/php-src/pull/22386)）
- ext/intl 让 `IntlListFormatter::__construct()` 在重复构造已初始化对象时抛出 `Error`，避免覆盖 ICU 句柄造成内存泄漏。([PR #22394](https://github.com/php/php-src/pull/22394))
- ext/phar 修复以 `.phar` 为前缀但不是魔术目录的目录处理。（从 PHP 8.4 合并上来；[PR #22372](https://github.com/php/php-src/pull/22372)）
- `base_convert()` 修复较小缓冲区长度下的转换结果错误。(从 PHP 8.4 合并上来；[PR #22406](https://github.com/php/php-src/pull/22406))
- ext/zip 修复 `ZipArchive::getFromIndex()` 忽略已删除条目的 `FL_UNCHANGED` 标志。(从 PHP 8.4 合并上来；[PR #21706](https://github.com/php/php-src/pull/21706))
- ext/zip 避免重置 `ZipArchive` 注释时发生崩溃。（从 PHP 8.4 合并上来；[PR #22652](https://github.com/php/php-src/pull/22652)）
- ext/readline 修复交互式 Shell 中的类常量自动补全功能。(从 PHP 8.4 合并上来；[PR #23218](https://github.com/php/php-src/pull/23218))
- ext/gd 修复 `imageaffinematrixget()` 和 `imageaffinematrixconcat` 报错信息中参数位置错位的问题。(从 PHP 8.4 合并上来；[PR #23356](https://github.com/php/php-src/pull/23356))
- ext/zip 修复当 `ZipArchive` 子类保存了它自身打开的流时，该子类对象无法被垃圾回收的问题。(从 PHP 8.4 合并上来；[PR #23282](https://github.com/php/php-src/pull/23282))
- ext/phar 修复访问已挂载 Phar 目录的子目录时可能触发的 use-after-free。（从 PHP 8.4 合并上来；[PR #23442](https://github.com/php/php-src/pull/23442)）
- ext/phar 修复原生 Phar manifest 含有重复文件名时泄漏文件名和元数据的问题。（从 PHP 8.4 合并上来；[PR #23479](https://github.com/php/php-src/pull/23479)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_stristr()` 在匹配位置之前包含补充平面字符时返回错误子串的问题，涵盖两种 `beforeNeedle` 模式。（从 PHP 8.4 合并上来；[PR #24012](https://github.com/php/php-src/pull/24012)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_strpos()` 漏掉 Unicode 规范等价匹配的问题，并避免字素搜索在空字符串中查找非空字符串时产生 ICU 错误。（从 PHP 8.4 合并上来；[PR #24029](https://github.com/php/php-src/pull/24029)）
- ext/intl 修复 `grapheme_strrpos()` 和 `grapheme_strripos()` 在使用负偏移量时漏掉重叠匹配的问题。（从 PHP 8.4 合并上来；[PR #24028](https://github.com/php/php-src/pull/24028)）
- ext/readline 修复 `readline_info()` 在 `completion_append_character` 含有非 ASCII 字节时可能崩溃的问题。（从 PHP 8.4 合并上来；[PR #24263](https://github.com/php/php-src/pull/24263)）
- ext/readline 修复 `readline_info()` 将非 ASCII 的 `pending_input` 字节解释为负数的问题，避免 `0xff` 被误认为 EOF 而使 `readline()` 提前返回 `false`。（从 PHP 8.4 合并上来；[PR #25285](https://github.com/php/php-src/pull/25285)）
- ext/opcache 修复 tracing JIT 比较时的整数范围上界推断，避免对最小整数减一造成溢出，并保留正确的操作数上界。（从 PHP 8.4 合并上来；[PR #24633](https://github.com/php/php-src/pull/24633)）
- ext/zip 在配置阶段排除 libzip 1.12 和 1.12.0，避免 TorrentZip 归档无法添加或替换文件的回归问题。（从 PHP 8.4 合并上来；[PR #24358](https://github.com/php/php-src/pull/24358)）
- ext/zip 在 Windows 配置阶段拒绝已知有问题的 libzip 1.3.1、1.7.0、1.12 和 1.12.0，与 Unix 的版本检查保持一致。（从 PHP 8.4 合并上来；[PR #24371](https://github.com/php/php-src/pull/24371)）
- ext/intl 修复 `Locale::lookup()` 和 `locale_lookup()` 在语言标签列表为空时忽略指定的默认 locale 并返回空字符串的问题。（从 PHP 8.4 合并上来；[PR #25462](https://github.com/php/php-src/pull/25462)）
- ext/opcache 修复 SCCP 在向编译期只能确定部分内容的数组解包时错误推断整数键，导致读取已有元素时可能得到错误值的问题。（从 PHP 8.4 合并上来；[PR #25508](https://github.com/php/php-src/pull/25508)）
- ext/intl 修复 `MessageFormatter::setPattern()` 拒绝无效模式后丢失原有模式的问题，使后续 `format()` 仍按原模式格式化。（从 PHP 8.4 合并上来，[PR #25642](https://github.com/php/php-src/pull/25642)）
- ext/intl 修复 `IntlTimeZone::fromDateTimeZone()` 和 `IntlCalendar::fromDateTime()` 丢弃固定时区偏移秒数的问题。（从 PHP 8.4 合并上来，[PR #26301](https://github.com/php/php-src/pull/26301)）

## PHP 8.4.x

### Bug 修复

- ext/intl 修复使用低于 58 的 ICU 版本并启用 `-Werror` 时，`Spoofchecker` 因未使用变量导致的构建失败。（[PR #26464](https://github.com/php/php-src/pull/26464)）
- ext/intl 修复 `IntlTimeZone::fromDateTimeZone()` 和 `IntlCalendar::fromDateTime()` 丢弃固定时区偏移秒数的问题。（[PR #26301](https://github.com/php/php-src/pull/26301)）
- ext/intl 修复 `MessageFormatter::setPattern()` 拒绝无效模式后丢失原有模式的问题，使后续 `format()` 仍按原模式格式化。（[PR #25642](https://github.com/php/php-src/pull/25642)）
- ext/opcache 修复 SCCP 在向编译期只能确定部分内容的数组解包时错误推断整数键，导致读取已有元素时可能得到错误值的问题。（[PR #25508](https://github.com/php/php-src/pull/25508)）
- ext/curl 保持回调接收者和闭包在回调执行完成前存活，允许 cURL 回调替换或清除自身，避免过早释放对象。（[PR #23863](https://github.com/php/php-src/pull/23863), [commit 9e7117f](https://github.com/php/php-src/commit/9e7117f20f506c4b1022561e4ddb3d2cb6b42d8d)）
- ext/dom 修复 `DOMNode::isEqualNode()` 比较深层嵌套 DOM 树时可能触发栈溢出的问题。([PR #23140](https://github.com/php/php-src/pull/23140))
- ext/hash 修复 `php_hash.h` 无法被 C++ 代码包含的问题。([PR #22940](https://github.com/php/php-src/pull/22940))
- ext/intl 修复日历日期/时间 API 中越界的参数位置。([commit 10704f0](https://github.com/php/php-src/commit/10704f079f6087a51e3b579faca00d833141d889))
- ext/intl 在 `IntlDateFormatter` 错误信息中使用 `PATTERN` 常量名。([commit 2d78489](https://github.com/php/php-src/commit/2d784891fff579eef86e326bf969e3cf41dc5244))
- ext/intl 修复未初始化日历参数的参数位置。([commit 27d593e](https://github.com/php/php-src/commit/27d593e546c86a3aebe02b926d06f4e5dd7dd71f))
- ext/soap 修复解码 SOAP 数组索引时的整数溢出。([PR #21963](https://github.com/php/php-src/pull/21963))
- ext/phar 在 `Phar::addEmptyDir()` 中更正确地保留 `.phar` 魔术目录。([commit 3064540](https://github.com/php/php-src/commit/3064540134148ca469c4757ec658d690d8cd90b3))
- ext/intl 为无效显示类型同步 `IntlTimeZone` 对象错误状态。([commit 9e68cf8](https://github.com/php/php-src/commit/9e68cf888ac8c8620349d684495c3c4ed52daabe))
- ext/intl 保持 `Spoofchecker` 限制级别 API 的 ICU 53 版本保护。([commit edde169](https://github.com/php/php-src/commit/edde16948a8729886b9cab0de1f69a189823bac2))
- ext/opcache 修复有类型按值返回时未解开引用包装的问题。([PR #21973](https://github.com/php/php-src/pull/21973))
- ext/intl 修复 `transliterator_transliterate()` 错误信息中的参数位置。([commit d8e7418](https://github.com/php/php-src/commit/d8e741838a534d30e9e329c25d90592d988398a7))
- ext/phar 拒绝格式错误的 ZIP 额外字段，避免剩余长度下溢。([commit 657f0d6](https://github.com/php/php-src/commit/657f0d6b21d1af9f1c0d80f890b42b09b04c9880), [PR #22330](https://github.com/php/php-src/pull/22330))
- ext/intl 让 `Locale::lookup()` 和 `locale_lookup()` 在语言标签无效时返回 `null`，而不是回退到默认 locale。([PR #22306](https://github.com/php/php-src/pull/22306))
- ext/intl 让 `Collator::__construct()` 和 `Spoofchecker::__construct()` 在重复构造已初始化对象时抛出 `Error`，避免覆盖 ICU 句柄造成内存泄漏。([PR #22386](https://github.com/php/php-src/pull/22386))
- ext/phar 修复以 `.phar` 为前缀但不是魔术目录的目录处理。([PR #22372](https://github.com/php/php-src/pull/22372))
- `base_convert()` 修复较小缓冲区长度下的转换结果错误。([PR #22406](https://github.com/php/php-src/pull/22406))
- ext/zip 修复 `ZipArchive::getFromIndex()` 忽略已删除条目的 `FL_UNCHANGED` 标志。([PR #21706](https://github.com/php/php-src/pull/21706))
- ext/zip 避免重置 `ZipArchive` 注释时发生崩溃。([PR #22652](https://github.com/php/php-src/pull/22652))
- ext/readline 修复交互式 Shell 中的类常量自动补全功能。([PR #23218](https://github.com/php/php-src/pull/23218))
- ext/gd 修复 `imageaffinematrixget()` 和 `imageaffinematrixconcat` 报错信息中参数位置错位的问题。([PR #23356](https://github.com/php/php-src/pull/23356))
- ext/zip 修复当 `ZipArchive` 子类保存了它自身打开的流时，该子类对象无法被垃圾回收的问题。([PR #23282](https://github.com/php/php-src/pull/23282))
- ext/phar 修复访问已挂载 Phar 目录的子目录时可能触发的 use-after-free。([PR #23442](https://github.com/php/php-src/pull/23442))
- ext/phar 修复原生 Phar manifest 含有重复文件名时泄漏文件名和元数据的问题。([PR #23479](https://github.com/php/php-src/pull/23479))
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_stristr()` 在匹配位置之前包含补充平面字符时返回错误子串的问题，涵盖两种 `beforeNeedle` 模式。（[PR #24012](https://github.com/php/php-src/pull/24012)）
- ext/intl 修复 `grapheme_strstr()` 和 `grapheme_strpos()` 漏掉 Unicode 规范等价匹配的问题，并避免字素搜索在空字符串中查找非空字符串时产生 ICU 错误。（[PR #24029](https://github.com/php/php-src/pull/24029)）
- ext/intl 修复 `grapheme_strrpos()` 和 `grapheme_strripos()` 在使用负偏移量时漏掉重叠匹配的问题。（[PR #24028](https://github.com/php/php-src/pull/24028)）
- ext/intl 修复 `grapheme_extract()` 从多字节 UTF-8 字符内部开始提取时返回错误的 `$next` 字节偏移量的问题。（[PR #24160](https://github.com/php/php-src/pull/24160)）
- ext/readline 修复 `readline_info()` 在 `completion_append_character` 含有非 ASCII 字节时可能崩溃的问题。（[PR #24263](https://github.com/php/php-src/pull/24263)）
- ext/readline 修复 `readline_info()` 将非 ASCII 的 `pending_input` 字节解释为负数的问题，避免 `0xff` 被误认为 EOF 而使 `readline()` 提前返回 `false`。（[PR #25285](https://github.com/php/php-src/pull/25285)）
- ext/opcache 修复 tracing JIT 比较时的整数范围上界推断，避免对最小整数减一造成溢出，并保留正确的操作数上界。（[PR #24633](https://github.com/php/php-src/pull/24633)）
- ext/zip 在配置阶段排除 libzip 1.12 和 1.12.0，避免 TorrentZip 归档无法添加或替换文件的回归问题。（[PR #24358](https://github.com/php/php-src/pull/24358)）
- ext/zip 在 Windows 配置阶段拒绝已知有问题的 libzip 1.3.1、1.7.0、1.12 和 1.12.0，与 Unix 的版本检查保持一致。（[PR #24371](https://github.com/php/php-src/pull/24371)）
- ext/intl 修复 `Locale::lookup()` 和 `locale_lookup()` 在语言标签列表为空时忽略指定的默认 locale 并返回空字符串的问题。（[PR #25462](https://github.com/php/php-src/pull/25462)）

# TODO

## Zend 内核

### 新 API

- 添加 inline 的 helper function，分别是
  - zend_bin2hex()
  - ~~zend_bin2hex_upper()~~
  - zend_bin2hex_str()

这是因为内核里有很多扩展依赖 `ext/hash`，这本身没什么问题，但是这个依赖仅仅是要调用 `ext/hash/php_hash` 的 `php_hash_bin2hex`。这些功能很简单。所以我们可以把这些 `bin2hex` 的东西做成 Zend 里内置的 API，直接给 ext 使用。这样可以避免很多 ext 依赖于 `ext/hash`。

- 添加 inline 的 helper function，分别是
  - zend_cstr_append_char
  - zend_cstr_concat
  - zend_cstr_concat3

现在，我们有很多 zend_str_* 的 helper 可以完成 zend_string 的拼接。但是对于 C char，利用这些 helper 会多进行一次内存的 allocation，导致性能下降，因此，所有对于 C char 拼接的场景我们都是用原始的 memchr 方式。这样会导致代码的可读性降低。我们可以实现这些 helper 来帮助我们进行 C char 的拼接。
我们还可以在这些 helper 里融入溢出检查（拼接的时候涉及到长度的整形相加），避免长度溢出导致 bug。

### API 改进

- 重写 `zend_string_concat2` 和 `zend_string_concat3`。这两个 inline helper 被大量使用，却没有检查字符串长度是否超出边界。理想情况下我们应该重写这些函数，在拼接前检查一下长度之和是否超出字符串最大长度以防止溢出。
- 对以下函数
  - ext/zlib deflate_init
  - ext/zlib inflate_init
  - …

用 `zval_try_get_*` 替换 `zval_get_*`。`zval_get_*`系列的函数，比如 `zval_get_long`，会直接强制把 `zval` 类型的参数转化为 `long`。这个强转甚至是静默的。所以在我看来任何人都不应该用这个函数（它应该被 deprecated）。我们应当审计所有该函数的应用场景并换成更严格的 `zval_try_get_*`，以在强制转换时抛出 TypeError/ValueError。

## 性能优化

- 对以下函数
  - 优化 ext/zip php_zip_glob
  - 优化 ext/zip php_zip_pcre
  - 优化 ext/uri fill_errors
  - …

php代码库中有很多地方采用 `array_init` 来初始化数组。这个函数会先计算参数的长度，分配内存再创建数组。**很多情况下**我们在初始化之前就知道数组的长度了。因此，可以使用 `array_init_size` 函数直接分配内存创建数组，省去计算长度的一部分以达到性能优化。

- 对以下函数
  - 优化 ext/json php_json_pretty_print_indent
  - 优化 ext/uri php_uri_parser_rfc3986_path_read
  - 优化 ext/uri php_uri_parser_rfc3986_path_host
  - …

这些函数中都多多少少涉及到利用循环的方式动态扩容字符串/数组长度的行为。我们可以使用分配（pre-allocation）的方式一次性将长度计算完全后直接分配所有内存，避免在循环体中多次动态扩容，以在复杂场景（即，假设使用优化前版本需要循环很多次的场景）下带来**巨量**优化。

## ext

- php 的 `password_verify` 函数里的密码会被 NUL 截断。这主要是因为 php 的 bcrypt 实现是完全用 C char 写的。我们应该整个用 zend_string 重写一遍这个实现 （ps：巨大工作量）
- 对以下函数进行如下描述中的改动
  - linkinfo
  - putenv
  - getenv
  - proc_open
  - parse_string
  - …

检查所有 ext 的函数在参数中包含空 and/or 含 NUL 的字符串时是否能正常工作。如果不能，抛出 ValueError。

- 重写整个 `RecursiveArrayIterator` 的逻辑。目前该类会存储 bucket pointer。这是一种相当危险的行为（i.e. 导致静默的内存泄露），而且已经使 UAF 在任意版本中的存在。
- OpenSSL 对于证书的处理用的是 libc 的 `mktime`，然后因为微软死了亲妈导致经典的 2038 问题，这个时间在 windows 系统上一旦超过 2038 年就会溢出。我们要重写这个实现避免使用微软的傻逼接口。

## RFC

- deprecate 掉 open_basedir。（我知道听起来很疯狂。我懒得解释为什么…）
- deprecate 掉 `soundex` 函数。
- deprecate 掉 php://dechunk 的 filter。
- php 的 UUID 扩展。

## 研究

- __PHP_Incomplete_Class
- Reflection
