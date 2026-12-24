course_name = "Python негіздері"   # курс атауы
capacity = 2                       # орын саны
students = []                      # студенттер

def enroll(name):
    if len(students) >= capacity:
        print("Орын жоқ:", name)
        return
    students.append(name)
    print(name, "курсқа тіркелді")

def cancel(name):
    if name in students:
        students.remove(name)
        print(name, "тіркеуден бас тартты")

enroll("Айдана")
enroll("Нұрлан")
enroll("Дана")
cancel("Айдана")
enroll("Дана")
print("Тіркелгендер:", students)
print("Бос орын:", capacity - len(students))
