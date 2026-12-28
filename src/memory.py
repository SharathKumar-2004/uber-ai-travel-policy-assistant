class ConversationMemory:

    def __init__(self):
        self.history = []
        self.travel_context = {}

    def add_message(self, role, message):

        self.history.append({
            "role": role,
            "message": message
        })

    def update_context(self, key, value):

        self.travel_context[key] = value

    def get_context(self):

        return self.travel_context

    def get_history(self):

        return self.history

    def get_recent_history(self, limit=5):

        return self.history[-limit:]

    def is_empty(self):

        return len(self.history) == 0

    def reset(self):

        self.history.clear()
        self.travel_context.clear()