# 공통 학생의 s1/s2 점수를 모두 더하고 (학생 수 × 2) 로 나눔.
s1_sets = [
    {"윤서": 85, "지우": 92, "민준": 65, "도윤": 88},
    {"A": 70, "B": 80},
    {"X": 90},
]
s2_sets = [
    {"지우": 88, "민준": 70, "도윤": 95, "예준": 60},
    {"A": 80, "B": 70},
    {"X": 90},
]
t = int(input())
s1 = s1_sets[t]
s2 = s2_sets[t]

# 값 초기화하기
total_scores = 0
# 공통 학생 set
common_students = set(s1.keys()) & set(s2.keys())
# 공통 학생을 더하기
for name in common_students:
    total_scores += s1[name]
    total_scores += s2[name]

# 공통 학생이라면
if common_students:
    # 평균 구하기
    avg = total_scores / (len(common_students) * 2)

# 학생 평균 출력하기
print(f"양 학기 학생 평균: {avg:.1f}")
