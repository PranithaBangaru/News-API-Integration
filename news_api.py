import requests

API_KEY = "bc87852e6b5d43fbbd53e24cd4008417"

while True:
    keyword = input("Enter news topic (or type exit): ")

    if keyword.lower() == "exit":
        break

    url = f"https://newsapi.org/v2/everything?q={keyword}&apiKey={API_KEY}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        if data["totalResults"] == 0:
            print("No news found!")
        else:
            print("\nLatest News:\n")

            for article in data["articles"][:5]:
                print("Title:", article["title"])
                print("Source:", article["source"]["name"])
                print("Published:", article["publishedAt"])
                print("-" * 50)

    else:
        print("Error:", response.status_code)
        print(response.text)