# 빈도 dict 구축 → 2회 이상만 추출 → (-count, name) tuple 정렬로 내림차순.
words = input().split()

# 카운트 리스트 만들기
counts = {}
# 단어 순회하기
for word in words:
    # 단어가 리스트에 있으면 +1하기
    if word in counts:
        counts[word] += 1
    # 새로운 단어면 새로 추가하기
    else:
        counts[word] = 1

# 새 리스트 만들기
items = []
# 단어 순회하기
for word in counts:
    # 2회 이상 등장한 단어면
    if counts[word] >= 2:
        # 새 리스트에 저장하기
        items.append((counts[word], word))

# 2회 이상 리스트라면
if items:
    # 내림찬순으로 단어: 횟수 형식으로 한 줄씩 출력
    items.sort(reverse=True)
    for count, word in items:
        print(f"{word}: {count}")
# 모든 단어가 1회씩이면
else:
    # 중복 없음 출력하기
    print("중복 없음")