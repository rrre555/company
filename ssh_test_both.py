# 再试一次 cloud1
import subprocess

print("=== 测试 cloud1（用密码）===")
cmd = 'echo 200316QW@ | ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@10.21.220.190 \'echo "cloud1 执行成功，当前时间: $(date)"\''
print(f"执行: {cmd}")
result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
print(f"cloud1 输出:\n{result.stdout}")
print(f"cloud1 错误:\n{result.stderr}")
print(f"cloud1 返回码: {result.returncode}")

print("\n=== 测试 cloud2（免密码）===")
cmd2 = 'ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null root@10.21.220.72 \'echo "cloud2 执行成功，当前时间: $(date)"\''
print(f"执行: {cmd2}")
result2 = subprocess.run(cmd2, shell=True, capture_output=True, text=True)
print(f"cloud2 输出:\n{result2.stdout}")
print(f"cloud2 错误:\n{result2.stderr}")
print(f"cloud2 返回码: {result2.returncode}")

print("\n=== 汇总结果 ===")
print(f"cloud1 状态: {'成功' if result.returncode == 0 else '失败'}")
print(f"cloud2 状态: {'成功' if result2.returncode == 0 else '失败'}")
