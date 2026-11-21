import requests
response = requests.get("https://automatetheboringstuff.com/files/rj.txt")
response.raise_for_status()
print(response.status_code == requests.codes.ok)
print(len(response.text))
playFile = open("RomeoAndJuliet.txt","wb")
for chunk in response.iter_content(100000):
    playFile.write(chunk)

playFile.close()