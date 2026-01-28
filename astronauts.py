def beolvas():
    with open('astronauts.csv', 'r') as forrasfajl:
        sorok = forrasfajl.readlines()
    return sorok


def honapot_hozzaad(sorok):
    mennyien_havonta = [[], [], [], [], [], [], [], [], [], [], [], []]
    for sor in sorok:
        if sor.strip().split(',')[4].split('/')[0] == '1':
            mennyien_havonta[0].append('január')
        elif sor.strip().split(',')[4].split('/')[0] == '2':
            mennyien_havonta[1].append('február')
        elif sor.strip().split(',')[4].split('/')[0] == '3':
            mennyien_havonta[2].append('március')
        elif sor.strip().split(',')[4].split('/')[0] == '4':
            mennyien_havonta[3].append('április')
        elif sor.strip().split(',')[4].split('/')[0] == '5':
            mennyien_havonta[4].append('május')
        elif sor.strip().split(',')[4].split('/')[0] == '6':
            mennyien_havonta[5].append('június')
        elif sor.strip().split(',')[4].split('/')[0] == '7':
            mennyien_havonta[6].append('július')
        elif sor.strip().split(',')[4].split('/')[0] == '8':
            mennyien_havonta[7].append('augusztus')
        elif sor.strip().split(',')[4].split('/')[0] == '9':
            mennyien_havonta[8].append('szeptember')
        elif sor.strip().split(',')[4].split('/')[0] == '10':
            mennyien_havonta[9].append('október')
        elif sor.strip().split(',')[4].split('/')[0] == '11':
            mennyien_havonta[10].append('november')
        else:
            mennyien_havonta[11].append('december')
    return mennyien_havonta


def main():
    sorok = beolvas()
    mennyien_havonta = honapot_hozzaad(sorok)
    mennyien_havonta.sort(key=len)
    print(f'A leggyakoribb születési hónap az a(z) {mennyien_havonta[11][0]}. '
          f'Az űrhajósok {len(mennyien_havonta[11]) / len(sorok) * 100:.1f}%-a'
          f' született ebben a hónapban.')
    print(f'A 2. leggyakoribb születési hónap az a(z) {mennyien_havonta[10][0]}. '
          f'Az űrhajósok {len(mennyien_havonta[10]) / len(sorok) * 100:.1f}%-a '
          f'született ebben a hónapban.')
    print(f'A 3. leggyakoribb születési hónap az a(z) {mennyien_havonta[9][0]}. '
          f'Az űrhajósok {len(mennyien_havonta[9]) / len(sorok) * 100:.1f}%-a '
          f'született ebben a hónapban.')


main()
