# (점수, 이름) tuple 리스트로 묶어 sort(reverse=True) 후 N-1 인덱스로 접근.
names  = ["윤서", "지우", "민준", "서윤", "도윤"]
scores = [85, 92, 65, 78, 95]
n = int(input())

# 리스트 새로 만들기
pairs = []

# (점수, 이름) 리스트로 묶기
for score, name in zip(scores, names):
    # 새 리스트에 점수, 이름 저장하기
    pairs.append((score, name))

# 내림차순으로 정렬하기
pairs.sort(reverse=True)
# 양의 정수 N(1부터 시작)
score, name = pairs[n - 1] 
# 이름: 점수 출력하기
print(f"{name}: {score}")