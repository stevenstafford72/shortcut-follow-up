from flask import Flask, json, request
from slack_home import update_home_tab
from script import extract_data, load_json_file
from slack_block import slack_block_loader, slack_user_matcher
from mention_store import add_mentions

app = Flask(__name__)

@app.route("/", methods=["POST"])
def webhook():
    # Save the raw request for debugging
    with open('request.json', 'w') as file:
        json.dump(request.json, file, indent=4)

    data = request.json
    shortcut_data = extract_data(data)

    # Not a mention? Nothing to do
    if not shortcut_data:
        return "", 200

    matched_users_json = load_json_file('matched_users.json')

    # 1. Find who it's for (everyone mentioned, maybe nobody we know)
    for user in slack_user_matcher(matched_users_json, shortcut_data):
        # 2. Save the new mention, get their FULL list back
        all_mentions = add_mentions(user, shortcut_data)

        # 3. Build the page from the full list (fresh template per person)
        slack_json = load_json_file('slack_block_kit.json')
        slack__block = slack_block_loader(slack_json, all_mentions)
        print("Slack_block: " f"{slack__block}")

        # 4. Publish
        update_home_tab(user, slack__block)
    return "", 200

app.run(port=5000, debug=True)