from server.dummy import run, myhttphandler
from client.djinni_client import execute_djinni_request
from parser133.djinni_parser import parse_job_card
import demo_mongo

class runmyhttphandler(myhttphandler):
    def execute_request(self):
        djinni_html = execute_djinni_request()
        job_titles = parse_job_card(djinni_html.decode())
        
        for job_title in job_titles:
            demo_mongo.storeData({'title': job_title})

        return str(job_titles).encode()
    

run(abc=runmyhttphandler)