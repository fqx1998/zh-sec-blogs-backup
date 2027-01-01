---
title: 部署k8s
author: Dorimu
blog_name: Dorimu
blog_url: https://blog.dorimu.cn/
source_url: https://blog.dorimu.cn/2025/07/26/install-k8s
published_at: '2025-07-26'
archived_at: '2027-01-01'
category: 80-dev-ops
tags: []
summary: 在内网环境下部署 Kubernetes (k8s) 的详细步骤。
license: 版权归原作者所有
content_hash: sha256:8c6b429ff5bd66598b38802ac3e1922fd9de71aef554b7f550a34e63a4b3735a
---

> **原文标题**：部署k8s
> **作者 / 博客**：Dorimu（[Dorimu](https://blog.dorimu.cn/)）
> **原文链接**：<https://blog.dorimu.cn/2025/07/26/install-k8s>
> **发布日期**：2025-07-26 ｜ **归档日期**：2027-01-01
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

94 字

1 分钟

部署k8s

2025-07-26

[运维](/archive/?category=%E8%BF%90%E7%BB%B4)

/

 [Kubernetes](/archive/?tag=Kubernetes)

/

 [k8s](/archive/?tag=k8s)

/

 [Docker](/archive/?tag=Docker)

/

 [容器](/archive/?tag=%E5%AE%B9%E5%99%A8)

统计加载中...

## 前言

上网环境真坑。

## 步骤

### 准备

```bash
# 时区sudo timedatectl set-timezone Asia/Shanghaisudo ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime
# 配置内核模块cat <<EOF | sudo tee /etc/modules-load.d/k8s.confoverlaybr_netfilterEOF
sudo modprobe overlaysudo modprobe br_netfilter
# 设置所需的 sysctl 参数，参数在重新启动后保持不变cat <<EOF | sudo tee /etc/sysctl.d/k8s.confnet.bridge.bridge-nf-call-iptables = 1net.bridge.bridge-nf-call-ip6tables = 1net.ipv4.ip_forward = 1EOF
# 应用 sysctl 参数而不重新启动sudo sysctl --system
```

### 配置容器运行时

- **安装 containerd**

```bash
sudo apt-get update && sudo apt-get install -y containerd
```

- **配置 containerd**

```bash
sudo mkdir -p /etc/containerdsudo containerd config default | sudo tee /etc/containerd/config.toml
```

- **修改为 SystemdCgroup**

```bash
sudo sed -i 's/SystemdCgroup = false/SystemdCgroup = true/' /etc/containerd/config.tomlcat /etc/containerd/config.toml | grep SystemdCgroup
```

- **配置 containerd 服务**

```bash
sudo systemctl enable containerdsudo systemctl restart containerdsudo systemctl status containerd
```

- **containerd 配置镜像加速**

```bash
nano /etc/containerd/config.toml
# 查找并修改 config_path# [plugins."io.containerd.cri.v1.images".registry]# config_path = "/etc/containerd/certs.d"
mkdir -p /etc/containerd/certs.d/docker.iomkdir -p /etc/containerd/certs.d/registry.k8s.io
cat > /etc/containerd/certs.d/docker.io/hosts.toml <<EOFserver = "https://docker.io"
[host."https://docker.m.daocloud.io"]  capabilities = ["pull", "resolve"][host."https://dockerproxy.com/"]  capabilities = ["pull", "resolve"]EOF
cat > /etc/containerd/certs.d/registry.k8s.io/hosts.toml <<EOFserver = "https://registry.k8s.io"
[host."https://k8s.m.daocloud.io"]  capabilities = ["pull", "resolve"]EOF
systemctl restart containerd.service
```

### 安装 kubelet/kubeadm/kubectl

```bash
sudo apt-get updatesudo apt-get install -y apt-transport-https ca-certificates curl gpg
sudo mkdir -p -m 755 /etc/apt/keyringscurl -fsSL https://pkgs.k8s.io/core:/stable:/v1.33/deb/Release.key | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo 'deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.33/deb/ /' | sudo tee /etc/apt/sources.list.d/kubernetes.list
sudo apt-get updatesudo apt-get install -y kubelet kubeadm kubectlsudo apt-mark hold kubelet kubeadm kubectl
```

### 修改 machine-id

```bash
nano /etc/machine-id
```

### 启动 control-plane

```bash
sudo kubeadm init --control-plane-endpoint=10.15.2.70 --node-name=k8s-control-plane --pod-network-cidr=10.244.0.0/16 --kubernetes-version=v1.33.3 --image-repository=registry.aliyuncs.com/google_containers --upload-certs -v=5
mkdir -p $HOME/.kubesudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/configsudo chown $(id -u):$(id -g) $HOME/.kube/config
kubectl apply -f https://github.com/flannel-io/flannel/releases/latest/download/kube-flannel.yml
```

### 安装 helm

```bash
curl -fsSL -o get_helm.sh https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3chmod 700 get_helm.sh./get_helm.sh
```

### 安装 Kubernetes Dashboard kite

```bash
kubectl apply -f https://raw.githubusercontent.com/zxh326/kite/refs/heads/main/deploy/install.yaml
```

### 安装 ingress-nginx

```bash
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginxhelm repo updatekubectl create namespace ingress-nginxhelm install ingress-nginx ingress-nginx/ingress-nginx --namespace ingress-nginx --set controller.publishService.enabled=true
kubectl patch svc ingress-nginx-controller -n ingress-nginx -p '{"spec":{"type":"NodePort"}}'
```

- **代理 kite**

```bash
echo "admin:$(openssl passwd -apr1 admin)" > authkubectl create secret generic basic-auth --from-file=auth -n kube-system
```

ingress.yaml

```yaml
apiVersion: networking.k8s.io/v1kind: Ingressmetadata:  name: kite-ingress  namespace: kube-system  annotations:    nginx.ingress.kubernetes.io/auth-type: basic    nginx.ingress.kubernetes.io/auth-secret: basic-auth    nginx.ingress.kubernetes.io/auth-realm: "Authentication Required"spec:  ingressClassName: nginx  rules:  - host: console.private.dorimu.cn    http:      paths:      - path: /        pathType: Prefix        backend:          service:            name: kite            port:              number: 80
```

### 手抖可用

- **排查问题**

```bash
crictl ps -ajournalctl -u containerd -n 50 --no-pagerjournalctl -u kubelet -n 100 --no-pager
```

- **清除配置**

```bash
sudo kubeadm reset -fsudo rm -rf /etc/kubernetes/ /var/lib/kubelet/ /var/lib/etcd/
```

- **打印加入参数**

```bash
sudo kubeadm token create --print-join-command
```

- **添加备用控制平面**

```bash
kubeadm token create --print-join-commandkubeadm init phase upload-certs --upload-certs
#拼接kubeadm join <LB_IP:6443> \  --token<TOKEN> \  --discovery-token-ca-cert-hash sha256:<HASH> \  --control-plane \  --certificate-key<CERTIFICATE_KEY>
```

部署k8s

<https://blog.dorimu.cn/2025/07/26/install-k8s/>

作者

Dorimu

发布于

2025-07-26

许可协议

[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

部分信息可能已经过时

[H3C F1020 添加HTTPS证书](/posts/h3c-f1020-https/) [PVE8更换国内源](/posts/pve-yuan/)

[蜀ICP备2024081619号](https://beian.miit.gov.cn/)

© 2026 Dorimu. All Rights Reserved. /
[RSS](/rss/) /
[Atom](/atom/) /
[Sitemap](/sitemap-index.xml)

Powered by
[Astro](https://astro.build) &
[Mizuki](https://github.com/LyraVoid/Mizuki)  Version [9.0](https://github.com/LyraVoid/Mizuki)
