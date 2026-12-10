import re

def denoise(txt):
    text = re.sub(r'\r', '', txt)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)

if __name__ == '__main__':
    test_input = "   noisy   input   \r\n"
    result = denoise(test_input)
    print("Result:", repr(result))
    assert result == "noisy   input"
