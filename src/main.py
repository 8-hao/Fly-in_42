import sys
from exceptions import ArgumentsError
from parser import Map_parser

def main():
    if len(sys.argv) < 2:
        raise ArgumentsError("expected 1 file name, but received nothing !!")
    if len(sys.argv) > 2:
        raise ArgumentsError("Too many arguments! Please enter one file name.")
    parser = Map_parser(sys.argv[1])
    

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)