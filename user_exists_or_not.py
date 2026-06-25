users = dict(kalyan=123,naresh=345,sai=567)
username=input('Enter username: ')
pwd = int(input('Enter password: '))
if username in users and users[username]==pwd:
    print('Go to the next page')
else:
    print('not there')

