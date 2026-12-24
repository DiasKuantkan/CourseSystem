course_name = "Python негіздері"   # курс атауы
capacity = 2                       # орын саны
students = []                      # студенттер

def enroll(name):
    if len(students) >= capacity:
        print("Орын жоқ:", name)
        return
    students.append(name)
    print(name, "курсқа тіркелді")
