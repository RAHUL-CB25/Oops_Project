class Counter:
    def __init__(self):
        self.value = 0

    def incr(self):
        self.value += 1

    def decr(self):
        self.value -= 1

    def incrby(self, n):
        self.value += n

    def decrby(self, n):
        self.value -= n


counter = Counter()

while True:
    print("\n1. Increment")
    print("2. Decrement")
    print("3. Increment by n")
    print("4. Decrement by n")
    print("5. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        counter.incr()
    elif choice == 2:
        counter.decr()
    elif choice == 3:
        n = int(input("Enter n: "))
        counter.incrby(n)
    elif choice == 4:
        n = int(input("Enter n: "))
        counter.decrby(n)
    elif choice == 4:
        n = int(input("Enter n: "))
        counter.decrby(n)
    elif choice == 5:
        break
    else:
        print("Invalid choice")

    print("Current value: ", counter.value)
