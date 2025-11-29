"""
Utility functions used by the house rental system.
"""


def read_str(prompt: str, default_val: str) -> str:
    """
    Read user input from the command line. If the user enters nothing
    (just presses Enter), return the given default value.

    :param prompt: Text shown to the user.
    :param default_val: Value returned if user input is empty.
    :return: The user input or the default value.
    """
    s = input(prompt)
    if s.strip():
        return s
    return default_val


def read_confirm_select() -> str:
    """
    Ask the user to confirm with 'Y' or 'N'. The function keeps asking
    until the user enters a valid value.

    :return: 'y' for yes, 'n' for no (always lowercase).
    """
    print("Please enter your choice (Y/N): ", end="")
    while True:
        key = input().strip().lower()
        if key in ("y", "n"):
            return key
        print("Invalid choice. Please enter Y or N: ", end="")
