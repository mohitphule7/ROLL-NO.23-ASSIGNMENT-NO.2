def border(func):
    def inner(*args, **kwargs):
        print("=" * 30)
        result = func(*args, **kwargs)
        print("=" * 30)
        return result
    return inner


class Document:
    report_type = "General Report"

    def __init__(self, name, description):
        self.name = name
        self.description = description

    @classmethod
    def update_report_type(cls, new_type):
        cls.report_type = new_type

    def __str__(self):
        return (
            f"Report Type : {self.report_type}\n"
            f"Name        : {self.name}\n"
            f"Description : {self.description}"
        )

    @border
    def display(self):
        print(self)


# Driver Code
Document.update_report_type("Book Report")

doc1 = Document("Atomic Habits", "A self-improvement book")
doc1.display()