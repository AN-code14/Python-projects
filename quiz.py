print("Welcome to Bind's Quiz")

score = 0

def question():
        global score
        #q1 
        print("\n What is the Capital of India? Pick one from a, b , c or d")
        print("(a) Rajasthan")
        print("(b) Maharashtra")
        print("(c) Delhi")
        print("(d) Uttar pradesh")

        answer1 = str(input("Enter your answer: ")).strip().lower()

        if answer1 == "c" :
            print("Correct answer! You got 1 point")

            score += 1

        else:
            print("wrong answer! Delhi is the correct one")

        #q2
        print("\n What is the Currency of India? Pick one from a, b, c or d")
        print("(a) Dollar")
        print("(b) ₹ Rupee")
        print("(c) Dinar")
        print("(d) Euro")

        answer2 = str(input("Enter your answer: ")).strip().lower()

        if answer2 == "b":
            print("Correct answer! You got 1 point")

            score += 1

        else:
            print("Wrong answer! ₹ Rupee is the correct one")

        #q3
        print("\n What is the Money capital of India? Pick one from a, b, c or d")
        print("(a) Noidaa")
        print("(b) Lucknow")
        print("(c) Mumbai")
        print("(d) Sri Nagar")

        answer3 = str(input("Enter your answer: ")).strip().lower()

        if answer3 == "c" : 
            print("Correct answer! You got one point")

            score += 1 

        else:
            print("Wrong answer! Mumbai is the correct one")

        #q4
        print("\n Who invented Zero (0)? Pick one from a, b, c or d")
        print("(a) Issac Newton")
        print("(b) Peter Thiel")
        print("(c) james clear")
        print("(d) Araya Bhatt")

        answer4 = str(input("Enter your answer: ")).strip().lower()

        if answer4 == "d":
            print("Correct answer! You got one point")

            score += 1

        else:
            print("Wrong answer! Araya Bhatt is the correct one")

        #q5
        print("\n Name of the largest river on the Earth? Pick one from a, b, c or d")
        print("(a) Nile")
        print("(b) Yamuna")
        print("(c) Nala")
        print("(d) Ganga")

        answer5 = str(input("Enter your answer: ")).strip().lower()

        if answer5 == "a":
            print("Correct answer! You got one point")

            score += 1 

        else:
            print("Wrong answer! Nile is the correct one")

question()
percentage = (score / 5) * 100

result = f"You have {score} Correct Your score is {score}/5 or {percentage}"
print(result)