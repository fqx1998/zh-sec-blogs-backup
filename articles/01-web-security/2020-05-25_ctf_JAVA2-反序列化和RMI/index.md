---
title: JAVA2-反序列化和RMI
author: ctf
blog_name: 书鱼
blog_url: https://ctf.org.cn/
source_url: https://ctf.org.cn/2020/05/25/%E4%B9%8B%E5%89%8D%E7%9A%84/java%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E5%85%A5%E9%97%A82-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%92%8CRMI
published_at: '2020-05-25'
archived_at: '2027-01-01'
category: 01-web-security
tags: []
summary: 博客前面也记了很多php，python反序列化的内容，所以本文也就不再复述序列化反序列化的作用之类的，直奔主题-java的反序列化利用 java反序序列化例子 tips:从文件中读取字节流 直接将用户序列化了，然后反序列化 我们可以查看生成的bin文件
  我们发现对于php的反序列化大部分是肉眼可读了，java的序列化的...
license: 版权归原作者所有
content_hash: sha256:85500c1911febfeb1c200bfe0d127239d1ec0814e47445b4d9f991cb8f331899
---

> **原文标题**：JAVA2-反序列化和RMI
> **作者 / 博客**：ctf（[书鱼](https://ctf.org.cn/)）
> **原文链接**：<https://ctf.org.cn/2020/05/25/%E4%B9%8B%E5%89%8D%E7%9A%84/java%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%E5%85%A5%E9%97%A82-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%92%8CRMI>
> **发布日期**：2020-05-25 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

### java反序列化

博客前面也记了很多php，python反序列化的内容，所以本文也就不再复述序列化反序列化的作用之类的，直奔主题-java的反序列化利用

> Java 序列化是指把 Java 对象转换为字节序列的过程
> ObjectOutputStream类的 writeObject() 方法可以实现序列化
> Java 反序列化是指把字节序列恢复为 Java 对象的过程
> ObjectInputStream 类的 readObject() 方法用于反序列化。

java反序序列化例子

```java
class User implements Serializable {
    private String name;
    public void setName(String name) {
        this.name=name;
    }
    public String getName() {
        return name;
    }
}
public class Helloworld{
        public static void main(String[] args) throws Exception {
            User user=new User();
            user.setName("st4ck");
            byte[] serializeData=serialize(user);
            FileOutputStream fout = new FileOutputStream("user.bin");
            fout.write(serializeData);
            fout.close();

            User user2=(User) unserialize(serializeData);
            System.out.println(user2.getName());
        }
        public static byte[] serialize(final Object obj) throws Exception {
            ByteArrayOutputStream btout = new ByteArrayOutputStream();
            ObjectOutputStream objOut = new ObjectOutputStream(btout);
            objOut.writeObject(obj);
            return btout.toByteArray();
        }
        public static Object unserialize(final byte[] serialized) throws Exception {
            ByteArrayInputStream btin = new ByteArrayInputStream(serialized);
            ObjectInputStream objIn = new ObjectInputStream(btin);
            return objIn.readObject();
        }
}
//输出st4ck
```

tips:从文件中读取字节流

```java
public static byte[] getContent(String filePath) throws IOException {
       File file = new File(filePath);
       long fileSize = file.length();
       if (fileSize > Integer.MAX_VALUE) {
           System.out.println("file too big...");
           return null;
       }
       FileInputStream fi = new FileInputStream(file);
       byte[] buffer = new byte[(int) fileSize];
       int offset = 0;
       int numRead = 0;
       while (offset < buffer.length
               && (numRead = fi.read(buffer, offset, buffer.length - offset)) >= 0) {
           offset += numRead;
       }
       if (offset != buffer.length) {
           throw new IOException("Could not completely read file "
                   + file.getName());
       }
       fi.close();
       return buffer;
   }
```

直接将用户序列化了，然后反序列化
我们可以查看生成的bin文件

![](./images/01.webp)

我们发现对于php的反序列化大部分是肉眼可读了，java的序列化的字节流确实不太友好。

---

### 修改readObject()方法，引发恶意代码执行

> 在进行反序列化时，java会调用ObjectInputStream类的readObject()方法。如果被反序列化的类重写了readObject()，那么该类在进行反序列化时，Java会优先调用重写的readObject()方法

writeObject类同
这就有点像php反序列化的魔法函数和python反序列化的__reduce__函数了
我们可以尝试修改上面的user类，添加一个恶意函数，参数就为名字了，这样我们名字可以当作任意代码执行的参数比如calc.exe

```java
class User implements Serializable {
    private String name;
    public void setName(String name) {
        this.name=name;
    }
    public String getName() {
        return name;
    }
    private void readObject(java.io.ObjectInputStream stream) throws Exception {
        stream.defaultReadObject();
        Runtime.getRuntime().exec(name);
    }
}
public class Helloworld{
        public static void main(String[] args) throws Exception {
            User user=new User();
            user.setName("calc.exe");
            byte[] serializeData=serialize(user);
            FileOutputStream fout = new FileOutputStream("user.bin");
            fout.write(serializeData);
            fout.close();
            User user2=(User) unserialize(serializeData);
            System.out.println(user2.getName());
        }
        public static byte[] serialize(final Object obj) throws Exception {
            ByteArrayOutputStream btout = new ByteArrayOutputStream();
            ObjectOutputStream objOut = new ObjectOutputStream(btout);
            objOut.writeObject(obj);
            return btout.toByteArray();
        }
        public static Object unserialize(final byte[] serialized) throws Exception {
            ByteArrayInputStream btin = new ByteArrayInputStream(serialized);
            ObjectInputStream objIn = new ObjectInputStream(btin);
            return objIn.readObject();
        }
}
```

如我们所愿

![](./images/02.webp)

当然java直接反序列化的情况太少了这个只能当基础，更多情况需要结合反射，rmi等机制

### RMI介绍

`RMI(Remote Method Invocation)`即`Java`远程方法调用，`RMI`用于构建分布式应用程序，`RMI`实现了`Java`程序之间跨`JVM`的远程通信。

![](./images/03.webp)

调用机制大概如下：

1. `RMI客户端`在调用远程方法时会先创建`Stub(sun.rmi.registry.RegistryImpl_Stub)`。
2. `Stub`会将`Remote`对象传递给`远程引用层(java.rmi.server.RemoteRef)`并创建`java.rmi.server.RemoteCall(远程调用)`对象。
3. `RemoteCall`序列化`RMI服务名称`、`Remote`对象。
4. `RMI客户端`的`远程引用层`传输`RemoteCall`序列化后的请求信息通过`Socket`连接的方式传输到`RMI服务端`的`远程引用层`。
5. `RMI服务端`的`远程引用层(sun.rmi.server.UnicastServerRef)`收到请求会请求传递给`Skeleton(sun.rmi.registry.RegistryImpl_Skel#dispatch)`。
6. `Skeleton`调用`RemoteCall`反序列化`RMI客户端`传过来的序列化。
7. `Skeleton`处理客户端请求：`bind`、`list`、`lookup`、`rebind`、`unbind`，如果是`lookup`则查找`RMI服务名`绑定的接口对象，序列化该对象并通过`RemoteCall`传输到客户端。
8. `RMI客户端`反序列化服务端结果，获取远程对象的引用。
9. `RMI客户端`调用远程方法，`RMI服务端`反射调用`RMI服务实现类`的对应方法并序列化执行结果返回给客户端。
10. `RMI客户端`反序列化`RMI`远程方法调用结果。

### rmi-demo

通过rmi调用服务器读取flag的函数,（ps:好像是server不该是serve,英语tcl）
代码<https://github.com/Kit4y/rmi-demo>

![](./images/04.webp)

/client/src/Client

```java
public class Client {
    public static void main(String[] args){
        try {
            Registry registry= LocateRegistry.getRegistry("localhost", 8086);
            RmiTestInterface t=(RmiTestInterface) registry.lookup("test");
            System.out.println("Client:"+t.getTest());
        } catch (RemoteException e) {
            e.printStackTrace();
        }catch (NotBoundException e) {
            e.printStackTrace();
        }
    }
}
```

/client/src/RmiTestInterface和/serve/src/RmiTestInterface

```java
public interface RmiTestInterface extends Remote {
    public String getTest() throws RemoteException;
}
```

/serve/src/RmiTestImpl

```java
public class RmiTestImpl implements RmiTestInterface{
    public RmiTestImpl() throws RemoteException {

    }
    public static void readToBuffer(StringBuffer buffer, String filePath) throws IOException {
        InputStream is = new FileInputStream(filePath);
        String line; // 用来保存每行读取的内容
        BufferedReader reader = new BufferedReader(new InputStreamReader(is));
        line = reader.readLine(); // 读取第一行
        while (line != null) { // 如果 line 为空说明读完了
            buffer.append(line); // 将读到的内容添加到 buffer 中
            buffer.append("\n"); // 添加换行符
            line = reader.readLine(); // 读取下一行
        }
        reader.close();
        is.close();
    }
    @Override
    public String getTest() throws IOException {
        StringBuffer sb = new StringBuffer();
        RmiTestImpl.readToBuffer(sb, "C:\\Users\\38138\\Desktop\\rmi-demo\\serve\\src\\flag.txt");
        return  sb.toString();
    }
    public static void main(String[] args) throws RemoteException {
        RmiTestImpl t=new RmiTestImpl();
        RmiTestInterface tt=(RmiTestInterface) UnicastRemoteObject.exportObject(t, 0);
        Registry registry= LocateRegistry.createRegistry(8086);
        registry.rebind("test", tt);
        System.out.println("server is start");
    }
}
```

先运行RmiTestImpl，然后运行Client

![](./images/05.webp)

### RMI引起的反序列化漏洞

`RMI`通信中所有的对象都是通过Java序列化传输的
既然`RMI`使用了反序列化机制来传输`Remote`对象，那么可以通过构建一个恶意的`Remote`对象，这个对象经过序列化后传输到服务器端，服务器端在反序列化时候就会触发反序列化漏洞。

### RMI引起的反序列化漏洞-demo(待填坑)
