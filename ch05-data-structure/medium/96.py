# `set(input().split())` 으로 중복을 제거하고, `sorted()` 로 정렬한 뒤 join 으로 출력하세요.

# 중복 제거하기
words = set(input().split())

# 정렬하고 띄어서 출력하기
print(" ".join(sorted(words)))