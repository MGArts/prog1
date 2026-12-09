def main():
    text = input("Text:")
    print(convert(text))

def convert(to_convert):
    new_text = to_convert.replace(":)","🙂").replace(":(", "🙁")
    return new_text

main()