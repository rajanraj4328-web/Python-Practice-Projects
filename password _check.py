correct_password = "Rajan@123"

attempts = 3

for i in range(attempts):

    password = input("Enter Password:")

    if password == correct_password:
        print("Login Succesful")
        break

    else:
        print("Worng Password")
else:
    print("Account Locked")