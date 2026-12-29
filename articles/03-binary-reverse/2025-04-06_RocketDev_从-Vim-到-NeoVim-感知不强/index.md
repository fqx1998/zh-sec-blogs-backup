---
title: 从 Vim 到 NeoVim：感知不强
author: RocketDev
blog_name: RocketDevlog
blog_url: https://rocketma.dev/
source_url: https://rocketma.dev/2025/04/06/neovimSetup
published_at: '2025-04-06'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- CTF
- pwn
- non-ctf
summary: Explore pwn blogs from here
license: 版权归原作者所有
content_hash: sha256:13da344491ad010a87e62e1b1a0817cec7de247c02cb48ee8f716f3336407fd3
---

> **原文标题**：从 Vim 到 NeoVim：感知不强
> **作者 / 博客**：RocketDev（[RocketDevlog](https://rocketma.dev/)）
> **原文链接**：<https://rocketma.dev/2025/04/06/neovimSetup>
> **发布日期**：2025-04-06 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Vim原来的功能固然很强大，但是总有人说，现在是时候把Vim换成新时代的NeoVim了。
话虽如此，但是要想把NeoVim配得和我现在用的Vim一样丝滑，就需要花大量的时间调配置。
所以我迟迟没有更换的意愿，直到看见了 **Neovide** ， *dbgbgtf* 问我Vim可以丝滑滚动吗？
我拿出Neovide：不但有丝滑滚动，还有光标拖尾呢！

得益于NeoVim前后端分离，实现一个美观的编辑器前端并不是难事，甚至可以将NeoVim
集成到浏览器中。NeoVim还支持LSP等特性，有现代编辑器的各种特性。于是我决定配一下。

新编辑器需要新配置。为了适配NeoVim对lua的原生支持，我决定把所有配置迁移到lua。
一上来NeoVim的插件管理系统就比Vim复杂，我用了`Lazy.nvim`来管理插件，
首先需要学一下[spec怎么写](https://lazy.folke.io/spec)。然后是准备插件，
我的基础目标是先启用我Vim中的所有插件，如下所示：

```iseeu
call plug#begin('~/.vim/plugged')
Plug 'jiangmiao/auto-pairs'     " nvim-autopair.lua
Plug 'itchyny/lightline.vim'    " lualine.nvim.lua
Plug 'tpope/vim-commentary'     " nvim builtin
Plug 'tpope/vim-unimpaired'     " nvim builtin
Plug 'tpope/vim-repeat'         " nvim builtin
Plug 'tpope/vim-surround'       " nvim-surround.lua
Plug 'preservim/nerdtree', {'on': 'NERDTreeToggle'} " nvim-tree.lua
Plug 'neoclide/coc.nvim', {'branch': 'release'} " nvim-cmp.lua
Plug 'godlygeek/tabular'        " mini.align.lua
Plug 'preservim/vim-markdown'   " render-markdown.nvim.lua
Plug 'iamcco/markdown-preview.nvim', { 'do': 'cd app && yarn install' }
Plug 'kana/vim-textobj-user'    " nvim-various-textobjs.lua
Plug 'kana/vim-textobj-entire'  " nvim-various-textobjs.lua
Plug 'kana/vim-textobj-indent'  " nvim-various-textobjs.lua
Plug 'pocke/vim-textobj-markdown' " nvim-various-textobjs.lua
Plug 'cposture/vim-textobj-argument' " nvim-treesitter-textobjects.lua
Plug 'lilydjwg/fcitx.vim'       " fcitx.nvim.lua
Plug 'easymotion/vim-easymotion' " hop.nvim.lua
call plug#end()
```

除了这些vim中写过的插件，我还尝试加入dap支持，但是无论是`nvim-dap-ui`
还是`nvim-dap-view`，都会出现一些奇奇怪怪的错误，最后只好作罢。
个人觉得效果比较好的插件是`render-markdown.nvim`，在NeoVim里显示效果还是不错的。
在把全部的插件配完以后，我意识到，实际上和我原来的vim配置差距并不大...

在NeoVim中使用root权限保存文件

在NeoVim中是无法直接使用`:w !sudo tee % > /dev/null`的，因为会显示需要一个终端，
即使加上`-S`也无法通过标准输入来输入密码。这时有一些work around可以选，
比如我就选了`pkexec`。写了以下lua代码并添加到`init.lua`中：

```iseeu
-- Define :S command to save the file using pkexec and force reload
vim.api.nvim_create_user_command('S', function()
    vim.cmd('silent! w !pkexec env DISPLAY=$DISPLAY XAUTHORITY=$XAUTHORITY tee % >/dev/null') -- Save file using pkexec
    vim.cmd('edit!')  -- Force reload the file
end, {})
```

当执行`:S`时会唤起KDE的要求权限窗口。不能使用`:WW`，因为没有`:W`命令，所以neovim在输入`:W`时，
会自动运行`:WW`，造成不必要的权限申请，将其改为`:S`就不会有这个问题。

![](./images/01.webp)

Anyway，我已经把[我的配置放到GitHub](https://github.com/RocketMaDev/RocketMaDev/tree/main/.config/nvim)
上了，如果想借鉴的可以到这个地址看看。接下来是配置好的NeoVim演示：

[![demo](./images/02.webp)](https://www.bilibili.com/video/BV1rmRmYmEXb)

250422更新

`nvim-cmp`有奇怪的bug，即使光标前没有任何字符，按下`<CR>/<Tab>/` ，
都会有补全，但是这种情况下我根本不需要补全啊！没办法，只能切换到
`blink.cmp`，这个框架没有凭空补全的问题。除此之外，基于treesitter
的函数参数文本对象也有问题，当使用clangd补全时，遇到函数里有`const char *`
这样的表述时，参数文本对象就乱掉了，我只好换回vim的参数文本对象插件。
不知道注册了哪些快捷键？neovim还提供了打印所有映射的键位的功能：

```iseeu
:lua vim.print(vim.api.nvim_get_keymap("a"))
```

这时候在绑定键位时写desc的优势就体现出来了：每个键在做什么一目了然。
[查看所有变更](https://github.com/RocketMaDev/RocketMaDev/commit/e450bfe8514d1cc3768efb4289ca702b9dc453df)

## 参考

1. [Plugin Spec | lazy.nvim](https://lazy.folke.io/spec)
2. [My neovim setup](https://github.com/RocketMaDev/RocketMaDev/tree/main/.config/nvim)
3. [配置一下Neovim&Neovide_哔哩哔哩_bilibili](https://www.bilibili.com/video/BV1rmRmYmEXb)
