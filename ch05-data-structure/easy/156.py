# set 으로 중복 제거 + 정렬 + 출력.
data_sets = [
    ["윤서", "지우", "민준", "윤서", "도윤", "지우", "예준"],
    ["A", "B", "C"],
    ["혼자", "혼자", "혼자"],
]
t = int(input())
names = data_sets[t]

# 이름 중복 제거하기
unique_names = set(names)
# 이름 정렬하기
sorted_names = sorted(unique_names)

# 총 몇 명인지 출력하기
print(f"총 {len(unique_names)}명")
# 한 칸 씩 띄어서 이름 출력하기
print(" ".join(sorted_names))