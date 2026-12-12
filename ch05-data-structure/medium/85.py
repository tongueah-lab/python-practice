# 빈 그룹은 라벨 뒤에 공백 없이 끝나도록 처리.
data_sets = [
    {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95, "예준": 50},
    {"A": 78, "B": 95, "C": 55},
    {"윤서": 100, "지우": 95, "민준": 90},
]
t = int(input())
scores = data_sets[t]

# A 리스트 만들기
A = []
# B 리스트 만들기
B = []
# C 리스트 만들기
C = []
# F 리스트 만들기
F = []

# data_set 순회하기
for name, score in scores.items():
    # 점수가 90점이 넘는 A이면
    if score >= 90:
        # A 리스트에 이름 저장하기
        A.append(name)
    # 점수가 80~89점 사이인 B이면
    elif score >= 80:
        # B 리스트에 이름 저장하기
        B.append(name)
    # 점수가 70~79점 사이인 C이면
    elif score >= 70:
        # C 리스트에 이름 저장하기
        C.append(name)
    # 점수가 70점 미만인 F이면
    elif score < 70:
        # F 리스트에 이름 저장하기
        F.append(name)

# 등급이 A이면
if A:
    # A: 이름들 출력하기
    print("A:", " ".join(A))
# A가 아니면
else:
    # A: 만 출력하기
    print("A:")
# 등급이 B이면
if B:
    # B: 이름들 출력하기
    print("B:", " ".join(B))
# B가 아니면
else:
    # B: 만 출력하기
    print("B:")
# 등급이 C이면
if C:
    # C: 이름들 출력하기
    print("C:", " ".join(C))
# C가 아니면
else:
    # C: 만 출력하기
    print("C:")
# 등급이 F이면
if F:
    # F: 이름들 출력하기
    print("F:", " ".join(F))
# F가 아니면
else:
    # F: 만 출력하기
    print("F:")