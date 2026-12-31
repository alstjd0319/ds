age = input("나이를 입력하세요: ")
time = input("상영 시각을 입력하세요:")

guest = int(age)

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

print(f"관람객 : {guest}")