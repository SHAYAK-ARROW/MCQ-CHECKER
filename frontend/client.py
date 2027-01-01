import requests as r

BASE_URL = "http://127.0.0.1:8000"


# Helper: safely parse JSON even if the server sends plain text or an error body
def _parse_response(response):
    try:
        return response.status_code, response.json()
    except ValueError:
        return response.status_code, {"detail": response.text}


# to see available answer sets
def get_answer_keys():
    url = f"{BASE_URL}/ansawer_keys"
    try:
        response = r.get(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# to calculate result
def check_student(name, uid, set_name, answers, if_true, if_false):
    payload = {
        "name": name,
        "uid": uid,
        "ansawer_set_name": set_name,
        "ansawer": answers,
        "if_true": if_true,
        "if_false": if_false,
    }
    url = f"{BASE_URL}/cheek"
    try:
        response = r.post(url, json=payload, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# to home (returns True/False)
def is_live():
    url = f"{BASE_URL}/home"
    try:
        response = r.get(url, timeout=15)
        return response.status_code == 200
    except r.RequestException:
        return False


# returns (status_code, dict)
def viwe_ansawer_key(set_name):
    url = f"{BASE_URL}/ansawer_keys/{set_name}"
    try:
        response = r.get(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# returns (status_code, dict)
def info(topic):
    url = f"{BASE_URL}/info/{topic}"
    try:
        response = r.get(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# get all reports for a student uid
def student_details(uid):
    url = f"{BASE_URL}/student/{uid}"
    try:
        response = r.get(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# returns (status_code, dict)
def master_record():
    url = f"{BASE_URL}/master"
    try:
        response = r.get(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# save answer key
def save_key(set_name, ansawers):
    url = f"{BASE_URL}/save_key"
    payload = {"name": set_name, "ansawers": ansawers}
    try:
        response = r.post(url, json=payload, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# delete answer key (timeout works on DELETE too)
def delete_ansawer_key(set_name):
    url = f"{BASE_URL}/ansawer_keys/{set_name}"
    try:
        response = r.delete(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


# save final combined report for a uid
def save_final(uid):
    url = f"{BASE_URL}/save_final/{uid}"
    try:
        response = r.post(url, timeout=15)
        return _parse_response(response)
    except r.RequestException as exc:
        return None, {"detail": f"Request failed: {exc}"}


if __name__ == "__main__":
    print("Server live:", is_live())
    status, data = get_answer_keys()
    print(f"GET /ansawer_keys -> {status}: {data}")

    status, result = check_student(
        name="rahul",
        uid="6",
        set_name="set1",
        answers=["a", "b", "c", "a", "b"],
        if_true=4,
        if_false=1,
    )
    print(f"POST /cheek -> {status}: {result}")
