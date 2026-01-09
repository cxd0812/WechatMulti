import winreg
import os
import re
import json
import sys


def load_cfg():
    config_path = f"C:\\weichat_config.json"
    if False == os.path.exists(config_path):
        return None
    with open(config_path, 'r',encoding="utf-8") as f:
        conf = json.load(f)
    
    path = conf.get("wechat_path","")
    if path and True == os.path.exists(path):
        return path
    return None


def get_wechat_path():
    # 微信通常在这个注册表路径下
    reg_path = r"Software\Tencent\Weixin"
    try:
        # 打开注册表键
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, reg_path) as key:
            # 读取默认值，即微信的 exe 绝对路径
            path, _ = winreg.QueryValueEx(key, "InstallPath")
            return path+"\\Weixin.exe"
    except FileNotFoundError:
        return load_cfg()
        
        
        
# 获取EXE文件的完整路径
exe_path = sys.executable

# 提取文件名
exe_filename = os.path.basename(exe_path)

print(f"当前EXE文件完整路径: {exe_path}")
print(f"当前EXE文件名: {exe_filename}")

ret = re.findall(r"\d+",exe_filename)

if 0 == len(ret):
    n = 2
else :
    n = int(ret[0])

wechat_path = get_wechat_path()

if wechat_path:
    print(f"微信路径为: {wechat_path}")

else:
    input("未在系统中找到微信安装信息,按任意键退出！！")
    sys.exit()
    
    
    
for i in range(n):
    os.startfile(wechat_path)




