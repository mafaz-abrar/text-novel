from enum import Enum
from rich import print
import time
import sys
from .character import Character


class TextType(Enum):
    NARRATE = 0
    NARRATE_DIALOGUE = 1
    USER_INPUT = 2


class Scene:
    def __init__(self) -> None:
        self.characters: dict[str, Character] = {
            "elize": Character("Elize Faldell", "Elize")
        }
        self.last_text_type: TextType = TextType.NARRATE

    def readable_print(self, text: str, delay: float = 0.05):
        for char in text:
            print(char, end="")
            time.sleep(delay)
        print()

    def add_leading_new_line(self, text_type: TextType, text: str) -> str:
        final_text = ""

        match text_type:
            case TextType.NARRATE:
                if self.last_text_type in [
                    TextType.NARRATE_DIALOGUE,
                    TextType.USER_INPUT,
                ]:
                    final_text = final_text + "\n"

            case TextType.NARRATE_DIALOGUE:
                final_text = final_text + "\n"

            case TextType.USER_INPUT:
                final_text = final_text + "\n"

        final_text = final_text + text
        return final_text

    def narrate(self, text: str) -> None:
        self.readable_print(self.add_leading_new_line(TextType.NARRATE, text))
        self.last_text_type = TextType.NARRATE

    def narrate_dialogue(self, dialogue_text: str) -> None:
        self.readable_print(
            self.add_leading_new_line(TextType.NARRATE_DIALOGUE, dialogue_text)
        )
        self.last_text_type = TextType.NARRATE_DIALOGUE

    def user_continue(self) -> None:
        input(
            self.add_leading_new_line(
                TextType.USER_INPUT, "(Press Enter to continue...)"
            )
        )
        self.last_text_type = TextType.USER_INPUT
