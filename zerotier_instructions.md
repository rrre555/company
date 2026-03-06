# 加入 ZeroTier 网络的步骤

## 方法一：使用 ZeroTier 桌面客户端（推荐）

1. 点击 Windows 开始菜单，搜索 "ZeroTier"
2. 打开 ZeroTier 应用
3. 在系统托盘找到 ZeroTier 图标（右下角）
4. 右键点击图标 → "Join Network"
5. 输入网络 ID: `8d1c312afa79bdea`
6. 点击 "Join"

## 方法二：使用命令行（管理员权限）

以管理员身份打开 PowerShell，然后运行：

```powershell
# 加入网络
zerotier-cli join 8d1c312afa79bdea

# 查看网络状态
zerotier-cli listnetworks

# 查看本机信息
zerotier-cli info
```

## 方法三：通过 Web 界面添加

1. 在浏览器中访问: https://my.zerotier.com/network/8d1c312afa79bdea
2. 找到 "Add Member Device" 或 "添加成员设备" 按钮
3. 输入你的设备信息

## 网络信息

- **网络 ID**: 8d1c312afa79bdea
- **网络名称**: my-first-network (我的第一个网络)
- **当前设备数**: 6
- **已授权设备**: 3

## 加入后验证

加入网络后，可以使用以下命令验证连接：

```powershell
# 查看分配的 ZeroTier IP
zerotier-cli listnetworks

# 测试与其他设备的连通性
ping <其他设备的ZT IP>
```
