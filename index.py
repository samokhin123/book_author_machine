book1 = "Великий роман - Лев Толстой"
book2 = "Короткий рассказ - Антон Чехов"
book3 = "История мира - Геродот"
book4 = "Роман о любви - Виктор Гюго"
book5 = "Рассказ о путешествии - Джек Лондон"
array=[book1,book2,book3,book4,book5]
string=", ".join(array)
print(string)
for i in (array):
    if "роман" in i.lower():
        i=i.upper()
        print(i)
    if "рассказ" in i.lower():
        i=i.lower()
        print(i)
for i in (array):
    i=i.split(" - ")
    print(i[1])
for i in (array):
    c=i
    i=i.split(" - ")
    b= len(i[0])
    print(c, b, "символов")
    for i in (array):
        d=i
        i=i.split(" - ")
        i=i[0]
        i=i.split(" ")
        a=0
        for b in i:
            a=a+1
        print(d, a, "слова")






