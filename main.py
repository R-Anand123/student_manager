# entry point to the appliction\

print('hi world')
def main():
    student =[]
    status = True
    while status:
        print('==========MENU=========')
        print(' 1. add student')
        print(' 2.  add scholarship student')
        print(' 3.  view all student')
        print(' 4.  exit')

        user_choice = input('Enter your choice :')
        if(user_choice == '1'):
            print('student added succesfully')
        elif(user_choice == '2'):
            print("Scholarship student added successfully")
        elif(user_choice == '3'):
            print('**********************')
        elif(user_choice == '4'):
            status = False
            break                      # used to break a lopop(for or  while)
        else:
            print('Please select a valid choice')


# Initialize the project
if __name__=='__main__':  
    main()