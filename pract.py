"""

Password streanth checker and suggestion tool:

Build a python script that build streanth of password based on:
1- length (at least 8 characters)
2- at least one upper case
3- at least one lower case
4- at least one digit 
5- at least one special character 

Program should :
- ask the user to input and password 
- tell them what's missing if it's weak 
- tell them confirm it when password is strong
- suggetion a strong random password if input password is weak 
- hide password using getpass
"""

import random 
import string
import getpass
from typing import list

def check_pswd_strength(pswrd :str) -> list[str]:
    issues = []
    
    if len(pswrd) < 8 :
        issues.append("Password length must be 8 characters!")
    if not any(char.islower() for char in pswrd): # any( ) is an iteratable fun for any object 
        issues.append("Password should have at least one lower case!")
    if not any(char.isupper() for char in pswrd): 
        issues.append("Password should have at least one upper case!") 
    if not any(char.isdigit() for char in pswrd): 
        issues.append("Missing digit! ") 
    if not any(char in string.punctuation for char in pswrd): 
        issues.append("Missing special characters!")  

    return issues    

def random_password_suggestion(length:int=12) -> str:

  random_char = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
#   psw = ''
#   for _ in range(length):
#       psw += "".join(random.choice(random_char))
#   return (psw)  Not best practice
  return ''.join(random.choice(random_char) for _ in range(length))

      
def main() -> None:
    password = getpass.getpass("Enter your password :")
    issues = check_pswd_strength(f'{password}')
    print()

    if not issues:
        print("Password is strong and accepted!")
    else :
        for issue in issues:
            print(f'-{issue}')
        print(f'\nSuggestion for strong password!')
        print(f'\n{random_password_suggestion(12)}')

if __name__ == '__main__':
    main()        