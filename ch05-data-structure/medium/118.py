# `text.split(",")` 으로 분리 → `new_sep.join(parts)` 으로 다시 결합.
text = input()
new_sep = input()

# text.split(",")로 분리
parts = text.split(",")
#new_sep.join(parts)로 다시 결합
print(new_sep.join(parts))