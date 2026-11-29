from meeting_management_service.meeting import Meeting


class NotificationService:
    def __init__(self, channel: str = "email") -> None:
        self.channel: str = channel

    def messageAttendees(self, meeting: Meeting) -> str:
        recipient_names = [u.name for u in meeting.attendees]
        recipients_display = ", ".join(recipient_names) if recipient_names else "no attendees"
        print(
            f"[NotificationService | {self.channel}] Sent alert for "
            f"'{meeting.title}' ({meeting.startTime} - {meeting.endTime}) to: {recipients_display}"
        )
        return "notificationsSent"
        