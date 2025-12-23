class Accumator:
    def __init__(self) ->None:
        self._count=0
    
    @property
    def count(self) ->int:
        return self._count
    
    def add(self, more: int = 1) -> None:
        if not isinstance(more, int):
            raise TypeError(f"Expected int, got {type(more).__name__}")
        self._count += more


