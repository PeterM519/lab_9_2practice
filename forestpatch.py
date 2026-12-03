# TODO Create ForestPatch class here
import typing

from event import Event

class ForestPatch:
    _event: typing.Optional[Event]
    
    def __init__(self) -> None:
        self._event = None

    def get_event(self) -> typing.Optional[Event]:
        return self._event

    def add_event(self, event: Event) -> None:
        self._event = event
