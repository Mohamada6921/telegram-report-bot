import logging
import os
from datetime import time
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
from pytz import timezone
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

BOT_TOKEN = "8909082904:AAFf00s1coTeH2yALQC3VWZzCJ_03MwDal8" 
GROUP_ID = -1003928464484
REPORT_TOPIC_ID = 2

logging.basicConfig(level=logging.INFO)

# ساخت وب‌سرور برای پاس کردن تست Render
class HealthCheckHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

def run_dummy_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), HealthCheckHandler)
    server.serve_forever()

async def send_weekly_report(context: ContextTypes.DEFAULT_TYPE):
    report_text = (
        "📈 **گزارش هفتگی فاکتورها**\n\n"
        "✅ تعداد فاکتورهای تسویه‌شده: **0**\n"
        "⏳ تعداد فاکتورهای باقی‌مانده: **0**\n\n"
        "🤖 *ارسال شده به صورت خودکار*"
    )
    await context.bot.send_message(
        chat_id=GROUP_ID,
        text=report_text,
        message_thread_id=REPORT_TOPIC_ID,
        parse_mode="Markdown"
    )

async def test_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_weekly_report(context)
    await update.message.reply_text("✅ گزارش تست ارسال شد!")

def main():
    threading.Thread(target=run_dummy_server, daemon=True).start()

    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("test", test_command))

    tehran_tz = timezone("Asia/Tehran")
    app.job_queue.run_daily(
        send_weekly_report,
        time=time(hour=7, minute=0, tzinfo=tehran_tz),
        days=(5,)  # ارسال در روز شنبه
    )

    print("🤖 ربات روشن شد!")
    app.run_polling()

if __name__ == "__main__":
    main()
