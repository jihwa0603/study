from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 애플리케이션 생성
application = Application.builder().token(TELEGRAM_BOT_TOKEN).build()

# 버튼 생성
def get_city_keyboard():
    keyboard = [
        [
            InlineKeyboardButton("1번 버튼", callback_data="전송할 데이터1")
        ],
        [
            InlineKeyboardButton("2번 버튼", callback_data="전송할 데이터2")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)

# 버튼 클릭 이벤트 처리
query = update.callback_query               # 콜백 쿼리 가져오기
query.answer()                              # 클릭시 로딩 애니메이션 제거
city = query.data                           # 클릭한 버튼의 데이터 가져오기

# 핸들러 추가(명령어 및 메시지 처리)
application.add_handler(CommandHandler("start", start))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, 함수))
application.add_handler(CallbackQueryHandler(button_click))

# 폴링 시작(봇 실행)
application.run_polling(poll_interval=1)

# 메세지를 보내기
update.message.reply_html("html 문자열")
update.message.reply_text("문자열")
update.message.reply_text(" ",reply_markup=get_city_keyboard())
query.message.reply_html(message, reply_markup=get_city_keyboard())
query.message.reply_text(message, reply_markup=get_city_keyboard())

# 사용자의 메시지 가져오기
update.message.text

# 사용자의 채팅 ID 가져오기
update.message.chat_id

# 이전 메세지 수정
context.bot.edit_message_reply_markup(chat_id=update.message.chat_id, message_id=last_bot_message_id, reply_markup=None)
