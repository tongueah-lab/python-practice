# for문과 isupper(), islower(), isdigit()를 사용하세요.
s = input()
upper = 0
lower = 0
digit = 0
other = 0

# 문자열을 순회하기
for i in s:
    # 대문자가 있으면
    if i.isupper():
        # 대문자 수 세기
        upper += 1
    # 소문자가 있으면
    elif i.islower():
        # 소문자 수 세기
        lower += 1
    # 숫자가 있으면
    elif i.isdigit():
        # 숫자 수 세기
        digit += 1
    # 기타가 있으면
    else:
        # 기타 수 세기
        other += 1

# "대문자: " 출력하기
print(f"대문자: {upper}")
# "소문자: " 출력하기
print(f"소문자: {lower}")
# "숫자: " 출력하기
print(f"숫자: {digit}")
# "기타: " 출력하기
print(f"기타: {other}")