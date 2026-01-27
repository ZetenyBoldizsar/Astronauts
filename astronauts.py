with open('astronauts.csv', 'r') as forrasfajl:
    sorok = forrasfajl.readlines()
    birth_date_months = []
    for sor in sorok:
        birth_date = sor.strip().split(',')[4].split('/')
        birth_date_month = birth_date[0]
        birth_date_months.append(birth_date_month)
    del(birth_date_months[0])
    born_in_jan = birth_date_months.count(1)
    born_in_feb = birth_date_months.count(2)
    born_in_march = birth_date_months.count(3)
    born_in_april = birth_date_months.count(4)
    born_in_may = birth_date_months.count(5)
    born_in_june = birth_date_months.count(6)
    born_in_july = birth_date_months.count(7)
    born_in_august = birth_date_months.count(8)
    born_in_september = birth_date_months.count(9)
    born_in_october = birth_date_months.count(10)
    born_in_november = birth_date_months.count(11)
    born_in_december = birth_date_months.count(12)