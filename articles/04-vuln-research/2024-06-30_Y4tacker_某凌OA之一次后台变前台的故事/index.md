---
title: 某凌OA之一次后台变前台的故事
author: Y4tacker
blog_name: Y4tacker:Hacking The World!
blog_url: https://y4tacker.github.io/
source_url: https://y4tacker.github.io/2024/06/30/year/2024/6/%E6%9F%90%E5%87%8COA%E4%B9%8B%E4%B8%80%E6%AC%A1%E5%90%8E%E5%8F%B0%E5%8F%98%E5%89%8D%E5%8F%B0%E7%9A%84%E6%95%85%E4%BA%8B
published_at: '2024-06-30'
archived_at: '2027-01-02'
category: 04-vuln-research
tags:
- Java
- OA
summary: 前言​ 在某凌的后台功能中，无论是sysUiExtend还是sysUiComponent，都可以使用getThemeInfo完成WebShell的上传。至于这个点如何利用就不再细说了，网上已经有很多带POC的漏洞复现帖了，同时针对权限绕过，对于前者是配合了/api端点完成了权限检查的Bypass(这个看看配置即可)，对...
license: 版权归原作者所有
content_hash: sha256:7c44132b751af1055c1922043363b70dc2a9ba074aee20cf1d6cc7bc25d2948d
---

