# 以管理员身份运行 ZeroTier CLI 加入网络

# 首先获取 auth token
$authToken = Get-Content "C:\ProgramData\ZeroTier\One\authtoken.secret" -Raw
echo "Auth Token 读取成功"

# 设置环境变量以便 zerotier-cli 使用
$env:ZEROTIER_AUTH_TOKEN = $authToken

# 加入网络
& "C:\Program Files (x86)\ZeroTier\One\zerotier-cli.bat" join 8d1c312afa79bdea

# 等待一下
echo "等待网络连接..."
Start-Sleep -Seconds 3

# 查看网络状态
& "C:\Program Files (x86)\ZeroTier\One\zerotier-cli.bat" listnetworks

# 查看本机 ZeroTier 地址
& "C:\Program Files (x86)\ZeroTier\One\zerotier-cli.bat" info
