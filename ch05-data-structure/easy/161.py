# 본 사람 set + 중복 set 두 개를 운용. 처음 보면 seen 에, 다시 보면 dups 에 추가.
n = int(input())

# 처음 본 학생들
seen = set()
# 두 번 이상 등록한 학생들
dups = set()

# n번 순회하기
for i in range(n):
    # 이름 입력받기
    name = input().strip()
    # 만약 처음 본 학생 리스트에 이름이 있으면
    if name in seen:
        # 두 번 이상 등록한 학생들 리스트에 추가하기
        dups.add(name)
    # 이름이 없으면
    else:
        # 처음 본 학생 이름에 추가하기
        seen.add(name)
# 중복이 있으면
if dups:
    # 공백 구분으로 한 줄에 출력하기
    print(" ".join(sorted(dups)))
# 중복이 없으면
else:
    # 중복 없음 출력하기
    print("중복 없음")