import urllib.request
#шоб я міг передавати функцію кудась іньше в системі я повинен 
#зробити фунцію яка робить реквест і передати її куди мені потрібно
def execute_djinni_request():
    #в urllib яберу > в request я беру > urlopen 
        return urllib.request.urlopen(urllib.request.Request('https://djinni.co/my/dashboard/', headers={
        'Accept':'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language':'en,en-US;q=0.9,uk;q=0.8,en-GB-oxendict;q=0.7,en-GB;q=0.6',
        'Cache-Control':'max-age=0',
        'Connection':'keep-alive',
        'Cookie':'_pk_id.1.df23=8225c96d51b6d9ea.1772649527.; intercom-device-id-cg6zpunb=1b08854e-69e3-412d-81e9-9cdf73b21d64; _hjSessionUser_6500387=eyJpZCI6ImZmMmQwNWIzLTM3MDgtNTg2YS1iZTQ3LTEyOTllZjJhNTEwYiIsImNyZWF0ZWQiOjE3NzUwNDUyNzgxOTYsImV4aXN0aW5nIjp0cnVlfQ==; _pk_ref.1.df23=%5B%22%22%2C%22%22%2C1775495333%2C%22https%3A%2F%2Fwww.google.com%2F%22%5D; _pk_ses.1.df23=1; csrftoken=FPT8aM0lHyavoT6P1AXHKrodgFxFErmS; sessionid=.eJx1Uctu2zAQ_JWC19YGKVN86NaiQBIkQAqjOfRErPiQldCkQUp2XcP_Xso24rhAT7ucnZ3dWR6QjmMY0l7paCxq0MvjEn1BEGJAzQH1pkDMUeqI0w5bQ4FoiSVAVTNtNBW2FYWvk4XBTuQKV2yG6Qyzn4Q3WDa4mmOJMWWfMW4wLmTnoctF_XgseYrr0lVCGDbQWbWGPhRO7rswblSOugevYBxWhdXF2HlbqudkFie8Unkos0vZ7JeSPvz-btrlbit36-Xrztv7uHi9f_7xjbmXSfaj3gG1oN9sMO_SF8Ur0cAAEzHAeprwC1LMHrafnuDPmN7sdq9Xk6E-5UH9wym4hyt827Hp9TAmq8bkURNG74unsohN59d0mdOSasw2qdMvEE7EQqKbwnX_y746Jju_oHl-NjW_O4XnrxdrH_pXkKe7asFaIt1CABWEOS65qOvWtDVdGEJYBYy41rEaG8m54YwwJkUlsG65s5zS28Oqk20fuz6o_x34-BcQf9DB:1w9nS5:-b-TNecCMXlfkmcH9g5lcgesTiVLg8ifRwl9DsXPGuA; intercom-session-cg6zpunb=bnZKNXlQM1dId05QY0RPV2hxSmtjeEtseDk4d3pkQ01sbGRGem5YcHBpVUFselhjenFhVEM5NEFEVjJTM3dIWDZSVm1leWs3U3dySWVvZjZjWTh1Ni9JM2NLUzNGQmY4WlhET1hGaEk5Q3VaU0MzNHFvVU9PN3NtU3l4bFVidWFKdXBEdUU5TmljalA0VDliR1R1NzVTc004dWxXRTFRa1FkdW1ybWVDQURraFFVWC9UMDZTb0dHd0pSWTRROXhiYVNubWZseGJWd3FsZUhaWWR2aSt2UT09LS02MTMzdDhNdVlwQytTejJqZ1J3MSt3PT0=--a2e3291f5916d38b18daae842d0f5949af4c0ee4',
        'Referer':'https://djinni.co/',
        'Sec-Fetch-Dest':'document',
        'Sec-Fetch-Mode':'navigate',
        'Sec-Fetch-Site':'same-origin',
        'Sec-Fetch-User':'?1',
        'Upgrade-Insecure-Requests':'1',
        'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
        'sec-ch-ua':'"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
        'sec-ch-ua-mobile':'?0',
        'sec-ch-ua-platform':'"macOS"',
    })).read()
