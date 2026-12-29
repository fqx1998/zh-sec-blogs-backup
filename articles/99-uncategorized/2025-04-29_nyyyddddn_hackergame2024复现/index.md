---
title: hackergame2024复现
author: nyyyddddn
blog_name: nyyyddddn
blog_url: https://nyyyddddn.github.io/
source_url: https://nyyyddddn.github.io/2025/04/29/hackergame2024%E5%A4%8D%E7%8E%B0
published_at: '2025-04-29'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 不宽的宽字符(general)description A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 char，转而使用宽字符 wchar_t，显然这是一个国际化的好主意。
  经过一番思考，他写出了下面这样的代码，用来读入文件名： // R...
license: 版权归原作者所有
content_hash: sha256:6f779443a050448ef2affb01e133012eb66030ab874c8eec8ba11f0661036796
---

> **原文标题**：hackergame2024复现
> **作者 / 博客**：nyyyddddn（[nyyyddddn](https://nyyyddddn.github.io/)）
> **原文链接**：<https://nyyyddddn.github.io/2025/04/29/hackergame2024%E5%A4%8D%E7%8E%B0>
> **发布日期**：2025-04-29 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 不宽的宽字符(general)

description

A 同学决定让他设计的 Windows 程序更加「国际化」一些，首先要做的就是读写各种语言写下的文件名。于是他放弃 C 语言中的 `char`，转而使用宽字符 `wchar_t`，显然这是一个国际化的好主意。

经过一番思考，他写出了下面这样的代码，用来读入文件名：

```
// Read the filename
std::wstring filename;
std::getline(std::wcin, filename);
```

转换后要怎么打开文件呢？小 A 使用了 C++ 最常见的写法：

```
// Create the file object and open the file specified
std::wifstream f(filename);
```

可惜的是，某些版本的 C++ 编译器以及其自带的头文件中，文件名是 `char` 类型的，因此这并不正确。这时候小 A 灵光一闪，欸🤓👆，我为什么不做一个转换呢？于是：

```
std::wifstream f((char*)filename);
```

随便找了一个文件名测试过无误后，小 A 对自己的方案非常自信，大胆的在各个地方复用这段代码。然而，代价是什么呢？

---

现在你拿到了小 A 程序的一部分，小 A 通过在文件名后面加上一些内容，让你不能读取藏有 flag 的文件。

你需要的就是使用某种输入，读取到文件 `theflag` 的内容（完整位置是：`Z:\theflag`）。

> 注：为了使得它能在一些系统上正确地运行，我们使用 Docker 作了一些封装，并且使用 WinAPI 来保证行为一致，不过这并不是题目的重点。

**[完整题目附件下载](https://hack.lug.ustc.edu.cn/media/bbe89fa2-0b97-5282-8ecd-faf21fe682cf/what_if_wider.zip)**

**题目核心逻辑预览**（点击展开）

你可以通过 `nc 202.38.93.141 14202` 来连接题目，或者点击下面的「打开/下载题目」按钮通过网页终端与远程交互。

wider.cpp

```c
#include <iostream>
#include <fstream>
#include <cctype>
#include <string>
#include <windows.h>

int main()
{
    std::wcout << L"Enter filename. I'll append 'you_cant_get_the_flag' to it:" << std::endl;

    // Get the console input and output handles
    HANDLE hConsoleInput = GetStdHandle(STD_INPUT_HANDLE);
    HANDLE hConsoleOutput = GetStdHandle(STD_OUTPUT_HANDLE);

    if (hConsoleInput == INVALID_HANDLE_VALUE || hConsoleOutput == INVALID_HANDLE_VALUE)
    {
        // Handle error – we can't get input/output handles.
        return 1;
    }

    DWORD mode;
    GetConsoleMode(hConsoleInput, &mode);
    SetConsoleMode(hConsoleInput, mode | ENABLE_PROCESSED_INPUT);

    // Buffer to store the wide character input
    char inputBuffer[256] = { 0 };
    DWORD charsRead = 0;

    // Read the console input (wide characters)
    if (!ReadFile(hConsoleInput, inputBuffer, sizeof(inputBuffer), &charsRead, nullptr))
    {
        // Handle read error
        return 2;
    }

    // Remove the newline character at the end of the input
    if (charsRead > 0 && inputBuffer[charsRead - 1] == L'\n')
    {
        inputBuffer[charsRead - 1] = L'\0'; // Null-terminate the string
        charsRead--;
    }

    // Convert to WIDE chars
    wchar_t buf[256] = { 0 };
    MultiByteToWideChar(CP_UTF8, 0, inputBuffer, -1, buf, sizeof(buf) / sizeof(wchar_t));

    std::wstring filename = buf;

    // Haha!
    filename += L"you_cant_get_the_flag";

    std::wifstream file;
    file.open((char*)filename.c_str());

    if (file.is_open() == false)
    {
        std::wcout << L"Failed to open the file!" << std::endl;
        return 3;
    }

    std::wstring flag;
    std::getline(file, flag);

    std::wcout << L"The flag is: " << flag << L". Congratulations!" << std::endl;

    return 0;
}
```

在 file.open((char*)filename.c_str()); 时，filename.c_str()没有进行正确的编码转换，直接强制将wchar_t的指针转换成char *。只需要通过b’\x00’将 L”you_cant_get_the_flag” 截断就能拿到flag

```python
a = b"Z:\\theflag\x00\x00"
print(a.decode('utf-16-le'))
```

![](./images/01.webp)

## 无法获得的秘密(general)

description

小 A 有一台被重重限制的计算机，不仅没有联网，而且你只能通过 VNC 使用键鼠输入，看视频输出。上面有个秘密文件位于 `/secret`，你能帮他把文件**丝毫不差地**带出来吗？

题目提供novnc的方式访问虚拟机，虚拟机网络隔离，虚拟机中安装debian12操作系统，有firefox浏览器和python3的环境，secret文件大小512字节。只能通过图像的方式将secret的内容表示出来，之前有看过喷泉码传输文件的方式，但那些项目体积太大，静态编译出来的文件太大了，也有想过用hexdump的方式配合ocr，但太麻烦了，准确率不能达到百分百

搜了很久搜到这个单文件不涉及第三方依赖，可以将信息编码成二维码的项目

[https://github.com/six-two/qr.html/tree/main，项目只实现了将输入字符编码成二维码的功能，secret太大需要tiny-qr.html的基础上进行修改，添加切片编码等功能，将secret编码后切片然后生成多张二维码图片，再逐一解码，这样就能还原源文件了。](https://github.com/six-two/qr.html/tree/main%EF%BC%8C%E9%A1%B9%E7%9B%AE%E5%8F%AA%E5%AE%9E%E7%8E%B0%E4%BA%86%E5%B0%86%E8%BE%93%E5%85%A5%E5%AD%97%E7%AC%A6%E7%BC%96%E7%A0%81%E6%88%90%E4%BA%8C%E7%BB%B4%E7%A0%81%E7%9A%84%E5%8A%9F%E8%83%BD%EF%BC%8Csecret%E5%A4%AA%E5%A4%A7%E9%9C%80%E8%A6%81tiny-qr.html%E7%9A%84%E5%9F%BA%E7%A1%80%E4%B8%8A%E8%BF%9B%E8%A1%8C%E4%BF%AE%E6%94%B9%EF%BC%8C%E6%B7%BB%E5%8A%A0%E5%88%87%E7%89%87%E7%BC%96%E7%A0%81%E7%AD%89%E5%8A%9F%E8%83%BD%EF%BC%8C%E5%B0%86secret%E7%BC%96%E7%A0%81%E5%90%8E%E5%88%87%E7%89%87%E7%84%B6%E5%90%8E%E7%94%9F%E6%88%90%E5%A4%9A%E5%BC%A0%E4%BA%8C%E7%BB%B4%E7%A0%81%E5%9B%BE%E7%89%87%EF%BC%8C%E5%86%8D%E9%80%90%E4%B8%80%E8%A7%A3%E7%A0%81%EF%BC%8C%E8%BF%99%E6%A0%B7%E5%B0%B1%E8%83%BD%E8%BF%98%E5%8E%9F%E6%BA%90%E6%96%87%E4%BB%B6%E4%BA%86%E3%80%82)

![](./images/02.webp)

new_tiny_qr.html

```markup
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8" />
  <title>qr code</title>
  <style>
      * {
          box-sizing: border-box;
      }
      body {
          width: 100vw;
          height: 100vh;
          margin: 0;
          padding: 5px;
          display: flex;
          flex-direction: column;
          background-color: #ddd;
          font-family: sans-serif;
      }
      #control-panel {
          display: flex;
          flex-wrap: wrap;
          align-items: center;
          gap: 10px;
          margin-bottom: 10px;
      }
      #i {
          width: 100%;
          min-height: 50px;
          flex: 1;
          margin-bottom: 10px;
          resize: none;
      }
      #q {
          margin: auto;
          width: 100%;
          padding: 5px;
          flex: 3;
      }
      #q canvas {
          margin: auto;
          display: block;
      }
      #slice-info {
          text-align: center;
          font-weight: bold;
      }
      button {
          cursor: pointer;
      }
      input[type="number"] {
          width: 80px;
      }
  </style>
</head>
<body>
  <textarea autofocus id="i" placeholder="Enter text or select a file...">qr.15c.me</textarea>
  <div id="control-panel">
    <input type="file" id="fileInput" />
    <button id="startBtn">Play</button>
    <button id="stopBtn">Pause</button>
    <input type="number" id="jumpInput" placeholder="Frame" min="1" />
    <button id="jumpBtn">Jump</button>
    <button id="prevBtn">← Prev</button>
    <button id="nextBtn">Next →</button>
  </div>
  <div id="q"></div>
  <div id="slice-info"></div>
  <script>
    const M = 2950;
    let chunks = [];
    let currentIndex = 0;
    let intervalId = null;
    window.onload = () => {
      const q = document.getElementById("q");
      const i = document.getElementById("i");
      const fileInput = document.getElementById("fileInput");
      const startBtn = document.getElementById("startBtn");
      const stopBtn = document.getElementById("stopBtn");
      const jumpInput = document.getElementById("jumpInput");
      const jumpBtn = document.getElementById("jumpBtn");
      const prevBtn = document.getElementById("prevBtn");
      const nextBtn = document.getElementById("nextBtn");
      i.oninput = () => {
        if (chunks.length === 0) {
          updateQR();
        }
      };
      window.onresize = () => {
        if (chunks.length === 0) {
          updateQR();
        }
      };
      fileInput.addEventListener("change", async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        try {
          const base64 = await fileToBase64(file);
          chunks = sliceBase64(base64, M);
          currentIndex = 0;
          if (chunks.length > 0) {
            renderQR(chunks[0]);
            updateSliceInfo();
          } else {
            alert("File is empty or conversion failed");
          }
        } catch (err) {
          alert("File read error: " + err);
        }
      });
      startBtn.addEventListener("click", () => {
        if (chunks.length === 0) {
          const text = i.value;
          if (text.length > M) {
            alert(`Text length exceeds ${M} bytes`);
            return;
          }
          updateQR();
          return;
        }
        if (intervalId) return;
        intervalId = setInterval(() => {
          currentIndex++;
          if (currentIndex >= chunks.length) {
            currentIndex = 0;
          }
          renderQR(chunks[currentIndex]);
          updateSliceInfo();
        }, 1000);
      });
      stopBtn.addEventListener("click", () => {
        if (intervalId) {
          clearInterval(intervalId);
          intervalId = null;
        }
      });
      jumpBtn.addEventListener("click", () => {
        if (chunks.length === 0) {
          alert("No slices available. Please upload a file or input text.");
          return;
        }
        const frameNum = parseInt(jumpInput.value, 10);
        if (isNaN(frameNum) || frameNum < 1 || frameNum > chunks.length) {
          alert(`Please enter a number between 1 and ${chunks.length}.`);
          return;
        }
        currentIndex = frameNum - 1;
        renderQR(chunks[currentIndex]);
        updateSliceInfo();
      });
      prevBtn.addEventListener("click", () => {
        if (chunks.length === 0) {
          alert("No slices available. Please upload a file or input text.");
          return;
        }
        currentIndex--;
        if (currentIndex < 0) {
          currentIndex = chunks.length - 1;
        }
        renderQR(chunks[currentIndex]);
        updateSliceInfo();
      });
      nextBtn.addEventListener("click", () => {
        if (chunks.length === 0) {
          alert("No slices available. Please upload a file or input text.");
          return;
        }
        currentIndex++;
        if (currentIndex >= chunks.length) {
          currentIndex = 0;
        }
        renderQR(chunks[currentIndex]);
        updateSliceInfo();
      });
      updateQR();
    };
    function updateQR() {
      const q = document.getElementById("q");
      const i = document.getElementById("i");
      const t = i.value;
      q.innerHTML = "";
      if (t.length > M) {
        alert(`Text is ${t.length - M} bytes too long`);
        return;
      }
      try {
        const s = getQRSize();
        QrCreator.render({
          text: t,
          radius: 0,
          ecLevel: "L",
          background: "#fff",
          size: s
        }, q);
      } catch (e) {
        alert("Failed to generate QR code: " + e);
      }
      document.getElementById("slice-info").innerText = "";
    }
    function renderQR(text) {
      const q = document.getElementById("q");
      q.innerHTML = "";
      try {
        const s = getQRSize();
        QrCreator.render({
          text: text,
          radius: 0,
          ecLevel: "L",
          background: "#fff",
          size: s
        }, q);
      } catch (e) {
        alert("Failed to generate QR code: " + e);
      }
    }
    function updateSliceInfo() {
      const info = document.getElementById("slice-info");
      info.innerText = `Current slice: ${currentIndex + 1} / ${chunks.length}`;
    }
    function getQRSize() {
      const q = document.getElementById("q");
      return Math.max(Math.min(q.clientWidth, q.clientHeight) - 10, 50);
    }
    function fileToBase64(file) {
      return new Promise((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => {
          const result = reader.result.split(",")[1] || "";
          resolve(result);
        };
        reader.onerror = (err) => reject(err);
        reader.readAsDataURL(file);
      });
    }
    function sliceBase64(base64Str, sliceSize) {
      const arr = [];
      for (let i = 0; i < base64Str.length; i += sliceSize) {
        arr.push(base64Str.slice(i, i + sliceSize));
      }
      return arr;
    }
  </script>
</body>
</html>

<script>
//SOURCE: https://cdn.jsdelivr.net/npm/qr-creator/dist/qr-creator.min.js
//jquery-qrcode v0.14.0 - https://larsjung.de/jquery-qrcode/
'use strict';let G=null;class H{}H.render=function(w,B){G(w,B)};self.QrCreator=H;
(function(w){function B(t,c,a,e){var b={},h=w(a,c);h.u(t);h.J();e=e||0;var r=h.h(),d=h.h()+2*e;b.text=t;b.level=c;b.version=a;b.O=d;b.a=function(b,a){b-=e;a-=e;return 0>b||b>=r||0>a||a>=r?!1:h.a(b,a)};return b}function C(t,c,a,e,b,h,r,d,g,x){function u(b,a,f,c,d,r,g){b?(t.lineTo(a+r,f+g),t.arcTo(a,f,c,d,h)):t.lineTo(a,f)}r?t.moveTo(c+h,a):t.moveTo(c,a);u(d,e,a,e,b,-h,0);u(g,e,b,c,b,0,-h);u(x,c,b,c,a,h,0);u(r,c,a,e,a,0,h)}function z(t,c,a,e,b,h,r,d,g,x){function u(b,a,c,d){t.moveTo(b+c,a);t.lineTo(b,
a);t.lineTo(b,a+d);t.arcTo(b,a,b+c,a,h)}r&&u(c,a,h,h);d&&u(e,a,-h,h);g&&u(e,b,-h,-h);x&&u(c,b,h,-h)}function A(t,c){var a=c.fill;if("string"===typeof a)t.fillStyle=a;else{var e=a.type,b=a.colorStops;a=a.position.map((b)=>Math.round(b*c.size));if("linear-gradient"===e)var h=t.createLinearGradient.apply(t,a);else if("radial-gradient"===e)h=t.createRadialGradient.apply(t,a);else throw Error("Unsupported fill");b.forEach(([b,a])=>{h.addColorStop(b,a)});t.fillStyle=h}}function y(t,c){a:{var a=c.text,e=
c.v,b=c.N,h=c.K,r=c.P;b=Math.max(1,b||1);for(h=Math.min(40,h||40);b<=h;b+=1)try{var d=B(a,e,b,r);break a}catch(J){}d=void 0}if(!d)return null;a=t.getContext("2d");c.background&&(a.fillStyle=c.background,a.fillRect(c.left,c.top,c.size,c.size));e=d.O;h=c.size/e;a.beginPath();for(r=0;r<e;r+=1)for(b=0;b<e;b+=1){var g=a,x=c.left+b*h,u=c.top+r*h,p=r,q=b,f=d.a,k=x+h,m=u+h,D=p-1,E=p+1,n=q-1,l=q+1,y=Math.floor(Math.min(.5,Math.max(0,c.R))*h),v=f(p,q),I=f(D,n),w=f(D,q);D=f(D,l);var F=f(p,l);l=f(E,l);q=f(E,
q);E=f(E,n);p=f(p,n);x=Math.round(x);u=Math.round(u);k=Math.round(k);m=Math.round(m);v?C(g,x,u,k,m,y,!w&&!p,!w&&!F,!q&&!F,!q&&!p):z(g,x,u,k,m,y,w&&p&&I,w&&F&&D,q&&F&&l,q&&p&&E)}A(a,c);a.fill();return t}var v={minVersion:1,maxVersion:40,ecLevel:"L",left:0,top:0,size:200,fill:"#000",background:null,text:"no text",radius:.5,quiet:0};G=function(t,c){var a={};Object.assign(a,v,t);a.N=a.minVersion;a.K=a.maxVersion;a.v=a.ecLevel;a.left=a.left;a.top=a.top;a.size=a.size;a.fill=a.fill;a.background=a.background;
a.text=a.text;a.R=a.radius;a.P=a.quiet;if(c instanceof HTMLCanvasElement){if(c.width!==a.size||c.height!==a.size)c.width=a.size,c.height=a.size;c.getContext("2d").clearRect(0,0,c.width,c.height);y(c,a)}else t=document.createElement("canvas"),t.width=a.size,t.height=a.size,a=y(t,a),c.appendChild(a)}})(function(){function w(c){var a=C.s(c);return{S:function(){return 4},b:function(){return a.length},write:function(c){for(var b=0;b<a.length;b+=1)c.put(a[b],8)}}}function B(){var c=[],a=0,e={B:function(){return c},
c:function(b){return 1==(c[Math.floor(b/8)]>>>7-b%8&1)},put:function(b,h){for(var a=0;a<h;a+=1)e.m(1==(b>>>h-a-1&1))},f:function(){return a},m:function(b){var h=Math.floor(a/8);c.length<=h&&c.push(0);b&&(c[h]|=128>>>a%8);a+=1}};return e}function C(c,a){function e(b,h){for(var a=-1;7>=a;a+=1)if(!(-1>=b+a||d<=b+a))for(var c=-1;7>=c;c+=1)-1>=h+c||d<=h+c||(r[b+a][h+c]=0<=a&&6>=a&&(0==c||6==c)||0<=c&&6>=c&&(0==a||6==a)||2<=a&&4>=a&&2<=c&&4>=c?!0:!1)}function b(b,a){for(var f=d=4*c+17,k=Array(f),m=0;m<
f;m+=1){k[m]=Array(f);for(var p=0;p<f;p+=1)k[m][p]=null}r=k;e(0,0);e(d-7,0);e(0,d-7);f=y.G(c);for(k=0;k<f.length;k+=1)for(m=0;m<f.length;m+=1){p=f[k];var q=f[m];if(null==r[p][q])for(var n=-2;2>=n;n+=1)for(var l=-2;2>=l;l+=1)r[p+n][q+l]=-2==n||2==n||-2==l||2==l||0==n&&0==l}for(f=8;f<d-8;f+=1)null==r[f][6]&&(r[f][6]=0==f%2);for(f=8;f<d-8;f+=1)null==r[6][f]&&(r[6][f]=0==f%2);f=y.w(h<<3|a);for(k=0;15>k;k+=1)m=!b&&1==(f>>k&1),r[6>k?k:8>k?k+1:d-15+k][8]=m,r[8][8>k?d-k-1:9>k?15-k:14-k]=m;r[d-8][8]=!b;if(7<=
c){f=y.A(c);for(k=0;18>k;k+=1)m=!b&&1==(f>>k&1),r[Math.floor(k/3)][k%3+d-8-3]=m;for(k=0;18>k;k+=1)m=!b&&1==(f>>k&1),r[k%3+d-8-3][Math.floor(k/3)]=m}if(null==g){b=t.I(c,h);f=B();for(k=0;k<x.length;k+=1)m=x[k],f.put(4,4),f.put(m.b(),y.f(4,c)),m.write(f);for(k=m=0;k<b.length;k+=1)m+=b[k].j;if(f.f()>8*m)throw Error("code length overflow. ("+f.f()+">"+8*m+")");for(f.f()+4<=8*m&&f.put(0,4);0!=f.f()%8;)f.m(!1);for(;!(f.f()>=8*m);){f.put(236,8);if(f.f()>=8*m)break;f.put(17,8)}var u=0;m=k=0;p=Array(b.length);
q=Array(b.length);for(n=0;n<b.length;n+=1){var v=b[n].j,w=b[n].o-v;k=Math.max(k,v);m=Math.max(m,w);p[n]=Array(v);for(l=0;l<p[n].length;l+=1)p[n][l]=255&f.B()[l+u];u+=v;l=y.C(w);v=z(p[n],l.b()-1).l(l);q[n]=Array(l.b()-1);for(l=0;l<q[n].length;l+=1)w=l+v.b()-q[n].length,q[n][l]=0<=w?v.c(w):0}for(l=f=0;l<b.length;l+=1)f+=b[l].o;f=Array(f);for(l=u=0;l<k;l+=1)for(n=0;n<b.length;n+=1)l<p[n].length&&(f[u]=p[n][l],u+=1);for(l=0;l<m;l+=1)for(n=0;n<b.length;n+=1)l<q[n].length&&(f[u]=q[n][l],u+=1);g=f}b=g;f=
-1;k=d-1;m=7;p=0;a=y.F(a);for(q=d-1;0<q;q-=2)for(6==q&&--q;;){for(n=0;2>n;n+=1)null==r[k][q-n]&&(l=!1,p<b.length&&(l=1==(b[p]>>>m&1)),a(k,q-n)&&(l=!l),r[k][q-n]=l,--m,-1==m&&(p+=1,m=7));k+=f;if(0>k||d<=k){k-=f;f=-f;break}}}var h=A[a],r=null,d=0,g=null,x=[],u={u:function(b){b=w(b);x.push(b);g=null},a:function(b,a){if(0>b||d<=b||0>a||d<=a)throw Error(b+","+a);return r[b][a]},h:function(){return d},J:function(){for(var a=0,h=0,c=0;8>c;c+=1){b(!0,c);var d=y.D(u);if(0==c||a>d)a=d,h=c}b(!1,h)}};return u}
function z(c,a){if("undefined"==typeof c.length)throw Error(c.length+"/"+a);var e=function(){for(var b=0;b<c.length&&0==c[b];)b+=1;for(var r=Array(c.length-b+a),d=0;d<c.length-b;d+=1)r[d]=c[d+b];return r}(),b={c:function(b){return e[b]},b:function(){return e.length},multiply:function(a){for(var h=Array(b.b()+a.b()-1),c=0;c<b.b();c+=1)for(var g=0;g<a.b();g+=1)h[c+g]^=v.i(v.g(b.c(c))+v.g(a.c(g)));return z(h,0)},l:function(a){if(0>b.b()-a.b())return b;for(var c=v.g(b.c(0))-v.g(a.c(0)),h=Array(b.b()),
g=0;g<b.b();g+=1)h[g]=b.c(g);for(g=0;g<a.b();g+=1)h[g]^=v.i(v.g(a.c(g))+c);return z(h,0).l(a)}};return b}C.s=function(c){for(var a=[],e=0;e<c.length;e++){var b=c.charCodeAt(e);128>b?a.push(b):2048>b?a.push(192|b>>6,128|b&63):55296>b||57344<=b?a.push(224|b>>12,128|b>>6&63,128|b&63):(e++,b=65536+((b&1023)<<10|c.charCodeAt(e)&1023),a.push(240|b>>18,128|b>>12&63,128|b>>6&63,128|b&63))}return a};var A={L:1,M:0,Q:3,H:2},y=function(){function c(b){for(var a=0;0!=b;)a+=1,b>>>=1;return a}var a=[[],[6,18],
[6,22],[6,26],[6,30],[6,34],[6,22,38],[6,24,42],[6,26,46],[6,28,50],[6,30,54],[6,32,58],[6,34,62],[6,26,46,66],[6,26,48,70],[6,26,50,74],[6,30,54,78],[6,30,56,82],[6,30,58,86],[6,34,62,90],[6,28,50,72,94],[6,26,50,74,98],[6,30,54,78,102],[6,28,54,80,106],[6,32,58,84,110],[6,30,58,86,114],[6,34,62,90,118],[6,26,50,74,98,122],[6,30,54,78,102,126],[6,26,52,78,104,130],[6,30,56,82,108,134],[6,34,60,86,112,138],[6,30,58,86,114,142],[6,34,62,90,118,146],[6,30,54,78,102,126,150],[6,24,50,76,102,128,154],
[6,28,54,80,106,132,158],[6,32,58,84,110,136,162],[6,26,54,82,110,138,166],[6,30,58,86,114,142,170]],e={w:function(b){for(var a=b<<10;0<=c(a)-c(1335);)a^=1335<<c(a)-c(1335);return(b<<10|a)^21522},A:function(b){for(var a=b<<12;0<=c(a)-c(7973);)a^=7973<<c(a)-c(7973);return b<<12|a},G:function(b){return a[b-1]},F:function(b){switch(b){case 0:return function(b,a){return 0==(b+a)%2};case 1:return function(b){return 0==b%2};case 2:return function(b,a){return 0==a%3};case 3:return function(b,a){return 0==
(b+a)%3};case 4:return function(b,a){return 0==(Math.floor(b/2)+Math.floor(a/3))%2};case 5:return function(b,a){return 0==b*a%2+b*a%3};case 6:return function(b,a){return 0==(b*a%2+b*a%3)%2};case 7:return function(b,a){return 0==(b*a%3+(b+a)%2)%2};default:throw Error("bad maskPattern:"+b);}},C:function(b){for(var a=z([1],0),c=0;c<b;c+=1)a=a.multiply(z([1,v.i(c)],0));return a},f:function(b,a){if(4!=b||1>a||40<a)throw Error("mode: "+b+"; type: "+a);return 10>a?8:16},D:function(b){for(var a=b.h(),c=0,
d=0;d<a;d+=1)for(var g=0;g<a;g+=1){for(var e=0,t=b.a(d,g),p=-1;1>=p;p+=1)if(!(0>d+p||a<=d+p))for(var q=-1;1>=q;q+=1)0>g+q||a<=g+q||(0!=p||0!=q)&&t==b.a(d+p,g+q)&&(e+=1);5<e&&(c+=3+e-5)}for(d=0;d<a-1;d+=1)for(g=0;g<a-1;g+=1)if(e=0,b.a(d,g)&&(e+=1),b.a(d+1,g)&&(e+=1),b.a(d,g+1)&&(e+=1),b.a(d+1,g+1)&&(e+=1),0==e||4==e)c+=3;for(d=0;d<a;d+=1)for(g=0;g<a-6;g+=1)b.a(d,g)&&!b.a(d,g+1)&&b.a(d,g+2)&&b.a(d,g+3)&&b.a(d,g+4)&&!b.a(d,g+5)&&b.a(d,g+6)&&(c+=40);for(g=0;g<a;g+=1)for(d=0;d<a-6;d+=1)b.a(d,g)&&!b.a(d+
1,g)&&b.a(d+2,g)&&b.a(d+3,g)&&b.a(d+4,g)&&!b.a(d+5,g)&&b.a(d+6,g)&&(c+=40);for(g=e=0;g<a;g+=1)for(d=0;d<a;d+=1)b.a(d,g)&&(e+=1);return c+=Math.abs(100*e/a/a-50)/5*10}};return e}(),v=function(){for(var c=Array(256),a=Array(256),e=0;8>e;e+=1)c[e]=1<<e;for(e=8;256>e;e+=1)c[e]=c[e-4]^c[e-5]^c[e-6]^c[e-8];for(e=0;255>e;e+=1)a[c[e]]=e;return{g:function(b){if(1>b)throw Error("glog("+b+")");return a[b]},i:function(b){for(;0>b;)b+=255;for(;256<=b;)b-=255;return c[b]}}}(),t=function(){function c(b,c){switch(c){case A.L:return a[4*
(b-1)];case A.M:return a[4*(b-1)+1];case A.Q:return a[4*(b-1)+2];case A.H:return a[4*(b-1)+3]}}var a=[[1,26,19],[1,26,16],[1,26,13],[1,26,9],[1,44,34],[1,44,28],[1,44,22],[1,44,16],[1,70,55],[1,70,44],[2,35,17],[2,35,13],[1,100,80],[2,50,32],[2,50,24],[4,25,9],[1,134,108],[2,67,43],[2,33,15,2,34,16],[2,33,11,2,34,12],[2,86,68],[4,43,27],[4,43,19],[4,43,15],[2,98,78],[4,49,31],[2,32,14,4,33,15],[4,39,13,1,40,14],[2,121,97],[2,60,38,2,61,39],[4,40,18,2,41,19],[4,40,14,2,41,15],[2,146,116],[3,58,36,
2,59,37],[4,36,16,4,37,17],[4,36,12,4,37,13],[2,86,68,2,87,69],[4,69,43,1,70,44],[6,43,19,2,44,20],[6,43,15,2,44,16],[4,101,81],[1,80,50,4,81,51],[4,50,22,4,51,23],[3,36,12,8,37,13],[2,116,92,2,117,93],[6,58,36,2,59,37],[4,46,20,6,47,21],[7,42,14,4,43,15],[4,133,107],[8,59,37,1,60,38],[8,44,20,4,45,21],[12,33,11,4,34,12],[3,145,115,1,146,116],[4,64,40,5,65,41],[11,36,16,5,37,17],[11,36,12,5,37,13],[5,109,87,1,110,88],[5,65,41,5,66,42],[5,54,24,7,55,25],[11,36,12,7,37,13],[5,122,98,1,123,99],[7,73,
45,3,74,46],[15,43,19,2,44,20],[3,45,15,13,46,16],[1,135,107,5,136,108],[10,74,46,1,75,47],[1,50,22,15,51,23],[2,42,14,17,43,15],[5,150,120,1,151,121],[9,69,43,4,70,44],[17,50,22,1,51,23],[2,42,14,19,43,15],[3,141,113,4,142,114],[3,70,44,11,71,45],[17,47,21,4,48,22],[9,39,13,16,40,14],[3,135,107,5,136,108],[3,67,41,13,68,42],[15,54,24,5,55,25],[15,43,15,10,44,16],[4,144,116,4,145,117],[17,68,42],[17,50,22,6,51,23],[19,46,16,6,47,17],[2,139,111,7,140,112],[17,74,46],[7,54,24,16,55,25],[34,37,13],[4,
151,121,5,152,122],[4,75,47,14,76,48],[11,54,24,14,55,25],[16,45,15,14,46,16],[6,147,117,4,148,118],[6,73,45,14,74,46],[11,54,24,16,55,25],[30,46,16,2,47,17],[8,132,106,4,133,107],[8,75,47,13,76,48],[7,54,24,22,55,25],[22,45,15,13,46,16],[10,142,114,2,143,115],[19,74,46,4,75,47],[28,50,22,6,51,23],[33,46,16,4,47,17],[8,152,122,4,153,123],[22,73,45,3,74,46],[8,53,23,26,54,24],[12,45,15,28,46,16],[3,147,117,10,148,118],[3,73,45,23,74,46],[4,54,24,31,55,25],[11,45,15,31,46,16],[7,146,116,7,147,117],
[21,73,45,7,74,46],[1,53,23,37,54,24],[19,45,15,26,46,16],[5,145,115,10,146,116],[19,75,47,10,76,48],[15,54,24,25,55,25],[23,45,15,25,46,16],[13,145,115,3,146,116],[2,74,46,29,75,47],[42,54,24,1,55,25],[23,45,15,28,46,16],[17,145,115],[10,74,46,23,75,47],[10,54,24,35,55,25],[19,45,15,35,46,16],[17,145,115,1,146,116],[14,74,46,21,75,47],[29,54,24,19,55,25],[11,45,15,46,46,16],[13,145,115,6,146,116],[14,74,46,23,75,47],[44,54,24,7,55,25],[59,46,16,1,47,17],[12,151,121,7,152,122],[12,75,47,26,76,48],
[39,54,24,14,55,25],[22,45,15,41,46,16],[6,151,121,14,152,122],[6,75,47,34,76,48],[46,54,24,10,55,25],[2,45,15,64,46,16],[17,152,122,4,153,123],[29,74,46,14,75,47],[49,54,24,10,55,25],[24,45,15,46,46,16],[4,152,122,18,153,123],[13,74,46,32,75,47],[48,54,24,14,55,25],[42,45,15,32,46,16],[20,147,117,4,148,118],[40,75,47,7,76,48],[43,54,24,22,55,25],[10,45,15,67,46,16],[19,148,118,6,149,119],[18,75,47,31,76,48],[34,54,24,34,55,25],[20,45,15,61,46,16]],e={I:function(b,a){var e=c(b,a);if("undefined"==
typeof e)throw Error("bad rs block @ typeNumber:"+b+"/errorCorrectLevel:"+a);b=e.length/3;a=[];for(var d=0;d<b;d+=1)for(var g=e[3*d],h=e[3*d+1],t=e[3*d+2],p=0;p<g;p+=1){var q=t,f={};f.o=h;f.j=q;a.push(f)}return a}};return e}();return C}());
</script>
</body>
</html>
```

通过pyautogui 模拟输入的方式将文件写入虚拟机中。然后录屏手动逐帧播放，自动播放有时候会因为网络问题跳帧，再通过ffmpeg去除重复帧

```bash
ffmpeg -i input.mp4 -vf "mpdecimate,setpts=N/(FRAME_RATE*TB)" -vsync vfr frame_%04d.png
```

ffmpeg去除重复帧后发现还是有部分重复帧没有成功删除。

![](./images/03.webp)

解码时再筛选一次，筛去重复项然后写入文件中

```python
from pyzbar import pyzbar
from PIL import Image
import os

def decode_qr_codes_in_folder(folder_path):
    results = {}
    seen_values = set()

    for i in range(999):
        filename = f"frame_{i:04d}.png"
        file_path = os.path.join(folder_path, filename)

        if os.path.exists(file_path):
            print(f"Decoding {filename}...")

            try:
                image = Image.open(file_path)
                decoded_objs = pyzbar.decode(image)

                if not decoded_objs:
                    results[filename] = None
                    print("No QR code detected.\n")
                else:
                    qr_value = decoded_objs[0].data.decode("utf-8")

                    if qr_value not in seen_values:
                        results[filename] = qr_value
                        seen_values.add(qr_value)
                        print(f"Decoded content: {qr_value}\n")
                    else:
                        print("Decoded content is duplicate, skipped.\n")

            except Exception as e:
                results[filename] = None
                print(f"Decoding error: {e}\n")

    return results

if __name__ == "__main__":
    folder = "./img"
    output_file = "result.b64"

    results = decode_qr_codes_in_folder(folder)

    print(results)
    with open(output_file, 'w', encoding='utf-8') as f:
        for content in results.values():
            if content:
                f.write(content)

    print("finish")
```

最后再解码一次得到原文件

```python
import base64

with open("result.b64", 'r', encoding='utf-8') as f:
    b64_data = f.read().strip()
    decoded_data = base64.b64decode(b64_data)
    print(len(decoded_data))

with open('result.bin', 'wb') as f:
    f.write(decoded_data)
```

![](./images/04.webp)

Ciallo～(∠・ω< )⌒★
