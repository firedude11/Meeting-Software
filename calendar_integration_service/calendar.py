from datetime import datetime
from typing import List
from uuid import UUID, uuid4
from meeting_management_service.meeting import Meeting
from meeting_management_service.meeting_status import MeetingStatus


class Calendar:
    def __init__(self, timeZone: str = "UTC", calendar_id: UUID | None = None) -> None:
        self.id: UUID = calendar_id or uuid4()
        self.timeZone: str = timeZone
        self._meetings: List[Meeting] = []

    def add_meeting_to_calendar(self, meeting: Meeting) -> None:
        self._meetings.append(meeting)

    def viewScheduledMeetings(self) -> List[Meeting]:
        return [m for m in self._meetings if m.status != MeetingStatus.CANCELLED]

    def has_conflict(self, startTime: datetime, endTime: datetime) -> bool:
        return any(m.overlaps(startTime, endTime) for m in self.viewScheduledMeetings())
        
    