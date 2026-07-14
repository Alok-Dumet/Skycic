#THIS SCRIPT IS FOR COLLECTING LIVE FLIGHT DATA. THIS IS NOT FOR TRAINING THE MODEL. THIS IS FOR TESTING PREDICTION ACCURACY ONLY

from opensky_api import OpenSkyApi, TokenManager
from datetime import datetime, timezone
import requests
import time
import json
import os

api = OpenSkyApi(token_manager=TokenManager.from_json_file("credentials.json"))
pollPeriod = 10                                                                                         #I have a cap of 4000 requests daily and run period of 6 hours
baseDelay = 1
delayCap = 30
retryCap = 5
#jitter
#timeout                                                                                                #the library has a timeout value of 15 seconds by default


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, "..", "data", "live"))
os.makedirs(DATA_DIR, exist_ok=True)                                                                    #create a dir to track our collected data if it doesn't exist


while(True):
    attempts = 0
    states = None
    while(True):                                                                                        #a loop to keep retrying the request if a Network Error occur
        try:
            states = api.get_states()
        except requests.exceptions.RequestException:
            attempts += 1
            if attempts >= retryCap:                                                                    #exit the retry loop if we hit the retryCap
                break
            time.sleep(min(baseDelay * (2 ** attempts), delayCap))                                      #after every attempt, wait exponentially longer before retrying
            continue
        break                                                                                           #exit the retry loop if no Netork Error occurs

    if states is None:                                                                                  #end the script if a non-200 status code (like 429 "Too Many Requests") is returned or retries are exhausted due to Network Error
        break


    now = datetime.now(timezone.utc).date().isoformat()                                                 #log each stateVector within jsonl files based on the date recorded
    with open(os.path.join(DATA_DIR, f"{now}.jsonl"), "a") as file:
        for s in states.states:
            file.write(json.dumps(s.__dict__) + "\n")
            print(s)


    time.sleep(pollPeriod)



# Reading data back
# records = []
# with open("opensky_data.jsonl") as f:
#     for line in f:
#         records.append(json.loads(line))