import pygame
import tile

def main() :
    player_count = int(input("player count? ")) # 1-4
    player_points = []
    for i in range(player_count) :
        player_points.append(0)

    tile_count = int(input("tile count? ")) # playercount - 64


    placing_phase = True

    while placing_phase :
        for i in range(player_count) : # 0-3
            placing_phase = place_tile(i+1, tile_count)
            tile_count -= 1


    playing_phase = True

    while playing_phase :
        for i in range(player_count) : # 0-3
            playing_phase = play_turn(i+1)

    end_game(player_points)


def place_tile(player, tile_count) :

    #generate and show tile

    #check if possible to place

    if tile_count > 0 :
        print("tile placed")
        return True

    return False



def play_turn(player) :
    #make a players turn
    return False


def end_game(pointlist) :
    #to do: draws
    maxpoints = -100
    maxpointer = 0 #player number
    for i in pointlist :
        if pointlist[i] > maxpoints :
            maxpoints = pointlist[i]
            maxpointer = i + 1

    print("Good game! Player number " + str(maxpointer) + " won with " + str(maxpoints) + " points.")


if __name__ == "__main__" :
    main()