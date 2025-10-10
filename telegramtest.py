from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler,filters, ContextTypes

#애플리케이션 빌더 생성
application = Application.builder().token(Telegram_token).build()

#핸들러 추가
application.add_handler(CommandHandler("start", start))
application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, 함수))

#폴링 시작(봇 실행)
application.run_polling(poll_interval=1)  #1초마다 새 메시지 확인

# 메세지를 보내기
Update.message.reply_html("html 메시지 내용")
Update.message.reply_text("메시지 내용")

#사용자의 메세지 가져오기
Update.message.text