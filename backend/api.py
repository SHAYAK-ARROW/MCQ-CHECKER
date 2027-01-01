from fastapi import FastAPI,HTTPException
import os
import csv
import re
from pydantic import BaseModel 
app=FastAPI()

import evaluate

def _safe_name(value: str, label: str = "name", allow_spaces: bool = False) -> str:
    cleaned = (value or "").strip()
    pattern = r"^[A-Za-z0-9_ -]+$" if allow_spaces else r"^[A-Za-z0-9_-]+$"
    if not cleaned or not re.match(pattern, cleaned):
        raise HTTPException(
            status_code=400,
            detail=f"Invalid {label}: use letters, numbers, '_' or '-' only",
        )
    return cleaned
@app.get("/home")# decoretor #done
def home():
    return{"massage":"api server working"}

@app.get("/ansawer_keys")#done
def keys():
    return {"keys":os.listdir("ANSAWER_KEYS")}

@app.get("/student/{uid}")
def students(uid:str):#done
    safe_uid=_safe_name(uid,"uid")
    reports=[]
    for file in os.listdir("Report_Roll"):
        if file.startswith(f"{safe_uid}_"):
            with open (f"Report_Roll/{file}","r") as f:
                data=list(csv.reader(f))
            reports.append({"file":file,"statement":data})
    if reports:
        return {"find_code":1,"uid":safe_uid,"reports":reports}
    raise HTTPException(status_code=404,detail="student uid not found")


@app.get("/master") #done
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

@app.post("/save_key")#done
def save_key(item:KeyItem):
    safe_set=_safe_name(item.name,"set name").upper()
    with open(f"ANSAWER_KEYS/{safe_set}.csv","w") as f:
        for i in range(len(item.ansawers)):
            f.write(f"{i+1},{item.ansawers[i].strip().upper()}\n")

    return{"status":1,"massage":"ansawer saved"}

class AnsawerCheek(BaseModel):
    name:str
    uid:str
    ansawer_set_name:str
    ansawer:list[str]
    if_true:int
    if_false:int

@app.post("/cheek")#done
def cheeker(item:AnsawerCheek):
    safe_set=_safe_name(item.ansawer_set_name,"set name").upper()
    safe_uid=_safe_name(item.uid,"uid")
    safe_student=_safe_name(item.name,"student name",allow_spaces=True)
    for file in os.listdir("ANSAWER_KEYS"):
            if f"{safe_set}.csv"==file:
                with open (f"ANSAWER_KEYS/{safe_set}.csv") as f:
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
                report_file=f"Report_Roll/{safe_uid}_{safe_student}_{safe_set}.csv"
            
                with open(report_file,"w") as f:
                    f.write("Question,Correct_Ans,Student_Ans,Marks\n")
                    for q_no in details:
                        row=details[q_no]
                        f.write(f"{q_no},{row[0]},{row[1]},{row[2]}\n")
                    f.write(f"\n\n Total Score,{score}, \n")
                with open("MASTER_record.csv","a") as f:
                    f.write(f"{safe_student} (UID: {safe_uid}): {score} \n")
                return {"status":1,"uid":safe_uid,"score":score,"details":details,"report_file":report_file}
    raise HTTPException(status_code=404,detail="ansawer key file not found")        
                 
@app.get("/ansawer_keys/{set_name}")#done
def viwe_ansawer(set_name:str):
    safe_set=_safe_name(set_name,"set name").upper()
    for file in os.listdir("ANSAWER_KEYS"):
        if f"{safe_set}.csv"==file:
            with open (f"ANSAWER_KEYS/{safe_set}.csv") as f:
                data=f.read().splitlines()
            ansawer_data=dict()
            for line in data:
                if line.strip():
                    parts=line.split(",")
                    ansawer_data[int(parts[0])]=parts[1].strip().upper()
            return ansawer_data
    raise HTTPException(status_code=404,detail="ansawer_set not found")
            

@app.get("/info/{topic}")#done
def info(topic:str):
    if topic.lower() in["about_us","help","privacy"]:
        with open (f"{topic.lower()}.txt") as f:
            text=f.read()
        return {"topic":topic,"sms":text}
    else:
        raise HTTPException(status_code=404,detail="url not found")

@app.delete("/ansawer_keys/{set_name}")#done
def delete_ansawer_key(set_name:str):
    safe_set=_safe_name(set_name,"set name").upper()
    for file in os.listdir("ANSAWER_KEYS"):
        if f"{safe_set}.csv"==file:
            os.remove(f"ANSAWER_KEYS/{safe_set}.csv")
            return {"status":1,"sms":"file deleted"}
    raise HTTPException(status_code=404,detail="file not found")


@app.post("/save_final/{uid}") #eta ki autometic hobar kotha noi report toiri??
def save_record(uid:str):
    safe_uid=_safe_name(uid,"uid")
    final_report=""
    for file in os.listdir("Report_Roll"):
        if file.startswith(f"{safe_uid}_"):
            with open(f"Report_Roll/{file}","r") as f:
                individual_record=f.read()
            title=file.replace(".csv","").replace("_"," ").replace(f"{safe_uid} ","")
            final_report += f"\n{title}\n{individual_record}\n\n"
    if final_report=="":
        raise HTTPException(status_code=404,detail="student uid not found")
    output_file=f"Final_result/Final_Result_{safe_uid}.txt"
    with open(output_file,"w") as f:
        f.write(final_report)
    return {"status":1,"uid":safe_uid,"file":output_file}
               

                