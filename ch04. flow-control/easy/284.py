# 검증용 while 루프와 자릿수 분해용 while 루프 두 개를 순차로 사용하세요 (중첩 아님).
number = int(input())

# 입력값이 0 이하이면
while number <= 0:
    # "양의 정수를 입력하세요" 출력한 뒤
    print("양의 정수를 입력하세요")
    # 양의 정수가 들어올 때까지 다시 입력받기
    number = int(input())

# 총 합 초기화하기
total = 0
# 입력값이 0 초과이면
while number > 0:
    # 총 합에 맨뒷자리 숫자꺼내서 더하기
    total += number % 10
    # 입력받은 숫자의 맨 뒷자리 꺼내기
    number = number // 10

# 결과 출력하기
print(total)