import OurSort


def user_input():
    print("\n=====\nProject Team: Swen\n======\n")
    inp = input("Enter your list of numbers: ")
    inp = [int(i) for i in inp.split()]
    algorithm = input("\nChoose Algorithm from the list below\n1. for Quick sort.\n2. for Bubble sort.\n\nEnter your choice: ")
    algorithm = int(algorithm)
    while(algorithm != 1 and algorithm != 2):
        print("\n!!!Please Enter the valid choice.!!!")
        algorithm = input("\nChoose Algorithm from the list below\n1. for Quick sort.\n2. for Bubble sort.\n\nEnter your choice: ")
        algorithm = int(algorithm)
    return inp, algorithm

def user_output(inp, algorithm):
    result = []
    if(algorithm == 1):
        result = OurSort.OurQuickSort(inp)
    elif(algorithm == 2):
        result = OurSort.OurBubbleSort(inp)
    print("\nResult:", result)

inp, algo = user_input()
user_output(inp, algo)