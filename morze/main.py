import morze.translator as tr


def main():
    string = input("Input: ")

    output = tr.text_to_morze(string)

    tr.print_output(output)

    tr.morze_to_sound(output)


if __name__ == "__main__":
    main()