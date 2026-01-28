import requests
print('Make your request, meatbag')
while True:
    params = {'prompt':input()}

    if params['prompt'].lower() in ['quit','q']:
        print('See ya, meatbag')
        break

    r = requests.get('http://192.168.1.53:5000/request', params=params)
    print(str(r.content.decode('utf-8')))
