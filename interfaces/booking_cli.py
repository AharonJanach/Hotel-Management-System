from datetime import datetime

class BookingCLI:
    def __init__(self, booking_manager):
        self.booking_manager = booking_manager

    def show_menu(self):
        while True:
            print("\n--- Booking Management Menu ---")
            print("1. Create Booking")
            print("2. Update Booking Dates")
            print("3. Update Booking Status")
            print("4. Mark Booking as Paid")
            print("5. Cancel Booking")
            print("6. View All Bookings")
            print("7. Generate Invoice")
            print("8. Waitlist Management")
            print("9. Back to Main Menu")

            choice = input("Enter your choice (1-9): ").strip()

            if choice == "1":
                self.create_booking()
            elif choice == "2":
                self.update_booking_dates()
            elif choice == "3":
                self.update_booking_status()
            elif choice == "4":
                self.mark_booking_as_paid()
            elif choice == "5":
                self.cancel_booking()
            elif choice == "6":
                self.view_all_bookings()
            elif choice == "7":
                self.generate_invoice()
            elif choice == "8":
                self.manage_waitlist()
            elif choice == "9":
                print("Returning to Main Menu...")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 9.")

    def create_booking(self):
        booking_id = input("Enter booking ID: ").strip()
        guest_id = input("Enter guest ID: ").strip()
        guest = self.booking_manager.guest_manager.get_guest(guest_id)
        if not guest:
            print(f"Guest with ID {guest_id} not found.")
            return

        room_number = input("Enter room number: ").strip()
        room = self.booking_manager.room_manager.get_room(room_number)
        if not room:
            print(f"Room {room_number} not found.")
            return

        try:
            check_in_str = input("Enter check-in date (dd-mm-yyyy): ").strip()
            check_out_str = input("Enter check-out date (dd-mm-yyyy): ").strip()
            check_in_date = datetime.strptime(check_in_str + " 11:00", "%d-%m-%Y %H:%M")
            check_out_date = datetime.strptime(check_out_str + " 10:00", "%d-%m-%Y %H:%M")

            if check_in_date >= check_out_date:
                print("Check-out must be after check-in.")
                return
            if check_in_date.date() < datetime.now().date():
                print("Check-in date cannot be in the past.")
                return

            use_points = False
            if guest.guest_type == "member" and guest.points > 0:
                print(f"Guest is a Member with {guest.points} points.")
                print("Do you want to use points for this booking?")
                print("1. Yes")
                print("2. No")
                use_points_choice = input("Enter your choice (1-2): ").strip()
                use_points = use_points_choice == "1"

            self.booking_manager.create_booking(
                booking_id, guest_id, room_number, check_in_date, check_out_date, use_points
            )

        except ValueError:
            print("Invalid date format. Please use dd-mm-yyyy.")

    def update_booking_dates(self):
        booking_id = input("Enter booking ID to update dates: ").strip()
        try:
            check_in_str = input("Enter new check-in date (dd-mm-yyyy) or leave blank to keep: ").strip()
            check_out_str = input("Enter new check-out date (dd-mm-yyyy) or leave blank to keep: ").strip()

            check_in_date = datetime.strptime(check_in_str + " 11:00", "%d-%m-%Y %H:%M") if check_in_str else None
            check_out_date = datetime.strptime(check_out_str + " 10:00", "%d-%m-%Y %H:%M") if check_out_str else None

            self.booking_manager.update_booking(booking_id, check_in_date, check_out_date)
        except ValueError:
            print("Invalid date format. Please use dd-mm-yyyy.")

    def update_booking_status(self):
        booking_id = input("Enter booking ID to update status: ").strip()
        status_options = ["confirmed", "checked-in", "checked-out", "cancelled"]
        print("Select new status:")
        for idx, status in enumerate(status_options, 1):
            print(f"{idx}. {status}")
        status_choice = input("Enter choice (1-4): ").strip()
        if status_choice in ["1", "2", "3", "4"]:
            new_status = status_options[int(status_choice) - 1]
            self.booking_manager.update_booking_status(booking_id, new_status)
        else:
            print("Invalid choice.")

    def mark_booking_as_paid(self):
        booking_id = input("Enter booking ID to mark as paid: ").strip()
        self.booking_manager.mark_booking_as_paid(booking_id)

    def cancel_booking(self):
        booking_id = input("Enter booking ID to cancel: ").strip()
        self.booking_manager.cancel_booking(booking_id)

    def view_all_bookings(self):
        self.booking_manager.list_bookings()

    def generate_invoice(self):
        booking_id = input("Enter booking ID for invoice: ").strip()
        self.booking_manager.generate_invoice(booking_id)

    def manage_waitlist(self):
        while True:
            print("\n--- Waitlist Management ---")
            print("1. View all waitlists")
            print("2. Assign guest to a specific room")
            print("3. Remove a guest from waitlist")
            print("4. Back")

            choice = input("Choose an option (1-4): ").strip()

            if choice == "1":
                self.view_all_waitlists()

            elif choice == "2":
                room_number = input("Enter room number to manage: ").strip()
                waitlist_entries = self.booking_manager.waitlist_manager.get_waitlist_for_room(room_number)
                if not waitlist_entries:
                    print(f"No waitlist entries found for Room {room_number}.")
                    continue

                print(f"\nWaitlist for Room {room_number}:")
                for idx, guest in enumerate(waitlist_entries, 1):
                    guest_obj = self.booking_manager.guest_manager.get_guest(guest['guest_id'])
                    guest_name = guest_obj.name if guest_obj else "Unknown"
                    print(
                        f"{idx}. Guest ID: {guest['guest_id']}, Name: {guest_name}, Requested Date: {guest['requested_date']}")

                print("\nDo you want to assign a guest to a room?")
                print("1. Yes")
                print("2. No")
                assign_choice = input("Enter your choice (1-2): ").strip()
                if assign_choice == "1":
                    guest_id = input("Enter guest ID to assign: ").strip()
                    room = self.booking_manager.room_manager.get_room(room_number)
                    if not room:
                        print("Room not found.")
                        continue

                    now = datetime.now()
                    check_in = datetime(now.year, now.month, now.day, 11, 0)
                    check_out = datetime(now.year, now.month, now.day + 1, 10, 0)

                    booking_id = self.booking_manager.get_next_booking_id()
                    success = self.booking_manager.create_booking(
                        booking_id, guest_id, room_number, check_in, check_out, use_points=False, from_waitlist=True
                    )

                    if not success:
                        continue

                    self.booking_manager.waitlist_manager.remove_guest(room_number, guest_id)
                    guest_obj = self.booking_manager.guest_manager.get_guest(guest_id)
                    if guest_obj:
                        print(
                            f"Guest {guest_obj.name} has been assigned to Room {room_number}. SMS sent to {guest_obj.phone}.")

            elif choice == "3":
                room_number = input("Enter room number: ").strip()
                guest_id = input("Enter guest ID to remove from waitlist: ").strip()
                self.booking_manager.waitlist_manager.remove_guest(room_number, guest_id)
                print(f"Guest {guest_id} removed from waitlist for Room {room_number}.")

            elif choice == "4":
                break
            else:
                print("Invalid choice.")

    def view_all_waitlists(self):
        print("\n--- All Waitlists by Room ---")

        waitlists = self.booking_manager.waitlist_manager.waitlist

        if not waitlists:
            print("No rooms in waitlist.")
            return

        for room_number in sorted(waitlists.keys(), key=lambda x: int(x)):
            print(f"\n--- Waitlist for Room {room_number} ---")
            guests = waitlists[room_number]
            if not guests:
                print("No guests are currently waiting for this room")
            else:
                for idx, guest in enumerate(guests, 1):
                    guest_obj = self.booking_manager.guest_manager.get_guest(guest['guest_id'])
                    guest_name = guest_obj.name if guest_obj else "Unknown"
                    print(
                        f"{idx}. Guest ID: {guest['guest_id']}, Name: {guest_name}, Requested Date: {guest['requested_date']}")