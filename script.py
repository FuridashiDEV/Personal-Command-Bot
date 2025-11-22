import os
from dotenv import load_dotenv
from telethon import TelegramClient, events

# Загрузка переменных из .env
load_dotenv()
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
target_username = os.getenv("TARGET_USERNAME")

# Инициализация Telethon клиента
client = TelegramClient('session_name', api_id, api_hash)

# Словарь для хранения пользовательских команд и сообщений
custom_commands = {}

# Обработчик команды для установки пользовательских команд администратором
@client.on(events.NewMessage(pattern=r'^set_command'))
async def set_command(event):
    # Проверка, является ли пользователь администратором
    if event.sender.username != target_username:
        await event.reply("Извините, только администраторы могут добавлять команды.")
        return

    # Получение команды и сообщения
    try:
        _, command_name, *message_text = event.message.text.split()
        command_name = command_name.lower()
        message_text = ' '.join(message_text)
    except ValueError:
        await event.reply("Использование: set_command <command> <message>")
        return
    
    # Сохранение команды и сообщения в словаре
    custom_commands[command_name] = message_text
    await event.reply(f"Команда {command_name} успешно добавлена!")

# Обработчик команды для удаления пользовательской команды администратором
@client.on(events.NewMessage(pattern=r'^delete_command'))
async def delete_command(event):
    # Проверка, является ли пользователь администратором
    if event.sender.username != target_username:
        await event.reply("Извините, только администраторы могут удалять команды.")
        return

    # Получение команды для удаления
    try:
        _, command_name = event.message.text.split()
        command_name = command_name.lower()
    except ValueError:
        await event.reply("Использование: delete_command <command>")
        return
    
    # Удаление команды, если она существует
    if command_name in custom_commands:
        del custom_commands[command_name]
        await event.reply(f"Команда {command_name} успешно удалена.")
    else:
        await event.reply("Команда не найдена.")

# Обработчик пользовательских команд без "/"
@client.on(events.NewMessage)
async def handle_custom_command(event):
    command_name = event.message.text.strip().lower()  # Получаем команду без "/"
    
    # Проверяем, существует ли команда в словаре
    if command_name in custom_commands:
        await client.send_message(event.chat_id, custom_commands[command_name])

# Запуск клиента
async def main():
    await client.start()
    print("Личный аккаунт подключен")
    await client.run_until_disconnected()

# Запускаем программу
import asyncio
asyncio.run(main())
