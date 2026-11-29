# organizer_ui/cli_ui.py
from datetime import datetime
from meeting_management_service.meeting import SchedulingConflictError
from user_service.user import User


class OrganizerUI:
    def __init__(self, organizer: User, sample_attendees: list[User]) -> None:
        self.organizer = organizer
        self.sample_attendees = sample_attendees

    def run(self) -> None:
        print("=== Meeting Management System Prototype ===")
        while True:
            print("\n1. Create Meeting")
            print("2. View Scheduled Meetings")
            print("3. Reschedule / Cancel Meeting (Not yet implemented)")
            print("4. Exit")
            choice = input("Select an option: ").strip()

            if choice == "1":
                self._handle_create_meeting()
            elif choice == "2":
                self._handle_view_meetings()
            elif choice == "3":
                print("Feature not built yet in this prototype (stub).")
            elif choice == "4":
                print("Goodbye.")
                break
            else:
                print("Invalid selection. Please choose 1-4.")

    def _handle_create_meeting(self) -> None:
        title = input("Meeting title: ").strip() or "Untitled Meeting"
        start_raw = input("Start time (YYYY-MM-DD HH:MM): ").strip()
        end_raw = input("End time (YYYY-MM-DD HH:MM): ").strip()

        try:
            start_dt = datetime.strptime(start_raw, "%Y-%m-%d %H:%M")
            end_dt = datetime.strptime(end_raw, "%Y-%m-%d %H:%M")
            meeting = self.organizer.createMeeting(
                title=title,
                startTime=start_dt,
                endTime=end_dt,
                attendees=self.sample_attendees,
            )
            print(
                f"Confirmed: '{meeting.title}' scheduled for "
                f"{meeting.startTime} to {meeting.endTime} (Status: {meeting.status.value})."
            )
        except ValueError as exc:
            print(f"Input error: {exc}. Please use YYYY-MM-DD HH:MM with end > start.")
        except SchedulingConflictError as exc:
            print(f"Conflict Error: {exc}")

    def _handle_view_meetings(self) -> None:
        meetings = self.organizer.calendar.viewScheduledMeetings()
        if not meetings:
            print("No scheduled meetings.")
            return
        for m in meetings:
            print(f"- [{m.id}] {m.title}: {m.startTime} -> {m.endTime} ({m.status.value})")