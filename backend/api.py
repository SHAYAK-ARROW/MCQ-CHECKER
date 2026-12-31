from fastapi import FastAPI,HTTPException
import os
import csv
from pydantic import BaseModel 
app=FastAPI()

import evaluate
@app.get("/home")# decoretor
def home():
    return{"massage":"api server working"}

@app.get("/ansawer_keys")
def keys():
    return {"keys":os.listdir("ANSAWER_KEYS")}

@app.get("/student/{roll}")
def students(roll:int): 
    for file in os.listdir("Report_Roll"):
        if file.startswith(str(roll)+"_"):
            with open (f"Report_Roll/{file}","r") as f:
                data=list(csv.reader(f))
            return {"find_code":1,"statement":data}
    raise HTTPException(status_code=404,detail="student roll not found")


@app.get("/master")
def master():
    with open("MASTER_record.csv",'r') as f:
        data=f.read().splitlines()
    return{"master":data}


class KeyItem(BaseModel):
    name:str
    ansawers:list[str]


@app.post("/post_api")
def test_post(item:KeyItem):#eta ki dhorner argument
    return {"received_name":item.name,"total":len(item.ansawers)}
@app.post("/save_key")
def save_key(item:KeyItem):
    with open(f"ANSAWER_KEYS/{item.name.upper()}.csv","w") as f:
        for i in range(len(item.ansawers)):
            f.write(f"{i+1},{item.ansawers[i]}\n")

    return{"status":1,"massage":"ansawer saved"}

class AnsawerCheek(BaseModel):
    name:str
    roll:int
    ansawer_set_name:str
    ansawer:list[str]
    if_true:int
    if_false:int

@app.post("/cheek")
def cheeker(item:AnsawerCheek):
    for file in os.listdir("ANSAWER_KEYS"):
            if f"{item.ansawer_set_name.upper()}.csv"==file:
                with open (f"ANSAWER_KEYS/{item.ansawer_set_name.upper()}.csv") as f:
                    data=f.read().splitlines()
                ansawer_data=dict()
                for line in data:
                    if line.strip():
                        parts=line.split(",")
                        ansawer_data[int(parts[0])]=parts[1].strip().upper()
                user_data=dict()
                for i in range(len(item.ansawer)):
                    user_data[i+1]=item.ansawer[i].upper()

                details,score=evaluate.ansawer_cheeker(ansawer_data, user_data,item.if_true, item.if_false)
                if score is None:
                    raise HTTPException(status_code=400,detail="Answer count does not match answer key")
                report_file=f"Report_Roll/{item.roll}_{item.name}_{item.ansawer_set_name.upper()}.csv"
            
                with open(report_file,"w") as f:
                    f.write("Question,Correct_Ans,Student_Ans,Marks\n")
                    for q_no in details:
                        row=details[q_no]
                        f.write(f"{q_no},{row[0]},{row[1]},{row[2]}\n")
                    f.write(f"\n\n Total Score,{score}, \n")
                with open("MASTER_record.csv","a") as f:
                    f.write(f"{item.name} (Roll: {item.roll}): {score} \n")
                return {"status":1,"score":score,"details":details,"report_file":report_file}
    raise HTTPException(status_code=404,detail="ansawer key file not found")        
                 


