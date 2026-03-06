# OpenClaw 双节点互联配置

## 🏠 节点概览

| 节点 | 位置 | 网关地址 | Token | 模型 |
|------|------|----------|-------|------|
| **本地** | Windows | `ws://127.0.0.1:18789` | `2c4deb6510f379a8` | Moonshot/Kimi |
| **云端** | WSL Ubuntu | `ws://172.19.182.235:18790` | `200316` | Ollama/DeepSeek |

---

## 🖥️ WSL "云端" 信息

```
IP地址:     172.19.182.235
主机名:     mimi
用户名:     qw192
网关:       ws://172.19.182.235:18790
Token:      200316
状态:       ✅ 运行中
```

### 进入 WSL
```bash
wsl -d Ubuntu-24.04
```

### WSL 中查看网关
```bash
ps aux | grep openclaw-gateway
ss -tln | grep 18790
```

---

## 🔗 互联方式

### 方式1：Windows 直接连接 WSL 网关

在 Windows PowerShell 中：
```powershell
# 连接到 WSL 云端
openclaw connect ws://172.19.182.235:18790 --token 200316

# 或者使用子命令
openclaw run --node ws://172.19.182.235:18790 --token 200316 "你的任务"
```

### 方式2：Windows 使用 Ollama (WSL 后端)

在 WSL 中配置 Ollama：
```bash
# 安装 Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 拉取模型
ollama pull deepseek-r1:7b

# 配置 Ollama 监听所有接口
export OLLAMA_HOST=0.0.0.0:11434
ollama serve
```

Windows 配置指向 WSL Ollama：
```json
{
  "models": {
    "providers": {
      "ollama": {
        "baseUrl": "http://172.19.182.235:11434",
        "api": "ollama"
      }
    }
  }
}
```

---

## 📂 文件存储

| 类型 | Windows 本地 | WSL 云端 |
|------|--------------|----------|
| 配置 | `C:\Users\QW192\.openclaw\` | `/home/qw192/.openclaw/` |
| 工作区 | `D:\OpenClaw\data\workspace\` | `/home/qw192/openclaw-workspace/` |
| Skills | `D:\OpenClaw\data\skills\` | `/home/qw192/.openclaw/skills/` |
| 截图 | `D:\OpenClaw\data\snapshots\` | `/home/qw192/openclaw-workspace/snapshots/` |

---

## 🚀 常用操作

### 重启 WSL 网关
```bash
# 在 WSL 中
pkill -f openclaw-gateway
~/.npm-global/bin/openclaw gateway --token 200316 --port 18790 --bind lan
```

### 从 Windows 发送任务到 WSL
```powershell
# 在 Windows PowerShell 中
$headers = @{ "Authorization" = "Bearer 200316" }
Invoke-RestMethod -Uri "http://172.19.182.235:18790/api/task" -Headers $headers -Method POST
```

### 检查连接状态
```powershell
# Windows 检查 WSL 连通性
curl.exe http://172.19.182.235:18790
```

---

## 📝 模型对比

| 特性 | Windows (Moonshot) | WSL (Ollama) |
|------|-------------------|--------------|
| 需要联网 | ✅ 是 | ❌ 否 |
| 推理能力 | 强 (Kimi K2.5) | 中 (DeepSeek 7B) |
| 速度 | 快 | 取决于硬件 |
| 隐私 | 云端处理 | 本地处理 |
| 费用 | API 计费 | 免费 |

---

## 💡 使用建议

- **复杂任务** → Windows + Moonshot (联网、推理强)
- **隐私敏感** → WSL + Ollama (本地、免费)
- **长时间运行** → WSL (不占用 Windows 资源)

---

*配置时间: 2026-02-25*
