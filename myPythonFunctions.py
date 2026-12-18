import random
import os


def getUserPoint(userName):
    """Return the saved score for userName, or '-1' if the user is not found."""
    with open("userScores.txt", "r") as scoreFile:
        for line in scoreFile:
            userData = line.strip().split(",")
            if len(userData) == 2 and userData[0].strip() == userName:
                score = userData[1].strip()
                scoreFile.close()
                return score

    return "-1"


getUserScore = getUserPoint


def updateUserPoints(newUser, userName, score):
    """Append a new user or update an existing user's score."""
    if newUser:
        with open("userScores.txt", "a") as scoreFile:
            scoreFile.write(f"{userName}, {score}\n")
    else:
        with open("userScores.txt", "r") as oldFile:
            with open("userScores.tmp", "w") as tempFile:
                for line in oldFile:
                    userData = line.strip().split(",")
                    if len(userData) == 2 and userData[0].strip() == userName:
                        tempFile.write(f"{userName}, {score}\n")
                    else:
                        tempFile.write(line)

        os.remove("userScores.txt")
        os.rename("userScores.tmp", "userScores.txt")


def generateQuestion():
    """Generate a BODMAS question, check the answer, and return 1 or 0."""
    operandList = [0, 0, 0, 0, 0]
    operatorList = ["", "", "", ""]
    operatorDict = {
        1: "+",
        2: "-",
        3: "*",
        4: "**"
    }

    # Action 4.1:
    for i in range(len(operandList)):
        operandList[i] = random.randint(0, 9)

    # Action 4.2:
    for i in range(len(operatorList)):
        operatorList[i] = operatorDict[random.randint(1, 4)]

        if i > 0 and operatorList[i] == "**" and operatorList[i - 1] == "**":
            while operatorList[i] == "**":
                operatorList[i] = operatorDict[random.randint(1, 4)]

    # Action 4.3: 
    questionString = str(operandList[0])
    for i in range(len(operatorList)):
        questionString += operatorList[i] + str(operandList[i + 1])

    # Action 4.4: 
    result = eval(questionString)

    # Action 4.5: 
    displayQuestion = questionString.replace("**", "^")
    print("\nWhat is the result of:", displayQuestion, "?")

    while True:
        try:
            userAnswer = int(input("Your answer: "))

            if userAnswer == result:
                print("Correct! Well done.")
                return 1
            else:
                print("Incorrect. The correct answer is:", result)
                return 0

        except ValueError:
            print("Invalid input. Please enter a whole number.")
