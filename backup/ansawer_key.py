import os
def input_ansawer( n):
    i=1
    store_of_possibale_option=['A', 'B', 'C', 'D', 'E']
    list_of_ansawers=[]
    while i <n+1:
        print(f"Enter ansawer of {i} : " )
        question_number=i
        while True:
                 print("Enter the answer option (A,B,C,D,E):  ")
                 ansawer=input().upper()
                 if ansawer in store_of_possibale_option :
                    break
                 else:
                    pass
        
        list_of_ansawers.append([ question_number, ansawer])
        i+=1
    return list_of_ansawers

def write_in_file(list_of_ansawer):
    while True:
        print("Set name of ansawer key sheets")
        user_given_name=input().upper()
        file_name="ANSAWER_KEYS/"+user_given_name+".csv"
        if f"{user_given_name}.csv" not in os.listdir("ANSAWER_KEYS"):
            with open(file_name,'w') as file:
                for item in list_of_ansawer:
                     line = str(item[0]) + "," + item[1] +"\n"
                     file.write(line)
                print("File saved successfully as " + file_name)
            break
        else:
            print("FILE ALREADY EXSISTS")
def main():
    diccnary_of_ansawer_set=dict()
    print("ANSWER KEY  INPUT MEKANIX \n\n")
    while True:
        try:
            print("Enter number of question :")
            number_of_question= int(input())
            break
        except ValueError:
           print("Wrong input please try a valid integer")
    list_of_ansawer=input_ansawer(number_of_question)
    write_in_file(list_of_ansawer)


