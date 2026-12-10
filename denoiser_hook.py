import re

def denoise(txt):
    text = re.sub(r'\r', '', txt)
    lines = [line.strip() for line in text.splitlines()]
    return "\n".join(lines)
