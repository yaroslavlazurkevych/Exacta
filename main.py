from server.dummy import run, myhttphandler
from client.djinni_client import execute_djinni_request
from solicit.djinni_parser import MyHTMLParser

class runmyhttphandler(myhttphandler):
    def execute_request(self):
        raw_data = execute_djinni_request()
        x = MyHTMLParser()
        x.feed(raw_data.decode())
        result = '\n'.join(x.output)
        openfile = open("database.txt", 'a')
        openfile.write(result)
        return result.encode()
    

run(abc=runmyhttphandler)