# 분모(max - min) 가 0 인 경우는 입력 데이터에서 보장하지 않음 (모든 시나리오 range > 0).
data_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
scores = data_sets[t]

# 최소값 계산해서 변수 저장
min_score = min(scores)
# 최댓값 계산해서 변수 저장
max_score = max(scores)

# 결과 리스트 만들기
result = []
# 점수 리스트 순회하기
for x in scores:
    # 정규화 식 구하기
    normalized = (x - min_score) / (max_score - min_score)
    # 결과 리스트에 저장하기
    result.append(normalized)
# 소주 점 둘째 자리까지, 셋째 자리에서 반올림 출력하기
print(" ".join(f"{v:.2f}" for v in result))