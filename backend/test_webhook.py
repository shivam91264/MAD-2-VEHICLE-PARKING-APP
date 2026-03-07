from app.app import app
from app.models.models import User, Booking
from app.utils.templates import google_chat_webhook
from datetime import datetime, timedelta, timezone, date

app.app_context().push()



utc_now = datetime.now(timezone.utc)

today_start_utc = utc_now.replace(hour=0, minute=0, second=0, microsecond=0)
end_of_day_utc = today_start_utc + timedelta(days=1)


orders = Booking.query.filter(Booking.booking_time > today_start_utc).all()

order_user_ids = {order.user_id for order in orders}



for user in User.query.filter_by(role='user').all():
    print(user.full_name)
    if user.id not in order_user_ids:
        google_chat_webhook(user.full_name)