# split() 후 길이 기준으로 추적 변수를 갱신하세요. 동률 시 갱신하지 않으면 먼저 나온 단어가 유지됩니다.
text = input()

# 공백으로 구분된 단어들 입력 받기
words = text.split()

# 입력한 단어 첫번째를 가장 긴 단어로 지정함
longest_word = words[0]

# 입력받은 단어들을 순회함
for w in words:
    # 순회한 단어가 가장 긴 단어라고 지정한 단어보다 크면
    if len(w) > len(longest_word):
        # 가장 긴 단어는 바뀜
        longest_word = w
# 결과 출력하기
print(longest_word)