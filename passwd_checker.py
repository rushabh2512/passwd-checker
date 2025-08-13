import re

def passwd(password):
    
    uppercase = 0
    lowercase = 0
    special_char = 0
    one_digit = 0
    
    ##re.search() stops as soon as it finds a match, while re.findall() will return all matches found in the string.
    ## # Use bool to check if re.search returns a match, then convert it to 1 or 0 using int()
    if int(bool(re.search(r'[A-Z]',password))):   
        
         uppercase += 1 
        
    if int(bool(re.search(r'[a-z]',password))):
        
         lowercase += 1
        
    if int(bool(re.search(r'[~`!@#$%^&*()_+\-=\[\]{};:"\\|,.<>\/?]',password))):
        
         special_char += 1
        
    if int(bool(re.search(r'[\d]',password))):
        
         one_digit += 1
     
    if uppercase==1 and lowercase==1 and special_char==1 and one_digit==1:
         print("strong password")
         
    else:   
          check_list = [uppercase,lowercase,special_char,one_digit]
          labels = ["uppercase", "lowercase", "special character", "one_digit"]

    ##  zip(),,When you want to iterate over two or more iterables simultaneously, and you want to pair corresponding elements together. 

          for i,label in zip(check_list,labels):
               if i==0:
                    print(f'need at least 1 {label} character')

    

print("........password checker.......")
print("1)one uppercase\n2)one lowercase\n3)one digit\n4)one special char")


while True:

     password =input("Enter your password:")
     lenght_passwd = len(password)
     if (lenght_passwd>=8):
          passwd(password)
     else:
          print("Need length of 8 char long password") 
     
     user_input = input(("Do u want to check another password,press 'c' for continue and quit for 'q':")).lower()
     
     if user_input == 'q':
        print("Goodbye!")
        break           # Exit the loop and end the program
     elif user_input != 'c':
        print("Invalid input.")
        break
     