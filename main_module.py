import input_module
import logic_module
import output_module

def main():
    score = input_module.get_score()
    result = logic_module.check_grade(score)
    output_module.display_result(score, result)

main()