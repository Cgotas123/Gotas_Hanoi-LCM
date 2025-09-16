
def tower_of_hanoi(n, source, target, auxiliary):
    """Recursive function to solve Tower of Hanoi."""
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n - 1, source, auxiliary, target)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n - 1, auxiliary, target, source)


try:
    n = int(input("Enter the number of disks: "))

    if n <= 0:
        print("Error: Please enter a positive integer for disks.")
    else:
        print(f"\nSolution for Tower of Hanoi with {n} disks:\n")
        tower_of_hanoi(n, "A", "C", "B")

except ValueError:
    print("Error: Please enter a valid integer.")
