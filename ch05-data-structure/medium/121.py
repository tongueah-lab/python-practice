# `line.split(",")` 으로 3개 부분으로 나누고 인덱싱 또는 언패킹으로 사용하세요.
line = input()

# 이름, 나이, 점수 3개 부분으
name, age, score = line.split(",")

# 이름 출력하기
print(f"이름: {name}")
# 나이 출력하기
print(f"나이: {age}")
# 점수 출력하기
print(f"점수: {score}")