import json
import os
from collections import deque

class WaitlistManager:
    def __init__(self, filename="data/waitlist.json"):
        self.waitlist = {}  # dict[room_number] = deque of guests
        self.filename = filename
        self.load_from_file()

    def add_to_waitlist(self, room_number, guest_id, requested_date=None):
        room_number = str(room_number)
        if room_number not in self.waitlist:
            self.waitlist[room_number] = deque()
        self.waitlist[room_number].append({
            "guest_id": guest_id,
            "requested_date": requested_date.strftime("%d-%m-%Y %H:%M") if requested_date else None
        })
        self.save_to_file()

    def get_waitlist_for_room(self, room_number):
        return list(self.waitlist.get(str(room_number), []))

    def remove_guest(self, room_number, guest_id):
        room_number = str(room_number)
        if room_number in self.waitlist:
            self.waitlist[room_number] = deque(
                g for g in self.waitlist[room_number] if g["guest_id"] != guest_id
            )
            self.save_to_file()

    def get_next_guest(self, room_number):
        room_number = str(room_number)
        if room_number in self.waitlist and self.waitlist[room_number]:
            guest = self.waitlist[room_number].popleft()
            self.save_to_file()
            return guest
        return None

    def save_to_file(self):
        os.makedirs(os.path.dirname(self.filename), exist_ok=True)
        serializable_waitlist = {k: list(v) for k, v in self.waitlist.items()}
        with open(self.filename, "w") as f:
            json.dump(serializable_waitlist, f, indent=4)

    def load_from_file(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for room_number, guests in data.items():
                    self.waitlist[room_number] = deque(guests)

    def ensure_room_in_waitlist(self, room_number):
        room_number = str(room_number)
        if room_number not in self.waitlist:
            self.waitlist[room_number] = deque()
            self.save_to_file()

    def remove_room_from_waitlist(self, room_number):
        room_number = str(room_number)
        if room_number in self.waitlist:
            del self.waitlist[room_number]
            self.save_to_file()