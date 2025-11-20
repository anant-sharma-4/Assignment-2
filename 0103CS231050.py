import store 
import registeration as r
import login as l
import show_profile as sp
import update_profile as up
import logout as lo
import terminate as t

def main():
    print("Welcome in LNCT")
    while True:
        response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

            select option 1/2/3/4/5/6/7: ''')

        if response == '1':
            r.register()
        elif response == '2':
            l.login()
        elif response == '3':
            sp.show_profile()
        elif response == '4':
            up.update_profile()
        elif response == '5':
            lo.logout()
        elif response == '6':
            continue
        elif response == '7':
            t.terminate()
            break
        else:
            print("Invalid Choice, Please select correct option")
main()