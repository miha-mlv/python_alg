
class Ticket:

    name = "ticket name"

    def __init__(self, ticket_id, service):
        if ticket_id <= 0 or not service.strip():
            raise ValueError
        self.ticket_id = ticket_id
        self.service = service.strip()
        self.status = "new"

    def close(self):
        self.status = "closed"

    def describe(self):
        return f"{self.ticket_id}: {self.service} / {self.status}"
