import ansawer_key
import os
def student_data(count):
    print("Enter student name:")
    student_name=input()
    while True:
        try:
            print("Enter class: ")
            student_class=int(input())
            if 1<=student_class<=12:
                break
            else:
                raise ValueError
        except:
            print("Enter vaild class")

    while True:
        try:
            print("Enter Roll: ")
            student_roll=int(input())
            break
             
        except:
            print("Enter vaild  Roll")

    
    dictnary=student_ansawer(count)    
            
    return student_class,student_roll,student_name,dictnary 

def student_ansawer(count):
     dictnary={}
     list_of_ansawer=ansawer_key.input_ansawer(count)
     for i  in list_of_ansawer:
         dictnary[i [0]]=i [1]

     return dictnary

    

    
def ansawer_cheeker(ansawer_data,user_data,if_true,if_false):
    score=0
    
    dictt_student_store={}
    if len(ansawer_data)==len(user_data):
        c=0
        for i in ansawer_data:
            t_ans = ansawer_data[i]
            s_ans = user_data.get(i, "")
            if t_ans==s_ans :
                score+=if_true
                c=if_true
            else:
                score-=if_false
                c=-if_false
            dictt_student_store[ i]=[ansawer_data[i],user_data[i],c]
        return dictt_student_store ,score
    else:
        print("Number of ansawer not match with ansawer key")
        return None,None
    
     
def main():
    while True:
        try:
            print("Enter number If ansawer True : ")
            student_true_num=int(input())
            break
             
        except:
            print("Enter vaild  number")

    while True:
        try:
            print("Enter number If ansawer False : ")
            student_false_num=int(input())
            break
             
        except:
            print("Enter vaild  number")
    
    while True:
        try:
           print("Enter number of student:")
           number_of_student=int(input())
           break
        except:
            print("Enter a integer, a real value ")
    while True:
        
        file_given=input("Enter name of  corresponding ansawer sheet:  ").upper()
        file_name=f"ANSAWER_KEYS/{file_given}.csv"
        if f"{file_given}.csv" in os.listdir("ANSAWER_KEYS"):
            with open (file_name , "r") as file:
                all_line=file.readlines()
            ansawer_data=dict()
            for line in all_line:
                if line.strip()!= "":
                    
                    parts = line.strip().split(',')
                    if len(parts) >= 2:
                        q_no = int(parts[0])
                        ans = parts[1].replace(',','')
                        ansawer_data[q_no] = ans
                
            break
        else:
            print("FILE NOT FOUND, PLEASE TRY AGAIN")
    for i in range(number_of_student):
        student_class,student_roll,student_name,student_dictnary =student_data(len(ansawer_data))
        
        dictt_student_store,score= ansawer_cheeker(ansawer_data,student_dictnary ,student_true_num,student_false_num)
        
         
        print(f"\nResult for {student_name} (Roll: {student_roll}): {score}")
        report_file = f"Report_Roll/{student_roll}_{student_name}_{file_given}.csv"
        with open(report_file, "w+") as f:
            f.write("Question,Correct_Ans,Student_Ans,Marks\n")
            for i in dictt_student_store:
                data = dictt_student_store[i]
                 
                f.write(f"{i},{data[0]},{data[1]},{data[2]}\n")  
            f.write(f"\n\n Total Score,{score}, \n") 
        
            print(f"Detailed report saved as {report_file}")

        with open("MASTER_record.csv",'a+') as file:
            file.write(f"{student_name} (Roll: {student_roll}): {score} \n")
        print("RECORD UPDATED")
            
