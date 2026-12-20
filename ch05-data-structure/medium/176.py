# 문자별 빈도 dict 후 sorted(items) 로 사전순 출력. 공백 문자는 건너뜁니다.
s = input()

# 카운트 리스트 만들기
counts = {}

# 입력받은 s순회하기
for i in s:
    # 만약 공백이라면
    if i == " ":
        # 공백 건너띄기
        continue
    # 카운트에 단어가 있다면
    if i in counts:
        # +1하기
        counts[i] += 1
    # 새로운 단어하면 
    else:
        # 1이된다
        counts[i] = 1

# 사전순으로 순회하기
for i in sorted(counts):
    # 결과 출력하기
    print(f"{i}: {counts[i]}")