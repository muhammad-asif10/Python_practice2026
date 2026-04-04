import requests, bs4
res = requests.get('http://localhost:5500/index.html')
res.raise_for_status()
noStarchSoup = bs4.BeautifulSoup(res.text, 'html.parser')
type(noStarchSoup)
exampleFile = open('example.html')
exampleSoup = bs4.BeautifulSoup(exampleFile, 'html.parser')
elems = exampleSoup.select('#author')
print(str(elems[0])) 
