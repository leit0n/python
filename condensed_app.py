import requests
url = "https://www.freetogame.com/api/games?platform=pc"
try:
    response = requests.get(url).json()
    for game in response[:5]:
        print(f"Title: {game['title']}, Genre: {game['genre']}")
except Exception as e:
    print(f"Error: {e}")
if __name__ == "__main__":
    pass
