# strict greater 비교로 첫 본 학생 유지.
data_sets = [
    {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95},
    {"A": 80, "B": 90, "C": 70},
    {"X": 50, "Y": 60},
]
t = int(input())
scores = data_sets[t]

# top_name 만들기
top_name = ""
# top_score 값 초기화하기(0점이 있을 수도 있으니까 -1로 설정함)
top_score = -1

# 이름, 점수 순회하기
for name, score in scores.items():
    # 점수가 최고점보다 크면
    if score > top_score:
        # 최고점이됨
        top_score = score
        # 그 최고점을 가진 사람 이름 저장하기
        top_name = name
# 결과 출력하기
print(top_name)