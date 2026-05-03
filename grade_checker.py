def get_score():
    score = float(input("Enter your score: "))
    return score

def check_grade(score):
    if score >= 50:
        result = "Pass"
    else:
        result = "Fail"
    return result

def display_result(score, result):
    print("Score:", score)
    print("Result:", result)

def main():
    score = get_score()
    result = check_grade(score)
    display_result(score, result)

main()