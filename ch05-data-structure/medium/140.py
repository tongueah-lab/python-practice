# 각 누적 슬라이스의 평균을 모아 한 줄로 출력.
data_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
scores = data_sets[t]

# 결과 리스트 만들기
result = []

# 점수 리스트 n번째까지 순회하기
for i in range(len(scores)):
    # 누적 슬라이스 만들기
    sliced_scores = scores[:i+1]
    # 누적 슬라이스의 평균
    avg = sum(sliced_scores) / len(sliced_scores)
    # 결과 리스트에 점수 저장하기
    result.append(avg)
    
# 소수점 첫째 자리까지 출력하기
print(" ".join(f"{v:.1f}" for v in result))