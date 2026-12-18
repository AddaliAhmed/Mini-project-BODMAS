import myPythonFunctions

try:
    userName = input("Enter your username: ")
    userScore = int(myPythonFunctions.getUserScore(userName))


    if userScore == -1:
        newUser = True
        userScore = 0
        print("Welcome, new user!")
    else:
        newUser = False
        print("Welcome back,", userName + "!")
        print("Your current score is:", userScore)

   
    userChoice = "0"

    while userChoice != "-1":
        questionScore = myPythonFunctions.generateQuestion()
        userScore += questionScore

        print("Your total score is:", userScore)
        userChoice = input(
            "Press Enter (or any other key) for another question, "
            "or type -1 to quit: "
        )


    myPythonFunctions.updateUserPoints(newUser, userName, userScore)
    print("\nYour final score is:", userScore)
    print("Your score has been saved. Goodbye!")

except Exception as error:
    print("An error occurred. The program will now terminate.")
    print("Error details:", error)
