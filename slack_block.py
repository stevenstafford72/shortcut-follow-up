from script import extract_data, load_json_file
import copy
import re

def slack_block_loader(slack_json, extracted_data):
    new_block = []
    print("Extracted_data: " f"{extracted_data}")
    for item in extracted_data:
        if new_block:
             new_block.append({"type": "divider"})

        block = copy.deepcopy(slack_json["blocks"][3])
        block['block_id'] = str(item['id'])
        
        clean_text = re.sub(r'^\[.*?\]\(.*?\)\s*', '', item['text'])
        
        # 2. Extract the ending slug from app_url and format it into a readable title
        # Example: ".../setup-supabase-connect-test" -> "Setup Supabase Connect Test"
        url_slug = item['app_url'].rstrip('/').split('/')[-1]
        ticket_title = url_slug.replace('-', ' ').title()
        
        # 3. Format as a clickable Slack link on top, followed by the comment
        block["text"]["text"] = f"<{item['app_url']}|{ticket_title}>\n{clean_text}"
        
        new_block.append(block)
    slack_json["blocks"][3:4] = new_block
    print("Slack_json:" f"{slack_json['blocks'][3]}")
    print("2 Slack_json:" f"{slack_json}")
    return slack_json
    
    

def slack_user_matcher(matched_users_json, extracted_data):
        # Slack IDs of everyone mentioned, so each of them gets the ticket.
        # Empty when nobody mentioned is in matched_users.json.
        slack_ids = []
        for item in extracted_data:
            for user in matched_users_json:
                if user.get('shortcut_id') in item.get('mention_ids') and user['slack_id'] not in slack_ids:
                    slack_ids.append(user['slack_id'])
        return slack_ids







# slack_block = load_json_file('slack_block_kit.json')
# shortcut_mention = load_json_file('sample_data.json')
# matched_users = load_json_file('matched_users.json')
# load_block = slack_block_loader(slack_block, shortcut_mention)
# load_match = slack_user_matcher(load_block, matched_users)

        