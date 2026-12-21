# 각 학생마다 scores 를 순회하며 더 높은 점수 개수 + 1.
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

# 이름, 점수 순회하기
for name, score in zip(names, scores):
    # 랭크는 1부터 시작
    rank = 1
    # 점수 순회하기
    for other_score in scores:
        # 자신보다 높은 점수를 받은 학생 수
        if other_score > score:
            # +1 하기
            rank += 1
    # 이름: 등수 출력하기
    print(f"{name}: {rank}등")