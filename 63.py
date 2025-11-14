import requests

response = requests.get("https://dfedorov.spb.ru/python3/sport.txt")
response.encoding = 'cp1251'

sports = {}
for line in response.text.splitlines():

    sport = line.split('\t')[3].split(',')

    for sport_vid in sport:

        sport_vid = sport_vid.strip()

        if sport_vid:

            if sport_vid in sports:

                sports[sport_vid] += 1

            else:

                sports[sport_vid] = 1

result = [(k, sports[k]) for k in sorted(sports, key=sports.get, reverse=True)[:3]]

for vid, count in result:

    print(vid, count)