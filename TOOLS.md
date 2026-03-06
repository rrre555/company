# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

Add whatever helps you do your job. This is your cheat sheet.

---

## 📂 文件存储规则（D盘存储）

**原则：所有用户数据都放在 D盘，C盘只保留程序必要文件**

### 目录结构

```
D:\OpenClaw\data\
├── skills\          ← 用户自定义技能
├── snapshots\       ← 截图/快照（命名规范见下文）
├── downloads\       ← 下载的文件
└── media\           ← 媒体文件
    └── inbound\     ← 接收的媒体
```

### 截图命名规范

| 前缀 | 用途 | 示例 |
|------|------|------|
| `desktop_ctrl_` | 桌面控制相关截图 | `desktop_ctrl_qishui_playing.png` |
| `browser_` | 浏览器自动化截图 | `browser_login_page.png` |
| `app_` | 应用相关截图 | `app_wechat_main.png` |
| `temp_` | 临时截图 | `temp_debug_001.png` |
| `ocr_` | OCR识别截图 | `ocr_document_001.png` |

### 新技能安装位置

- **系统技能**：保持默认（`C:\Users\QW192\.openclaw\skills`）
- **用户技能**：`D:\OpenClaw\data\skills\`

### 已迁移内容

- ✅ Skills: `C:\...\.openclaw\skills` → `D:\OpenClaw\data\skills`
- ✅ Screenshots: `C:\...\workspace\*.png` → `D:\OpenClaw\data\snapshots`
- ✅ Media: `C:\...\.openclaw\media\inbound` → `D:\OpenClaw\data\media\inbound`
- ✅ Workspace: `C:\...\.openclaw\workspace` → `D:\OpenClaw\data\workspace`

---

## 📝 未来操作指南

**下载文件 →** `D:\OpenClaw\data\downloads\`

**新技能 →** `D:\OpenClaw\data\skills\<skill-name>\`

**截图 →** `D:\OpenClaw\data\snapshots\<前缀>_<描述>.png`

**接收的媒体 →** `D:\OpenClaw\data\media\inbound\`

**Python脚本/代码 →** `D:\OpenClaw\data\workspace\`

---

*Last updated: 2026-02-25*
