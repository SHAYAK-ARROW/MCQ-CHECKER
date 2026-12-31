import requests as r
urls=["http://127.0.0.1:8000/ansawer_keys","http://127.0.0.1:8000/cheek"]

response=r.get(urls[0],timeout=15)
if response.status_code!=200:
    raise SystemExit(1)
data=response.json()
print("status_code",response.status_code)
for i in data.keys():
    print(f"{i}:{data[i]} ")


payload={
    "name":"rahul",
    "roll":6,
    "ansawer_set_name":"set1",
    "ansawer":["a","b","c","a","b"],
    "if_true":4,
    'if_false': 1
}
cheek_response=r.post(urls[1],json=payload,timeout=15)
if cheek_response.status_code!=200:
    raise SystemExit(1)
print(f"status:{cheek_response.status_code}")

result=cheek_response.json()
for i in result.keys():
    print(f"{i}:{result[i]} ")

