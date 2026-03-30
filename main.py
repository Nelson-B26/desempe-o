score = []
menu = int

confirm = "Y"

print("Welcome")

while menu == int:
    try:
        print("1. Register Student")
        print("2. View student list")
        print("3. Search for student")
        print("4. Update student information")
        print("5. Eliminate students")

        option = input("Please select the action to perform: ")

        while confirm.upper() != "N":

            if option == "1":
                id_num = input("Enter Student's id: ")
                name = input("Enter Student's name: ")
                age = input("Enter the student's age: ")
                course = input("In which course is the student registered?: ")
                status = input("Student status: ")

                students ={
                    "ID" : id_num,
                    "NAME" : name,
                    "AGE" : age,
                    "COURSE" : course,
                    "STATUS" : status
                }
                score.append(students)

                confirm = input("Do you want to register another student? (Y/N): ").upper()
                continue

            else:
                confirm = "N"

        if option == "2":
            for student in score:
                print(f"ID: {student[id_num]}, NAME: {student[name]}, AGE: {student[age]}, COURSE: {student[course]}, STATUS: {student[status]}")

        if option == "3":
            data = input("What type of student are you looking for?: ")
            for data in students.values():
                print(data)

        if option == "4":
            students.update

        if option == "5":
            students.clear  

    except ValueError:
        print("Por favor, ingrese solo valores adecuados en los campos")