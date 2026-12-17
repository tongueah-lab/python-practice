# 동률 시 갱신 안 하도록 strict less (<) 사용.
names_sets = [
    ["윤서", "지우", "민준", "서윤", "도윤"],
    ["A", "B", "C"],
    ["X", "Y"],
]
scores_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
names = names_sets[t]
scores = scores_sets[t]

# 평균 구하기
avg = float(sum(scores) / len(names))

# 첫 번째 학생들을 기준으로 만들기
# 최고 이름
best_name = names[0]
# 최고 점수
best_score = scores[0]
# 최고 차이
best_diff = abs(scores[0] - avg)

# 학생들을 끝까지 순회하기
for i in range(len(names)):
    # 차이 계산하기
    diff = abs(scores[i] - avg)
    # 차이가 최고 차이보다 덜나면
    if diff < best_diff:
        # 최고 차이가 됨
        best_diff = diff
        # 그럼 최고 점수도 됨
        best_score = scores[i]
        # 그럼 최고 이름도 됨
        best_name = names[i]
# 결과 출력하기
print(f"{best_name}: {best_score}")