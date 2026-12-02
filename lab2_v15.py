# Лабораторная работа №2.Вариант 15
# Входные данные:
# Программа получает список заявок.
# Каждая заявка содержит номер и приоритет от 1 до 3.
# Также используются команды для добавления,изменения, просмотра и получения заявок.
# Выходные данные:
# Программа возвращает список заявок с нужным приоритетом.
# True - операция выполнена успешно.
# False - операция не выполнена.
# None - возращается,если функция take_issue() вызывается при пустом списке заявок.
# Также возвращается удалённая заявка.
# Алгоритм работы:
# 1. Создать список заявок.
# 2. Проверить номер новой заявки.
# 3. Добавить заявку, если такого номера нет.
# 4. Найти заявку и изменить её приоритет.
# 5. Показать заявки с нужным приоритетом.
# 6. Найти самый высокий приоритет.
# 7. Выбрать самую старую заявку с этим приоритетом.
# 8. Удалить заявку и вернуть её.
# 9. Если список пустой, вернуть None.
# Сравнение способов хранения:
# Список списков - простой способ хранения,позволяет добавлять, изменять и удалять заявки.
# Словарь - удобен для поиска по номеру,но нужно отдельно учитывать порядок поступления.
# Очередь - удобна для обработки по порядку,но сложнее учитывать разные приоритеты.
# Выбран способ хранения: список списков,потому что он простой и подходит для этой задачи.
# Использование return:
# return True - операция выполнена успешно.
# return False - операция не выполнена.
# return None - возращается,если функция take_issue() вызывается при пустом списке заявок
# return result - возвращает найденные заявки.
# return issues.pop(i) - удаляет и возвращает заявку.
# Проверки программы:
# Проверка 1 - изменение приоритета и получение заявок.
# Проверка 2 - добавление и проверка повторного номера.
# Проверка 3 - получение заявки с самым высоким приоритетом.
issues = [["A",1],["B",3],["C",3]]
def show_issues(issues,priority):
    result=[]

    for issue in issues:
        if issue[1]==priority:
            result.append(issue[0])

    return result

def add_issue(issues, number, priority):
    for issue in issues:
        if issue[0] == number:
            return False

    issues.append([number, priority])
    return True

def update_issue(issues, number, new_priority):
    for issue in issues:
        if issue[0] == number:
            issue[1] = new_priority
            return True

    return False

def take_issue(issues):
    if not issues:
        return None

    priorities = []

    for issue in issues:
        priorities.append(issue[1])

    max_priority = max(priorities)

    for i in range(len(issues)):
          if issues[i][1] == max_priority:
              return issues.pop(i)

# Проверка 1
issues = [["A", 1], ["B", 3], ["C", 3]]

print("Проверка 1")
print(update_issue(issues, "A", 3))
print(show_issues(issues, 3))
print(take_issue(issues))
print(take_issue(issues))
print(show_issues(issues, 3))

# Проверка 2
issues = []

print("Проверка 2")
print(take_issue(issues))
print(add_issue(issues, "D", 2))
print(add_issue(issues, "D", 3))
print(update_issue(issues, "X", 1))
print(take_issue(issues))

# Своя проверка
issues = [["A", 1]]

print("Своя проверка")
print(add_issue(issues, "B", 3))
print(take_issue(issues))
print(take_issue(issues))
print(take_issue(issues))
