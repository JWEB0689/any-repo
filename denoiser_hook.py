import re, sys

def denoise(txt):
    text = re.sub(r'\r', '', txt)
    return text.strip()

if __name__ == '__main__':
    test_input = "   noisy   input   \r\n"
    result = denoise(test_input)
    print("Result:", repr(result))
    assert result == "noisy   input"
