# 컴퓨터 패턴과 비교하여 승패를 판정하세요.
n = int(input())

# 컴퓨터 첫 패턴 "바위"
comp = "바위"

# 승 초기화
win_count = 0
# 패 초기화
lose_count = 0
# 무 초기화
draw_count = 0

# 1판부터 n판까지 반복하기
for i in range(1, n + 1):
    # 플레이어의 선택 입력받기
    player_choice = input()
    
    # 컴퓨터가 "바위"이고
    if comp == "바위":
        # 플레이어가 "보"를 내면
        if player_choice == "보":
            # 승 +=1
            win_count += 1
            result = "승" 
        # 플레이어가 "가위"를 내면
        elif player_choice == "가위":
            # 패 += 1
            lose_count += 1
            result = "패"
        # 플레이가 "바위"를 내면
        else:
            # 무 += 1
            draw_count += 1
            result = "무"

    # 컴퓨터가 "보"를 내고
    elif comp == "보":
        # 플레이어가 "가위"를 내면
        if player_choice == "가위":
            # 승 += 1
            win_count += 1
            result = "승"
        # 플레이어가 "바위"를 내면
        elif player_choice == "바위":
            # 패 += 1
            lose_count += 1
            result = "패"
        # 플레이거가 "보"를 내면
        else:
            # 무 += 1
            draw_count += 1
            result = "무"
    
    # 컴퓨터가 "가위"를 내고
    elif comp == "가위":
        # 플레이어가 "바위"를 내면
        if player_choice == "바위":
            # 승 += 1
            win_count += 1
            result = "승"
        # 플레이어가 "보"를 내면
        elif player_choice == "보":
            # 패 += 1
            lose_count += 1
            result = "패"
        # 플레이어가 "가위"를 내면
        else:
            # 무 += 1
            draw_count += 1
            result = "무"

    # "{i}판: 플레이어(player_choice) vs 컴퓨터(comp) -> {result}" 출력하기
    print(f"{i}판: 플레이어({player_choice}) vs 컴퓨터({comp}) -> {result}")

    # 컴퓨터 순서 지정하기
    if comp == "바위":
        comp = "보"
    elif comp == "보":
        comp = "가위"
    elif comp == "가위":
        comp = "바위"

# 전적: {A}승 {B}패 {C}무 출력하기
print(f"전적: {win_count}승 {lose_count}패 {draw_count}무")