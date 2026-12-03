import random

from player import Player
from event import Event
from forestpatch import ForestPatch
from pond import Pond
from blueberrybush import BlueberryBush
from deerherd import DeerHerd
from bearden import BearDen

def create_forest() -> list[list[ForestPatch]]:
    forest: list[list[ForestPatch]] = []
    for _ in range(5):
        row = []
        for _ in range(5):
            row.append(ForestPatch())
        forest.append(row)
    place_events(forest)
    return forest

def place_random(forest: list[list[ForestPatch]], event: Event) -> None:
    empty = False
    while not empty:
        row = random.randint(0, 4)
        column = random.randint(0, 4)
        empty = forest[row][column].get_event() is None
    forest[row][column].add_event(event)

def place_events(forest: list[list[ForestPatch]]) -> None:
    forest[0][0].add_event(BlueberryBush())
    forest[4][4].add_event(BlueberryBush())
    forest[0][4].add_event(Pond())
    forest[4][0].add_event(DeerHerd())
    for _ in range(3):
        place_random(forest, BearDen())

def main() -> None:
    # TODO Remove `pass` below, and write your main function here.
    # Remember to obey the course's style and design guide. Don't put too
    # much code here.
    forest = create_forest()
    player = Player()

if __name__ == '__main__':
    main()
