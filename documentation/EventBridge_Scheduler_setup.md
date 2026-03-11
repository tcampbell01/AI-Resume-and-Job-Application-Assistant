EventBridge Scheduler setup

Use Scheduler for two things.

A. Daily cleanup

Create a recurring schedule:

every day at off-hours

target: cleanup_old_runs Lambda

B. Optional follow-up reminders

Later, when a user saves a job:

create a one-time schedule for 7 days later

trigger reminder Lambda or email action

EventBridge Scheduler supports both one-time and recurring schedules, retry limits, and retention for failed invocations.