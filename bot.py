
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from pyrogram.enums import ChatMemberStatus, ParseMode
from pyrogram.errors import UserNotParticipant
import os

api_id = int(os.environ.get("API_ID"))
api_hash = os.environ.get("API_HASH")
bot_token = os.environ.get("BOT_TOKEN")
channel_username = "irenturutina_golos"
video_file_id = os.environ.get("VIDEO_FILE_ID")

app = Client("voice_bot", api_id=api_id, api_hash=api_hash, bot_token=bot_token)

@app.on_message(filters.command("start"))
def start(client, message):
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Я подписался — пришли видео", callback_data="check_subscription")]
    ])
    text = (
        "Привет.\n\n"
        "*Меня зовут Ирина Турутина.*\n\n"
        "Я помогаю людям говорить так, чтобы их слушали, уважали и доверяли...\n\n"
        "👉 Подпишитесь здесь: [@irenturutina_golos](https://t.me/irenturutina_golos)\n\n"
        "А затем нажмите кнопку ниже — и я пришлю вам видео. 🌿"
    )
    message.reply(text, reply_markup=keyboard, parse_mode=ParseMode.MARKDOWN)

@app.on_callback_query(filters.regex("check_subscription"))
def check_subscription(client, callback_query):
    user_id = callback_query.from_user.id
    try:
        member = app.get_chat_member(channel_username, user_id)
        if member.status in (
            ChatMemberStatus.MEMBER,
            ChatMemberStatus.ADMINISTRATOR,
            ChatMemberStatus.OWNER
        ):
            callback_query.message.delete()
            client.send_video(
                chat_id=user_id,
                video=video_file_id,
                caption="Спасибо за подписку! Вот ваше видео 🎥",
                parse_mode=ParseMode.MARKDOWN
            )
        else:
            raise UserNotParticipant
    except UserNotParticipant:
        callback_query.message.reply(
            "К сожалению, я не вижу вашей подписки на [@irenturutina_golos](https://t.me/irenturutina_golos).\n\n"
            "Пожалуйста, подпишитесь и нажмите кнопку снова.",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🔄 Проверить подписку ещё раз", callback_data="check_subscription")]
            ]),
            parse_mode=ParseMode.MARKDOWN
        )

app.run()
