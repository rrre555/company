# 使用 PowerShell 脚本以管理员身份运行 ZeroTier CLI

# 创建临时脚本
$script = @"
`$token = Get-Content 'C:\ProgramData\ZeroTier\One\authtoken.secret' -Raw
echo "Token: `$token"
zerotier-cli join 8d1c312afa79bdea
zerotier-cli listnetworks
"@

# 保存脚本
$scriptPath = "$env:TEMP\zerotier_join.ps1"
$script | Out-File -FilePath $scriptPath -Encoding UTF8

# 以管理员身份运行
Start-Process powershell -Verb RunAs -ArgumentList "-ExecutionPolicy Bypass -File `"$scriptPath`"" -Wait

# 清理
Remove-Item $scriptPath -ErrorAction SilentlyContinue
