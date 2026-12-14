# 인덱스 0과 len-1만 원래 글자, 나머지는 *
text = input()
result = ""

# 문자 순회하기
for i in range(len(text)):
    # 문자 첫글자거나 마지막 글자면
    if i == 0 or i == len(text) - 1:
        # 결과 문자열에 그대로 이어 붙이기
        result += text[i]
    # 그렇지 않으면
    else:
        # *로 바꿔 저장하기
        result += "*"
        
# 결과 출력하기
print(f"마스킹 결과: {result}")