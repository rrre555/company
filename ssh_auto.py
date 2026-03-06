# SSH 自动输入密码脚本
import subprocess
import sys

# 使用 sshpass 或 expect 来自动输入密码
# 但 Windows 上可能没有这些工具，让我用另一种方式

# 尝试使用 plink (PuTTY 的命令行工具)
import os

# 设置环境变量来避免交互
os.environ['SSH_ASKPASS'] = 'echo'
os.environ['DISPLAY'] = ':0'

# 使用 ssh 并尝试自动输入密码
# 这里需要用 echo 管道方式
cmd = 'echo 200316QW@ | ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=10 root@10.21.220.198 "echo cloud1通了"'

result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print(f"stdout: {result.stdout}")
print(f"stderr: {result.stderr}")
print(f"returncode: {result.returncode}")
