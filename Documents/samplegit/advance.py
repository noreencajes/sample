
#RECTANGLE
# print("AREA OF A RECTANGLE")

# length = int(input("Enter length: "))

# width = int(input("Enter Width: "))

# area = length * width
# print(f"The area of the rectangle is {area}")

#SHOPPING CART PROGRAM

# print("Welcome to the shop!")
# honey = 20
# ice = 5
# svtmerch = 500
# print("1. Honey\n2.Ice\n3.SVT Merch")

# while True: 
#     item = input("Enter item you want to purchase: ")
#     if item == 'honey':
#         quantity = int(input("Enter quantity: "))
#         total = float(honey * quantity)
#         print(f"The total price of your purchase is {total}")

#     if item == 'ice':
#         quantity = int(input("Enter quantity: "))
#         total = float(ice * quantity)
#         print(f"The total price of your purchase is {total}")
#     if item == 'svt':
#         quantity = int(input("Enter quantity: "))
#         total = float(svtmerch * quantity)
#         print(f"The total price of your purchase is {total}")
    

#     choice = input("Do you want to add more?: ")
#     while choice =='yes':
#         item = input("Enter item you want to purchase: ")
#         if item == 'honey':
#             quantity = int(input("Enter quantity: "))
#             total = total + honey * quantity
#             print(f"The total price of your purchase is {total}")
#         elif item == 'ice':
#             quantity = int(input("Enter quantity: "))
#             total = total + ice * quantity
#             print(f"The total price of your purchase is {total}")
#         elif item == 'svt':
#             quantity = int(input("Enter quantity: "))
#             total = total + svtmerch * quantity
#             print(f"The total price of your purchase is {total}")
#         choice = input("Do you want to add more?: ")
      
#     while choice == 'no':
#         print(f"The total price of your purchase is {total}")
#         break
#     break

# def words(n):
#     if n == 6: #base case or the stop
#         return 
#     else:
#         print(n)
#         return words(n+1) #recursion 
# words(1)


# def fact(n):
#     if n == 0:
#         return 1
#     return n * fact(n-1)

# print(fact(5))

# n = int(input("number: "))

# for n in range (n, 0, -1):
#     print(n)

# n = input("word: ")

# if n == n[::-1]:
#     print("palindrome")
# else:
#     print("nope")

n = int(input("number: "))

for n in range (0,n,2):
    print(n)

    
