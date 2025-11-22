# Personal Command Bot

Telegram bot that allows an admin to create, delete, and manage custom commands dynamically. Users can trigger these commands to receive predefined messages. Only the designated admin can modify commands, ensuring secure control.

## Features

* Add custom commands: `set_command <command> <message>`
* Delete custom commands: `delete_command <command>`
* Users can trigger commands by sending the command name
* Admin-only access for command management

## Setup

1. Clone the repository:

```bash
git clone <repo_url>
cd <repo_folder>
```

2. Install dependencies:

```bash
pip install telethon python-dotenv
```

3. Create a `.env` file with:

```
API_ID=<your_api_id>
API_HASH=<your_api_hash>
TARGET_USERNAME=<admin_username>
```

4. Run the bot:

```bash
python bot.py
```

## Usage

* Admin sends `set_command hello Hello, world!` → adds a command `hello`
* Admin sends `delete_command hello` → removes the command
* Any user sends `hello` → bot replies with `Hello, world!`

## Security

Only the username specified in `TARGET_USERNAME` can add or delete commands.

---
