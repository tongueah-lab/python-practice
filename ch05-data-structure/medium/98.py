# `seen` 이라는 빈 set을 만들고, 입력마다 `in` 체크 후 처음 중복되면 출력 + break.
n = int(input())

# 'seen'이라는 빈 set 만들기
seen = set()
# n번 순회하기
for _ in range(n):
    # 단어 반복 입력받기
    word = input()
    # 단어가 중복되면
    if word in seen:
        # 그 단어를 출력하기
        print(word)
        # 반복문 멈추기
        break
    # seen에 새 단어 넣기
    seen.add(word)
# 중복이 없으면
else:
    # "중복 없음" 출력하기
    print("중복 없음")