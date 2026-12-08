# Missed call calculator: estimates revenue lost from missed calls
calls_missed = float(input('How many calls a week do you miss? '))
average_job_cost = float(input('How much does a job typically cost? ').replace('$','').replace(',',''))
percent_job = float(input('What percent of those missed calls would you have booked? ').replace('%',''))/100
jobs_lost = calls_missed * percent_job
weekly_cost = jobs_lost * average_job_cost
yearly_cost = weekly_cost * 52
print('You lose about ' + str(round(jobs_lost, 2)) + ' jobs a week.')
print('You lose about $' + str(round(weekly_cost, 2)) + ' a week.')
print('You lose about $' + str(round(yearly_cost, 2)) + ' a year.')
