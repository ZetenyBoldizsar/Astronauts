with open('astronauts.csv', 'r') as forrasfajl:
    sorok = forrasfajl.readlines()
    for sor in sorok:
        birth_date = sor.strip().split(',')[4].split('/')
        birth_date_month = birth_date[0]
        print(birth_date_month)
