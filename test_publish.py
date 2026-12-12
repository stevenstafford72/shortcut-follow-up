from slack_home import update_home_tab, load_json_file

view = load_json_file("slack_block_kit.json")
update_home_tab("U0781H9P4N5", view)