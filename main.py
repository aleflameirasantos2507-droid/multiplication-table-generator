number = int(input('Enter a number: '))

print('The multiplication table of {} is:'.format(number))
print('-' * 15)

for i in range(1, 11):
    print('{} x {:2} = {}'.format(number, i, number * i))
