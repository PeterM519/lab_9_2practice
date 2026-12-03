# TODO Create abstract Event class here. Remember to inherit from ABC and
# decorate abstract methods with @abstractmethod

from abc import ABC, abstractmethod

from player import Player

class Event(ABC):
    _symbol: str

    def __init__(self, symbol: str) -> None:
        self._symbol = symbol

    def get_symbol(self) -> str:
        return self._symbol

    @abstractmethod
    def encounter(self, player: Player) -> bool:
        pass
