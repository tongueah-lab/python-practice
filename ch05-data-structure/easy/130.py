# 점수를 tuple 의 첫 자리로 두면 sort 만으로 점수 기준 정렬.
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

# 점수 정렬하고 오름차순 명단 만들기
sorted_pairs = sorted([(s, n) for n, s in zip(names, scores)])

# 이름: 점수 형태로 출력하기
for score, name in sorted_pairs:
    print(f"{name}: {score}")