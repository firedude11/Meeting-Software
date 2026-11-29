from datetime import datetime
from typing import Optional
from uuid import UUID, uuid4
from calendar_integration_service.calendar import Calendar
from meeting_management_service.meeting import Meeting, SchedulingConflictError
from notification_delivery_service.notification_service import NotificationService


class User:
    def __init__(
        self,
        name: str,
        email: str,
        calendar: Optional[Calendar] = None,
        notification_service: Optional[NotificationService] = None,
        user_id: UUID | None = None,
    ) -> None:
        self.id: UUID = user_id or uuid4()
        self.name: str = name
        self.email: str = email
        self.calendar: Calendar = calendar or Calendar()
        self.notification_service: NotificationService = (
            notification_service or NotificationService()
        )

    def createMeeting(
        self,
        title: str,
        startTime: datetime,
        endTime: datetime,
        attendees: list["User"] | None = None,
    ) -> Meeting:
        # Step 2-3 of sequence diagram: check scheduled meetings on calendar
        _ = self.calendar.viewScheduledMeetings()

        # Alternative [scheduling conflict] -> conflictError
        if self.calendar.has_conflict(startTime, endTime):
            raise SchedulingConflictError(
                f"Scheduling conflict: another meeting already overlaps "
                f"{startTime.strftime('%Y-%m-%d %H:%M')} - {endTime.strftime('%H:%M')}."
            )

        # Alternative [time slot available] -> create meeting & notify attendees
        meeting = Meeting(title=title, startTime=startTime, endTime=endTime)
        meeting.addAttendee(self)
        for attendee in attendees or []:
            meeting.addAttendee(attendee)

        self.calendar.add_meeting_to_calendar(meeting)
        self.notification_service.messageAttendees(meeting)
        return meeting

    def cancelMeeting(self, meeting: Meeting) -> None:
        # Stub for unbuilt feature
        raise NotImplementedError("cancelMeeting is a stub in this prototype.")
    
    