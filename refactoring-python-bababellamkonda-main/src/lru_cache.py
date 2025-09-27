#!/usr/bin/env python3
from typing import Any, Optional

class LRUCache:
    """
    A Least Recently Used (LRU) cache keeps items in the cache until it reaches its size
    and/or item limit (only item in our case). In which case, it removes an item that was accessed
    least recently.
    An item is considered accessed whenever `has`, `get`, or `set` is called with its key.

    Implement the LRU cache here and use the unit tests to check your implementation.
    """

    def __init__(self, item_limit: int):
        if item_limit < 1:
            raise ValueError("item_limit must be at least 1")
            self._limit = item_limit
            self._item:"orderedDict[str,Any]"=orderedDict()
        # TODO: implement this function
        raise NotImplementedError()
    def_touch(self, key: str) -> None:
       self'_items.move_to_end(key, last=True)
        

    def has(self, key: str) -> bool:
        # TODO: implement this function
        raise NotImplementedError()
        if key in self._items:
            self._touch(key)
            return True 
        return False
        

    def get(self, key: str) -> Optional[Any]:
        # TODO: implement this function
        raise NotImplementedError()
        if key in self._items:
            self._touch(key)
            return self._items[key]
        return None


    def set(self, key: str, value: Any):
        # TODO: implement this function
        raise NotImplementedError()
        if key in self._items:
            self._items[key] = value
            self._touch(key)
        else:
            if len(self._items) >= self._limit:
 
                self._items.popitem(last=False)
            self._items[key] = value
            self._touch(key)
