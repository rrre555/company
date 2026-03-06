# SSH 自动输入密码脚本 - 试试 10.21.220.190
import subprocess
import os

# 使用 echo 管道方式
cmd = 'echo 200316QW@ | ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=10 root@10.21.220.190 "echo cloud1通了"'

result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print(f"stdout: {result.stdout}")
print(f"stderr: {result.stderr}")
print(f"returncode: {result.returncode}")
