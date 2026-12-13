import json
import os

STORE_FILE = "mentions.json"

def load_mentions():
    # No file yet = nobody has mentions yet
    if not os.path.exists(STORE_FILE):
        return {}
    with open(STORE_FILE, "r") as f:
        return json.load(f)

def save_mentions(store):
    with open(STORE_FILE, "w") as f:
        json.dump(store, f, indent=4)

def add_mentions(slack_id, new_items):
    store = load_mentions()
    user_list = store.get(slack_id, [])
    existing_ids = {str(m["id"]) for m in user_list}
    for item in new_items:
        # Skip duplicates (Shortcut can resend the same webhook)
        if str(item["id"]) not in existing_ids:
            user_list.append(item)
    store[slack_id] = user_list
    save_mentions(store)
    return user_list

def remove_mention(slack_id, mention_id):
    store = load_mentions()
    user_list = store.get(slack_id, [])
    store[slack_id] = [m for m in user_list if str(m["id"]) != str(mention_id)]
    save_mentions(store)
    return store[slack_id]