# Shortcut Follow-Up Tracker
 
A Python Slack bot that turns Shortcut @mentions into a personal to-do list in Slack, so comments that need a reply never get missed.
 
## The Problem

When you get @mentioned on a Shortcut ticket, a notification shows up, gets read, and gets forgotten, especially when it comes in during lunch, a meeting, or after hours. Days or weeks later, the ticket is still waiting on a reply. A quick response turns into a blocker, and it often doesn't come up again until a meeting.

While it sits, it creates headaches for everyone involved:
- **The person who asked** is still waiting on an answer
- **The ticket owner** can't move the work forward
- **The workflow owner** has to keep checking on it
- **The person mentioned** feels bad for becoming a blocker over something they just lost track of

## The Solution

The bot watches Shortcut comments. When someone is @mentioned, the ticket shows up on that person's list in the bot's Slack **Home** tab.

- Click the ticket name to open the comment in Shortcut
- Click **Done** to remove it from your list
- Each person only sees their own list

## How It Works
 
```
Shortcut comment with @mention
        ↓
Webhook sends the comment data
        ↓
Python extracts the comment, link, and mentioned members
        ↓
Shortcut member is matched to their Slack user (by email)
        ↓
Ticket is added to that person's Slack Home tab
        ↓
Person clicks Done → ticket is removed
```
 
## Tech Stack
 
- **Python**
- **Slack Bolt** – Slack app, Home tab, and button actions
- **Shortcut API + Webhooks** – comment data and member info
- **Slack Web API** – user lookup and publishing the Home tab
- **python-dotenv** – keeps tokens out of the code
 
## Project Status
 
**Working**
- Extracting comment data from a Shortcut webhook payload
- Matching Shortcut members to Slack users by email
- Publishing a ticket to the right person's Home tab
- Done button removes the ticket
 
**In progress**
- Live webhook listener (Flask) so new mentions are added automatically
 
**Planned**
- Deploy to Render so it runs 24/7
- Move storage from JSON files to a database (Supabase)
- Automatically clear a ticket when the person replies on it
 
## Setup
 
1. Clone the repo and create a virtual environment
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
2. Copy `.env.example` to `.env` and fill in your tokens
   ```
   SLACK_BOT_TOKEN=
   SLACK_APP_TOKEN=
   SHORTCUT_API_TOKEN=
   ```
3. In your Slack app settings:
   - Turn on **Socket Mode** and the **Home tab**
   - Bot scopes: `chat:write`, `users:read`, `users:read.email`
   - Event: `app_home_opened`
4. Match Shortcut and Slack users
   ```
   python match_users.py
   ```
5. Start the bot
   ```
   python slack_home.py
   ```

 
