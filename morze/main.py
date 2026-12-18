import morze.translator as tr
from morze.parser import parse


def translate(string):
    output = tr.text_to_morze(string)
    
    tr.print_output(output)
    
    tr.morze_to_sound(output)

def main():

    args = parse()
    if args:
        translate(" ".join(args))
    else:
        string = input("Input: ")
        translate(string)


if __name__ == "__main__":
    main()
