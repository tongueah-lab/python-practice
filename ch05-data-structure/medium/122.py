# `"@" in email` 로 검사 후 `email.split("@")` 의 두 번째 원소를 사용하세요.
email = input()

# 이메일에 @가 있으면
if "@" in email:
    # @ 뒤 도메인 부분을 출력하기
    domain = email.split("@")[1]
    print(domain)
# @가 없으면
else:
    # 유효하지 않은 이메일이라고 출력하기
    print("유효하지 않은 이메일")