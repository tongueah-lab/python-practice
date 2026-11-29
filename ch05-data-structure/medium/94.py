# set 도 `for x in s:` 로 순회할 수 있습니다 (순서는 보장되지 않음). 정렬 후 출력.
numbers = {1, 5, 3, 8, 2, 10, 7, 4}
cutoff = int(input())

# 결과 리스트 만들기
result = []

# 정수 set 순회하기
for x in numbers:
    # cutoff이상인 원소를 골라
    if x >= cutoff:
        # 결과 리스트에 저장하기
        result.append(x)

# set은 순서가 명확하지 않아서 정렬시키기
result.sort()

# 결과 출력하기
print(*result)