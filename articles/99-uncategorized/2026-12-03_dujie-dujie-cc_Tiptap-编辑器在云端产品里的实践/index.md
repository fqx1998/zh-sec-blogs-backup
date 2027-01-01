---
title: Tiptap 编辑器在云端产品里的实践
author: dujie (dujie.cc)
blog_name: 渡劫博客
blog_url: https://blog.dujie.cc/
source_url: https://blog.dujie.cc/post/72.html
published_at: '2026-12-03'
archived_at: '2027-01-01'
category: 99-uncategorized
tags:
- ' Cloudflare'
- ' Tiptap'
- ' 编辑器'
- ' 前端'
summary: Tiptap 编辑器在云端产品里怎么落地，Monaco 和 Tiptap 怎么分工，useEditor 的 SSR 开关、扩展拼装、图片上传的 MIME 白名单，以及防抖自动保存、blob URL 拦截和 generation
  版本号的真实写法。
license: 版权归原作者所有（原站含禁止转载声明）
content_hash: sha256:aecbd262390b5212e718d58e2a09f60d5a0c8eb71c8d8078c685fc3c573f19fb
---

> **原文标题**：Tiptap 编辑器在云端产品里的实践
> **作者 / 博客**：dujie (dujie.cc)（[渡劫博客](https://blog.dujie.cc/)）
> **原文链接**：<https://blog.dujie.cc/post/72.html>
> **发布日期**：2026-12-03 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

[返回文章列表](/posts)[实战](/category/%25E5%25AE%259E%25E6%2588%2598)

![](./images/01.webp)

渡劫·2026年12月3日·5 分钟

Tiptap 编辑器在云端产品里怎么落地，Monaco 和 Tiptap 怎么分工，useEditor 的 SSR 开关、扩展拼装、图片上传的 MIME 白名单，以及防抖自动保存、blob URL 拦截和 generation 版本号的真实写法。

[![Tiptap 编辑器在云端产品里的实践](./images/02.webp)](https://media.dujie.cc/covers/2026v3/cover-072.webp)

约 1,500 字5 分钟

云端产品里，编辑器是最容易做歪的一块。渡劫code 用 Monaco，博客后台写文章用的是 Tiptap，两套东西都跑在浏览器里，坑完全不一样。Tiptap 看着只是个富文本框，真接进产品，图片上传、自动保存、SSR 水合、扩展隔离，每一样都能磨掉几天。这篇讲博客后台跑通的那套写法，代码都来自真实源码。

## 两个产品，两种编辑器

渡劫code 是云端 IDE，编辑器用 Monaco，VS Code 同款内核。它操作的是文件和目录，浏览器里没有真磁盘，所有文件先落在虚拟文件系统上。命令也得过一道虚拟 Shell，只认 `ls`、`cat`、`echo`、`cd`、`mkdir`、`pwd`、`touch` 这几个白名单，路径被限制在项目根里，`..` 越界直接拒掉。

TypeScript

```
const ALLOWED = new Set(['ls', 'cat', 'echo', 'cd', 'mkdir', 'pwd', 'touch']);
function safePath(root: string, input: string): string | null {
  const p = normalize(join(root, input));
  return p.startsWith(root) ? p : null;
}
```

博客后台干的是另一件事。写文章要的是段落、标题、图片、表格、公式，产物是一份 `JSONContent`，直接存进 D1 的 `content_json` 字段。Tiptap 基于 ProseMirror，文档本来就是 JSON，和这个字段正好对上。把代码编辑器那套搬过来写文章，或者反过来拿富文本去改代码，两边都会别扭。选型别偷懒，按内容形态分。

## 编辑器本体就一个 useEditor

真正包住编辑器的东西很短。`useEditor` 接进扩展和内容，三个回调把生命周期交给上层，外层用 `memo` 挡掉无关重渲染。

TSX

```
const editor = useEditor({
  extensions,
  content,
  editable,
  onCreate: ({ editor: currentEditor }) => {
    onCreated?.(currentEditor);
  },
  onUpdate: ({ editor: currentEditor }) => {
    onUpdate?.(currentEditor);
  },
  onDestroy: () => {
    onCreated?.(null);
  },
  editorProps: {
    attributes: {
      class: cn(
        "prose dark:prose-invert prose-base max-w-none! fuwari-custom-md focus:outline-none min-h-[500px]",
        !editable && "min-h-0",
        contentClassName,
      ),
    },
  },
  immediatelyRender: false,
});
```

`immediatelyRender: false` 这一行是 SSR 项目里的保命设置。服务端不抢先渲染编辑器，等到浏览器里再挂，水合对不上号的那类报错就绕开了。工具栏和浮层只在 `editable` 为真时才挂，只读的历史版本页面走同一套 `EditorContent`，只是不带这些控件。

浮层那层也不轻。选中文字有气泡菜单，表格有专门的菜单和尺寸选择器，链接有悬停卡片和编辑弹层，公式有独立的输入弹层。这些都挂在 `EditorOverlays` 里，和正文编辑区分开。它们共用一个 `editor` 实例，命令直接打到 ProseMirror 的事务上，不需要各自维护一份文档状态。

## 扩展是一块块拼出来的

扩展列表决定了编辑器会什么。项目里先按 schema 生成一组基础扩展，再把功能一项项接上去。

TypeScript

```
export const extensions = [
  ...editorSchema,
  Placeholder.configure({
    placeholder: m.editor_content_placeholder(),
    emptyEditorClass: "is-editor-empty",
  }),
  ImageUpload.configure({
    onUpload: handleImageUpload,
    onError: (error) => {
      toast.error(m.editor_image_upload_failed(), {
        description: error.message || m.editor_action_unknown_error(),
      });
    },
  }),
  ImagePlaceholder,
  FileHandler.configure({
    allowedMimeTypes: ALLOWED_IMAGE_MIME_TYPES,
    onDrop: handleFileDrop,
    onPaste: handleFilePaste,
  }),
  SlashMenu,
  LinkEditing,
  MarkdownPaste.configure({
    onLocalImages: (count) => {
      toast.warning(m.editor_markdown_paste_local_images({ count }));
    },
  }),
];
```

图片这一路卡得最严。拖进来和粘贴进来的文件，先过一遍白名单，只有白名单里的类型才会调上传命令。

TypeScript

```
const ALLOWED_IMAGE_MIME_TYPES = [
  "image/png",
  "image/jpeg",
  "image/jpg",
  "image/gif",
  "image/webp",
];

function handleFileDrop(editor: TiptapEditor, files: Array<File>, pos: number) {
  files.forEach((file) => {
    if (ALLOWED_IMAGE_MIME_TYPES.includes(file.type)) {
      editor.commands.uploadImage(file, pos);
    }
  });
}
```

上传走 `orpcClient.media.upload`，拿到服务端返回的 URL、宽高再塞回文档。粘贴 Markdown 时，正文里的本地图片路径没法上传，`MarkdownPaste` 会弹一条警告把数量报出来，让用户自己补，总比悄悄塞个坏链接进去强。

这个白名单不是我拍脑袋定的，是拿数字把嘴上的要求落了地。提示词那篇我写过，形容词对模型没用，得换成数字和禁止项。编辑器里也一样，`allowedMimeTypes` 给死，比在文档里写一句"支持常见图片格式"管用得多。

## 自动保存比编辑器本身磨人

写文章最怕草稿丢。自动保存的防抖默认 1500 毫秒，正文和元数据分开判断脏没脏。

TypeScript

```
const content = getContentRef.current();
if (contentHasBlobUrl(content)) {
  assignStatus("PENDING");
  return "blocked";
}
```

`contentHasBlobUrl` 这道闸是关键。图片还在本地 blob 阶段就触发保存，一个临时 URL 会被写进文章里，过几天就成死链。所以宁可把状态挂成 `PENDING`，也不让这种内容落库。

保存过程里还有个 `generationRef`。每保存一次就把版本号加一，在途请求回来时发现版本号变了，结果直接丢掉，免得旧内容覆盖新内容。发布前调 `flush`，最多重试五次，每次都先等在途请求落地，还脏就再存一轮。标题、摘要、slug、标签这些元数据单独做快照比较，正文另用 `contentEpoch` 记版本，哪一边变了都能触发保存。

## 踩坑记录

这块吃的亏，跟提示词那篇是同一类。我一开始图省事，想让 AI 直接改整个编辑器组件，结果它顺手把上传逻辑和工具栏都重写了一遍，改一个按钮尺寸带出一堆新毛病。后来规矩定死，提示词里写清变更边界，只动某一个扩展，其他逻辑一行不碰，返工才停住。

还有一条是模型能力的边界。约束写得再细，它也可能只是听进去了，没真的把对象池、白名单这类东西写进代码。扩展拆分之后，审查范围能缩到一个文件里，肉眼扫一遍就知道有没有落地。这比指望一次生成就直接能用靠谱。

## 唠到这儿

富文本编辑器难的地方从来不在敲出第一个输入框，在于接进产品之后的那些边角。上传要拦、草稿要存、SSR 要绕、扩展要拆开。Tiptap 把这些口子都留好了，剩下的是自己一个个接稳。想看跑起来的样子，cone.dujie.cc 打开就是编辑器，博客后台那套也从同一个仓库出。

✿

感谢阅读，希望这篇记录对你有用。

[# Cloudflare](/tag/Cloudflare)[# Tiptap](/tag/Tiptap)[# 编辑器](/tag/%25E7%25BC%2596%25E8%25BE%2591%25E5%2599%25A8)[# 前端](/tag/%25E5%2589%258D%25E7%25AB%25AF)
