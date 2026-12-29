---
title: 使用Win32 API获取当前活动TCP/UDP连接端口对应进程信息
author: Flanker
blog_name: Flanker Sky
blog_url: https://blog.flanker017.me/
source_url: https://blog.flanker017.me/%E4%BD%BF%E7%94%A8win32-api%E8%8E%B7%E5%8F%96%E5%BD%93%E5%89%8D%E6%B4%BB%E5%8A%A8tcpudp%E8%BF%9E%E6%8E%A5%E7%AB%AF%E5%8F%A3%E5%AF%B9%E5%BA%94%E8%BF%9B%E7%A8%8B%E4%BF%A1%E6%81%AF
published_at: '2011-10-09'
archived_at: '2026-12-29'
category: 13-network-system
tags:
- GetExtendedTcpTable
- iphlpapi
summary: '闲的蛋疼，写的小程序，首先感谢Sakura的帮助~ 参考文献地址：GetTcpTable2的MSDN说明，其中的例子很详细，GetExtendedXXXTable虽然函数调用方式不一样但拿到的连接信息调用方式是一样的。 主要使用的API:
  GetTcpTable2和GetExtendedUdpTable(GetExte...'
license: 版权归原作者所有
content_hash: sha256:675d45f5c87b195030b76e33b5c895c8d162d8721264eaa6f892494f77c5ed86
---

> **原文标题**：使用Win32 API获取当前活动TCP/UDP连接端口对应进程信息
> **作者 / 博客**：Flanker（[Flanker Sky](https://blog.flanker017.me/)）
> **原文链接**：<https://blog.flanker017.me/%E4%BD%BF%E7%94%A8win32-api%E8%8E%B7%E5%8F%96%E5%BD%93%E5%89%8D%E6%B4%BB%E5%8A%A8tcpudp%E8%BF%9E%E6%8E%A5%E7%AB%AF%E5%8F%A3%E5%AF%B9%E5%BA%94%E8%BF%9B%E7%A8%8B%E4%BF%A1%E6%81%AF>
> **发布日期**：2011-10-09 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

闲的蛋疼，写的小程序，首先感谢Sakura的帮助~
参考文献地址：GetTcpTable2的[MSDN](http://msdn.microsoft.com/en-us/library/windows/desktop/bb408406(v=vs.85).aspx)说明，其中的例子很详细，GetExtendedXXXTable虽然函数调用方式不一样但拿到的连接信息调用方式是一样的。
主要使用的API: GetTcpTable2和GetExtendedUdpTable(GetExtendedTcpTable)

```cpp
#include
#include
#include
#include
#pragma comment(lib, "iphlpapi.lib")
#pragma comment(lib, "ws2_32.lib")
typedef unsigned int uint;
typedef QMultimap INFOMAP;
#define MALLOC(x) HeapAlloc(GetProcessHeap(), 0, (x))
#define FREE(x) HeapFree(GetProcessHeap(), 0, (x))
bool GetProcessPort(INFOMAP& portmap)
{
	portmap.clear();
	PMIB_TCPTABLE2 pTcpTable;
	ULONG ulSize = 0;
	DWORD dwRetVal = 0;
	char szLocalAddr[128];
	char szRemoteAddr[128];
	struct in_addr IpAddr;
	int i;
	pTcpTable = (MIB_TCPTABLE2 *) MALLOC(sizeof (MIB_TCPTABLE2));
	if (pTcpTable == NULL) {
		status=("Error allocating memoryn");
		return false;
	}
	ulSize = sizeof (MIB_TCPTABLE);
	// Make an initial call to GetTcpTable2 to
	// get the necessary size into the ulSize variable
	if ((dwRetVal = GetTcpTable2(pTcpTable, &ulSize, TRUE)) ==
		ERROR_INSUFFICIENT_BUFFER) {
			FREE(pTcpTable);
			pTcpTable = (MIB_TCPTABLE2 *) MALLOC(ulSize);
			if (pTcpTable == NULL) {
				status=("Error allocating memoryn");
				return false;
			}
	}
	// Make a second call to GetTcpTable2 to get
	// the actual data we require
	if ((dwRetVal = GetTcpTable2(pTcpTable, &ulSize, TRUE)) == NO_ERROR) {
		printf("tNumber of entries: %dn", (int) pTcpTable->dwNumEntries);
		for (i = 0; i < (int) pTcpTable->dwNumEntries; i++) {
			uint portnum = ntohs((u_short)pTcpTable->table[i].dwLocalPort);
			uint pid = pTcpTable->table[i].dwOwningPid;
			portmap.insert(portnum,pid);
		}
	} else {
		status=QString("tGetTcpTable2 failed with %1n").arg(dwRetVal);
		FREE(pTcpTable);
		return false;
	}
	if (pTcpTable != NULL) {
		FREE(pTcpTable);
		pTcpTable = NULL;
	}
	MIB_UDPTABLE_OWNER_PID* pUdpTable;
	pUdpTable = (MIB_UDPTABLE_OWNER_PID *) MALLOC(sizeof (MIB_UDPTABLE_OWNER_PID));
	if (pUdpTable == NULL) {
		status=("Error allocating memoryn");
		return false;
	}
	ulSize = sizeof (MIB_UDPTABLE_OWNER_PID);
	if ((dwRetVal = GetExtendedUdpTable(pUdpTable, &ulSize, false,AF_INET,UDP_TABLE_OWNER_PID,0)) ==
		ERROR_INSUFFICIENT_BUFFER) {
			FREE(pUdpTable);
			pUdpTable = (MIB_UDPTABLE_OWNER_PID *) MALLOC(ulSize);
			if (pUdpTable == NULL) {
				status=("Error allocating memoryn");
				return false;
			}
	}
	if ((dwRetVal = GetExtendedUdpTable(pUdpTable, &ulSize, false,AF_INET,UDP_TABLE_OWNER_PID,0)) == NO_ERROR) {
		printf("tNumber of entries: %dn", (int) pUdpTable->dwNumEntries);
		for (i = 0; i < (int) pUdpTable->dwNumEntries; i++) {
			uint portnum = ntohs((u_short)pUdpTable->table[i].dwLocalPort);
			uint pid = pUdpTable->table[i].dwOwningPid;
			portmap.insert(portnum,pid);
		}
	} else {
		status=QString("tGetTcpTable2 failed with %1n").arg(dwRetVal);
		FREE(pUdpTable);
		return false;
	}
	if (pUdpTable != NULL) {
		FREE(pUdpTable);
		pUdpTable = NULL;
	}
	return true;
}
```

最终的进程pid<->端口信息存储在portmap这个multimap里面。（我用的QT做GUI，当然QMultimap可以换成其他任何map）
关于GetExtendedXXXTable需要注意的是，这个函数有不同的table参数可以传入，根据你想获得什么样的扩展信息，其他的和GetTcpTable2基本一致。

### Share this:

- [Click to share on Twitter (Opens in new window)](https://blog.flanker017.me/%e4%bd%bf%e7%94%a8win32-api%e8%8e%b7%e5%8f%96%e5%bd%93%e5%89%8d%e6%b4%bb%e5%8a%a8tcpudp%e8%bf%9e%e6%8e%a5%e7%ab%af%e5%8f%a3%e5%af%b9%e5%ba%94%e8%bf%9b%e7%a8%8b%e4%bf%a1%e6%81%af/?share=twitter "Click to share on Twitter")
- [Click to share on Facebook (Opens in new window)](https://blog.flanker017.me/%e4%bd%bf%e7%94%a8win32-api%e8%8e%b7%e5%8f%96%e5%bd%93%e5%89%8d%e6%b4%bb%e5%8a%a8tcpudp%e8%bf%9e%e6%8e%a5%e7%ab%af%e5%8f%a3%e5%af%b9%e5%ba%94%e8%bf%9b%e7%a8%8b%e4%bf%a1%e6%81%af/?share=facebook "Click to share on Facebook")
