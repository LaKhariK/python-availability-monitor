#We're importing the requests library to make HTTP requests to the services defined in the conf module. The services are being called using the GET method to check their availability or status.
import requests
#from the conf module, we're importing the service URLs defined in the conf.py file. These URLs represent the health check endpoints of the services we want to monitor. By importing them, we can use these URLs directly in our code to make requests and check the status of each service.
from conf import service1, service2, service3, REQUEST_TIMEOUT, CHECK_INTERVAL 
#We import the time module to introduce delays between health check requests.
import time
#We import the logging module to log messages related to the health check process. Logging allows us to record important events, such as service failures or recoveries, in a structured manner. This can be useful for debugging and monitoring the overall health of the services.
import logging

logging.Formatter.converter = time.gmtime  # Set the logging timestamp to UTC time

logging.basicConfig(
    filename="logs/monitor.log",
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

#Now we're creating a fail_counts dictionary starting with a count of 0 for each service
fail_counts = {
    "service1": 0,
    "service2": 0,
    "service3": 0
}   

alert_sent = {
    "service1": False,
    "service2": False,
    "service3": False
}


while True: 
    #If a request fails, the corresponding response variable will remain None, allowing us to handle the failure appropriately in the subsequent code.
    service1_response = None 
    try:
        start_time = time.monotonic()  # Record the start time before making the request to measure the response time.
        service1_response = requests.get(service1, timeout=REQUEST_TIMEOUT, allow_redirects=False, verify=True)  # We set a timeout of 5 seconds for the request to avoid hanging indefinitely if the service is unresponsive.
        end_time = time.monotonic()  # Record the end time after receiving the response.
        elasped_time = end_time - start_time  # Calculate the response time by subtracting the start time from the end time.
        elasped_time_ms = elasped_time * 1000  # Convert the response time to milliseconds for better readability.
        print("Service 1 Response Time:", elasped_time_ms, "ms")  # Print the response time for service 1.
        logging.info("Service 1 Response Time: %s.2f ms", elasped_time_ms)  # Log the response time for service 1.
    except requests.exceptions.RequestException as error: #error information is stored in the variable error and we print a message indicating that service 1 has failed along with the error details.
        print("Service 1 Failed:", error)
        logging.error("Service 1 Failed: %s", error)
        
    if service1_response is not None:
        print(service1_response.status_code)  # Print the status code of the response if the request was successful.
        
        if 200 <= service1_response.status_code < 300:
            print("Service 1 is up and running.")
            logging.info("Service 1 is up and running.")
        else:
            print("Service 1 is down.")
            logging.warning("Service 1 is down.")

    service2_response = None    
    try:
        start_time = time.monotonic()  # Record the start time before making the request to measure the response time.
        service2_response = requests.get(service2, timeout=REQUEST_TIMEOUT, allow_redirects=False, verify=True)  # We set a timeout of 5 seconds for the request to avoid hanging indefinitely if the service is unresponsive.
        end_time = time.monotonic()  # Record the end time after receiving the response.
        elasped_time = end_time - start_time  # Calculate the response time by subtracting the start time from the end time.
        elasped_time_ms = elasped_time * 1000  # Convert the response time to milliseconds for better readability.
        print("Service 2 Response Time:", elasped_time_ms, "ms")  # Print the response time for service 2.
        logging.info("Service 2 Response Time: %s.2f ms", elasped_time_ms)  # Log the response time for service 2.
    except requests.exceptions.RequestException as error:
        print("Service 2 Failed:", error)
        logging.error("Service 2 Failed: %s", error)
        
    if service2_response is not None:
        print(service2_response.status_code)
        
        if 200 <= service2_response.status_code < 300:
            print("Service 2 is up and running.")
            logging.info("Service 2 is up and running.")
        else:
            print("Service 2 is down.")
            logging.warning("Service 2 is down.")

    service3_response = None 
    try:
        start_time = time.monotonic()  # Record the start time before making the request to measure the response time.
        service3_response = requests.get(service3, timeout=REQUEST_TIMEOUT, allow_redirects=False, verify=True)  # We set a timeout of 5 seconds for the request to avoid hanging indefinitely if the service is unresponsive.
        end_time = time.monotonic()  # Record the end time after receiving the response.
        elasped_time = end_time - start_time  # Calculate the response time by subtracting the start time from the end time.
        elasped_time_ms = elasped_time * 1000  # Convert the response time to milliseconds for better readability.
        print("Service 3 Response Time:", elasped_time_ms, "ms")  # Print the response time for service 3.
        logging.info("Service 3 Response Time: %s.2f ms", elasped_time_ms)  # Log the response time for service 3.
    except requests.exceptions.RequestException as error:
        print("Service 3 Failed:", error)
        logging.error("Service 3 Failed: %s", error)
    
    if service3_response is not None:
        print(service3_response.status_code)
        
        if 200 <= service3_response.status_code < 300:
            print("Service 3 is up and running.")
            logging.info("Service 3 is up and running.")
        else:
            print("Service 3 is down.")
            logging.warning("Service 3 is down.")

    
    #We check if the status code of each service's response is not 200. If it's not, we increment the fail count for that service. If the fail count reaches 3 and an alert has not been sent yet, we print an alert message and set the alert_sent flag to True for that service.
    if service1_response is None or not 200 <= service1_response.status_code < 300: 
        fail_counts["service1"] += 1
        
        if fail_counts["service1"] >= 3 and not alert_sent["service1"]: #If the fail count for service 1 reaches 3 and an alert has not been sent yet, we print an alert message indicating that service 1 has failed 3 times in a row. We then set the alert_sent flag to True for service 1 to indicate that an alert has been sent.
            print("ALERT: Service 1 has failed 3 times in a row.")
            logging.warning("ALERT: Service 1 has failed 3 times in a row.")
            alert_sent["service1"] = True
    else:
        fail_counts["service1"] = 0  # Reset fail count if service is back up. 
        
        if alert_sent["service1"]: #double check if the alert was sent and if the service is back up, print a recovery message and reset the alert_sent flag to False for that service.
            print("RECOVERY: Service 1 is back up and running.")
            logging.info("RECOVERY: Service 1 is back up and running.")
            alert_sent["service1"] = False
            
    
    #Service 2
    if service2_response is None or not 200 <= service2_response.status_code < 300:
        fail_counts["service2"] += 1
        
        if fail_counts["service2"] >= 3 and not alert_sent["service2"]:
            print("ALERT: Service 2 has failed 3 times in a row.")
            logging.warning("ALERT: Service 2 has failed 3 times in a row.")
            alert_sent["service2"] = True
    else:
        fail_counts["service2"] = 0  # Reset fail count if service is back up. 
        
        if alert_sent["service2"]: #double check if the alert was sent and if the service is back up, print a recovery message and reset the alert_sent flag to False for that service.
            print("RECOVERY: Service 2 is back up and running.")
            logging.info("RECOVERY: Service 2 is back up and running.")
            alert_sent["service2"] = False 
            
    
    
    #Service 3
    if service3_response is None or not 200 <= service3_response.status_code < 300:      
        fail_counts["service3"] += 1
        
        if fail_counts["service3"] >= 3 and not alert_sent["service3"]:
            print("ALERT: Service 3 has failed 3 times in a row.")
            logging.warning("ALERT: Service 3 has failed 3 times in a row.")
            alert_sent["service3"] = True
    else:
        fail_counts["service3"] = 0  # Reset fail count if service is back up. 
        
        if alert_sent["service3"]: #double check if the alert was sent and if the service is back up, print a recovery message and reset the alert_sent flag to False for that service.
            print("RECOVERY: Service 3 is back up and running.")
            logging.info("RECOVERY: Service 3 is back up and running.")
            alert_sent["service3"] = False 
    
#We introduce a delay of 30 seconds
    time.sleep(CHECK_INTERVAL)  # Wait for 30 seconds before the next health check cycle. This delay helps to avoid overwhelming the services with frequent requests and allows for a reasonable interval between checks.



    