# 5개 카운터 + if/elif 분기로 분류.
data_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
scores = data_sets[t]

# 5개 카운터 변수 0 초기화하기
count_a = count_b = count_c = count_d = count_f = 0

# 점수 리스트 순회하기
for s in scores:
    # A(90점 이상)가 있으면
    if s >= 90:
        # 카운터 변수 +1
        count_a += 1
    # B(80~89점)이면
    elif s >= 80:
        # 카운터 변수 +1
        count_b += 1
    # C(70~79점)이면
    elif s >= 70:
        # 카운터 변수 +1
        count_c += 1
    # D(60~69점)이면
    elif s >= 60:
        # 카운터 변수 +1
        count_d += 1
    # F(60 미만)이면 
    else:
        # 카운터 변수 +1
        count_f += 1

# A 인원 수 출력하기
print(f"A: {count_a}")
# B 인원 수 출력하기
print(f"B: {count_b}")
# C 인원 수 출력하기
print(f"C: {count_c}")
# D 인원 수 출력하기
print(f"D: {count_d}")
# F 인원 수 출력하기
print(f"F: {count_f}")