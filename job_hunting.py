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
    found_jobs=display_job(job_list)
    if len(found_jobs)>0:
        save_jobs=input("Would you like to save the jobs? (yes/no) ").lower()
        if save_jobs == "yes":
            with open('saved_jobs.json', 'w') as outfile:
                json.dump(found_jobs, outfile, indent=4)
            print("Jobs saved successfully!")
    play=True
    while play:
        choice = input("do you want to check again(yes/no): ").lower()
        if choice =="yes":
            display_job(job_list)
        else:
            play = False
            print("All system shutdown Good bye")
except URLError:
    print("The server couldn't fulfill the request.")
