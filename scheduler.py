from apscheduler.schedulers.blocking import BlockingScheduler

from etl.pipeline import run_pipeline

scheduler = BlockingScheduler()

scheduler.add_job(
    run_pipeline,
    trigger="interval",
    hours=24
)

print("Scheduler started.")
print("Pipeline will run every 24 hours.")

run_pipeline()

scheduler.start()