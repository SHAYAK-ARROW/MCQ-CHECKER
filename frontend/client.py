import requests as r

BASE_URL = "http://127.0.0.1:8000"


def get_answer_keys():
    response = r.get(f"{BASE_URL}/ansawer_keys", timeout=15)
    return response.status_code, response.json()


def check_student(name, roll, set_name, answers, if_true, if_false):
    payload = {
        "name": name,
        "roll": roll,
        "ansawer_set_name": set_name,
        "ansawer": answers,
        "if_true": if_true,
        "if_false": if_false,
    }
    response = r.post(f"{BASE_URL}/cheek", json=payload, timeout=15)
    return response.status_code, response.json()


if __name__ == "__main__":
    status, data = get_answer_keys()
    print(f"GET /ansawer_keys -> {status}: {data}")

    status, result = check_student(
        name="rahul",
        roll=6,
        set_name="set1",
        answers=["a", "b", "c", "a", "b"],
        if_true=4,
        if_false=1,
    )
    print(f"POST /cheek -> {status}: {result}")
