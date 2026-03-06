# 自动输入密码连接 cloud1
import subprocess
import sys

def run_ssh_cmd(host, cmd, password):
    """使用 plink (PuTTY) 自动输入密码"""
    # 尝试使用 PowerShell 的方式
    ps_cmd = f'''
    $secpasswd = ConvertTo-SecureString "{password}" -AsPlainText -Force
    $credential = New-Object System.Management.Automation.PSCredential ("root", $secpasswd)
    $session = New-SSHSession -ComputerName {host} -Credential $credential -AcceptKey
    Invoke-SSHCommand -SessionId $session.SessionId -Command "{cmd}"
    Remove-SSHSession -SessionId $session.SessionId
    '''
    
    # 或者用更简单的方式 - echo 管道
    simple_cmd = f'echo {password} | ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@{host} "{cmd}"'
    
    print(f"执行命令: {simple_cmd}")
    result = subprocess.run(simple_cmd, shell=True, capture_output=True, text=True)
    print(f"stdout: {result.stdout}")
    print(f"stderr: {result.stderr}")
    print(f"returncode: {result.returncode}")
    return result

# 测试 cloud1
print("=== 测试 cloud1 ===")
result1 = run_ssh_cmd("10.21.220.190", 'echo "cloud1 执行成功，当前时间: $(date)"', "200316QW@")

print("\n=== 测试 cloud2 ===")
# cloud2 用密钥，不用密码
result2 = subprocess.run(
    'ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@10.21.220.72 \'echo "cloud2 执行成功，当前时间: $(date)"\'',
    shell=True,
    capture_output=True,
    text=True
)
print(f"cloud2 stdout: {result2.stdout}")
print(f"cloud2 stderr: {result2.stderr}")
print(f"cloud2 returncode: {result2.returncode}")
