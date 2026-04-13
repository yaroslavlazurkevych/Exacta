from html.parser import HTMLParser
#тут ми імпортуємо функцію реквест яка робить реквест на вказаний нами юрл
from client.djinni_client import execute_djinni_request
import urllib.request
seentag = False #
spectag = [('class', 'job-item__position fs-4 m-0 mb-1')]
pricetag = [('class', 'text-success text-nowrap')]

class MyHTMLParser(HTMLParser):
    output = []
    def handle_starttag(self, tag, attrs):
        global seentag

        if tag == 'span' and attrs == pricetag:
            seentag = True 

    def handle_endtag(self, tag):
        global seentag
        if tag != 'span':
            seentag = False

    def handle_data(self, data):
        global seentag
        strippeddata = data.strip()
        if seentag and strippeddata.isprintable() and strippeddata != '':
            print(f"{strippeddata!r}")
            self.output.append(strippeddata)
            
    