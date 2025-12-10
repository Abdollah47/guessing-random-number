import random

#number=random.randint(min , high)
#options=("rock","siccors","paper")
#cards=["a","v","c","s","1","2","4","7"]
#random.shuffle(cards)
#print(cards)
#print(random.choice(options))
#number=random.random()
#print(number)#
print("--------------WELCOME--------------")
max=int(input("enter the highest number:"))
min=int(input("enter the lowest  number:"))
answer=random.randint(min,max)
number_guesses=0
is_running=True
while is_running:
    print(f"select a number between {min} and {max}:")
    guess=input("guess the random number: ")
    if guess.isdigit():
        guess=int(guess)
        if guess<min and guess>max:
            print("The number is out of range")     
        if guess== answer:
            print(f"Your guess is correct ")
            print(f"the answer was {answer}")
            is_running=False
        elif guess<answer :
            print("Your guess is lower!")
        else:
            print("Your guess is higher!") 
        
    else :
        print("Error!") 
    number_guesses=number_guesses+1          
print(f"Your attemps: {number_guesses}")    
    
