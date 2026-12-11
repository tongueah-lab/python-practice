# `enumerate(labels[:n])` 으로 (인덱스, 이름) 쌍을 얻고, dict comp 로 {이름: 인덱스} 를 만드세요.
labels = ["cat", "dog", "bird", "fish", "lion"]
n = int(input())

# 앞에서 n개만 자르기
sub_labels = labels[:n]
# {이름: 인덱스} 매필 만들기
mapping = {name: i for i, name in enumerate(sub_labels)}

# "이름: 인덱스"로 출력하기
for name, idx in mapping.items():
    print(f"{name}: {idx}")