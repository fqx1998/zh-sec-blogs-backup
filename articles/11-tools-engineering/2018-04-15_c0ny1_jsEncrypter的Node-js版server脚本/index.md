---
title: jsEncrypter的Node.js版server脚本
author: c0ny1
blog_name: 回忆飘如雪
blog_url: https://gv7.me/
source_url: https://gv7.me/articles/2018/jsEncrypter-nodejs-server-script
published_at: '2018-04-15'
archived_at: '2026-12-29'
category: 11-tools-engineering
tags:
- Burp Suite
summary: 最近在公众号发现有小伙伴在使用nodejs调用加密脚本对密码进行加密暴力破解。于是打算给Burp插件jsEncrypter添加nodejs版本的server脚本。目前已经更新该脚本到项目中，感兴趣的小伙伴可以去试试效果。 Node.js版server脚本代码1234567891011121314151617181920...
license: 版权归原作者所有
content_hash: sha256:1d4c3a92a41f69389a3ea2ece6fa685129190369a75ebff69ae73d0adcabe28e
---

> **原文标题**：jsEncrypter的Node.js版server脚本
> **作者 / 博客**：c0ny1（[回忆飘如雪](https://gv7.me/)）
> **原文链接**：<https://gv7.me/articles/2018/jsEncrypter-nodejs-server-script>
> **发布日期**：2018-04-15 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

最近在公众号发现有小伙伴在使用nodejs调用加密脚本对密码进行加密暴力破解。于是打算给Burp插件jsEncrypter添加`nodejs`版本的server脚本。目前已经更新该脚本到项目中，感兴趣的小伙伴可以去试试效果。

## Node.js版server脚本代码

```js
/**
 * author: c0ny1
 * date: 2018-4-14
 * file: nodejs_server.js
 */

var http = require('http');
var querystring = require('querystring');

var host = '127.0.0.1'; //地址
var port = '1664'; //端口

//require('your_encrypte_script.js'); /*引入实现加密的js文件*/

require('./sha384.js');

// 处理函数
function js_encrypt(payload){
	var newpayload;
	/**********在这里编写调用加密函数进行加密的代码************/
	var pwdhash=CryptoJS.SHA384(payload);
	newpayload = pwdhash.toString();
	/**********************************************************/
	return newpayload;
}

var server = http.createServer(function(request,response){

	if(request.method === 'POST'){
		var postData = '';
		request.on('data',function(params){
			postData += params;
		});

		request.on('end',function(){
			var dataString = postData.toString();
			var dataObj = querystring.parse(dataString);
			var payload = dataObj.payload;
			var encrypt_payload = js_encrypt(payload);
			console.log('[+] ' + payload + ':' + encrypt_payload);

			response.statusCode = 200;
			response.write(encrypt_payload);
			response.end();
		});
	}else{
		response.statusCode = 200;
		response.write("^_^\n\rhello jsEncrypter!");
		response.end();
	}
});

server.listen(port, host, function () {
	console.log("[!] ^_^");
	console.log("[*] nodejs server start!");
	console.log("[+] address: http://"+host+":"+port);
});
```

## nodejs版server脚本使用

nodejs版本的server脚本和phantomjs版本基本一样，不过nodejs版本的使用需要多一个步骤。下面我们搭建起jsEncrypter项目自带的实验环境，并通过演示md5加密传输来说明脚本如何使用。

#### 1.修改调用需要调用的加密脚本

在加密脚本的末尾加入两行代码。代码格式如下：

```js
global.function = function //将需要调用的函数或对象编程全局
exports.function = function //使用export来暴露接口，不然nodejs无法找到我们的加密方法
```

我们查看例子中的页面源码，可知前端引入`md5.js`实现对数据的加密,所以我们把md5.js保存到本地。然后再看看前端调用加密函数的代码是什么？

![图1-寻找加密脚本文件](./images/01.webp)

所以我们在`md5.js`结尾加入这两行代码。

![图2-添加代码到加密脚本文件末尾](./images/02.webp)

#### 2.编写调用脚本

在nodejs_server.js中引入加密脚本，并在js_encrypt方法中编写调用加密函数进行加密。

```js
......
......
......
require('./md5.js'); /*引入实现加密的js文件*/

// 处理函数
function js_encrypt(payload){
	var newpayload;
	/**********在这里编写调用加密函数进行加密的代码************/
	newpayload = hex_md5(payload);
	/**********************************************************/
	return newpayload;
}
......
......
......
```

#### 3.执行脚本

```bash
node nodejs_server.js
```

![图3-加密效果](./images/03.webp)

**最后补充一点，测试环境中`sha384`加密例子有点特殊。**sha384前端调用加密函数的代码为

```
en_password = CryptoJS.SHA384(password);
```

所以在`sha384.js`结尾应加入这两行代码

```
global.CryptoJS = CryptoJS;
exports.CryptoJS = CryptoJS;
```

而不是

```
global.CryptoJS = SHA384;
exports.CryptoJS = SHA384;
```

## 总结

nodejs版本的server在使用过程需要修改原加密脚本，比phantomjs版本号稍微繁琐一点。大家看自己的习惯吧，萝卜青菜各有所爱！
