# === 1 ===
# class Schedule:
#     def __init__(self):
#         self.bookings: list[list[int]] = []
#
#     def _has_conflict(self, start: int, end: int) -> bool:
#         """Вспомогательный метод: есть ли пересечение с существующими?"""
#         for s, e in self.bookings:
#             if start < e and s < end:  # формула пересечения
#                 return True
#         return False
#
#     def add(self, start: int, end: int) -> bool:
#         if start >= end:
#             return False  # невалидный интервал
#         if self._has_conflict(start, end):
#             return False  # конфликт
#         self.bookings.append([start, end])
#         return True
#
#     def remove(self, start: int, end: int) -> bool:
#         booking = [start, end]
#         if booking in self.bookings:
#             self.bookings.remove(booking)
#             return True
#         return False
#
#     def is_free(self, start: int, end: int) -> bool:
#         return not self._has_conflict(start, end)
#
#
# if __name__ == "__main__":
#     s = Schedule()
#     assert s.add(10, 20)
#     assert s.add(20, 30)
#     assert not s.add(15, 25)
#     assert s.remove(10, 20)
#     assert s.is_free(10, 20)


# === 2 ===
class Booking:
    def __init__(self):
        self.slots = {}

    def add_slot(self, slot_id: int, capacity: int):
        if slot_id not in self.slots:
            self.slots[slot_id] = {"capacity": capacity, "booked": set()}

    def reserve(self, slot_id: int, user_id: int) -> bool:
        if slot_id not in self.slots:
            return False

        slot = self.slots[slot_id]
        if user_id not in slot["booked"] and len(slot["booked"]) < slot["capacity"]:
            slot["booked"].add(user_id)
            return True

        return False

    def cancel(self, slot_id: int, user_id: int) -> bool:
        if slot_id not in self.slots:
            return False

        slot = self.slots[slot_id]
        if user_id in slot["booked"]:
            slot["booked"].remove(user_id)
            return True

        return False

    def free_places(self, slot_id: int) -> int:
        if slot_id not in self.slots:
            return -1

        slot = self.slots[slot_id]
        return slot["capacity"] - len(slot["booked"])


if __name__ == "__main__":
    b = Booking()
    b.add_slot(1, 2)

    # 1. Успешное бронирование
    assert b.reserve(1, 1)
    assert b.free_places(1) == 1

    # 2. Повторная запись того же пользователя (идемпотентность)
    assert b.reserve(1, 1)
    assert b.free_places(1) == 1  # место не занялось второй раз

    # 3. Заполнение слота и отказ
    b.reserve(1, 2)
    assert b.reserve(1, 3)  # мест нет
    assert b.free_places(1) == 0

    # 4. Отмена бронирования
    assert b.cancel(1, 1)
    assert b.free_places(1) == 1
    assert b.cancel(1, 1)  # уже отменён
