# === 1 ===
class Schedule:
    def __init__(self):
        self.bookings: list[list[int]] = []

    def _has_conflict(self, start: int, end: int) -> bool:
        """Вспомогательный метод: есть ли пересечение с существующими?"""
        for s, e in self.bookings:
            if start < e and s < end:  # формула пересечения
                return True
        return False

    def add(self, start: int, end: int) -> bool:
        if start >= end:
            return False  # невалидный интервал
        if self._has_conflict(start, end):
            return False  # конфликт
        self.bookings.append([start, end])
        return True

    def remove(self, start: int, end: int) -> bool:
        booking = [start, end]
        if booking in self.bookings:
            self.bookings.remove(booking)
            return True
        return False

    def is_free(self, start: int, end: int) -> bool:
        return not self._has_conflict(start, end)


if __name__ == "__main__":
    s = Schedule()
    assert s.add(10, 20)
    assert s.add(20, 30)
    assert not s.add(15, 25)
    assert s.remove(10, 20)
    assert s.is_free(10, 20)


# === 2 ===
# class Booking:
#     def __init__(self):
#         self.slots = {"capacity": int, "booked": set()}
#
#     def add(self, slot_id: int, user_id: int) -> bool:
#         if slot_id not in self.slots:
#             self.slots[slot_id] += user_id
#             return True
#         else:
#             return False
#
#     def cancel(self, slot_id: int, user_id: int) -> bool:
#         if slot_id in self.slots:
#             self.slots[slot_id] -= user_id
#             return True
#         else:
#             return False
#
#     def free_places(self, slot_id: int) -> int:
#         pass
