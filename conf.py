#Making a list storing the services. 
services = [
    "http://localhost:5001/health",
    "http://localhost:5002/health",
    "http://localhost:5003/health",
]

#Storing the services link
service1 = "http://localhost:5001/health"
service2 = "http://localhost:5002/health"
service3 = "http://localhost:5003/health"

# Interval in seconds to check the services
CHECK_INTERVAL = 30 
# Timeout for the health check requests in seconds
REQUEST_TIMEOUT = 5 