> **原文标题**：某凌OA之一次后台变前台的故事
> **作者 / 博客**：Y4tacker（[Y4tacker:Hacking The World!](https://y4tacker.github.io/)）
> **原文链接**：<https://y4tacker.github.io/2024/06/30/year/2024/6/%E6%9F%90%E5%87%8COA%E4%B9%8B%E4%B8%80%E6%AC%A1%E5%90%8E%E5%8F%B0%E5%8F%98%E5%89%8D%E5%8F%B0%E7%9A%84%E6%95%85%E4%BA%8B>
> **发布日期**：2024-06-30 ｜ **归档日期**：2027-01-02
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

## 前言

​ 在某凌的后台功能中，无论是`sysUiExtend`还是`sysUiComponent`，都可以使用`getThemeInfo`完成WebShell的上传。至于这个点如何利用就不再细说了，网上已经有很多带POC的漏洞复现帖了，同时针对权限绕过，对于前者是配合了`/api`端点完成了权限检查的Bypass(这个看看配置即可)，对于后者，则是由新版本引入的功能。据不准确猜测大概是V16之后有的，至于为什么直接访问可以不经过鉴权在后文也会简单讲到，另外在文末也会介绍一种新的利用姿势，避免在对抗流量设备时因为严格限制拦截`getThemeInfo`的调用导致束手无策。

## 为什么突然变成了前台

​ 这个其实非常好理解，简单提一下即可，我们直接看desgin.xml中对于权限的配置部分，漏洞路由为`/sys/ui/sys_ui_component/sysUiComponent.do`，可以看到在下面的配置当中并没有对端点`/sys_ui_component`做权限的配置，猜测应该是来源开发的疏忽，同时由于这个类是新引入的，所以如果在老一点的系统，是没有这个类的，这点在看代码的时候需要注意下

```xml
<?xml version="1.0" encoding="UTF-8"?>
<configs
	xmlns="http://www.example.org/design-config"
	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
	xsi:schemaLocation="http://www.example.org/design-config ../../design.xsd ">
	<module
		messageKey="sys-ui:module.sys.ui"
		urlPrefix="/sys/ui/"
		defaultValidator="true">
		<request
			path="index.jsp*"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;SYSROLE_SYSADMIN)" />
		<request
			path="tools.jsp*"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;SYSROLE_SYSADMIN)" />
		<request
			path="tree.jsp*"
			defaultValidator="roleValidator(role=SYSROLE_USER)" />
		<request
			path="help/font/**"
			defaultValidator="roleValidator(role=SYSROLE_USER)" />
		<request
			path="help/component/**"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;ROLE_SYSPORTAL_BASE_SETTING)" />
		<request
			path="help/**"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;ROLE_SYSPORTAL_EXT_SETTING)" />
		<request
			path="demo/**"
			defaultValidator="roleValidator(role=SYSROLE_USER)" />
		<request
			path="jsp/**"
			defaultValidator="roleValidator(role=SYSROLE_USER)" />
		<request
			path="sys_ui_logo/**"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;SYSROLE_SYSADMIN)" />
		<request
			path="sys_ui_extend/**"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;ROLE_SYSPORTAL_EXT_SETTING)" />
		<request
			path="sys_ui_tool/**"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;SYSROLE_SYSADMIN)" />
		<request
			path="sys_ui_config/**"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;SYSROLE_SYSADMIN)" />
		<request
			path="sys_ui_qrcode/**"
			defaultValidator="roleValidator(role=SYSROLE_USER)" />
		<request
			path="/sys_ui_compress/sysUiCompress.do*"
			defaultValidator="roleValidator(role=SYSROLE_ADMIN;SYSROLE_SYSADMIN)"/>
	</module>
</configs>
```

## getThemeInfo调用被拦截怎么破

​ 我们知道一些流量设备对于拦截的策略比较严格，特别是在hvv期间，为了防止被攻击会更容易使用一些更严格的规则，那假设我们对于`getThemeInfo`的调用被拦截了怎么办，最容易想到的思路就是尝试去寻找其他的利用，以`com.landray.kmss.sys.ui.actions.SysUiComponentAction#replaceExtend`为例，这里接收两个非空参数`extendId`和`folderName`

```java
public void replaceExtend(ActionMapping mapping, ActionForm form, HttpServletRequest request, HttpServletResponse response) throws Exception {
    response.setCharacterEncoding("UTF-8");
    if (UserOperHelper.allowLogOper("Base_UrlParam", (String)null)) {
        UserOperHelper.setModelNameAndModelDesc((String)null, ResourceUtil.getString("sys-admin:home.nav.sysAdmin") + "(" + ResourceUtil.getString("sys-ui:ui.extend.replace") + ")");
    }

    String extendId = request.getParameter("extendId");
    String folderName = request.getParameter("folderName");
    if (StringUtil.isNotNull(extendId) && StringUtil.isNotNull(folderName)) {
        try {
            boolean bool = this.getSysUiComponentService().replaceExtend(request);
            response.getWriter().print(bool ? "1" : "2");
        } catch (Exception var8) {
            this.logger.error("替换部件包失败：", var8);
            response.getWriter().print("0");
        }
    } else {
        response.getWriter().print("0");
    }

}
```

继续往下看，再往下一层调用的是`com.landray.kmss.sys.ui.service.SysUiComponentService#replaceExtend`，在这里可以看到首先会删除`extendId`对应的目录，如果对应目录存在则删除并返回`true`

```java
public boolean replaceExtend(HttpServletRequest request) throws Exception {
    String extendId = request.getParameter("extendId");
    String folderName = request.getParameter("folderName");
    boolean bool = this.deleteExtendDirectory(extendId);
    if (bool) {
        this.saveExtend(extendId, folderName);
    }

    return bool;
}

public boolean deleteExtendDirectory(String extendId) throws Exception {
    boolean bool = false;
    if (StringUtil.isNotNull(extendId)) {
        File extendFolder = new File(PluginConfigLocationsUtil.getWebContentPath() + "/sys/portal/template/ui_component/" + extendId);
        if (extendFolder.exists()) {
            File file = new File(ResourceUtil.KMSS_RESOURCE_PATH + "/ui_component/" + extendId);
            FileUtils.deleteQuietly(file);
            FileUtils.deleteDirectory(extendFolder);
            SysFileLocationUtil.getFileService().deleteFile("/ui_component/" + extendId + ".zip");
            bool = true;
            ResourceCacheListener.updateResourceCache();
        }
    }

    return bool;
}
```

接下来我们重点看`com.landray.kmss.sys.ui.service.SysUiComponentService#saveExtend`，可以看到配合路径穿越能够复制任意目录到指定位置

```java
// com.landray.kmss.sys.ui.service.SysUiComponentService#saveExtend
public void saveExtend(String extendId, String folderName) throws Exception {
    String folderPath = System.getProperty("java.io.tmpdir");
    if (!folderPath.endsWith("/") && !folderPath.endsWith("\\")) {
        folderPath = folderPath + "/";
    }

    folderPath = folderPath + folderName;
    File extendFolder = new File(ConfigLocationsUtil.getWebContentPath() + "/sys/portal/template/ui_component/" + extendId);
    File resourcePath = new File(ResourceUtil.KMSS_RESOURCE_PATH + "/ui_component/" + extendId);
    File sourcePath = new File(folderPath);
    FileUtils.copyDirectory(sourcePath, resourcePath);
    FileUtils.copyDirectory(sourcePath, extendFolder);
    SysFileLocationUtil.getFileService().writeOFolder(folderPath, "/ui_component/", extendId + ".zip", "/ui_component/", (Map)null);
    ResourceCacheListener.updateResourceCache();
}

// org.apache.commons.io.FileUtils#copyDirectory(File, File)
public static void copyDirectory(File srcDir, File destDir) throws IOException {
    copyDirectory(srcDir, destDir, true);
}

public static void copyDirectory(File srcDir, File destDir, boolean preserveFileDate) throws IOException {
    copyDirectory(srcDir, destDir, (FileFilter)null, preserveFileDate);
}

public static void copyDirectory(File srcDir, File destDir, FileFilter filter) throws IOException {
    copyDirectory(srcDir, destDir, filter, true);
}

public static void copyDirectory(File srcDir, File destDir, FileFilter filter, boolean preserveFileDate) throws IOException {
    checkFileRequirements(srcDir, destDir);
    if (!srcDir.isDirectory()) {
        throw new IOException("Source '" + srcDir + "' exists but is not a directory");
    } else if (srcDir.getCanonicalPath().equals(destDir.getCanonicalPath())) {
        throw new IOException("Source '" + srcDir + "' and destination '" + destDir + "' are the same");
    } else {
        List<String> exclusionList = null;
        if (destDir.getCanonicalPath().startsWith(srcDir.getCanonicalPath())) {
            File[] srcFiles = filter == null ? srcDir.listFiles() : srcDir.listFiles(filter);
            if (srcFiles != null && srcFiles.length > 0) {
                exclusionList = new ArrayList(srcFiles.length);
                File[] arr$ = srcFiles;
                int len$ = srcFiles.length;

                for(int i$ = 0; i$ < len$; ++i$) {
                    File srcFile = arr$[i$];
                    File copiedFile = new File(destDir, srcFile.getName());
                    exclusionList.add(copiedFile.getCanonicalPath());
                }
            }
        }

        doCopyDirectory(srcDir, destDir, filter, preserveFileDate, exclusionList);
    }
}

// com.landray.kmss.sys.filestore.location.server.service.spring.SysFileServerProxyServiceImpl#writeOFolder
public void writeOFolder(String folderPath, String relativePath, String zipName, String zipRelativePath, Map<String, String> exParams) throws Exception {
    this.checkBeforeWriteFolder(folderPath, relativePath);
    if (!relativePath.endsWith("/")) {
        relativePath = relativePath + "/";
    }

    if (zipName.lastIndexOf(".") != -1) {
        zipName = zipName.substring(0, zipName.lastIndexOf("."));
    }

    File folder = new File(folderPath);
    String targetFullPath = this.getTargetPath(relativePath) + zipName;
    File targetFolder = new File(targetFullPath);
    if (StringUtils.equals(folder.getCanonicalPath(), targetFolder.getCanonicalPath())) {
        throw new RuntimeException("源路径和目标路径不能相同");
    } else {
        if (targetFolder.exists()) {
            if (!targetFolder.isDirectory()) {
                throw new RuntimeException(targetFullPath + " 目标路径不是文件夹");
            }
        } else if (!targetFolder.mkdirs() && !targetFolder.isDirectory()) {
            throw new RuntimeException(targetFullPath + " 目标路径创建失败");
        }

        if (!targetFolder.canWrite()) {
            throw new IOException(targetFullPath + " 目标路径没有写入权限");
        } else {
            FileUtils.copyDirectory(folder, targetFolder);
        }
    }
}
```

因此我们很容易想到我们的老朋友，在`/ekp/sys/common`下面的几个老朋友，之前他们所在的路径都是需要鉴权的，而利用这个漏洞我们便可以将其移动到不需要鉴权的位置，对应配置中的静态资源或者匿名路径所在的位置即可

![image-20240630232704502](./images/01.webp)

POC就不直接发了，分享思路为主
