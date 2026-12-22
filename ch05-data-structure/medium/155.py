# `{v: k for k, v in scores.items()}` 으로 역방향 dict 를 만들면 조회가 깔끔합니다.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
target = int(input())

# 역방향 조회하기
result = {v: k for k, v in scores.items()}

# 역방향 순서dp 타겟이 있으면
if target in result:
    # 학생 이름 출력하기
    print(result[target])
# 타겟이 없으면
else:
    # 없음 출력하기
    print("없음")