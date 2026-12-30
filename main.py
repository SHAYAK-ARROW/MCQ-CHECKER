import os

if "Report_Roll" not in os.listdir():
    os.mkdir("Report_Roll")
if "Final_result" not in os.listdir():
    os.mkdir("Final_result")
if "ANSAWER_KEYS" not in os.listdir():
    os.mkdir("ANSAWER_KEYS")

try:
    import ansawer_key
    import evaluate
    import portal
    def show():
        print ('''
              -----MENU-----   
Enter Ansawer Key :-------------------Press 1
Evaluate Student  :-------------------Press 2
Portal(Viwe result of induvisual) :---Press 3
Help:---------------------------------Press 4
Privacy :-----------------------------Press 5
About us :----------------------------Press 6
Exit :--------------------------------Press 7
               
                         
''')
    while True:
        show()
        try:
           user_choise=int(input())
           match user_choise:
             case 1:
                 ansawer_key.main()
             case 2:
                 evaluate.main()
             case 3:
                 portal.main()
             
             case 4:
                 with open("help.txt","r") as file:
                     help_content=file.read()
                 print(help_content)
             case 5 :
                  with open("PRIVACY.txt","r") as file:
                     privacy_content=file.read()
                  print(privacy_content)
             case 6:
                 with open("ABOUT_US.txt","r") as file:
                     about_content=file.read()
                 print(about_content)
             case 7:
                 print("Exiting the program.")
                 break
             case _:
                 print("Invalid choice, please try again.") 
        except ValueError:
         print("Invalid input, please enter a number corresponding to the menu options.")
except:
    print(" !!!!!!! Unexpected error occurred. Somehow .py files are not working as requred ,may be all or some of them is not found.")
    print("SYSTEM IS REPEARING ITSELF... \n\n (###** NOTE:if this prosess ocars more than 2 times open help.txt from main folder of from backup folder.\n \n )")
    print("SYSTEM RESTOREING PLESS WAIT........")
    list_of_backup_files=os.listdir("backup")
    for file in list_of_backup_files:
        f="backup/"+file
        with open(f,"r") as backup_file:
            content=backup_file.read()
        with open(file,"w") as original_file:
            original_file.write(content) 

    c=input("SYSTEM RESTORED SUCCESSFULLY ,PLEASE RESTART THE PROGRAM.")
