import telebot
from apscheduler.schedulers.background import BackgroundScheduler
import pytz
import datetime

# 1. توكن البوت الخاص بك (تأكد أنه صحيح ومأخوذ من BotFather)
API_TOKEN = YOUR_BOT_TOKEN_HERE 
bot = telebot.TeleBot(API_TOKEN)

# 2. تحديد توقيت القاهرة
cairo_tz = pytz.timezone('Africa/Cairo')

# 3. تحديد تاريخ ميلادها (يوم 29 شهر 7)
BIRTH_MONTH = 7
BIRTH_DAY = 29

# الجملة الجديدة التي طلبتها
BIRTHDAY_MESSAGE = "كل سنه وانتي طيبه يحبيبتي كل سنه وانتي حبيبتي وبنتي وكل ما ليا ومكملين لآخر العمر بإذن الله ❤️\nبحبك ❤️"

# قائمة لتخزين المعرفات (Chat IDs) لكل المستخدمين الذين ضغطوا Start
subscribed_users = set()

def send_birthday_congrats():
    """وظيفة ترسل التهنئة لكل من قام بتفعيل البوت"""
    for chat_id in subscribed_users:
        try:
            bot.send_message(chat_id, BIRTHDAY_MESSAGE)
            print(f"تم إرسال رسالة التهنئة بنجاح للمستخدم: {chat_id}")
        except Exception as e:
            print(f"فشل الإرسال للمستخدم {chat_id}: {e}")

# إعداد المجدول الزمني ليقوم بالإرسال يوم 29-7 الساعة 12:00 صباحاً (بتوقيت القاهرة)
scheduler = BackgroundScheduler(timezone=cairo_tz)
scheduler.add_job(
    send_birthday_congrats, 
    'cron', 
    month=BIRTH_MONTH, 
    day=BIRTH_DAY, 
    hour=0, 
    minute=0
)
scheduler.start()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    chat_id = message.chat.id
    subscribed_users.add(chat_id)
    
    # حساب الوقت المتبقي لعيد الميلاد
    now = datetime.datetime.now(cairo_tz)
    target_year = now.year
    if now.month > BIRTH_MONTH or (now.month == BIRTH_MONTH and now.day >= BIRTH_DAY):
        target_year += 1
        
    target_time = cairo_tz.localize(datetime.datetime(target_year, BIRTH_MONTH, BIRTH_DAY, 0, 0))
    time_left = target_time - now
    
    days = time_left.days
    hours, remainder = divmod(time_left.seconds, 3600)
    minutes, _ = divmod(remainder, 60)
    
    countdown_text = f"باقي {days} يوم، و {hours} ساعة، و {minutes} دقي
