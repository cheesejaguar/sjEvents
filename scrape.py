from contextlib import closing
from http.client import HTTPSConnection
from bs4 import BeautifulSoup

#import twitter

my_consumer_key = ''
my_consumer_secret = ''
my_access_token = ''
my_access_token_secret = ''

'''
api = twitter.Api(consumer_key=my_consumer_key,
                  consumer_secret=my_consumer_secret,
                  access_token_key=my_access_token,
                  access_token_secret=my_access_token_secret)
'''
user_token = ''

MAX_RESPONSE_BYTES = 2 * 1024 * 1024


def crawl():
    with closing(HTTPSConnection('sjdowntown.com', timeout=10)) as connection:
        connection.request('GET', '/liveandlocal/')
        with connection.getresponse() as response:
            if response.status != 200:
                raise ValueError('Event feed returned HTTP {}'.format(response.status))
            body = response.read(MAX_RESPONSE_BYTES + 1)
    if not body or len(body) > MAX_RESPONSE_BYTES:
        raise ValueError('Event feed is empty or exceeds the response limit')
    return body


class venue:
    def __init__(self,input):
        self.name = input.contents[2].text
        self.address = input.contents[4].text
        self.website = input.contents[2].a["href"]

class event: 
    def __init__(self,input,column,days):
        self.text = input
        self.column = column
        self.day = days[column-4]
        temp = input.split()
        index = temp.index("p.m.")
        self.time = temp[index-1] + ' ' + temp[index]

def main():
    soup = BeautifulSoup(crawl(), "html.parser")
    raw = []
    venues = []
    events = []
    days = []
    week = soup.thead.contents[1]
    for each in range(4,len(week)-1):
        days.append(week.contents[each].text)
    for each in soup.tbody.children:
        raw.append(each)
    raw = raw[1::2]
    raw[0].contents.insert(0,0) #Stupid web designers have unique first row...
    for each in raw:
        print(venue(each))
        venues.append(venue(each))
    for each in raw:
        for all in range(4,len(raw[0])-1):
            if each.contents[all].text != '':
                events.append(event(each.contents[all].text, all, days))
    for each in events:
        print(each)
    
