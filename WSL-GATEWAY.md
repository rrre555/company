# WSL OpenClaw 云端网关配置

## WSL 网关信息

- **地址**: `ws://172.19.182.235:18790`
- **Token**: `200316`
- **状态**: ✅ 运行中

## 连接到 WSL 网关

从 Windows 连接：
```bash
openclaw connect ws://172.19.182.235:18790 --token 200316
```

## 文件位置

| 内容 | Windows | WSL |
|------|---------|-----|
| OpenClaw | `C:\Users\QW192\.openclaw\` | `/home/qw192/.openclaw/` |
| 工作区 | `D:\OpenClaw\data\workspace\` | `/home/qw192/openclaw-workspace/` |
| Skills | `D:\OpenClaw\data\skills\` | `/home/qw192/.openclaw/skills/` |

## 启动 WSL 网关命令

```bash
~/.npm-global/bin/openclaw gateway --token 200316 --port 18790 --bind lan
```

## 互联方式

1. **本地优先**: Windows OpenClaw 作为主控，WSL 作为计算节点
2. **云端优先**: WSL OpenClaw 作为主控，Windows 作为前端

当前配置: **云端优先** - WSL网关已启动，Windows可以连接
