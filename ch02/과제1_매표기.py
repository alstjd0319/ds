while True:
    age = input("나이를 입력하세요: ")
    if  age.isdigit():
        age = int(age)  
        break
    print(f"숫자만 입력해 주세요")
    continue

while True:
    time = input("상영 시각을 입력하세요: ")
    if  time.isdigit(): 
        time = int(time)
        break
    print(f"숫자만 입력해 주세요")
    continue

guest = int(age)
time = int(time)

if 0 <= guest <= 6:
    #print(f"영유아")
    guest = "영유아"
    cost = 0
elif 7 <= guest <= 12:
    #print(f"어린이")
    guest = "어린이"
    cost = 7000
elif 13 <= guest <= 18:
    #print(f"청소년")
    guest = "청소년"
    cost = 9000
elif 19 <= guest <= 64:
    #print(f"일반")
    guest = "일반"
    cost = 12000
elif 65 <= guest <= 120:
    #print(f"경로")    
    guest = "경로"
    cost = 6000

print("=" * 40)
print(f"{'한빛시네마 입장권' :^30}")
print("-" * 40)
print(f"관람객 : {guest}({age}세)")
print(f"상영 시각 : {time}시")
print(f"기본 요금 : {cost:,}원")
if 0 <= time < 10:
   discount = cost * 0.2
   print(f"조조 할인 : {discount:,.0f}원")
   print("-" * 40)
   print(f"결제 금액 : {cost - discount:,.0f}원")
else:
    print("-" * 40)
    print(f"결제 금액 : {cost:,}원")

# print(f"결제 금액 : {cost - discount:,.0f}원")
print("=" * 40)
