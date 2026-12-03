# TODO Create Pond class here
from abc import abstractmethod
from typing import override

from player import Player
from event import Event

class Pond(Event):
    def __init__(self) -> None:
        super().__init__('P')

    @override
    def encounter(self, player: Player) -> bool:
        if player.is_thirsty():
            print('You drink from the pond.')
            player.drink()
        else:
            print('You\'re not thirsty.')
        return False
