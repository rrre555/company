# 分别测试 cloud1 和 cloud2
import subprocess
import time

print("--- 先测试 cloud2 ---")
cmd2 = 'ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=10 root@10.21.220.72 \'echo "cloud2执行成功: $(date)"\''
print(f"执行: {cmd2}")
result2 = subprocess.run(cmd2, shell=True, capture_output=True, text=True, timeout=15)
print("cloud2 结果:")
print(" stdout:", repr(result2.stdout))
print(" stderr:", repr(result2.stderr))
print(" code:", result2.returncode)

print("\n--- 再测试 cloud1 ---")
cmd1 = 'echo 200316QW@ | ssh -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o ConnectTimeout=10 root@10.21.220.190 \'echo "cloud1执行成功: $(date)"\''
print(f"执行: {cmd1}")
result1 = subprocess.run(cmd1, shell=True, capture_output=True, text=True, timeout=15)
print("cloud1 结果:")
print(" stdout:", repr(result1.stdout))
print(" stderr:", repr(result1.stderr))
print(" code:", result1.returncode)

print("\n--- 最终汇总 ---")
cloud1_ok = result1.returncode == 0
cloud2_ok = result2.returncode == 0
print(f"cloud1: {'✅ 成功' if cloud1_ok else '❌ 失败'}")
print(f"cloud2: {'✅ 成功' if cloud2_ok else '❌ 失败'}")

if cloud1_ok and cloud2_ok:
    print("\n🎉 验证成功！cloud1 和 cloud2 均已成功执行任务。")
else:
    print("\n⚠️ 部分或全部节点执行失败。")
