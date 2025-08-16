class MultiplyByN:
    def __init__(self, a, b, sums):
        self.a = a
        self.b = b
        self.sums = sums

    # Func 1, Direct multiplication (1 iteration)
    def multiply_direct(self):
        return self.a * self.b


    # Func 2, Repeated addition (N iterations)
    def multiply_iterative(self):
        for i in range(self.a):
            self.sums += self.b
        return self.sums

# Homework Project: MultiplyByN.py

sums = 0

a = int(input("Enter 'a' for a*b : "))
b = int(input("Enter 'b' for a*b : "))

program = MultiplyByN(a, b, sums)

print("1 iteration:", program.multiply_direct())
print("N iteration:", program.multiply_iterative())

# Doubts
# - What should I do since the description was not clear enough to me?

# This time, I did want to take the matters to my own hands, so without the doubt sessions (Do it next time for sure if needed), 
# I found stuff on the internet and some little bit chatgpt help to describe what I am supposed to do and how to do it clearly.
# Finally understood the task and completed it.
# I think the code is working fine, but I am not sure if it is what was asked entirely.

# Also added it as a class, just to make it more organized and cooler for fun