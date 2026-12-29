---
title: WindowsAPI编程核心技术-传输技术
author: Monoceros406
blog_name: The Blog of Monoceros406
blog_url: https://monoceros406.github.io/
source_url: https://monoceros406.github.io/2024/04/24/WindowsAPI%E7%BC%96%E7%A8%8B%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF-%E4%BC%A0%E8%BE%93%E6%8A%80%E6%9C%AF
published_at: '2024-04-24'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- Win内核安全
summary: WindowsAPI编程核心技术-传输技术TCPSocket分配个套接字。 12345678SOCKET WAAPI Socket( _In_ int af, //指定地址族规范 _In_ int type, //套接字类型
  _In_ int protocol //协议)//成功返回引用新套接字的描述符 否则返回INV...
license: 版权归原作者所有
content_hash: sha256:7ca3c97491dec8d9a63a0c3d17630834fca0853fa86605f14787c83917952ee2
---

> **原文标题**：WindowsAPI编程核心技术-传输技术
> **作者 / 博客**：Monoceros406（[The Blog of Monoceros406](https://monoceros406.github.io/)）
> **原文链接**：<https://monoceros406.github.io/2024/04/24/WindowsAPI%E7%BC%96%E7%A8%8B%E6%A0%B8%E5%BF%83%E6%8A%80%E6%9C%AF-%E4%BC%A0%E8%BE%93%E6%8A%80%E6%9C%AF>
> **发布日期**：2024-04-24 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## TCP

### Socket

分配个套接字。

```c++
SOCKET WAAPI Socket(
    _In_ int af,
    //指定地址族规范
    _In_ int type,
    //套接字类型
    _In_ int protocol
    //协议
)//成功返回引用新套接字的描述符 否则返回INVALID_SOCKET并通过WSAGetLastError来获取错误代码
```

### bind

本地地址与套接字绑定。

```c++
int bind(
    _In_ SOCKET s,
    //标识未绑定套接字的描述符
    _In_ const struct sockaddr* name,
    //sockaddr结构分配给绑定的套接字
    _In_ int namelen
    //值的长度
)//成功返回0 否则SOCKET_ERROR
```

### htons

将整数变量从主机字节序转为网络字节序。

```c++
u_short WSAAPI htons(
    _In_ u_short hostshort
    //主机字节序
)//网络字节序
```

### inet_addr

点分十进制IP转换为长整数。

```c++
unsigned long inet_addr(
    _In_ const char* cp
)
```

### listen

将套接字置于正在监听传入连接的状态。

```c++
int listen(
    _In_ SOCKET s,
    _In_ int backlog
    //指定待连接队列的最大长度
)//成功0 否则SOCKET_ERROR
```

### accept

在套接字上尝试连接。

```c++
SOCKET accept(
    _In_ SOCKET s,
    _Out_ struct sockaddr* addr,
    _Inout_ int* addrlen
)
```

### send

在套接字上尝试发送数据。

```c++
int send(
    _In_ SOCKET s,
    _In_ const char* buf,
    //要发送的数据缓冲区
    _In_ int len,
    //长度
    _In_ int flags
    //调用方式 一般0
)
```

### recv

从连接的或无连接的套接字接收数据。

```c++
int recv(
    _In_ SOCKET s,
    _Out_ char* buf,
    _In_ int len,
    _In_ int flags
)
```

### 例子

服务端：

```c++
#pragma comment(lib,"ws2_32.lib")
SOCKET g_ServerSocket=NULL,g_ClientSocket=NULL;
VOID CALLBACK RecvThreadProc(VOID) {
    sockaddr_in addr = { 0 };
    int iLen = sizeof(addr);
    g_ClientSocket = ::accept(g_ServerSocket, (sockaddr*)(&addr), &iLen);
    char szBuf[MAX_PATH] = { 0 };
    while (TRUE) {
        int iRet = ::recv(g_ClientSocket, szBuf, MAX_PATH, 0);
        if (0 >= iRet)
            continue;
        printf("%s\n", szBuf);
    };
    return;
};
BOOL SocketBindAndListen(char* lpszIp, int iPort) {
    WSADATA wsaData = { 0 };
    ::WSAStartup(MAKEWORD(2, 2), &wsaData);
    g_ServerSocket = ::socket(AF_INET, SOCK_STREAM, 0);
    if (INVALID_SOCKET == g_ServerSocket)
        return FALSE;
    sockaddr_in addr;
    addr.sin_family = AF_INET;
    addr.sin_port = ::htons(iPort);
    addr.sin_addr.S_un.S_addr = ::inet_addr(lpszIp);
    if (0 != ::bind(g_ServerSocket, (sockaddr*)(&addr), sizeof(addr)))
        return FALSE;
    if (0 != ::listen(g_ServerSocket, 1))
        return FALSE;
    ::CreateThread(NULL, NULL, (LPTHREAD_START_ROUTINE)RecvThreadProc, NULL, NULL, NULL);
    return TRUE;
};
VOID SendMsg(char* pszSend) { //接受连接请求后发送信息并关闭套接字
    ::send(g_ClientSocket, pszSend, (1 + ::lstrlen((LPCWSTR)pszSend)), 0);
    printf("%s\n", pszSend);
    ::closesocket(g_ClientSocket);
    ::closesocket(g_ServerSocket);
    ::WSACleanup();
    return;
};
```

客户端：

```c++
#pragma comment(lib,"ws2_32.lib")
SOCKET g_ServerSocket=NULL,g_ClientSocket=NULL;
VOID CALLBACK RecvThreadProc(VOID) {
    char szBuf[MAX_PATH] = { 0 };
    while (TRUE) {
        int iRet = ::recv(g_ClientSocket, szBuf, MAX_PATH, 0);
        if (0 >= iRet)
            continue;
        printf(szBuf);
    };
    return;
};
BOOL SocketBindAndListen(char* lpszIp, int iPort) {
    WSADATA wsaData = { 0 };
    ::WSAStartup(MAKEWORD(2, 2), &wsaData);
    g_ServerSocket = ::socket(AF_INET, SOCK_STREAM, 0);
    if (INVALID_SOCKET == g_ServerSocket)
        return FALSE;
    sockaddr_in addr;
    addr.sin_family = AF_INET;
    addr.sin_port = ::htons(iPort);
    addr.sin_addr.S_un.S_addr = ::inet_addr(lpszIp);
    if (0 != ::connect(g_ClientSocket, (sockaddr*)(&addr), sizeof(addr)))
        return FALSE;
    ::CreateThread(NULL, NULL, (LPTHREAD_START_ROUTINE)RecvThreadProc, NULL, NULL, NULL);
    return TRUE;
};
VOID SendMsg(char* pszSend) {
    ::send(g_ClientSocket, pszSend, (1 + ::lstrlen((LPCWSTR)pszSend)), 0);
    ::closesocket(g_ClientSocket);
    ::closesocket(g_ServerSocket);
    ::WSACleanup();
    return;
};
```

## UDP

### sendto

发送。

```c++
int sendto(
    _In_ SOCKET s,
    _In_ const char* buf,
    //要发送的缓冲区
    _In_ int len,
    //缓冲区大小
    _In_ int flags,
    _In_ const struct sockaddr* to,
    _In_ int tolen
)//成功返回发送的总字节数 否则SOCKET_ERROR
```

### recvfrom

接收数据。

```c++
int recvfrom(
    _In_ SOCKET s,
    _Out_ char* buf,
    //传入数据缓冲区
    _In_ int len,
    _In_ int flags,
    _Out_ struct sockaddr* from,
    _Inout_opt_ int* fromlen
)//成功返回接受字节数 连接正常关闭返回0 否则返回SOCKET_ERROR
```

### 例子

```c++
#pragma comment(lib,"ws2_32.lib")
SOCKET g_sock = NULL;
BOOL Bind(char* lpszIp, int iPort) {
    WSADATA wsaData = { 0 };
    ::WSAStartup(MAKEWORD(2, 2), &wsaData);
    g_sock = ::socket(AF_INET, SOCK_STREAM, 0);
    if (INVALID_SOCKET == g_sock)
        return FALSE;
    sockaddr_in addr = { 0 };
    addr.sin_family = AF_INET;
    addr.sin_port = ::htons(iPort);
    addr.sin_addr.S_un.S_addr = ::inet_addr(lpszIp);
    if (0 != ::connect(g_sock, (sockaddr*)(&addr), sizeof(addr)))
        return FALSE;
    ::CreateThread(NULL, NULL, (LPTHREAD_START_ROUTINE)RecvThreadProc, NULL, NULL, NULL);
    return TRUE;
};
VOID SendMsg(char* lpszText,char* lpszIp,int iPort) {
    sockaddr_in addr = { 0 };
    addr.sin_family = AF_INET;
    addr.sin_port = ::htons(iPort);
    addr.sin_addr.S_un.S_addr = ::inet_addr(lpszIp);
    ::sendto(g_sock, lpszText, (1 + ::lstrlen(lpszText)), 0, (sockaddr*)(&addr), sizeof(addr));
    return;
};
VOID CALLBACK RecvThreadProc(VOID) {
    char szBuf[MAX_PATH] = { 0 };
    while (TRUE) {
        sockaddr_in addr = { 0 };
        int iLen = sizeof(addr);
        ::recvfrom(g_sock, szBuf, MAX_PATH, 0, (sockaddr*)(&addr), &iLen);
        printf("%s\n", szBuf);
    };
    return;
};
```

## FTP

### InternetOpen

初始化一个应用程序。

```c++
HINTERNET WINAPI InternetOpen(
    _In_ LPCTSTR lpszAgent,
    //调用WinInet的应用程序或实体名
    _In_ DWORD dwAccessType,
    //访问类型 枚举值
    _In_ LPCTSTR lpszProxyName,
    //代理服务器名
    _In_ LPCTSTR lpszProxyBypass,
       //可选列表的主机名
    _In_ DWORD dwFlags
    //选项
)//成功返回句柄 失败NULL
```

### InternetConnect

建立互联网连接。

```c++
HINTERNET WINAPI InternetConnect(
    HINTERNET hInternet,
    LPCTSTR lpszServerName,
    //连接的主机名和IP
    INTERNET_PORT nServerPort,
    //端口
    LPCTSTR lpszUserName,
    LPCTSTR lpszPassword,
    DWORD dwService,
    //服务类型
    DWORD dwFlags,
    DWORD dwContext
)//成功非0 失败0且需要InternetCloseHandle释放
```

### FtpOpenFile

访问FTP远程服务器上远程文件，可读写。

```c++
HINTERNET WINAPI FtpOpenFile(
    _In_ HINTERNET hConnect,
    _In_ LPCTSTR lpszFileName,
    //要访问的文件名
    _In_ DWORD dwAccess,
    //文件访问 读写二选一
    _In_ DWORD dwFlags,
    _In_ DWORD_PTR dwContext
)//成功句柄 失败NULL
```

### InternetWriteFile

远程写。

```c++
BOOL WINAPI InternetWriteFile(
    _In_ HINTERNET hFile,
    _Out_ LPVOID lpBuffer,
    //缓冲区指针
    _In_ DWORD dwNumberOfBytesToRead,
    //写入数据字节量
    _Out_ LPDWORD lpdwNumberOfBytesRead
    //接收写入字节量
)//成功TRUE 失败FALSE
```

### InternetReadFile

```c++
BOOL WINAPI InternetReadFile(
    _In_ HINTERNET hFile,
    _Out_ LPVOID lpBuffer,
    //缓冲区
    _In_ DWORD dwNumberOfBytesToRead,
    //欲读取的字节量
    _Out_ LPDWORD lpdwNumberOfBytesRead
    //实际读取字节量
) //成功TRUE 失败FALSE
```

### 例子

```c++
#include <WinInet.h>
#pragma comment(lib,"ws2_32.lib")
BOOL Ftp_UrlCrack(PWCHAR pszUrl, PWCHAR pszScheme, PWCHAR pszHostName, PWCHAR pszUserName, PWCHAR pszPassword, PWCHAR pszUrlPath, PWCHAR pszExtraInfo, DWORD dwBufferSize) {
    BOOL bRet = FALSE;
    URL_COMPONENTS uc = { 0 };
    ::RtlZeroMemory(&uc, sizeof(uc));
    ::RtlZeroMemory(pszScheme, dwBufferSize);
    ::RtlZeroMemory(pszHostName, dwBufferSize);
    ::RtlZeroMemory(pszUserName, dwBufferSize);
    ::RtlZeroMemory(pszPassword, dwBufferSize);
    ::RtlZeroMemory(pszUrlPath, dwBufferSize);
    ::RtlZeroMemory(pszExtraInfo, dwBufferSize);
    uc.dwStructSize = sizeof(uc);
    uc.dwSchemeLength = dwBufferSize - 1;
    uc.dwHostNameLength = dwBufferSize - 1;
    uc.dwUserNameLength = dwBufferSize - 1;
    uc.dwPasswordLength = dwBufferSize - 1;
    uc.dwUrlPathLength = dwBufferSize - 1;
    uc.dwExtraInfoLength = dwBufferSize - 1;
    uc.lpszScheme = pszScheme;
    uc.lpszHostName = pszHostName;
    uc.lpszUserName = pszUserName;
    uc.lpszPassword = pszPassword;
    uc.lpszUrlPath = pszUrlPath;
    uc.lpszExtraInfo = pszExtraInfo;
    bRet = ::InternetCrackUrl(pszUrl, 0, 0, &uc);
    return bRet;
};
BOOL Ftp_SaveToFile(PWCHAR pszFileName, PBYTE pData, DWORD dwDataSize) {
    HANDLE hFile = ::CreateFile(pszFileName, GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_ARCHIVE, NULL);
    if (INVALID_HANDLE_VALUE == hFile)
        return FALSE;
    DWORD dwRet = 0;
    ::WriteFile(hFile, pData, dwDataSize, &dwRet, NULL);
    ::CloseHandle(hFile);
    return TRUE;
};
BOOL FTPDownload(PWCHAR pszDownloadUrl, PBYTE* ppDownloadData, PDWORD pdwDownloadDataSize) {
    WCHAR szScheme[MAX_PATH] = { 0 };
    WCHAR szHostName[MAX_PATH] = { 0 };
    WCHAR szUserName[MAX_PATH] = { 0 };
    WCHAR szPassword[MAX_PATH] = { 0 };
    WCHAR szUrlPath[MAX_PATH] = { 0 };
    WCHAR szExtraInfo[MAX_PATH] = { 0 };
    ::RtlZeroMemory(szScheme, MAX_PATH);
    ::RtlZeroMemory(szHostName, MAX_PATH);
    ::RtlZeroMemory(szUserName, MAX_PATH);
    ::RtlZeroMemory(szPassword, MAX_PATH);
    ::RtlZeroMemory(szUrlPath, MAX_PATH);
    ::RtlZeroMemory(szExtraInfo, MAX_PATH);
    if (FALSE == Ftp_UrlCrack(pszDownloadUrl, szScheme, szHostName, szUserName, szPassword, szUrlPath, szExtraInfo, MAX_PATH))
        return FALSE;
    if (0 < ::lstrlen(szExtraInfo))
        ::lstrcat(szUrlPath, szExtraInfo);
    HINTERNET hInternet = NULL;
    HINTERNET hConnect = NULL;
    HINTERNET hFTPFile = NULL;
    PBYTE pDownloadData = NULL;
    DWORD dwDownloadDataSize = 0;
    DWORD dwBufferSize = 4096;
    PBYTE pBuf = NULL;
    DWORD dwBytesReturn = 0;
    DWORD dwOffset = 0;
    BOOL bRet = FALSE;
    do {
        hInternet = ::InternetOpen(L"WinInet Ftp Download V1.0", INTERNET_OPEN_TYPE_PRECONFIG, NULL, NULL, 0);
        if (NULL == hInternet)
            break;
        hConnect = ::InternetConnect(hInternet, szHostName, INTERNET_INVALID_PORT_NUMBER, szUserName, szPassword, INTERNET_SERVICE_FTP, INTERNET_FLAG_PASSIVE, 0);
        if (NULL == hConnect)
            break;
        hFTPFile = ::FtpOpenFile(hConnect, szUrlPath, GENERIC_READ, FTP_TRANSFER_TYPE_BINARY | INTERNET_FLAG_RELOAD, NULL);
        if (NULL == hFTPFile)
            break;
        dwDownloadDataSize = ::FtpGetFileSize(hFTPFile, NULL);
        pDownloadData = new BYTE[dwDownloadDataSize];
        if (NULL == pDownloadData)
            break;
        ::RtlZeroMemory(pDownloadData, dwDownloadDataSize);
        pBuf = new BYTE[dwBufferSize];
        if (NULL == pBuf)
            break;
        ::RtlZeroMemory(pBuf, dwBufferSize);
        do {
            bRet = ::InternetReadFile(hFTPFile, pBuf, dwBufferSize, &dwBytesReturn);
            if (FALSE == bRet)
                break;
            ::RtlCopyMemory((pDownloadData + dwOffset), pBuf, dwBytesReturn);
            dwOffset = dwOffset + dwBytesReturn;
        } while (dwDownloadDataSize > dwOffset);
    } while (FALSE);
    if (FALSE == bRet){
        delete[]pDownloadData;
        pDownloadData = NULL;
        dwDownloadDataSize = 0;
    }
    *ppDownloadData = pDownloadData;
    *pdwDownloadDataSize = dwDownloadDataSize;
    if (NULL != pBuf){
        delete[]pBuf;
        pBuf = NULL;
    }
    if (NULL != hFTPFile)
        ::InternetCloseHandle(hFTPFile);
    if (NULL != hConnect)
        ::InternetCloseHandle(hConnect);
    if (NULL != hInternet)
        ::InternetCloseHandle(hInternet);
    return bRet;
};
BOOL FTPUpload(PWCHAR pszUploadUrl, PBYTE pUploadData, DWORD dwUploadDataSize) {
    WCHAR szScheme[MAX_PATH] = { 0 };
    WCHAR szHostName[MAX_PATH] = { 0 };
    WCHAR szUserName[MAX_PATH] = { 0 };
    WCHAR szPassword[MAX_PATH] = { 0 };
    WCHAR szUrlPath[MAX_PATH] = { 0 };
    WCHAR szExtraInfo[MAX_PATH] = { 0 };
    ::RtlZeroMemory(szScheme, MAX_PATH);
    ::RtlZeroMemory(szHostName, MAX_PATH);
    ::RtlZeroMemory(szUserName, MAX_PATH);
    ::RtlZeroMemory(szPassword, MAX_PATH);
    ::RtlZeroMemory(szUrlPath, MAX_PATH);
    ::RtlZeroMemory(szExtraInfo, MAX_PATH);
    if (FALSE == Ftp_UrlCrack(pszUploadUrl, szScheme, szHostName, szUserName, szPassword, szUrlPath, szExtraInfo, MAX_PATH))
        return FALSE;
    if (0 < ::lstrlen(szExtraInfo))
        ::lstrcat(szUrlPath, szExtraInfo);
    HINTERNET hInternet = NULL;
    HINTERNET hConnect = NULL;
    HINTERNET hFTPFile = NULL;
    DWORD dwBytesReturn = 0;
    BOOL bRet = FALSE;
    do {
        hInternet = ::InternetOpen(L"WinInet Ftp Upload V1.0", INTERNET_OPEN_TYPE_PRECONFIG, NULL, NULL, 0);
        if (NULL == hInternet)
            break;
        hConnect = ::InternetConnect(hInternet, szHostName, INTERNET_INVALID_PORT_NUMBER, szUserName, szPassword, INTERNET_SERVICE_FTP, INTERNET_FLAG_PASSIVE, 0);
        if (NULL == hConnect)
            break;
        hFTPFile = ::FtpOpenFile(hConnect, szUrlPath, GENERIC_WRITE, FTP_TRANSFER_TYPE_BINARY | INTERNET_FLAG_RELOAD, NULL);
        if (NULL == hFTPFile)
            break;
        bRet = ::InternetWriteFile(hFTPFile, pUploadData, dwUploadDataSize, &dwBytesReturn);
        if (FALSE == bRet)
            break;
    } while (FALSE);
    if (NULL != hFTPFile)
        ::InternetCloseHandle(hFTPFile);
    if (NULL != hConnect)
        ::InternetCloseHandle(hConnect);
    if (NULL != hInternet)
        ::InternetCloseHandle(hInternet);
    return bRet;
};
```

## HTTP

### HttpOpenRequest

创建一个HTTP请求句柄。

```c++
HINTERNET HttpOpenRequest(
    _In_ HINTERNET hConnect,
    _In_ LPCTSTR lpszVerb,
    //请求需要用的动词
    _In_ LPCTSTR lpszObjectName,
    _In_ LPCTSTR lpszVersion,
    _In_ LPCTSTR lpszReferer,
    _In_ LPCTSTR* lplpszAcceptTypes,
    _In_ DWORD dwFlags,
    _In_ DWORD_PTR dwContext
)//成功句柄 否则NULL
```

### HttpSendRequestEx

指定请求发送到HTTP服务器。

```c++
BOOL HttpSendRequestEx(
    _In_ HINTERNET hRequest,
    _In_ LPINTERNET_BUFFERS lpBuffersIn,
    _Out_ LPINTERNET_BUFFERS lpBuffersOut,
    _In_ DWORD dwFlags,
    _In_ DWORD_PTR dwContext
)//成功TRUE 失败FALSE
```

### HttpQueryInfo

查询HTTP请求信息。

```c++
BOOL WINAPI HttpQueryInfo(
    _In_ HINTERNET hRequest,
    _In_ DWORD dwInfoLevel,
    _Inout_ LPVOID lpBuffer,
    //接收信息的缓冲区
    _Inout_ LPDWORD lpdwBufferLength,
    //缓冲区长度值
    _Inout_ LPDWORD lpdwIndex
)//成功TRUE 失败FALSE
```

### 例子

```c++
#include <WinInet.h>
#pragma comment(lib,"ws2_32.lib")
using namespace std;
BOOL Http_UrlCrack(PWCHAR pszUrl, PWCHAR pszScheme, PWCHAR pszHostName, PWCHAR pszUserName, PWCHAR pszPassword, PWCHAR pszUrlPath, PWCHAR pszExtraInfo, DWORD dwBufferSize) {
    BOOL bRet = FALSE;
    URL_COMPONENTS uc = { 0 };
    ::RtlZeroMemory(&uc, sizeof(uc));
    ::RtlZeroMemory(pszScheme, dwBufferSize);
    ::RtlZeroMemory(pszHostName, dwBufferSize);
    ::RtlZeroMemory(pszUserName, dwBufferSize);
    ::RtlZeroMemory(pszPassword, dwBufferSize);
    ::RtlZeroMemory(pszUrlPath, dwBufferSize);
    ::RtlZeroMemory(pszExtraInfo, dwBufferSize);
    uc.dwStructSize = sizeof(uc);
    uc.dwSchemeLength = dwBufferSize - 1;
    uc.dwHostNameLength = dwBufferSize - 1;
    uc.dwUserNameLength = dwBufferSize - 1;
    uc.dwPasswordLength = dwBufferSize - 1;
    uc.dwUrlPathLength = dwBufferSize - 1;
    uc.dwExtraInfoLength = dwBufferSize - 1;
    uc.lpszScheme = pszScheme;
    uc.lpszHostName = pszHostName;
    uc.lpszUserName = pszUserName;
    uc.lpszPassword = pszPassword;
    uc.lpszUrlPath = pszUrlPath;
    uc.lpszExtraInfo = pszExtraInfo;
    bRet = ::InternetCrackUrl(pszUrl, 0, 0, &uc);
    return bRet;
};
BOOL Ftp_SaveToFile(PWCHAR pszFileName, PBYTE pData, DWORD dwDataSize) {
    HANDLE hFile = ::CreateFile(pszFileName, GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, CREATE_ALWAYS, FILE_ATTRIBUTE_ARCHIVE, NULL);
    if (INVALID_HANDLE_VALUE == hFile)
        return FALSE;
    DWORD dwRet = 0;
    ::WriteFile(hFile, pData, dwDataSize, &dwRet, NULL);
    ::CloseHandle(hFile);
    return TRUE;
};
BOOL Http_GetContentLength(char* pResponseHeader, PDWORD pdwContentLength) {// 从Content-Length获取数据长度
    int i = 0;
    char szContentLength[MAX_PATH] = { 0 };
    DWORD dwContentLength = 0;
    char szSubStr[] = "Content-Length: ";
    ::RtlZeroMemory(szContentLength, MAX_PATH);
    char* p = ::strstr(pResponseHeader, szSubStr);
    if (NULL == p)
        return FALSE;
    p = p + ::lstrlen((LPCWSTR)szSubStr);
    while (('0' <= *p) && ('9' >= *p)) {
        szContentLength[i] = *p;
        p++;
        i++;
    };
    dwContentLength = ::atoi(szContentLength);
    *pdwContentLength = dwContentLength;
    return TRUE;
};
BOOL Http_Download(PWCHAR pszDownloadUrl, BYTE** ppDownloadData, DWORD* pdwDownloadDataSize) {
    WCHAR szScheme[MAX_PATH] = { 0 };
    WCHAR szHostName[MAX_PATH] = { 0 };
    WCHAR szUserName[MAX_PATH] = { 0 };
    WCHAR szPassword[MAX_PATH] = { 0 };
    WCHAR szUrlPath[MAX_PATH] = { 0 };
    WCHAR szExtraInfo[MAX_PATH] = { 0 };
    ::RtlZeroMemory(szScheme, MAX_PATH);
    ::RtlZeroMemory(szHostName, MAX_PATH);
    ::RtlZeroMemory(szUserName, MAX_PATH);
    ::RtlZeroMemory(szPassword, MAX_PATH);
    ::RtlZeroMemory(szUrlPath, MAX_PATH);
    ::RtlZeroMemory(szExtraInfo, MAX_PATH);
    if (FALSE == Http_UrlCrack(pszDownloadUrl, szScheme, szHostName, szUserName, szPassword, szUrlPath, szExtraInfo, MAX_PATH))
        return FALSE;
    HINTERNET hInternet = NULL;
    HINTERNET hConnect = NULL;
    HINTERNET hRequest = NULL;
    DWORD dwOpenRequestFlags = 0;
    BOOL bRet = FALSE;
    unsigned char* pResponseHeaderIInfo = NULL;
    DWORD dwResponseHeaderIInfoSize = 2048;
    PBYTE pBuf = NULL;
    DWORD dwBufSize = 64 * 1024;
    PBYTE pDownloadData = NULL;
    DWORD dwDownloadDataSize = 0;
    DWORD dwRet = 0;
    DWORD dwOffset = 0;
    do {
        hInternet = ::InternetOpen(L"WinInetGet/0.1", INTERNET_OPEN_TYPE_PRECONFIG, NULL, NULL, 0);
        if (NULL == hInternet)
            break;
        hConnect = ::InternetConnect(hInternet, szHostName, INTERNET_DEFAULT_HTTP_PORT, szUserName, szPassword, INTERNET_SERVICE_HTTP, 0, 0);
        if (NULL == hConnect)
            break;
        dwOpenRequestFlags = INTERNET_FLAG_IGNORE_REDIRECT_TO_HTTP |
            INTERNET_FLAG_KEEP_CONNECTION |
            INTERNET_FLAG_NO_AUTH |
            INTERNET_FLAG_NO_COOKIES |
            INTERNET_FLAG_NO_UI |
            INTERNET_FLAG_RELOAD;
        if (0 < ::lstrlen(szExtraInfo))
            ::lstrcat(szUrlPath, szExtraInfo);
        hRequest = ::HttpOpenRequest(hConnect, L"GET", szUrlPath, NULL, NULL, NULL, dwOpenRequestFlags, 0);
        if (NULL == hRequest)
            break;
        bRet = ::HttpSendRequest(hRequest, NULL, 0, NULL, 0);
        if (FALSE == bRet)
            break;
        pResponseHeaderIInfo = new unsigned char[dwResponseHeaderIInfoSize];
        if (NULL == pResponseHeaderIInfo)
            break;
        ::RtlZeroMemory(pResponseHeaderIInfo, dwResponseHeaderIInfoSize);
        bRet = ::HttpQueryInfo(hRequest, HTTP_QUERY_RAW_HEADERS_CRLF, pResponseHeaderIInfo, &dwResponseHeaderIInfoSize, NULL);
        if (FALSE == bRet)
            break;
        printf("[HTTP_Download_ResponseHeaderIInfo]\n\n%s\n\n", pResponseHeaderIInfo);
        bRet = Http_GetContentLength((char*)pResponseHeaderIInfo, &dwDownloadDataSize);
        if (FALSE == bRet)
            break;
        pBuf = new BYTE[dwBufSize];
        if (NULL == pBuf)
            break;
        pDownloadData = new BYTE[dwDownloadDataSize];
        if (NULL == pDownloadData)
            break;
        ::RtlZeroMemory(pDownloadData, dwDownloadDataSize);
        do {
            ::RtlZeroMemory(pBuf, dwBufSize);
            bRet = ::InternetReadFile(hRequest, pBuf, dwBufSize, &dwRet);
            if (FALSE == bRet)
                break;
            ::RtlCopyMemory((pDownloadData + dwOffset), pBuf, dwRet);
            dwOffset = dwOffset + dwRet;
        } while (dwDownloadDataSize > dwOffset);
        *ppDownloadData = pDownloadData;
        *pdwDownloadDataSize = dwDownloadDataSize;
    } while (FALSE);
    if (NULL != pBuf) {
        delete[]pBuf;
        pBuf = NULL;
    };
    if (NULL != pResponseHeaderIInfo) {
        delete[]pResponseHeaderIInfo;
        pResponseHeaderIInfo = NULL;
    };
    if (NULL != hRequest) {
        ::InternetCloseHandle(hRequest);
        hRequest = NULL;
    };
    if (NULL != hConnect) {
        ::InternetCloseHandle(hConnect);
        hConnect = NULL;
    };
    if (NULL != hInternet) {
        ::InternetCloseHandle(hInternet);
        hInternet = NULL;
    };
    return bRet;
};
BOOL Http_Upload(PWCHAR pszUploadUrl, BYTE* pUploadData, DWORD dwUploadDataSize){
    WCHAR szScheme[MAX_PATH] = { 0 };
    WCHAR szHostName[MAX_PATH] = { 0 };
    WCHAR szUserName[MAX_PATH] = { 0 };
    WCHAR szPassword[MAX_PATH] = { 0 };
    WCHAR szUrlPath[MAX_PATH] = { 0 };
    WCHAR szExtraInfo[MAX_PATH] = { 0 };
    ::RtlZeroMemory(szScheme, MAX_PATH);
    ::RtlZeroMemory(szHostName, MAX_PATH);
    ::RtlZeroMemory(szUserName, MAX_PATH);
    ::RtlZeroMemory(szPassword, MAX_PATH);
    ::RtlZeroMemory(szUrlPath, MAX_PATH);
    ::RtlZeroMemory(szExtraInfo, MAX_PATH);
    if (FALSE == Http_UrlCrack(pszUploadUrl, szScheme, szHostName, szUserName, szPassword, szUrlPath, szExtraInfo, MAX_PATH))
        return FALSE;
    HINTERNET hInternet = NULL;
    HINTERNET hConnect = NULL;
    HINTERNET hRequest = NULL;
    DWORD dwOpenRequestFlags = 0;
    BOOL bRet = FALSE;
    DWORD dwRet = 0;
    unsigned char* pResponseHeaderIInfo = NULL;
    DWORD dwResponseHeaderIInfoSize = 2048;
    PBYTE pBuf = NULL;
    DWORD dwBufSize = 64 * 1024;
    PBYTE pResponseBodyData = NULL;
    DWORD dwResponseBodyDataSize = 0;
    DWORD dwOffset = 0;
    DWORD dwPostDataSize = dwUploadDataSize;
    INTERNET_BUFFERS internetBuffers = { 0 };
    do{
        hInternet = ::InternetOpen(L"WinInetPost/0.1", INTERNET_OPEN_TYPE_PRECONFIG, NULL, NULL, 0);
        if (NULL == hInternet)
            break;
        hConnect = ::InternetConnect(hInternet, szHostName, INTERNET_DEFAULT_HTTP_PORT, szUserName, szPassword, INTERNET_SERVICE_HTTP, 0, 0);
        if (NULL == hConnect)
            break;
        dwOpenRequestFlags = INTERNET_FLAG_IGNORE_REDIRECT_TO_HTTP |
            INTERNET_FLAG_KEEP_CONNECTION |
            INTERNET_FLAG_NO_AUTH |
            INTERNET_FLAG_NO_COOKIES |
            INTERNET_FLAG_NO_UI |
            INTERNET_FLAG_RELOAD;
        if (0 < ::lstrlen(szExtraInfo))
            ::lstrcat(szUrlPath, szExtraInfo);
        hRequest = ::HttpOpenRequest(hConnect, L"POST", szUrlPath, NULL, NULL, NULL, dwOpenRequestFlags, 0);
        if (NULL == hRequest)
            break;
        ::RtlZeroMemory(&internetBuffers, sizeof(internetBuffers));
        internetBuffers.dwStructSize = sizeof(internetBuffers);
        internetBuffers.dwBufferTotal = dwPostDataSize;
        bRet = ::HttpSendRequestEx(hRequest, &internetBuffers, NULL, 0, 0);
        if (FALSE == bRet)
            break;
        bRet = ::InternetWriteFile(hRequest, pUploadData, dwUploadDataSize, &dwRet);
        if (FALSE == bRet)
            break;
        bRet = ::HttpEndRequest(hRequest, NULL, 0, 0);
        if (FALSE == bRet)
            break;
        pResponseHeaderIInfo = new unsigned char[dwResponseHeaderIInfoSize];
        if (NULL == pResponseHeaderIInfo)
            break;
        ::RtlZeroMemory(pResponseHeaderIInfo, dwResponseHeaderIInfoSize);
        bRet = ::HttpQueryInfo(hRequest, HTTP_QUERY_RAW_HEADERS_CRLF, pResponseHeaderIInfo, &dwResponseHeaderIInfoSize, NULL);
        if (FALSE == bRet)
            break;
        printf("[HTTP_Upload_ResponseHeaderIInfo]\n\n%s\n\n", pResponseHeaderIInfo);
        bRet = Http_GetContentLength((char*)pResponseHeaderIInfo, &dwResponseBodyDataSize);
        if (FALSE == bRet)
            break;
        pBuf = new BYTE[dwBufSize];
        if (NULL == pBuf)
            break;
        pResponseBodyData = new BYTE[dwResponseBodyDataSize];
        if (NULL == pResponseBodyData)
            break;
        ::RtlZeroMemory(pResponseBodyData, dwResponseBodyDataSize);
        do{
            ::RtlZeroMemory(pBuf, dwBufSize);
            bRet = ::InternetReadFile(hRequest, pBuf, dwBufSize, &dwRet);
            if (FALSE == bRet)
                break;
            ::RtlCopyMemory((pResponseBodyData + dwOffset), pBuf, dwRet);
            dwOffset = dwOffset + dwRet;
        } while (dwResponseBodyDataSize > dwOffset);
    } while (FALSE);
    if (NULL != pResponseBodyData) {
        delete[]pResponseBodyData;
        pResponseBodyData = NULL;
    };
    if (NULL != pBuf) {
        delete[]pBuf;
        pBuf = NULL;
    };
    if (NULL != pResponseHeaderIInfo) {
        delete[]pResponseHeaderIInfo;
        pResponseHeaderIInfo = NULL;
    };
    if (NULL != hRequest) {
        ::InternetCloseHandle(hRequest);
        hRequest = NULL;
    };
    if (NULL != hConnect) {
        ::InternetCloseHandle(hConnect);
        hConnect = NULL;
    };
    if (NULL != hInternet) {
        ::InternetCloseHandle(hInternet);
        hInternet = NULL;
    };
    return bRet;
};
```

## HTTPS

跟HTTP差不多，不讲了。

```c++
#include <WinInet.h>
#pragma comment(lib,"ws2_32.lib")
using namespace std;
BOOL Http_UrlCrack(PWCHAR pszUrl, PWCHAR pszScheme, PWCHAR pszHostName, PWCHAR pszUserName, PWCHAR pszPassword, PWCHAR pszUrlPath, PWCHAR pszExtraInfo, DWORD dwBufferSize) {
    BOOL bRet = FALSE;
    URL_COMPONENTS uc = { 0 };
    ::RtlZeroMemory(&uc, sizeof(uc));
    ::RtlZeroMemory(pszScheme, dwBufferSize);
    ::RtlZeroMemory(pszHostName, dwBufferSize);
    ::RtlZeroMemory(pszUserName, dwBufferSize);
    ::RtlZeroMemory(pszPassword, dwBufferSize);
    ::RtlZeroMemory(pszUrlPath, dwBufferSize);
    ::RtlZeroMemory(pszExtraInfo, dwBufferSize);
    uc.dwStructSize = sizeof(uc);
    uc.dwSchemeLength = dwBufferSize - 1;
    uc.dwHostNameLength = dwBufferSize - 1;
    uc.dwUserNameLength = dwBufferSize - 1;
    uc.dwPasswordLength = dwBufferSize - 1;
    uc.dwUrlPathLength = dwBufferSize - 1;
    uc.dwExtraInfoLength = dwBufferSize - 1;
    uc.lpszScheme = pszScheme;
    uc.lpszHostName = pszHostName;
    uc.lpszUserName = pszUserName;
    uc.lpszPassword = pszPassword;
    uc.lpszUrlPath = pszUrlPath;
    uc.lpszExtraInfo = pszExtraInfo;
    bRet = ::InternetCrackUrl(pszUrl, 0, 0, &uc);
    return bRet;
};
BOOL Http_GetContentLength(char* pResponseHeader, PDWORD pdwContentLength) {// 从Content-Length获取数据长度
    int i = 0;
    char szContentLength[MAX_PATH] = { 0 };
    DWORD dwContentLength = 0;
    char szSubStr[] = "Content-Length: ";
    ::RtlZeroMemory(szContentLength, MAX_PATH);
    char* p = ::strstr(pResponseHeader, szSubStr);
    if (NULL == p)
        return FALSE;
    p = p + ::lstrlen((LPCWSTR)szSubStr);
    while (('0' <= *p) && ('9' >= *p)) {
        szContentLength[i] = *p;
        p++;
        i++;
    };
    dwContentLength = ::atoi(szContentLength);
    *pdwContentLength = dwContentLength;
    return TRUE;
};
BOOL Http_Download(PWCHAR pszDownloadUrl, BYTE** ppDownloadData, DWORD* pdwDownloadDataSize) {
    WCHAR szScheme[MAX_PATH] = { 0 };
    WCHAR szHostName[MAX_PATH] = { 0 };
    WCHAR szUserName[MAX_PATH] = { 0 };
    WCHAR szPassword[MAX_PATH] = { 0 };
    WCHAR szUrlPath[MAX_PATH] = { 0 };
    WCHAR szExtraInfo[MAX_PATH] = { 0 };
    ::RtlZeroMemory(szScheme, MAX_PATH);
    ::RtlZeroMemory(szHostName, MAX_PATH);
    ::RtlZeroMemory(szUserName, MAX_PATH);
    ::RtlZeroMemory(szPassword, MAX_PATH);
    ::RtlZeroMemory(szUrlPath, MAX_PATH);
    ::RtlZeroMemory(szExtraInfo, MAX_PATH);
    if (FALSE == Http_UrlCrack(pszDownloadUrl, szScheme, szHostName, szUserName, szPassword, szUrlPath, szExtraInfo, MAX_PATH))
        return FALSE;
    HINTERNET hInternet = NULL;
    HINTERNET hConnect = NULL;
    HINTERNET hRequest = NULL;
    DWORD dwOpenRequestFlags = 0;
    BOOL bRet = FALSE;
    unsigned char* pResponseHeaderIInfo = NULL;
    DWORD dwResponseHeaderIInfoSize = 2048;
    PBYTE pBuf = NULL;
    DWORD dwBufSize = 64 * 1024;
    PBYTE pDownloadData = NULL;
    DWORD dwDownloadDataSize = 0;
    DWORD dwRet = 0;
    DWORD dwOffset = 0;
    do {
        hInternet = ::InternetOpen(L"WinInetGet/0.1", INTERNET_OPEN_TYPE_PRECONFIG, NULL, NULL, 0);
        if (NULL == hInternet)
            break;
        hConnect = ::InternetConnect(hInternet, szHostName, INTERNET_DEFAULT_HTTPS_PORT, szUserName, szPassword, INTERNET_SERVICE_HTTP, 0, 0);
        if (NULL == hConnect)
            break;
        dwOpenRequestFlags = INTERNET_FLAG_IGNORE_REDIRECT_TO_HTTP |
            INTERNET_FLAG_KEEP_CONNECTION |
            INTERNET_FLAG_NO_AUTH |
            INTERNET_FLAG_NO_COOKIES |
            INTERNET_FLAG_NO_UI |
            INTERNET_FLAG_RELOAD |
            INTERNET_FLAG_SECURE |
            INTERNET_FLAG_IGNORE_CERT_CN_INVALID; //忽略无效证书
        if (0 < ::lstrlen(szExtraInfo))
            ::lstrcat(szUrlPath, szExtraInfo);
        hRequest = ::HttpOpenRequest(hConnect, L"GET", szUrlPath, NULL, NULL, NULL, dwOpenRequestFlags, 0);
        if (NULL == hRequest)
            break;
        DWORD dwFlags = dwFlags | SECURITY_FLAG_IGNORE_UNKNOWN_CA; //忽略未知CA
        ::InternetSetOption(hRequest, INTERNET_OPTION_SECURITY_FLAGS,&dwFlags, sizeof(dwFlags));
        bRet = ::HttpSendRequest(hRequest, NULL, 0, NULL, 0);
        if (FALSE == bRet)
            break;
        pResponseHeaderIInfo = new unsigned char[dwResponseHeaderIInfoSize];
        if (NULL == pResponseHeaderIInfo)
            break;
        ::RtlZeroMemory(pResponseHeaderIInfo, dwResponseHeaderIInfoSize);
        bRet = ::HttpQueryInfo(hRequest, HTTP_QUERY_RAW_HEADERS_CRLF, pResponseHeaderIInfo, &dwResponseHeaderIInfoSize, NULL);
        if (FALSE == bRet)
            break;
        printf("[HTTP_Download_ResponseHeaderIInfo]\n\n%s\n\n", pResponseHeaderIInfo);
        bRet = Http_GetContentLength((char*)pResponseHeaderIInfo, &dwDownloadDataSize);
        if (FALSE == bRet)
            break;
        pBuf = new BYTE[dwBufSize];
        if (NULL == pBuf)
            break;
        pDownloadData = new BYTE[dwDownloadDataSize];
        if (NULL == pDownloadData)
            break;
        ::RtlZeroMemory(pDownloadData, dwDownloadDataSize);
        do {
            ::RtlZeroMemory(pBuf, dwBufSize);
            bRet = ::InternetReadFile(hRequest, pBuf, dwBufSize, &dwRet);
            if (FALSE == bRet)
                break;
            ::RtlCopyMemory((pDownloadData + dwOffset), pBuf, dwRet);
            dwOffset = dwOffset + dwRet;
        } while (dwDownloadDataSize > dwOffset);
        *ppDownloadData = pDownloadData;
        *pdwDownloadDataSize = dwDownloadDataSize;
    } while (FALSE);
    if (NULL != pBuf) {
        delete[]pBuf;
        pBuf = NULL;
    };
    if (NULL != pResponseHeaderIInfo) {
        delete[]pResponseHeaderIInfo;
        pResponseHeaderIInfo = NULL;
    };
    if (NULL != hRequest) {
        ::InternetCloseHandle(hRequest);
        hRequest = NULL;
    };
    if (NULL != hConnect) {
        ::InternetCloseHandle(hConnect);
        hConnect = NULL;
    };
    if (NULL != hInternet) {
        ::InternetCloseHandle(hInternet);
        hInternet = NULL;
    };
    return bRet;
};
BOOL Http_Upload(PWCHAR pszUploadUrl, BYTE* pUploadData, DWORD dwUploadDataSize) {
    WCHAR szScheme[MAX_PATH] = { 0 };
    WCHAR szHostName[MAX_PATH] = { 0 };
    WCHAR szUserName[MAX_PATH] = { 0 };
    WCHAR szPassword[MAX_PATH] = { 0 };
    WCHAR szUrlPath[MAX_PATH] = { 0 };
    WCHAR szExtraInfo[MAX_PATH] = { 0 };
    ::RtlZeroMemory(szScheme, MAX_PATH);
    ::RtlZeroMemory(szHostName, MAX_PATH);
    ::RtlZeroMemory(szUserName, MAX_PATH);
    ::RtlZeroMemory(szPassword, MAX_PATH);
    ::RtlZeroMemory(szUrlPath, MAX_PATH);
    ::RtlZeroMemory(szExtraInfo, MAX_PATH);
    if (FALSE == Http_UrlCrack(pszUploadUrl, szScheme, szHostName, szUserName, szPassword, szUrlPath, szExtraInfo, MAX_PATH))
        return FALSE;
    HINTERNET hInternet = NULL;
    HINTERNET hConnect = NULL;
    HINTERNET hRequest = NULL;
    DWORD dwOpenRequestFlags = 0;
    BOOL bRet = FALSE;
    DWORD dwRet = 0;
    unsigned char* pResponseHeaderIInfo = NULL;
    DWORD dwResponseHeaderIInfoSize = 2048;
    PBYTE pBuf = NULL;
    DWORD dwBufSize = 64 * 1024;
    PBYTE pResponseBodyData = NULL;
    DWORD dwResponseBodyDataSize = 0;
    DWORD dwOffset = 0;
    DWORD dwPostDataSize = dwUploadDataSize;
    INTERNET_BUFFERS internetBuffers = { 0 };
    do {
        hInternet = ::InternetOpen(L"WinInetPost/0.1", INTERNET_OPEN_TYPE_PRECONFIG, NULL, NULL, 0);
        if (NULL == hInternet)
            break;
        hConnect = ::InternetConnect(hInternet, szHostName, INTERNET_DEFAULT_HTTPS_PORT, szUserName, szPassword, INTERNET_SERVICE_HTTP, 0, 0);
        if (NULL == hConnect)
            break;
        dwOpenRequestFlags = INTERNET_FLAG_IGNORE_REDIRECT_TO_HTTP |
            INTERNET_FLAG_KEEP_CONNECTION |
            INTERNET_FLAG_NO_AUTH |
            INTERNET_FLAG_NO_COOKIES |
            INTERNET_FLAG_NO_UI |
            INTERNET_FLAG_RELOAD |
            INTERNET_FLAG_SECURE |
            INTERNET_FLAG_IGNORE_CERT_CN_INVALID;
        if (0 < ::lstrlen(szExtraInfo))
            ::lstrcat(szUrlPath, szExtraInfo);
        hRequest = ::HttpOpenRequest(hConnect, L"POST", szUrlPath, NULL, NULL, NULL, dwOpenRequestFlags, 0);
        if (NULL == hRequest)
            break;
        ::RtlZeroMemory(&internetBuffers, sizeof(internetBuffers));
        internetBuffers.dwStructSize = sizeof(internetBuffers);
        internetBuffers.dwBufferTotal = dwPostDataSize;
        DWORD dwFlags = dwFlags | SECURITY_FLAG_IGNORE_UNKNOWN_CA;
        ::InternetSetOption(hRequest, INTERNET_OPTION_SECURITY_FLAGS,&dwFlags, sizeof(dwFlags));
        bRet = ::HttpSendRequestEx(hRequest, &internetBuffers, NULL, 0, 0);
        if (FALSE == bRet)
            break;
        bRet = ::InternetWriteFile(hRequest, pUploadData, dwUploadDataSize, &dwRet);
        if (FALSE == bRet)
            break;
        bRet = ::HttpEndRequest(hRequest, NULL, 0, 0);
        if (FALSE == bRet)
            break;
        pResponseHeaderIInfo = new unsigned char[dwResponseHeaderIInfoSize];
        if (NULL == pResponseHeaderIInfo)
            break;
        ::RtlZeroMemory(pResponseHeaderIInfo, dwResponseHeaderIInfoSize);
        bRet = ::HttpQueryInfo(hRequest, HTTP_QUERY_RAW_HEADERS_CRLF, pResponseHeaderIInfo, &dwResponseHeaderIInfoSize, NULL);
        if (FALSE == bRet)
            break;
        printf("[HTTP_Upload_ResponseHeaderIInfo]\n\n%s\n\n", pResponseHeaderIInfo);
        bRet = Http_GetContentLength((char*)pResponseHeaderIInfo, &dwResponseBodyDataSize);
        if (FALSE == bRet)
            break;
        pBuf = new BYTE[dwBufSize];
        if (NULL == pBuf)
            break;
        pResponseBodyData = new BYTE[dwResponseBodyDataSize];
        if (NULL == pResponseBodyData)
            break;
        ::RtlZeroMemory(pResponseBodyData, dwResponseBodyDataSize);
        do {
            ::RtlZeroMemory(pBuf, dwBufSize);
            bRet = ::InternetReadFile(hRequest, pBuf, dwBufSize, &dwRet);
            if (FALSE == bRet)
                break;
            ::RtlCopyMemory((pResponseBodyData + dwOffset), pBuf, dwRet);
            dwOffset = dwOffset + dwRet;
        } while (dwResponseBodyDataSize > dwOffset);
    } while (FALSE);
    if (NULL != pResponseBodyData) {
        delete[]pResponseBodyData;
        pResponseBodyData = NULL;
    };
    if (NULL != pBuf) {
        delete[]pBuf;
        pBuf = NULL;
    };
    if (NULL != pResponseHeaderIInfo) {
        delete[]pResponseHeaderIInfo;
        pResponseHeaderIInfo = NULL;
    };
    if (NULL != hRequest) {
        ::InternetCloseHandle(hRequest);
        hRequest = NULL;
    };
    if (NULL != hConnect) {
        ::InternetCloseHandle(hConnect);
        hConnect = NULL;
    };
    if (NULL != hInternet) {
        ::InternetCloseHandle(hInternet);
        hInternet = NULL;
    };
    return bRet;
};
```
