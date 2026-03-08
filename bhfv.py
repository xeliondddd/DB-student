import sqlite3
connection = sqlite3.connect("university.db")
cursor = connection.cursor()



cursor.execute('''CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY  AUTOINCREMENT,
                    name TEXT,
                    age INTEGER,
                    major TEXT,
               ) ''')

cursor.execute('''CREATE NABLE IF NOT EXISTS courses
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_name TEXT,
                teacher TEXT
               ''')



cursor.execute('''CREATE TABLE IF NOT EXISTS studet_courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER,
                course_id INTEGER,
                FOREIGN KEY (student_id) REFERENCES student (id),
                FOREIGN KEY (course_id) REFERENCES courses (id)
               )''')




while True: 
    print("\n1. Додати нового студента")
    print("2. Додати новий курс") 
    print("3. Показати список студентів") 
    print("4. Показати список курсів") 
    print("5. Зареєструвати студента на курс")
    print("6. Показати студентів на конкретному курсі")
    print("7. Вийти")
    choice = input("Оберіть опцію (1-7): ")
    if choice == "1":
        name = input('Введіть імя студента:')
        age = int(input("Введіть імя студента"))
        major = input("Введіть спеціальність")
        cursor.execute('INSERT INTO students (name, age, major) VALUES(?, ?, ?)', (name, age, major))
        connection.commit()
# Додавання нового студента


    elif choice == "2":
        course = input('Введіть свій курс')
        teacher = input('Введіть вчителя')
        cursor.execute('INSERT INTO students (course, teacher) VALUES(?, ?)', (course, teacher))
        connection.commit()
# Додавання нового курсу
    elif choice == "3":
        cursor.execute('SELECT * FROM  students')
        students = cursor.fetchall()

    if not students:
        print('у базі даних немає зареєстрованих студентів')
    else:
        print('список студенті:')
        for student in students:
            print(f"ID: {student[0]}, імя: {student[1]}, Вік: {student[2]}, Спеціальність: {student[3]} ")
# Показати список студентів
    elif choice == "4":
        
# Показати список курсів
    elif choice •= "5":
        pass
# Зареєструвати студента на курс
    elif choice == "6":
# Показати студентів на конкретному курсі
    elif choice == "7":
        break
    else:
    print("Некоректний вибір. Будь ласка, введіть число від 1 до 7.")