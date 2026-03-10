colônia_A = 4
colônia_B = 10

taxa_de_crescimento_A = 0.03
taxa_de_crescimento_B = 0.015

dias = 0

while colônia_A <= colônia_B:
  colônia_A += colônia_A * taxa_de_crescimento_A
  colônia_B += colônia_B * taxa_de_crescimento_B
  dias += 1

print (f'Serão necessários {dias} para a colônia A ultrapassar ou igualar a colônia B.')
print(f'Colônia A: {colônia_A: .2f}')
print(f'Colônia B: {colônia_B:.2f}')