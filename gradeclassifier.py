# Grade Classifier
def gradeclassifier() :

    scores = input("Enter scores (e.g.: 85, 80, 91, 64, 56): ")

    scores = scores.split(",")

    for score in scores:
        score = float(score)

        if (score >= 90):
            grade = "A"
        elif (score >= 80 and score <= 89):
            grade = "B"
        elif (score >= 70 and score <= 79):
            grade = "C"
        elif (score >= 60 and score <= 69):
            grade = "D"
        elif (score >= 0 and score <= 60) :
            grade = "E"
        else : 
            grade = "Invalid Grade"

        print(f"Score: {score: .1f}", "Grade:", grade)

gradeclassifier()