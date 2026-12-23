# 기존 N명을 받아 리스트에 append 한 뒤, 마지막에 입력된 새 학생을 insert(0, ...) 로 넣으세요.
n = int(input())

# 결과 리스트 만들기
result = []
# n번 반복하기
for _ in range(n):
    # 이름 입력받기
    name = input()
    # 이름을 결과 리스트에 넣기
    result.append(name)

# 새로운 학생 입력받기
new_student = input()
# 결과 리스트에 0번째 위치에 넣기
result.insert(0, new_student)

# 결과 출력하기
print(" ".join(result))