# TODO Create BearDen class here
from typing import override

from player import Player
from event import Event

class BearDen(Event):
    _encountered: bool

    def __init__(self) -> None:
        super().__init__(' ')
        self._encountered = False

    @override
    def encounter(self, player: Player) -> bool:
        if not self._encountered:
            self._encountered = True
            print('Whew, that was close! You almost woke a nearby bear.')
            player.move_back()
        else:
            print('You woke a nearby bear. It\'s hungry. Game over.')
            player.lose()
        return False
