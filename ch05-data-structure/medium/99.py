# 두 set 의 대칭 차집합은 (a|b) - (a&b) 와 같음.
a_sets = [
    {"윤서", "지우", "민준", "도윤"},
    {"A", "B", "C"},
    {"X", "Y", "Z"},
]
b_sets = [
    {"지우", "도윤", "예준", "하준"},
    {"A", "B", "C"},
    set(),
]
t = int(input())
a = a_sets[t]
b = b_sets[t]

# 두 set의 대칭 차집합 변수 만들기
sym_diff = (a | b) - (a & b)
# 정렬해 공백 구분 한 줄로 출력하기
print(" ".join(sorted(sym_diff)))