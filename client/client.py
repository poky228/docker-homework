import requests
import time

while True:
	try:
		response = requests.get("http://webapp:5000")
		print("WEBAPP STATUS:", response.status_code)
		print("WEBAPP RESPONSE:", response.text)

	except EXception as e:
		print("ERROR:" , e)

	time.sleep(5)
