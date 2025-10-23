import os

import spotipy
from spotipy.oauth2 import SpotifyOAuth
from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv

load_dotenv()

client_id=os.getenv("CLIENT_ID")
client_secret=os.getenv("CLIENT_SECRET")
scope="playlist-modify-private"
date=input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
url="https://www.billboard.com/charts/hot-100/"+date
response = requests.get(url)
html_content=response.text
soup=BeautifulSoup(html_content,'html.parser')
songs=soup.select('li ul li h3')
song_titles=[song.text.strip() for song in songs]

sp=spotipy.Spotify(auth_manager=SpotifyOAuth(scope=scope,
                                             client_id=client_id,
                                             client_secret=client_secret,
                                             redirect_uri="https://127.0.0.1:5173/",
                                             show_dialog=True,
                                             cache_path=".cache"
                                             ))



# token=sp_client.get_access_token()
current_user=sp.current_user()['id']

song_uris=[]
year=date.split("-")[0]
for song in song_titles:
    result=sp.search(q=f"track:{song}",type="track")
    try:
        uri=result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"Song doesn't exist in spotify: {song}")

playlist=sp.user_playlist_create(user=current_user,name=f"{date} Billboard "
                                                         f"100",public=False)
sp.playlist_add_items(playlist_id=playlist["id"],items=song_uris)

