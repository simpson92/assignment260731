from game_manager import game_manager_menu, input_number, process

print(" ===== 게임 관리 프로그램 ===== ")

while True:
    print()
    try:
        game_manager_menu()
        num = input_number()

        if process(num) == 0:
            break


    except Exception as e:
        print(e)


