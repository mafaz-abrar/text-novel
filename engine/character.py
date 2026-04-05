from .formatter import bold


class Character:
    def __init__(self, full_name: str, short_name: str):
        self.full_name = full_name
        self.name = short_name

    def get_bold_name(self) -> str:
        return self.name

    def say(self, text_to_say: str) -> str:
        result = f"\t{self.get_bold_name()}:\n"
        result = result + f"\t{text_to_say}"
        return result
