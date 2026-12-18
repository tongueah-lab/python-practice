# `input().lower().split()` 으로 정규화 + 분리 → dict 빈도 카운트 → 최빈 추적.
text = input()

# 모두 소문자로 정규화하기
words = text.lower().split()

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

# 최고 횟수와 최고 단어 초기화하기
best_count = 0
best_words = ""

# 저장한 단어들을 순회하기
for word in counts:
    # 순회하는 단어들의 횟수사 최고 카운트보다 크면
    if counts[word] > best_count:
        # 최고 횟수가 됨
        best_count = counts[word]
        # 그럼 그 단어가 최고 단어가 됨
        best_words = word

# <단어>: <횟수> 출력하기
print(f"{best_words}: {best_count}")