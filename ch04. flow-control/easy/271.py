# 누적합 변수를 두고, K 이하인 원소는 continue로 건너뛰세요.
nums = [3, -2, 5, 0, -7, 4, -1, 6]
k = int(input())

# 합계 초기화하기
total = 0

# 정수 리스트 하나씩 순회하기
for num in nums:
    # k 이하이면
    if num <= k:
        # 건너뛰기
        continue
    # k 초과이면
    else:
        # 더하기
        total += num
# 결과 출력하기
print("합계:", total)