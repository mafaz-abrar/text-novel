from engine.scene import Scene


def main() -> None:
    scene1 = Scene()
    elize = scene1.characters["elize"]

    scene1.narrate("This is a story which you've probably never heard before...")
    scene1.narrate("Of a time long past... In a country long forgotten...")
    scene1.user_continue()

    scene1.narrate(f"The bed rustled as {elize.name} opened her eyes...")
    scene1.narrate_dialogue(
        elize.say("Huh...? Where am I? This place... I recognize it... somewhat...")
    )
    scene1.narrate(f"{elize.name} sat up in bed as the covers drifted to her lap...")
    scene1.user_continue()

    scene1.narrate_dialogue(
        elize.say("I've been here before... But when? Is this a... dream?")
    )
    scene1.narrate(f"{elize.name} looked around her.")
    scene1.narrate("Next to the bed she was on, there was a small table.")
    scene1.narrate("There was a door on the opposite wall.")
    scene1.narrate("Bright light shone in through an open window on the right.")
    scene1.narrate("There was a book on the table.")
    scene1.user_continue()

    scene1.narrate_dialogue(elize.say("This book..."))
    scene1.narrate_dialogue(elize.say("I recognize it..."))
    scene1.user_continue()

    scene1.narrate(f"{elize.name} picks up the book.")
    scene1.narrate("The title of the book... 'The Window Over the Ledge'")
    scene1.narrate(f"By '{elize.full_name}'")
    scene1.narrate_dialogue(elize.say("I... I wrote this?"))
    scene1.user_continue()

    scene1.narrate(f"{elize.name} leafed through the pages one by one.")
    scene1.narrate(
        "'This book is dedicated to my friends, my loving family, and of course...'"
    )
    scene1.narrate(
        "'my love, Harren, whom I could not have finished this book without.'"
    )


main()
