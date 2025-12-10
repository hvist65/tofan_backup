import requests
from requests.auth import HTTPBasicAuth
response = requests.get("http://127.0.0.1:8000/api/couriers/",auth = HTTPBasicAuth("admin","12345"))
print(response.json())