print('Para saber quantas litros de tintas voce vai usar para pintar a parede me diga a altura e a largura em metros: ')
h = float(input('Altura da parede: '))
l = float(input('Largura da parede: '))
area = h*l
lata = area/2
print('A area da sua pareda é {:.2f} m² e voce vai utilizar {:.1f} litros de tinta'.format(area,lata))