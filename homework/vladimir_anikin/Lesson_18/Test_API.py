import requests


def POST():
    body = {"title": "Test_shlack", "body": "Kamod", "userId": 1}
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts", json=body, headers=headers
    )

    assert response.status_code == 201, "Status code is incorrect"
    assert response.json()["id"] == 101, "Id is incorrect"


POST()


def new_POST():
    body = {"title": "Test_shlack", "body": "Kamod", "userId": 1}
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        "https://jsonplaceholder.typicode.com/posts", json=body, headers=headers
    )
    return response.json()["id"]


def clear(post_id):
    requests.delete(f"https://jsonplaceholder.typicode.com/posts/{post_id}")


def PUT():
    post_id = new_POST()
    body = {"title": "Test_block", "body": "Shkaf", "userId": 1}
    headers = {"Content-Type": "application/json"}
    response = requests.put(
        f"https://jsonplaceholder.typicode.com/posts/{post_id}",
        json=body,
        headers=headers,
    ).json()

    assert response["title"] == "Test_block"
    clear(post_id)


def PATCH():
    post_id = new_POST()
    body = {"title": "Test_stroika", "userId": 7}
    headers = {"Content-Type": "application/json"}
    response = requests.patch(
        f"https://jsonplaceholder.typicode.com/posts/{post_id}",
        json=body,
        headers=headers,
    ).json()
    print(response)
    clear(post_id)


PATCH()


def DELETE():
    post_id = new_POST()
    response = requests.delete(f"https://jsonplaceholder.typicode.com/posts/{post_id}")
    print(response.json())


DELETE()

# Сделал согласно видео, но тестовая среда не сохраняет больше 100,
# только имитирует но в БД не сохраняет, поэтому возвращает пустой массив
