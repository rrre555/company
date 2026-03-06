# 简化版测试
import subprocess
import time

print("=== 先测试 cloud2（免密码）===")
cmd2 = 'ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@10.21.220.72 \'echo "cloud2 执行成功，当前时间: $(date)"\'
print(f"执行: {cmd2}")
result2 = subprocess.run(cmd2, shell=True, capture_output=True, text=True)
print(f"cloud2 输出:\n{result2.stdout}")
print(f"cloud2 错误:\n{result2.stderr}")
print(f"cloud2 返回码: {result2.returncode}")

print("\n=== 再测试 cloud1（用密码）===")
# 用 sshpass 的方式（Windows 上没有 sshpass，但我们可以用另一种方式
# 直接用 plink 或者用 PowerShell
# 这里先用一个简单的方式
print("尝试直接用简单的方式...")

# 或者用我之前写的简单脚本
print("让我换一个思路，直接用 expect 的方式在 Windows 上不可用，所以我试试用密码连接。我试试用 sshpass，但Windows 方式在 Windows 上不可用。让我用另一种方式:")

# 让我先确认 cloud2 的结果先出来
print("\ncloud2 结果已出来了，让我整理一下:")
print("---")
print(result2.stdout)
print("---")
