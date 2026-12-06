# 공백 제거 + 소문자 변환 후 슬라이싱 `s[::-1]` 로 역순을 만들어 원본과 비교하세요.
s = input()

# 공백 제거 + 소문자 변환 후
normalized = s.replace(" ", "").lower()
# 슬라이싱으로 역순 만들기
reversed_text = normalized[::-1]
# 회문이면 회문 출력하기
if normalized == reversed_text:
    print("회문")
# 아니면 회원 아님 출력하기
else:
    print("회문 아님")