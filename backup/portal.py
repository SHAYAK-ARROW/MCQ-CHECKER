import os
def main():
     
    found=0
    final_report=""
    print("Welcome to the Portal!")
    print("1.View Master Record \n 2.View Individual Records" )
    while True:
        try:
            chiose=int(input())
            break
        except ValueError:
            print("Invalid input, please enter a number corresponding to the menu options.")
    match chiose:
        case 1:
            with open("MASTER_record.csv","r") as file:
                master_record=file.read()
            print(master_record)
        case 2:
            print("Enter student roll number:") 
            while True:
                try:
                    roll_number=int(input())
                    break
                except ValueError:
                    print("Invalid input, please enter a valid roll number.")
            
            list_of_files=os.listdir("Report_Roll")
            for i in list_of_files:
                     
                if i.startswith(f"{roll_number}_"):
                    with open(f"Report_Roll/{i}","r") as file:
                        individual_record=file.read()
                    te=i.replace(".csv","").replace("_", " ").replace(f"{roll_number} ", "")
                    final_report += "\n" + te + "\n" + individual_record + "\n \n"
                found=1
            print(final_report )
                 
             
            if found==0:
                print("No record found for the given roll number.") 
            else:
                print("Do you want to save this result? (yes/save to save, any other key to exit)")
                ch=input().lower().strip()
            
                if ch =="save":             
                     with open(f"Final_result/Final_Result_{roll_number}.txt","a+") as file:
                        file.write(final_report)
