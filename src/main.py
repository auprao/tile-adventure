import pygame

def main() :
    player_count = int(input("player count?")) # 1-4

    placing_phase = True

    while placing_phase :
        for i in range(player_count) : # 0-3
            placing_phase = place_tile(i+1)

    playing_phase = True

    while playing_phase :
        for i in range(player_count) :
            playing_phase = play_turn(i+1)

    end_game()


def place_tile(player) :
    #generate and show tile

    #have player place tile if possible
    #if placed
    return True
    #if impossible or all tiles placed
    return False


def play_turn(player) :
    #make a players turn
    return True


def end_game() :
    print("bye bye")


if __name__ == "__main__" :
    main()