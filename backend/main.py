from app.app import app

# from app.utils.celery_worker import celery_init_app
# from app.utils import task
# from celery.schedules import crontab, timedelta
#
# celery_app = celery_init_app(app)
#
# @celery_app.on_after_configure.connect
# def setup_periodic_tasks(sender, **kwargs):
#     sender.add_periodic_task(timedelta(seconds=30), task.daily_reminders.s())


if __name__ == '__main__':
    app.run(debug=True)