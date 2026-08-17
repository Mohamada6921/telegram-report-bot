import logging
from datetime import time
from pytz import timezone
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler

# تنظیمات اصلی ربات
BOT_TOKEN = "8909082904:AAFf00s1coTeH2yALQC3VWZzCJ_03MwDal8"  # توکن فعال خود را اینجا قرار دهید
GROUP_ID = -1003928464484    # آیدی واقعی گروه شما
REPORT_TOPIC_ID = 2          # آیدی واقعی تاپیک شما

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# تابع ساخت و ارسال گزارش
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

# تابع تست دستی با دستور /test
async def test_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_weekly_report(context)
    await update.message.reply_text("✅ گزارش تست با موفقیت ارسال شد!")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # تعریف دستور test/ برای تست دستی
    app.add_handler(CommandHandler("test", test_command))

    # تنظیم زمان‌بندی خودکار: هر شنبه ساعت ۷:۰۰ صبح به وقت تهران
    tehran_tz = timezone("Asia/Tehran")
    job_queue = app.job_queue
    job_queue.run_daily(
        send_weekly_report,
        time=time(hour=7, minute=0, tzinfo=tehran_tz),
        days=(6,)  # عدد 6 مربوط به روز شنبه است
    )

    print("🤖 ربات با موفقیت فعال شد و آماده کار است!")
    app.run_polling()

if __name__ == "__main__":
    main()