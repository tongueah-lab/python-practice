# 외부 순회 + 내부 dict sum/len 으로 학생별 평균.
data_sets = [
    {
        "윤서": {"수학": 85, "영어": 90, "과학": 78},
        "지우": {"수학": 92, "영어": 88, "과학": 95},
        "민준": {"수학": 65, "영어": 70, "과학": 80},
    },
    {
        "A": {"수학": 90, "영어": 80},
        "B": {"수학": 70, "영어": 80},
    },
    {
        "혼자": {"수학": 80},
    },
]
t = int(input())
students = data_sets[t]

# 데이터 셋 리스트 이름, 과목으로 순회하기
for name, subs in students.items():
    # 각 학생 평균 구하기
    average_score = sum(subs.values()) / len(subs)
    # 이름: 평균 소수 한 자리까지 출력하기
    print(f"{name}: {average_score:.1f}")