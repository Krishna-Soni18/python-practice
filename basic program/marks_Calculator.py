def calculator_grade(average):
    if average >= 90:
        return "A+"
    elif 80 <= average < 90:
        return "A"
    elif 70 <= average < 80:
        return "B+"
    elif 60 <= average < 70:
        return "B"
    elif 50 <= average < 60:
        return "C"
    else:
        return "F"

def calculate_average(marks):
    return sum(marks) / len(marks)

def main():
    marks = []
    for i in range(1,6):
        mark = float(input(f"Enter mark for subject {i}: "))
        marks.append(mark)

    average = calculate_average(marks)
    grade = calculator_grade(average)

    result = f"Marks: {marks}\nAverage: {average:.2f}\nGrade: {grade}"

    print("\nStudent Result")
    print(result)

    with open("student_result.txt", "w") as file:
        file.write(result)

    print("\nResult saved to student_result.txt")

if __name__ == "__main__":
    main()    
