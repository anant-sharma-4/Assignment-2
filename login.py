import store as s
def login():
    user_name=input("Enter your username:")
    pass_word=input("Enter your password:")
    for u,p in s.user_pass.items():
        if user_name==u and pass_word==p:
            s.logged=True
            s.logged_user=user_name
            print("Logged in successfully")
            return None
    print('First register or check username and password')