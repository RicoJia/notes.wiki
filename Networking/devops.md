========================================================================
## Amazon EKS  
========================================================================
- multiple pods so you can horizontally scale for peak hours, instead of a single ec2 instance
    - create a cluster -> deploy app in pod, using CI/CD, or amazon ECR (container registery)
- load balancers:
    1. layer 4: transport layer (TCP/IP): IP address, port number, packet size
    2. Layer 7: application layer: depending on HTTP requests, distribute requests.
    3. working principle: round robin, least connections, 
        - Do other things, like health check; SSL 
        - can cache static content
    4. A pod is not an EC2 (a virtual machine   )

========================================================================
## Gitlab CI 
========================================================================
 
    1. `CI_COMMIT_TAG, CI_COMMIT_BRANCH` are pre-defined.

