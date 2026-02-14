numberLargest = int(input("Enter Largest number : "))
numberSmallest = int(input("Enter Smallest number : "))
a = numberLargest
b = numberSmallest
while(numberSmallest):
    numberStore = numberSmallest
    numberSmallest = numberLargest % numberSmallest
    numberLargest = numberStore
hcf = numberLargest
lcm = (a * b) // hcf
print("LCM is : ", lcm)
