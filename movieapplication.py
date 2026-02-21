import requests

# TMDb Bearer token (keep it safe)
bearer_token = "eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiIzNzk3YjhiNjMyYTA1YTZkMTQ5ODI0NTcwMTI3Y2JmMiIsIm5iZiI6MTc1Mjc2MDM5OC44ODk5OTk5LCJzdWIiOiI2ODc5MDA0ZTc2ZTBiMjhkODhhZjBlMTYiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.24TeJMibBfxSWR4PRtmibmsCk_CvYHJx3guJf3NyZvQ"

# Set headers with authorization
headers = {
    "Authorization": f"Bearer {bearer_token}",
    "Content-Type": "application/json;charset=utf-8"
}

# Ask user for movie name
movie_name = input("Enter a movie name: ")

# Search movie URL
url = f"https://api.themoviedb.org/3/search/movie?query={movie_name}&language=en-US&page=1"

# Make the request
response = requests.get(url, headers=headers)

# Process response
if response.status_code == 200:
    data = response.json()
    results = data.get("results")

    if results:
        top_result = results[0]
        title = top_result.get("title")
        rating = top_result.get("vote_average")
        print(f"\nTop result for '{movie_name}':")
        print(f"Title: {title}")
        print(f"Rating: {rating}/10")
    else:
        print(f"No results found for '{movie_name}'.")
else:
    print(f"Failed to fetch data (Status code: {response.status_code})")
    