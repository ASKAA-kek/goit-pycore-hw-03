base = {
    'admin': "admin"
}
while True:
    print("Welcome! \n Please sellect what to do: \n 1. Login \n 2. New User \n 3. Delete User \n 4. Exit")
    txt = input()
    if txt == '1':
        print('Please enter username:')
        usr = input()
        if usr in base:
            print('Enter password:')
            pas = input()
            if base[usr] == pas:
                print(f'Welcome, {usr}!')
            else:
                print('Wrong password! Try again')
        else:
            print('Sorry! User not found, try again')
    elif txt == '2':
        print('Enter your username:')
        n_usr = input()
        print('Enter your password:')
        n_pas = input()
        if n_usr not in base:
            base[n_usr] = n_pas
            print('New user added!')
        else:
            print('Sorry! Someone already got that name! Try a differrent one.')
    elif txt == '3':
        print('Enter a user to gelete:')
        d_usr = input()
        if d_usr == 'admin':
            print('Cannot delete an admin user.')
        elif d_usr in base:
            print(f'Please enter a passsword for {d_usr} to delete.')
            d_usrpas = input()
            if base[d_usr] == d_usrpas:
                base.pop(d_usr)
                print(f'User {d_usr} deleted')
            else:
                print('Wrong password. Try again!')
        else:
            print('This user does not exist')
    elif txt == '4':
        print('Goodbye!')
        break