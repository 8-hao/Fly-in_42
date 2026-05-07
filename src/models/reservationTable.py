from typing import Dict
class ReservationTable:
    def __init__(self):
        self.turns : Dict[int, Dict[str,str]]