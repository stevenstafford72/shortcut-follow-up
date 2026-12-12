from script import extract_data, load_json_file


def slack_block_loader(slack_json, extracted_data):
    for item in extracted_data['actions']:
        for block in slack_json['blocks']:
            if block.get('block_id') == item['id']:
                block['text']['text'] = item['app_url']
                block['text'] = item['text']
                block['mention_ids'] = item['mention_ids']
            return slack_json
    
    



def slack_user_matcher(slack_json, matched_users_json):
        for block in slack_json['blocks']:
            for user in matched_users_json:
                if block.get('block_id') == user.get('shortcut_id'):
                    print({user['slack_id']})
                    return slack_json, user['slack_id']




slack_block = load_json_file('slack_block_kit.json')
shortcut_mention = load_json_file('sample_data.json')
matched_users = load_json_file('matched_users.json')
load_block = slack_block_loader(slack_block, shortcut_mention)
load_match = slack_user_matcher(load_block, matched_users)

        