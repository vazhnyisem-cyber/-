print(' === Welcome to the Application === ')

chare ="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
len_pass = int(input('Введиде длину пароля: '))
password = ''

for i in range(len_pass):
    password += random.choice(symbols)

print('\пвот твой пароль:', password)
