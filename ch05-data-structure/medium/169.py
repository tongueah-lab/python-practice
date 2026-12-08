# 차/교집합 결과의 길이만 카운트.
s1_sets = [
    {"윤서", "지우", "민준", "도윤"},
    {"A", "B", "C"},
    {"X", "Y"},
]
s2_sets = [
    {"지우", "민준", "도윤", "예준", "하준"},
    {"A", "B", "C"},
    {"P", "Q"},
]
t = int(input())
s1 = s1_sets[t]
s2 = s2_sets[t]

# 1학기에만 몇 명인지 출력하기
only_first = s1 - s2
print(f"1학기만: {len(only_first)}명")

# 2학기에만 몇 명인지 출력하기
only_second = s2 - s1
print(f"2학기만: {len(only_second)}명")

# 양 학기에 몇 명인지 출력하기
both = s1 & s2
print(f"양학기: {len(both)}명")