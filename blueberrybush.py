# TODO Create BlueberryBush class here
from typing import override

from player import Player
from event import Event

class BlueberryBush(Event):
    def __init__(self) -> None:
        super().__init__('B')

    @override
    def encounter(self, player: Player) -> bool:
        print('You chow down on some tasty blueberries.')
        player.eat()
        return True
