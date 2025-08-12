import pygame

def main() :
    player_count = int(input("player count?")) # 1-4
    player_points = []
    for i in range(player_count) :
        player_points.append(0)

    #tile_count = int(input(""))

    placing_phase = True

    while placing_phase :
        for i in range(player_count) : # 0-3
            placing_phase = place_tile(i+1)

    playing_phase = True

    while playing_phase :
        for i in range(player_count) : # 0-3
            playing_phase = play_turn(i+1)

    end_game(player_points)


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


def end_game(pointlist) :
    #to do: draws
    maxpoints = -100
    maxpointer = 0 #player number
    for i in pointlist :
        if pointlist[i] > maxpoints :
            maxpoints = pointlist[i]
            maxpointer = i + 1

    print("Good game! Player number " + maxpointer + " won with " + maxpoints + " points.")


if __name__ == "__main__" :
    main()