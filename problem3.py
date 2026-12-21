noOfUsers  = int(input())

dataList = {}
songTotals = {}
uniqueArtist = set()
totalMinutes = 0

for i in range(noOfUsers):
    userInput = input().split(",")
    
    user = userInput[0]
    song = userInput[1]
    artist = userInput[2]
    minutes = int(userInput[3])
    
    if user not in dataList:
        dataList[user] = {}
    
    if artist not in dataList[user]:
        dataList[user][artist] = 0
    
    dataList[user][artist] += minutes
    
    uniqueArtist.add(artist)

    if song not in songTotals:
        songTotals[song] = 0
    
    songTotals[song] += minutes
    
    totalMinutes += minutes
    


for user in sorted(dataList):
    artists = dataList[user]

    highestMinutes = max(artists.values())

    favouriteArtists = []
 
    for artist in artists:
        if artists[artist] == highestMinutes:
            favouriteArtists.append(artist)

    favouriteArtist = sorted(favouriteArtists)[0]
    favouriteMinutes = artists[favouriteArtist]

    print(f"{user} -> {favouriteArtist} ({favouriteMinutes} min)")
    
    
hours = totalMinutes // 60 
remainingMinutes = totalMinutes % 60

highestSongMinutes = max(songTotals.values())

topSongs = []

for song in songTotals:
    if songTotals[song] == highestSongMinutes:
        topSongs.append(song)

topSong = sorted(topSongs)[0]
topSongMinutes = songTotals[topSong]


explorers = []

for user in sorted(dataList):
    if len(dataList[user]) >= 3:
        explorers.append(user)
        
        
print(f"Top song: {topSong} ({topSongMinutes} min)")
print("Unique artists:", len(uniqueArtist))
print(f"Total: {hours}h {remainingMinutes}m")
if len(explorers) == 0:
    print("Explorers: none")
else:
    print("Explorers:", ", ".join(explorers))
# for user in dataList:
#     print(user, dataList[user])