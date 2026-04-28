import requests

url = "https://kisnafranchise.com/"
try:
    response = requests.get(url, verify=False)
    text = response.text

    # Replace local assets to pull from original site
    text = text.replace('href="assets/', 'href="https://kisnafranchise.com/assets/')
    text = text.replace('src="assets/', 'src="https://kisnafranchise.com/assets/')
    text = text.replace('url(\'assets/', 'url(\'https://kisnafranchise.com/assets/')
    text = text.replace('url("assets/', 'url("https://kisnafranchise.com/assets/')
    
    # Forms point to our backend route
    text = text.replace('action="" id="TopForm"', 'action="/submit" id="TopForm"')
    text = text.replace('action="" id="MiddleForm"', 'action="/submit" id="MiddleForm"')
    text = text.replace('action="" id="BottomForm"', 'action="/submit" id="BottomForm"')
    text = text.replace('action="" name="BottomForm"', 'action="/submit" name="BottomForm"')
    
    # Save the updated HTML
    with open('templates/index.html', 'w', encoding='utf-8') as f:
        f.write(text)
    
    print("Download and fix completed.")
except Exception as e:
    print("Error:", e)
