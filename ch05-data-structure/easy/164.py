# 입력을 split 후 각 토큰을 int로 변환해 set에 추가, list 순회로 `in` 검사 후 카운트.
scores = [85, 70, 92, 95, 88, 100, 65, 90, 85, 95]

# 빈 집합 만들기
allowed = set()

# 입력받은걸 하나씩 확인하기
for i in input().split():
    # 정수로 바꿔서 집합에 넣기
    allowed.add(int(i))

# 카운트 변수 만들기
count = 0

# 점수 리스트 순회하기
for i in scores:
    # 허용 점수에 속하면
    if i in allowed:
        # 카운트 세기
        count += 1
# 결과 출력하기
print(count)