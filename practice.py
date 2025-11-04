# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def hello():
     name = input("Hello! What is your name? ")
     for i in range(len(name)):
       print(name[i])



hello()



def fizzbuzz():
    number = int(input("Please Enter a number: "))
    print("Numbers Divisible by 3 will show as Fizz and numbers divisible by 5 will show as Buzz and numbers divisible by both will show as FizzBuzz. ")

    for i in range(0,number,):
        if number %3== 0 and number % 5 == 0:
            print("FizzBuzz")
            number = number - 1

        elif number %3 == 0:
            print("Fizz")
            number = number - 1

        elif number %5 == 0:
            print("Buzz")
            number = number - 1
        else:
            print(number)
            number = number - 1

fizzbuzz()



