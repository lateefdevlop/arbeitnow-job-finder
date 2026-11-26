import json
import urllib.request
from urllib.error import URLError


def display_job(job_list):
    matching_jobs =[]
    name_of_role = input("Please enter the job title: ").lower()
    match_count = 0
    for job in job_list:
        if name_of_role.lower() in job.get('title', '').lower():
            print(f"Here is the job: {job.get('title', 'unknow title')} at {job.get('company_name', 'unknow company')}")
            match_count += 1
            matching_jobs.append(job)
    if match_count == 0:
             print('No matching job found.')
    return matching_jobs


try:
    url = "https://www.arbeitnow.com/api/job-board-api"
    response = urllib.request.urlopen(url)
    job_data = json.loads(response.read().decode())
    job_list = job_data["data"]
    display_job(job_list)
    play=True
    while play:
        choice = input("do you want to check again(yes/no): ").lower()
        if choice =="no":
            play = False
            print("All system shutdown Good bye!")
        else:
            display_job(job_list)
except URLError:
    print("The server couldn't fulfill the request.")
