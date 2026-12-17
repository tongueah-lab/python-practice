# N개 라인을 split 해서 dict 에 저장. 마지막 입력 학번을 int 로 변환해 `in` 검사 후 조회.
n = int(input())

# 점수 리스트 만들기
scores = {}

# n번 순회하기
for i in range(n):
    # 학번, 점수 입력받기
    student_id, score = input().strip().split(",")
    # 점수리스트에 학번 = 학번
    scores[int(student_id)] = int(score)

# q 입력받기
q = int(input())
# 점수에 q가 있으면
if q in scores:
    # q번 학생의 점수 출력하기
    print(scores[q])
# 등록되지 않은 학번이면
else:
    # "없음" 출력하기
    print("없음")