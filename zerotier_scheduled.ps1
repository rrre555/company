# 创建计划任务来以管理员身份运行 ZeroTier 命令

$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-Command `& 'C:\Program Files (x86)\ZeroTier\One\zerotier-cli.bat' join 8d1c312afa79bdea"
$trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddSeconds(5)
$principal = New-ScheduledTaskPrincipal -UserId "$env:USERNAME" -RunLevel Highest
$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries

Register-ScheduledTask -TaskName "ZeroTierJoinNetwork" -Action $action -Trigger $trigger -Principal $principal -Settings $settings -Force

Start-ScheduledTask -TaskName "ZeroTierJoinNetwork"

Start-Sleep -Seconds 5

# 检查状态
& "C:\Program Files (x86)\ZeroTier\One\zerotier-cli.bat" listnetworks

# 清理
Unregister-ScheduledTask -TaskName "ZeroTierJoinNetwork" -Confirm:$false
