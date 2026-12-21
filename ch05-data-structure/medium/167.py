# `set(words)` 로 중복 제거 → `len` 으로 카운트, `sorted` 로 출력.
words = input().split()

# 중복 제거하기
unique_words = set(words)

# 단어 종류 수 출력하기
print(f"종류: {len(unique_words)}")
# 유일 단어들의 정렬 명단 출력하기
print(" ".join(sorted(unique_words)))