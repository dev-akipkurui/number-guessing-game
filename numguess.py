import random
print("Guess a number between one and 10")
secret_num= random.randint(1, 10)

while True:
       guess= int(input("Enter your guess! "))
       if guess==secret_num:
            print("Congratulations you guessed correctly")
            break
       elif guess< secret_num:
           print("Too low")
else:
    print("Too high")
