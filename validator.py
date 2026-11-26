class TaskValidator:
    def validate(self, title, subject, description=""):
        if title == "":
            return ["Title is required."]
        return []