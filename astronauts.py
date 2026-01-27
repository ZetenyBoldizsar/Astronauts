with open('astronauts.csv', 'r') as forrasfajl:
    sorok = forrasfajl.readlines()
    for sor in sorok:
        sor = sor.strip().split(',')
        birth_date = sor[4]
        