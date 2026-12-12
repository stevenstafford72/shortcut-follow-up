import os
import json
from dotenv import load_dotenv
from slack_bolt import App
from script import load_json_file
from slack_block import slack_block_loader, slack_user_matcher
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()
app = App(token=os.getenv("SLACK_BOT_TOKEN"))
client = app.client
def update_home_tab(event, block):
    try:
        client.views_publish(
            user_id=event,
            view=block
        )
    except Exception as e:
        print(f"Error publishing home tab: {e}")


@app.action("mark_done")
def delete_home_item(ack, body):
    ack()
    user_id = body["user"]["id"] 
    button_id = body["actions"][0]["value"]
    items = load_json_file('slack_block_kit.json')

    items['blocks'] = [item for item in items['blocks'] if item.get('accessory', {}).get('value') != button_id]
    with open('item.json', 'w') as file:
      json.dump(items, file)
    update_home_tab(user_id, items)




slack_block = load_json_file('slack_block_kit.json')
shortcut_mention = load_json_file('sample_data.json')
matched_users = load_json_file('matched_users.json')

load_block = slack_block_loader(slack_block, shortcut_mention)
slack_block, load_users = slack_user_matcher(load_block, matched_users)
# update_home_tab(load_users, slack_block)  # Replace with actual user ID



if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()