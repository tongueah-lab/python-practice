# 각 줄을 `split(",")` 한 후 두 번째 토큰을 int 로 변환해 누적 합산.
n = int(input())

# 값 초기화하기
total_score = 0

# n만큼 순회하기
for _ in range(n):
    # 입력받기
    name, score = input().split(",")
    # 두번째 인덱스를 숫자로 바꿔서 더하기
    total_score += int(score)

# 평균 구하기
average_score = total_score / n
# 결과 출력하기
print(f"평균: {average_score:.1f}")