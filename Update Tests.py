#!/usr/bin/env python3
import sys
import requests
import json
import pandas as pd

def CreateTest(token, testId):
    uri = f"https://io.catchpoint.com/api/v4/tests/{testId}"
    #uri = f"https://io.catchpoint.com/api/v3.2/tests/status" #Use this URL to deactivate the test

    headers = {
        'Accept': "application/json",
        'Content-Type': 'application/json',
        'Authorization': f"Bearer {token}"
    }
    #ReqData = json.dumps([{"value": "2035-03-22T04:59:00Z", "path": "/endTime", "op": "replace"}]) #Change end time from a test
    #ReqData = json.dumps([{"value": "", "path": "/endTime", "op": "replace"}]) #Flush out end time from a test
    #ReqData = json.dumps([{"value": {"id": 0, "name": "Active"}, "path": "/status", "op": "replace"}]) #Activate a test
    #ReqData = json.dumps([{"value": {"id": 3, "name": "Client Administrator"}, "path": "/systemAccess", "op": "replace"}]) #Change User acess level (Update both id and name)
    ReqData = json.dumps([{"value":{"id":14,"name":"24 Hours"}, "path": "/scheduleSettings/frequency", "op": "replace"}]) #Update Frequency
    #ReqData = json.dumps([{"value": 1,"path": "/scheduleSettings/roundRobinAmount", "op": "replace"}]) #Update Node Distribution
    #ReqData = json.dumps([ { "id":testId , "status": { "id": 1, "name": "Inactive" } } ]) #Deativate the test
    #ReqData = json.dumps([ { "op": "replace", "path": "/name", "value": testname } ]) #update the test name

    try:
        r = requests.patch(uri, headers=headers, data=ReqData)
        r.raise_for_status()  # Raise an error for bad responses
        data = r.json()
        return data
    except requests.exceptions.HTTPError as errh:
        print(f"HTTP Error: {errh}")
    except requests.exceptions.ConnectionError as errc:
        print(f"Error Connecting: {errc}")
    except requests.exceptions.Timeout as errt:
        print(f"Timeout Error: {errt}")
    except requests.exceptions.RequestException as err:
        print(f"Oops: Something Else: {err}")
    return None

#Sourcetoken = "API KEY HERE-1" #Honeywell API Key
#book = pd.read_excel("/Users/eknathreddy/Documents/Code/Migrate tests Inter Division/Test_Details.xlsx", sheet_name="Active")
book = pd.read_excel("/Users/eknath/Documents/Documents - Eknath’s MacBook Air/Code/Activations and Deactivations/Activate tests.xlsx", sheet_name="Sheet1")
for row in range(len(book)):
#for row in range(378,404):
    testId = int(book['Test ID'][row])
    Sourcetoken = book['API Key'][row]
    testname = book['Test Name'][row] 
    CatchpointData = CreateTest(Sourcetoken, testId)
    if CatchpointData:
        #print(f"{row} - Test ID {testId} updated successfully")
        print(f"Test ID {testId} updated successfully: {CatchpointData}")

    else:
        print(f"Failed to update Test ID {testId}")
