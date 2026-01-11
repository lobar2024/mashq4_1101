# 26. KARTA RAQAM (JUDA SODDA TEKSHIRISH)
num = input()
s = 0

for x in num:
    s += int(x)

print(s % 10 == 0)
