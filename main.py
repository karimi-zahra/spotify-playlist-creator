import os
import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth

CLIENT_ID= os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
redirect_url = "http://localhost:8888/callback"


input = input("Input your favorite date to explore popular songs.(in YYYY-MM-DD format.)")
url = f"https://www.billboard.com/charts/hot-100/{input}/"


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.content, 'html.parser')


songs = soup.select("li.o-chart-results-list__item h3")
tracks = [song.get_text(strip=True) for song in songs]
print(tracks)


sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id=CLIENT_ID,
                                               client_secret=CLIENT_SECRET,
                                               redirect_uri=redirect_url,
                                               scope=["playlist-modify-public", "playlist-modify-private"]))
user_id = sp.current_user()["id"]
track_ids = []
for track in tracks:
    result = sp.search(q=track, limit=1, type='track')
    track_ids.append(result['tracks']['items'][0]['id'])


playlist = sp.user_playlist_create(user="31tfceoro3soui42ljwjjvjtic6i", name="My Playlist", public=False)
sp.playlist_add_items(playlist['id'], track_ids)

print("Playlist created successfully!")




