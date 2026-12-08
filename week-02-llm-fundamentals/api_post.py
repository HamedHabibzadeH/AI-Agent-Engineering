import requests

url = "https://jsonplaceholder.typicode.com/posts"

headers = {
    "Content-Type": "application/json"
}

data = {
    "title": "Industrial Monitoring",
    "body": "Motor temperature is 110 C.",
    "userId": 1
}

response = requests.post(
    url,
    headers=headers,
    json=data,
    timeout=10
)

print("Status Code:", response.status_code)
print("Response:", response.json())


print(type(response))
print(type(response.status_code))
print(type(response.text))
print(type(response.json()))
