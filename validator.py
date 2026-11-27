class TaskValidator:
    def validate(self, title, subject, description=""):
        title = title.strip()
        subject = subject.strip()
        if title == "":
            return ["Title is required."]
        if len(title) > 50:
            return ["Title must be 50 characters or fewer."]
        if subject == "":
            return ["Subject is required."]
        return []
