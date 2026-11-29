# main.py
from calendar_integration_service.calendar import Calendar
from notification_delivery_service.notification_service import NotificationService
from organizer_ui.cli_ui import OrganizerUI
from user_service.user import User


def main() -> None:
    calendar = Calendar(timeZone="America/Denver")
    notifier = NotificationService(channel="email")
    organizer = User(
        name="Alex Organizer",
        email="alex@example.com",
        calendar=calendar,
        notification_service=notifier,
    )
    attendee = User(name="Sam Attendee", email="sam@example.com")

    ui = OrganizerUI(organizer=organizer, sample_attendees=[attendee])
    ui.run()


if __name__ == "__main__":
    main()
    
    