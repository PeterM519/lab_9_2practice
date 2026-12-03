# TODO Create DeerHerd class here
from typing import override

from player import Player
from event import Event

class DeerHerd(Event):
    def __init__(self) -> None:
        super().__init__('D')

    @override
    def encounter(self, player: Player) -> bool:
        if not player.is_hungry() and not player.is_thirsty():
            player.win()
            print('You\'ve finished browsing for the day and arrived safely '
                'back at the herd.')
        return False
