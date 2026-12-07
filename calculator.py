# Missed call calculator: estimates revenue lost from missed calls
calls_missed = float(input('How many calls does the business miss per week? '))
average_job_cost = float(input('Whats the average value of a job? ').replace('$', '').replace(',','') )
percent_job = float(input('What percent of callers would have booked a job? '))/100
jobs_lost = calls_missed * percent_job
weekly_lost = average_job_cost * jobs_lost
yearly_lost = weekly_lost * 52
print('You lose about ' + str(round(jobs_lost,1)) + ' jobs per week.' )
print('You lose about $' + str(round(weekly_lost,2)) + ' per week.')
print('You lose about $' + str(round(yearly_lost,2)) + ' per year.')
