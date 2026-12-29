---
title: Study nodejs「2」
author: zsm
blog_name: Zsm's blog
blog_url: https://www.zhuangsanmeng.xyz/
source_url: https://www.zhuangsanmeng.xyz/posts/study_nodejs2
published_at: '2025-04-01'
archived_at: '2026-12-29'
category: 10-ctf-writeups
tags:
- zsm
- CTF
- Crypto
- 密码学
- Web安全
- 渗透测试
- writeup
- 开发笔记
- nodejs
summary: 学习nodejs的一些笔记
license: 版权归原作者所有
content_hash: sha256:50161fdc07f816c54ff843e8619548604c76a1e2617457eece9105832671399a
---

> **原文标题**：Study nodejs「2」
> **作者 / 博客**：zsm（[Zsm's blog](https://www.zhuangsanmeng.xyz/)）
> **原文链接**：<https://www.zhuangsanmeng.xyz/posts/study_nodejs2>
> **发布日期**：2025-04-01 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

Study nodejs「2」

2025-04-01

[开发](/archive/?category=%E5%BC%80%E5%8F%91)

/

 [nodejs](/archive/?tag=nodejs)

897 字

4 分钟

## nodejs&mysql

现在学mysql和sqlserver(学校老师强制要求的)比较多，就先拿这些举例子了

### mysql2

一个把`nodejs&mysql&express`连接的包，顺便使用`js-yaml`去写配置

> npm install mysql2 express js-yaml

db.config.yaml

```yaml
db:    user:root    password:'root'    host:127.0.0.1    port:3306    database:test
```

主要把ip端口和账号密码以及库的名称写入进去

index.js

```javascript
import express from 'express';import mysql2 from 'mysql2/promise';import fs from 'fs';import jsyaml from 'js-yaml';
const yaml = fs.readFileSync('./db.config.yaml', 'utf8')    const config = jsyaml.load(yaml)console.log(config)const sql = await mysql2.createConnection({    ...config.db})
const app = express();app.use(express.json())app.get('/', async (res, req) => {    const [data] = await sql.query('SELECT * FROM users')    res.send(data)})
app.get('/user/:id', async (res, req) => {    const [row] = await sql.query('SELECT * FROM users WHERE id = ?', [req.params.id])    res.send(row)})
app.use('/create', async (req, res) => {    const { name, age, hobby } = req.body    await sql.query('INSERT INTO users (name,age,hobby) VALUES (?,?,?)', [name, age, hobby])    res.send('ok')})
app.use('/update', async (req, res) => {    const { id, name, age, hobby } = req.body    await sql.query('UPDATE users SET name = ?, age = ?, hobby = ? WHERE id = ?', [name, age, hobby, id])    res.send('ok')})
app.post('/delete',async (req,res)=>{    await sql.query(`delete from user where id = ?`,[req.body.id])    res.send({ok:1})})
const port = 3000;
app.listen(port, () => {    console.log(`Server is running on port ${port}`);});
```

通过上面的接口实现增删改查，然后测试的话用的是vsc的`REST Client`插件

```
# 查询全部 GET http://localhost:3000/ HTTP/1.1
# 单个查询GET http://localhost:3000/user/2 HTTP/1.1
# 添加数据POST http://localhost:3000/create HTTP/1.1Content-Type: application/json
{    "name":"张三",    "age":18}
# 更新数据POST http://localhost:3000/update HTTP/1.1Content-Type: application/json
{    "name":"法外狂徒",    "age":20,    "id":23}

#删除# POST http://localhost:3000/delete HTTP/1.1# Content-Type: application/json
# {#     "id":24# }
```

### prisma

一个现代的orm框架，使用起来比较方便，流行的数据库也都支持。

### 安装以及初始化

```
//安装npm install prisma//初始化prisma init --datasource-provider mysql//连接mysql修改.env文件 [DATABASE_URL="mysql://账号:密码@主机:端口/库名"]
```

### 创建数据库

prisma/schema.prisma

```
model Post {  id       Int     @id @default(autoincrement()) //id 整数 自增  title    String  //title字符串类型  publish  Boolean @default(false) //发布 布尔值默认false  author   User   @relation(fields: [authorId], references: [id]) //作者 关联用户表 关联关系 authorId 关联user表的id  authorId Int}
model User {  id    Int    @id @default(autoincrement())  name  String  email String @unique  posts Post[]}
```

执行命令

> prisma migrate dev

或者是直接全部写入

```
generator client {  provider = "prisma-client-js"}
datasource db {  provider = "mysql"  url      = env("DATABASE_URL")}
model Post {  id       Int     @id @default(autoincrement()) //id 整数 自增  title    String  //title字符串类型  publish  Boolean @default(false) //发布 布尔值默认false  author   User   @relation(fields: [authorId], references: [id]) //作者 关联用户表 关联关系 authorId 关联user表的id  authorId Int}
model User {  id    Int    @id @default(autoincrement())  name  String  email String @unique  posts Post[]}
```

他会自动帮你创建一个`.sql`文件

```sql
-- CreateTableCREATE TABLE `Post` (    `id` INTEGER NOT NULL AUTO_INCREMENT,    `title` VARCHAR(191) NOT NULL,    `publish` BOOLEAN NOT NULL DEFAULT false,    `authorId` INTEGER NOT NULL,
    PRIMARY KEY (`id`)) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- CreateTableCREATE TABLE `User` (    `id` INTEGER NOT NULL AUTO_INCREMENT,    `name` VARCHAR(191) NOT NULL,    `email` VARCHAR(191) NOT NULL,
    UNIQUE INDEX `User_email_key`(`email`),    PRIMARY KEY (`id`)) DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- AddForeignKeyALTER TABLE `Post` ADD CONSTRAINT `Post_authorId_fkey` FOREIGN KEY (`authorId`) REFERENCES `User`(`id`) ON DELETE RESTRICT ON UPDATE CASCADE;
```

### 使用

其实这个东西和`ts`联动是最强的，所以下面就写`ts`了

```ts
import express from 'express'import { PrismaClient } from '@prisma/client'const prisma = new PrismaClient()const app = express()const port: number = 3000
app.use(express.json())
//关联查找app.get('/', async (req, res) => {    const data = await prisma.user.findMany({        include: {            posts: true        }    })    res.send(data)})
//单个查找app.get('/user/:id', async (req, res) => {    const row = await prisma.user.findMany({        where: {            id: Number(req.prisma.id)        }    })    res.send(row)})
//新增app.post('/create', async (req, res) => {    const { name, email } = req.body    const data = await prisma.user.create({        data: {            name,            email,            posts: {                create: {                    title: '标题',                    publish: true                },            }        }    })    res.send(data)})
//更新app.post('/update',async (req, res) => {    const {id,name,email}=req.body    const data=await prisma.user.update({        where:{            id:Number(id)        },        data:{            name,            email        }    })    req.send(data)})
//删除app.post('/delete', async (req, res) => {    const { id } = req.body    await prisma.post.deleteMany({        where: {            authorId: Number(id)        }    })    const data = await prisma.user.delete({        where: {            id: Number(id),        },    })    res.send(data)})

app.listen(port, () => {    console.log(`Example app listening on port ${port}`)})
```

Study nodejs「2」

<https://www.zhuangsanmeng.xyz/posts/study_nodejs2/>

作者

zsm

发布于

2025-04-01

许可协议

MIT

部分信息可能已经过时

[Study nodejs 「4」](/posts/study_nodejs4/) [Study Nodejs「1」](/posts/study_nodejs1/)

[豫ICP备2024048128号-1](https://beian.miit.gov.cn/)

NORMAL | © 2026 zsm |     main

utf-8 | astro  | [RSS](/rss/) [Atom](/atom/) [Sitemap](/sitemap-index.xml)
