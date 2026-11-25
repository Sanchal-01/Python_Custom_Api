import requests 
import json

# The response variable will hold the response from the API request to get questions tagged with 'python' from Stack Overflow.
response  = requests.get("https://api.stackexchange.com/2.3/questions?site=stackoverflow&order=desc&sort=activity&tagged=python&filter=default")

# If we want to get only the questions with no answers, we can filter the response data based on the 'answer_count' field.
# Here's how you can do that:

# The meaning of below statement is that we are iterating through each item in the response JSON data, and checking if the 'answer_count' is equal to 0. If it is,
# we print the title and link of the question.
# If not, we print "Skipped". Finally, we print an empty line for better readability.

for data in response.json()['items']:
    if data['answer_count']== 0:
        print(data['title'])
        print(data['link'])
    else:
        print ("Skipped")
    print("")