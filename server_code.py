
from flask import Flask, json, request
from slack_home import update_home_tab

app = Flask(__name__)

@app.route("/", methods=["POST"])
def webhook():  
    data = request.json       
    print(request.json)
    with open('request.json', 'w') as file:
          json.dump(request.json, file, indent=4)
          update_home_tab(data["user"]["id"] block)
    return "", 200, 

app.run(port=5000)