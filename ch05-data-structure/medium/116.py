# `text.split()` 은 공백 기준으로 단어 리스트를 반환합니다. N-1 인덱스로 접근.
text = input()
n = int(input())

# 단어 변수 만들기
words = text.split()

# n이 단어 개수를 초과하면
if n > len(words):
    # "없음" 출력하기
    print("없음")
# 초과하지 않으면
else:
    # n번째 단어를 출력하기
    print(words[n - 1])