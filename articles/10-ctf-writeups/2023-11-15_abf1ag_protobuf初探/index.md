---
title: protobuf初探
author: abf1ag
blog_name: ABf1ag's blog
blog_url: https://abf1ag.github.io/
source_url: https://abf1ag.github.io/2023/11/15/protobuf-chu-tan
published_at: '2023-11-15'
archived_at: '2027-01-01'
category: 10-ctf-writeups
tags: []
summary: 首先编写一个devicemsg.proto 执行命令，生成devicemsg.pb-c.h/c 发现.c文件中存在下列函数 &devicemsgdescriptor就是我们需要着重分析的结构体 查看结构体定义 - magic，一般为0x28AAEEF9
  - nfields， 关系到原始的message结构内有几条记录...
license: 版权归原作者所有
content_hash: sha256:26af9f8042af1ce5aa0a27d207007b62b55433905b0aec7552ed9c5af955cc37
---

> **原文标题**：protobuf初探
> **作者 / 博客**：abf1ag（[ABf1ag's blog](https://abf1ag.github.io/)）
> **原文链接**：<https://abf1ag.github.io/2023/11/15/protobuf-chu-tan>
> **发布日期**：2023-11-15 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### protobuf安装

```
python3 -m pip install protobuf
```

### protobuf-c安装

```
git clone https://github.com/protobuf-c/protobuf-c.git
sudo apt install autoconf, automake, libtool,libprotobuf-dev,libprotoc-dev,protobuf-compiler
./autogen.sh
./configure --prefix=/usr/local/protobuf-c --libdir=/usr/lib
make -j8 && make install
sudo cp -r /usr/local/protobuf-c/include/protobuf-c /usr/include
sudo ln -s /usr/local/protobuf-c/bin/protoc-gen-c /usr/local/bin/protoc-c
```

### protobuf关键结构逆向

首先编写一个devicemsg.proto

```
syntax = "proto2";

message devicemsg{
    int64 choice = 1;
    sint64 money = 2;
}
```

执行命令，生成devicemsg.pb-c.h/c

```
protoc-c --c_out=. devicemsg.proto
```

发现.c文件中存在下列函数

```
Devicemsg *
devicemsg__unpack(ProtobufCAllocator *allocator,
                  size_t len,
                  const uint8_t *data)
{
  return (Devicemsg *)
      protobuf_c_message_unpack(&devicemsg__descriptor,
                                allocator, len, data);
}
```

`&devicemsg__descriptor`就是我们需要着重分析的结构体

查看结构体定义

- magic，一般为0x28AAEEF9
- n_fields， 关系到原始的message结构内有几条记录
- fields， 这个指向message内所有记录类型组成的一个数组，可以借此逆向分析message结构

```
struct ProtobufCMessageDescriptor {
	/** Magic value checked to ensure that the API is used correctly. */
	uint32_t			magic;

	/** The qualified name (e.g., "namespace.Type"). */
	const char			*name;
	/** The unqualified name as given in the .proto file (e.g., "Type"). */
	const char			*short_name;
	/** Identifier used in generated C code. */
	const char			*c_name;
	/** The dot-separated namespace. */
	const char			*package_name;

	/**
	 * Size in bytes of the C structure representing an instance of this
	 * type of message.
	 */
	size_t				sizeof_message;

	/** Number of elements in `fields`. */
	unsigned			n_fields;
	/** Field descriptors, sorted by tag number. */
	const ProtobufCFieldDescriptor	*fields;
	/** Used for looking up fields by name. */
	const unsigned			*fields_sorted_by_name;

	/** Number of elements in `field_ranges`. */
	unsigned			n_field_ranges;
	/** Used for looking up fields by id. */
	const ProtobufCIntRange		*field_ranges;

	/** Message initialisation function. */
	ProtobufCMessageInit		message_init;

	/** Reserved for future use. */
	void				*reserved1;
	/** Reserved for future use. */
	void				*reserved2;
	/** Reserved for future use. */
	void				*reserved3;
};
```

- name,变量名
- id， 在message结构体中的顺序
- label， 前面标记的required等，这里是proto2的语法
- type， 数据类型，string还是int64等

```
struct ProtobufCFieldDescriptor {
	/** Name of the field as given in the .proto file. */
	const char		*name;

	/** Tag value of the field as given in the .proto file. */
	uint32_t		id;

	/** Whether the field is `REQUIRED`, `OPTIONAL`, or `REPEATED`. */
	ProtobufCLabel		label;

	/** The type of the field. */
	ProtobufCType		type;

	/**
	 * The offset in bytes of the message's C structure's quantifier field
	 * (the `has_MEMBER` field for optional members or the `n_MEMBER` field
	 * for repeated members or the case enum for oneofs).
	 */
	unsigned		quantifier_offset;

	/**
	 * The offset in bytes into the message's C structure for the member
	 * itself.
	 */
	unsigned		offset;

	/**
	 * A type-specific descriptor.
	 *
	 * If `type` is `PROTOBUF_C_TYPE_ENUM`, then `descriptor` points to the
	 * corresponding `ProtobufCEnumDescriptor`.
	 *
	 * If `type` is `PROTOBUF_C_TYPE_MESSAGE`, then `descriptor` points to
	 * the corresponding `ProtobufCMessageDescriptor`.
	 *
	 * Otherwise this field is NULL.
	 */
	const void		*descriptor; /* for MESSAGE and ENUM types */

	/** The default value for this field, if defined. May be NULL. */
	const void		*default_value;

	/**
	 * A flag word. Zero or more of the bits defined in the
	 * `ProtobufCFieldFlag` enum may be set.
	 */
	uint32_t		flags;

	/** Reserved for future use. */
	unsigned		reserved_flags;
	/** Reserved for future use. */
	void			*reserved2;
	/** Reserved for future use. */
	void			*reserved3;
};
```

type枚举如下

```
typedef enum {
	PROTOBUF_C_TYPE_INT32,      /**< int32 */
	PROTOBUF_C_TYPE_SINT32,     /**< signed int32 */
	PROTOBUF_C_TYPE_SFIXED32,   /**< signed int32 (4 bytes) */
	PROTOBUF_C_TYPE_INT64,      /**< int64 */
	PROTOBUF_C_TYPE_SINT64,     /**< signed int64 */
	PROTOBUF_C_TYPE_SFIXED64,   /**< signed int64 (8 bytes) */
	PROTOBUF_C_TYPE_UINT32,     /**< unsigned int32 */
	PROTOBUF_C_TYPE_FIXED32,    /**< unsigned int32 (4 bytes) */
	PROTOBUF_C_TYPE_UINT64,     /**< unsigned int64 */
	PROTOBUF_C_TYPE_FIXED64,    /**< unsigned int64 (8 bytes) */
	PROTOBUF_C_TYPE_FLOAT,      /**< float */
	PROTOBUF_C_TYPE_DOUBLE,     /**< double */
	PROTOBUF_C_TYPE_BOOL,       /**< boolean */
	PROTOBUF_C_TYPE_ENUM,       /**< enumerated type */
	PROTOBUF_C_TYPE_STRING,     /**< UTF-8 or ASCII string */
	PROTOBUF_C_TYPE_BYTES,      /**< arbitrary byte sequence */
	PROTOBUF_C_TYPE_MESSAGE,    /**< nested message */
} ProtobufCType;
```

### 生成python模块

```
protoc --python_out=. devicemsg.proto
#######################################
    msg = bank_pb2.devicemsg()
    msg.choice = 1
    msg.money = 0x3F
    io.sendafter(
        b"4.show me flag\n", msg.SerializeToString()
    )
```

### 参考链接

[pwn题中的protobuf逆向 - Jmp·Cliff - 博客园 (cnblogs.com)](https://www.cnblogs.com/JmpCliff/articles/17595397.html)

[Loora1N’s Blog | 鹭雨 |](https://loora1n.github.io/2022/11/01/[%E7%A5%A5%E4%BA%91%E6%9D%AF2022]PWN-WriteUp-protocol/)

[[原创] 2021第五空间 pb WP-CTF对抗-看雪-安全社区|安全招聘|kanxue.com](https://bbs.kanxue.com/thread-270004.htm)

[Linux protobuf以及protobuf-c的安装与使用说明_protobuf c-CSDN博客](https://blog.csdn.net/w5941B/article/details/115771236)

[关于protobuf的解题步骤 | 196082’s blog (gitee.io)](https://cv196082.gitee.io/2023/05/30/protobuf/)
