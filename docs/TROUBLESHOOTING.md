# 网络连不上 DeepSeek 时排查

## 现象

- `test_deepseek.py` 报错 `ConnectError` 或 `无法连接 DeepSeek API`
- 接口返回 503

## 常见原因：Clash / VPN 的 fake-ip

在 PowerShell 执行：

```powershell
Resolve-DnsName api.deepseek.com
```

若 IP 为 **`198.18.x.x`**，说明代理软件劫持了 DNS（fake-ip 模式），直连会 TLS 失败。

**处理：**

1. 打开 Clash / v2rayN 等，将 `api.deepseek.com` 加入 **直连（DIRECT）** 规则
2. 或临时 **关闭 TUN/系统代理 / fake-ip**，再运行 `start.bat`
3. 或用手机热点（不开 VPN）重试

## 按顺序尝试

### 1. 关闭 VPN / 系统代理

- Windows：设置 → 网络和 Internet → 代理 → 关闭代理
- 若用 Clash / v2ray，先**完全退出**再试

### 2. 浏览器测试

打开：https://platform.deepseek.com  
能登录说明网络基本正常。

### 3. 换网络

用手机热点试一次（排除校园网/公司网拦截）。

### 4. 检查 API Key

- 登录 https://platform.deepseek.com/api_keys
- 确认 Key 未过期、有余额
- `.env` 里不要有多余空格或引号：
  ```env
  LLM_API_KEY=sk-xxxx
  ```

### 5. 可选：在 .env 指定代理

若必须走代理才能访问外网：

```env
HTTPS_PROXY=http://127.0.0.1:7890
LLM_TRUST_ENV=true
```

端口按你的 Clash 实际端口修改。

### 6. 仍不行 → 部署到 Render

本机网络受限时，把项目部署到 Render（云端往往能直连 API）。  
见 [CLOUD_ONLY.md](./CLOUD_ONLY.md) 方案三。

## 一键重试

双击项目根目录 **`start.bat`**（测不通也会询问是否仍启动服务）。

浏览器打开：**http://127.0.0.1:8000/demo**
