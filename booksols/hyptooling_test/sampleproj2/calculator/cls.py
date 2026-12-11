from . import add, mean, subtract


def mymain():
    print("Calculator application")
    print(f"Addition: {add(10, 20)}")
    print(f"Subtraction: {subtract(20, 10)}")
    print(f"Mean: {mean([10, 20])}")
