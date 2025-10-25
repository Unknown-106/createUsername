# createUsername Procedure
# Azhi Amin
# 25/10/2025
# OCR AS Computer Science

#note: users is filled with strings for testing
users = ["BenningtonC1","JordanM1","GreenH1","HanksT1"]

#Creates a unique username using the full inputted surname, first letter of the inputted surname, and a number - starting from one - and incrementing if necessary.
def createUsername(users):
    try:
        firstname = str(input("First Name: "))
        surname = str(input("Surname: "))
        num = 1
        username = f"{surname}{firstname[0] if firstname else ""}{num}"
        unique = False
        while unique == False:
            unique = existingUsers(users, username)
            if unique == False:
                num += 1
                username = f"{username[:-1]}{num}"
            else:
                print(f"\nUsername '{username}' is unique.")
    except Exception as e:
        print("Error occurred:",e)

#Checks if the created username is unique by searching the list of existing users and checking if any of them match the created username.
def existingUsers(users, username):
    try:
        unique = True
        for i in users:
            if username == i:
                unique = False
        return unique
    except Exception as e:
        print("Error occured",e)


#Executes the createUsername procedure
def main():
    try:
        createUsername(users)
    except Exception as e:
        print("Error occured",e)


#program starts here
if (__name__ == "__main__"):
    main()
