# 평균을 먼저 계산, `abs(scores[name] - avg)` 를 f-string `:.1f` 로 포맷.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
name = input()

# 평균 구하기
average = sum(scores.values()) / len(scores)

# 입력한 학생의 점수와 전체 평균의 차이(절댓값) 출력하기
difference = abs(scores[name] - average)
print(f"차이: {difference:.1f}")