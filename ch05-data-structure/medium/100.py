# 부분집합 검사는 `items <= allowed` 또는 `items.issubset(allowed)` 로 한 줄에 가능합니다.
allowed = {"apple", "banana", "cherry", "date", "fig"}
n = int(input())

# items라는 set만들기
items = set()
# n번 순회하기
for _ in range(n):
    # items 집합에 항목 추가하기
    items.add(input())
    
# 검사 set이 allowed의 부분집합이면
if items <= allowed:
    # "모두 포함" 출력하기
    print("모두 포함")
    # 하나라도 허용되지 않은 항목이 있으면
else:
    # "미포함 있음" 출력하기
    print("미포함 있음")