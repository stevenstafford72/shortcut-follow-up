import json 


def load_json_file(file_path):
    with open(file_path, 'r') as file:
        data = json.load(file)
    return data 


def extract_data(data):
    extracted_data = []
    for item in data["actions"]:
        extracted_item = {
            'id': item.get('id'),
            'app_url': item.get('app_url'),
            'text': item.get('text'),
            'mention_ids': item.get('mention_ids', [])
        }
        if item.get('entity_type') == "story-comment":
            extracted_data.append(extracted_item)
            return extracted_data



loaded_data = load_json_file('request.json')
extracted_data = extract_data(loaded_data)

