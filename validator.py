class TaskValidator:
    def validate(self, title, subject, description=""):
        if title.strip() == "":
            return ["Title is required."]
        if len(title.strip()) > 50:
            return ["Title must be 50 characters or fewer."]
        if subject.strip() =="":
            return ["Subject is required."]
        return []
