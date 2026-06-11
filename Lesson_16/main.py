from bank_account import BankAccount

user_1 = BankAccount('001', 'Andrii')
user_2 = BankAccount('002', 'Yulia')
user_3 = BankAccount('003', 'Oleksiy')

users = {
    'Andrii': user_1,
    'Yulia': user_2,
    'Oleksiy': user_3
}

is_on = True
while is_on:
    account_name = input('What user are you interested in?: ): ').capitalize()
    action = input('What do you want to do? (report/deposit/withdraw/send): ').lower()
    if action == 'report':
        users[account_name].report()
    elif action == 'deposit':
        amount = int(input('What amount do you want to deposit?: '))
        users[account_name].deposit(amount)
    elif action == 'withdraw':
        amount = int(input('What amount do you want to withdraw?: '))
        users[account_name].withdraw(amount)
    elif action == 'send':
        amount = int(input('What amount do you want to send?: '))
        receiver = input('What receiver do you want to send?: ').capitalize()
        users[account_name].transfer(users[receiver], amount)
    elif action == 'off':
        is_on = False
    elif action == 'report all':
        for user in users:
            users[user].report()
    else:
        print('Sorry, I did not understand. Please try again.')