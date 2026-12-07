# 빈 두 리스트를 만들고 items() 순회로 분류. 출력 시 빈 그룹 처리에 주의.
scores = {"윤서": 85, "지우": 92, "민준": 65, "서윤": 78, "도윤": 95}
cutoff = int(input())

# 합격 리스트 만들기
passed_names = []
# 불합격 리스트 만들기
failed_names = []
# 점수 리스트 순회하기
for name, score in scores.items():
    # cutoff 이상이면
    if score >= cutoff: 
        # 합격 리스트에 이름 저장하기
        passed_names.append(name)
    # 점수가 미만이면
    else:
        # 불합격 리스트에 이름 저장하기
        failed_names.append(name)

# 합격 이름들 출력하기
print("합격: " + " ".join(passed_names))
# 불합격 이름들 출력하기
print("불합격: " + " ".join(failed_names))