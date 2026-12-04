# 한 줄에 `.strip().lower().replace(...)` 로 체이닝하면 됩니다.
s = input()

# 메서드 체이닝으로 적용해 출력하기
print(s.strip().lower().replace(" ", "_"))