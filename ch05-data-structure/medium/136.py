# 평균 변수 한 번 계산 후 두 그룹 list 에 분류.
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

# 점수 평균 구하기
avg = sum(scores) / len(scores)

# 평균 이상 그룹 리스트 만들기
avg_up = []
# 평균 미만 그룹 리스트 만들기
avg_down = []
# 두 그룹 list에 분류
for name, score in zip(names, scores):
    # 평균 이상이면
    if score >= avg: 
        # 평균 이상 그룹 리스트에 저장하기
        avg_up.append(name)
    # 평균 미만이면
    else:
        # 평균 미만 그룹 리스트에 저장하기
        avg_down.append(name)
# 평균 이상 출력하기
print("평균 이상: " + " ".join(avg_up))
# 평균 미만 출력하기
print("평균 미만: " + " ".join(avg_down))