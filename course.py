course_name = "Python негіздері"   # курс атауы
capacity = 2                       # орын саны
students = []                      # студенттер

def enroll(name):
    students.append(name)
    print(name, "курсқа тіркелді")

def cancel(name):
    if name in students:
        students.remove(name)
        print(name, "тіркеуден бас тартты")
