from datetime import datetime
from typing import TYPE_CHECKING, List
from uuid import UUID, uuid4
from .meeting_status import MeetingStatus

if TYPE_CHECKING:
    from user_service.user import User


class SchedulingConflictError(Exception):
    """Raised when a requested meeting time slot overlaps an existing meeting."""


class Meeting:
    def __init__(
        self,
        title: str,
        startTime: datetime,
        endTime: datetime,
        status: MeetingStatus = MeetingStatus.SCHEDULED,
        meeting_id: UUID | None = None,
    ) -> None:
        if endTime <= startTime:
            raise ValueError("endTime must be after startTime.")
        self.id: UUID = meeting_id or uuid4()
        self.title: str = title
        self.startTime: datetime = startTime
        self.endTime: datetime = endTime
        self.status: MeetingStatus = status
        self.attendees: List["User"] = []

    def reschedule(self, start: datetime, end: datetime) -> None:
        if end <= start:
            raise ValueError("New endTime must be after new startTime.")
        self.startTime = start
        self.endTime = end
        self.status = MeetingStatus.RESCHEDULED

    def addAttendee(self, user: "User") -> None:
        if all(existing.id != user.id for existing in self.attendees):
            self.attendees.append(user)

    def overlaps(self, start: datetime, end: datetime) -> bool:
        if self.status == MeetingStatus.CANCELLED:
            return False
        return self.startTime < end and start < self.endTime