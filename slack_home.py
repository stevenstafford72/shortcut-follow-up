import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from script import load_json_file
from slack_block import slack_block_loader
from mention_store import remove_mention

load_dotenv()
app = App(token=os.getenv("SLACK_BOT_TOKEN"))
client = app.client

def update_home_tab(event, block):
    try:
        response = client.views_publish(
            user_id=event,
            view=block
        )
    except Exception as e:
        print(f"Error publishing home tab: {e}")


@app.action("mark_done")
def delete_home_item(ack, body):
    ack()
    user_id = body["user"]["id"]
    # The block ID is the mention ID we set in the loader
    mention_id = body["actions"][0]["block_id"]

    # 1. Remove it from the saved file, get what's left
    remaining = remove_mention(user_id, mention_id)
    # 2. Rebuild the page from what's left
    template = load_json_file('slack_block_kit.json')
    view = slack_block_loader(template, remaining)

    # 3. Publish
    update_home_tab(user_id, view)


if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()