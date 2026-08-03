import webbrowser

from model.game import Game


def game_manager_menu():
    print(" < Game Manager > ")
    print("0. 게임매니저 종료")
    print("1. 게임 등록")
    print("2. 게임 목록")
    print("3. 게임 바로가기")
    print("4. 게임 삭제")

def input_number():
    return int(input("메뉴 번호 : "))

def process(num):
    match num:
        case 0:
            return 0
        case 1:
            enroll_game()
        case 2:
            game_info()
        case 3:
            game_list()
        case 4:
            remove_game()




# 게임 등록
game_l = []
def enroll_game():
    print("[ - 게임 등록 - ]")
    n = input("name : ")
    r = input("rank : ")

    if n == "오버워치":
        homepage = "https://kr.battle.net/"
    elif n == "서든어택":
        homepage =  "https://sa.nexon.com/"
    elif n == "메이플":
        homepage = "https://maplestory.nexon.com/Home/Main"
    else:
        homepage = None

    game = Game(name = n, rank = r,homepage = homepage)
    game_l.append(game)
    print("등록 완료!")

# 게임 목록 조회
def game_list():
    print("[ - 게임 바로가기 - ]")
    for index, game in enumerate(game_l):
        print(f"[{index}] - {game.name}")

    number = int(input("게임 번호 : "))

    game = game_l[number]

    if game.homepage:
        webbrowser.open(game.homepage)



# 게임 목록 조회
def game_info():
    print("[ - 게임 목록 - ]")
    for game in game_l:
        print(game)

# 게임 삭제
def remove_game():
    print("[ - 게임 삭제 - ]")
    number = int(input("number : "))
    game = game_l[number]
    del game_l[number]
    print(f"{game.name} 삭제 완료!")
