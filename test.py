# test_readline.py
try:
    import readline
except ImportError:
    readline = None

names = ["Alice", "Bob", "Charlie"]

def completer(text, state):
    matches = [name for name in names if name.lower().startswith(text.lower())]
    if state < len(matches):
        return matches[state]
    return None

if readline:
    readline.set_completer(completer)
    readline.parse_and_bind("tab: complete")

name = input("Enter name: ")
print("You entered:", name)