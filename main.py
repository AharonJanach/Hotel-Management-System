import sys
import os

# קביעת נתיב לפרויקט
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# ייבוא מנהלים
from managers.guest_manager import GuestManager
from managers.room_manager import RoomManager
from managers.booking_manager import BookingManager
from interfaces.main_menu_cli import MainMenu
from models.waitlist_manager import WaitlistManager


def main():
    # טעינת אורחים וחדרים
    guest_manager = GuestManager()
    room_manager = RoomManager()

    # יצירת מנהל ההזמנות
    booking_manager = BookingManager(guest_manager, room_manager)

    # יצירת וניהול רשימת המתנה
    waitlist_manager = WaitlistManager()
    booking_manager.set_waitlist_manager(waitlist_manager)

    # יצירת תפריט ראשי
    menu = MainMenu(room_manager, guest_manager, booking_manager)
    menu.run()


if __name__ == "__main__":
    main()