import argparse

parser = argparse.ArgumentParser()

def parse():
    parser.add_argument('text', nargs="*", default=None)

    args = parser.parse_args()

    return args.text

