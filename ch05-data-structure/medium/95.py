# 빈 그룹은 라벨 뒤 공백 없이 끝.
s1_sets = [
    {"윤서", "지우", "민준"},
    {"A", "B", "C"},
    {"X", "Y"},
]
s2_sets = [
    {"지우", "민준", "도윤", "예준"},
    {"A", "B", "C"},
    {"P", "Q"},
]
t = int(input())
s1 = s1_sets[t]
s2 = s2_sets[t]

# 1학기에만 있는 학생
only1 = sorted(s1 - s2)
# 2학기에만 있는 학생
only2 = sorted(s2 - s1)
# 양 학기에 모두 있는 학생
both = sorted(s1 & s2)

# 1학기에만 있는 학생 출력하기
if only1:
    print("1학기만:", *only1)
# 없으면 "1학기만:" 출력하기
else:
    print("1학기만:")
# 2학기에만 있는 학생 출력하기
if only2:
    print("2학기만:", *only2)
# 없으면 "2학기만:" 출력하기
else:
    print("2학기만:")
# 양 학기에만 있는 학생 출력하기
if both:
    print("양학기:", *both)
# 없으면 "양학기:" 출력하기
else:
    print("양학기:")