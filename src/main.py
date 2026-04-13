import sys
from exceptions import ArgumentsError
from flyin_simulation import FlyinSimulation


if __name__ == "__main__":
    try:
        if len(sys.argv) < 2:
            raise ArgumentsError("expected 1 file name, but received nothing !!")
        if len(sys.argv) > 2:
            raise ArgumentsError("Too many arguments! Please enter one file name.")
        simulation = FlyinSimulation(sys.argv[1])
        simulation.run()
    except Exception as e:
        print(e)