# 입력 항목들을 set 으로 만들고, `items - allowed` 로 위반 set 을 한 번에 구하세요.
allowed = {"apple", "banana", "cherry", "date", "fig"}
n = int(input())

# 입력 항목들을 set으로 만들기
items_set = set()

# n번 순회하기
for i in range(n):
    # 단어 입력받기
    word = input()
    # 입력한 단어를 items에 넣기
    items_set.add(word)
# 허용 목록이 없는 항목을 추출하기
diff = items_set - allowed
# 위반이 있으면
if diff:
    # 미포함: 출력하기
    print(f"미포함: {' '.join(sorted(diff))}")
# 모두 포함이면
else:
    # 모두 포함 출력하기
    print("모두 포함")