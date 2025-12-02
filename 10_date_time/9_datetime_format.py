# 9_datetime_format.py

from datetime import datetime

now = datetime.now()

# format codes or directives

print(now.strftime("%d"))  # d က day # day of the month
print(now.strftime("%a")) # web # abbreviated weekday name
print(now.strftime("%m")) # 07 
print(now.strftime("%B")) # B က July ဆို ပြီး name နဲ့ ပြတယ် လကို
print(now.strftime("%y")) # y က 25 ဆို ပြီး အတို ရေးတယ်
print(now.strftime("%Y")) # Y က 2025 ဆို ပြီးအပြည့်အစုံကို ရေးတယ်
print(now.strftime("%a-%m-%Y")) # web-07-2025
print(now.strftime("%d-%B-%Y")) # 16-July-2025
print(now.strftime("%d-%m-%Y")) # 16-07-2025
print(now.strftime("%d/%B/%Y %H:%M:%S")) 
print(now.strftime("%d-%B-%Y %I:%M:%S"))

