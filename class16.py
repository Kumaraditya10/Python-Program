a = int(input("provide your input :- "))
b = int(input("provide your input :- "))

try:
    print(a/b)
# except Exception as error:
except ZeroDivisionError as error:
    print(f"sorry an error occured {error}")

else:
    print("there was no error")

finally:
    print("I will execute no matter what !!")

print(a+b)