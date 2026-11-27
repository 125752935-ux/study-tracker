class TaskValidator:
    def validate(self, title, subject, description=""):
        if title.strip() == "":
            return ["Title is required."]
        return []
