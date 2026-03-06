import ctypes
import sys
import subprocess
import os

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    # 重新以管理员身份运行
    print("需要管理员权限，正在重新启动...")
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()

print("已获得管理员权限")

# 读取 auth token
token_path = r"C:\ProgramData\ZeroTier\One\authtoken.secret"
try:
    with open(token_path, 'r') as f:
        token = f.read().strip()
    print(f"Auth Token: {token[:10]}...")
except Exception as e:
    print(f"读取 token 失败: {e}")
    token = None

# 加入网络
zerotier_cli = r"C:\Program Files (x86)\ZeroTier\One\zerotier-cli.bat"
if os.path.exists(zerotier_cli):
    print(f"\n加入网络 8d1c312afa79bdea...")
    result = subprocess.run([zerotier_cli, "join", "8d1c312afa79bdea"], capture_output=True, text=True)
    print(f"输出: {result.stdout}")
    if result.stderr:
        print(f"错误: {result.stderr}")
    
    print(f"\n查看网络状态...")
    result = subprocess.run([zerotier_cli, "listnetworks"], capture_output=True, text=True)
    print(f"输出: {result.stdout}")
    
    print(f"\n查看本机信息...")
    result = subprocess.run([zerotier_cli, "info"], capture_output=True, text=True)
    print(f"输出: {result.stdout}")
else:
    print(f"未找到 zerotier-cli: {zerotier_cli}")

print("\n完成！")
input("按回车键退出...")
