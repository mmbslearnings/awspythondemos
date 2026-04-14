import boto3

# Create an SNS client
sns_client = boto3.client('sns', region_name='us-east-1')

# Create a new topic
# Add AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in environment variables
response = sns_client.create_topic(
    Name='Python_SDK_Topic'   # Topic name must be unique within your account
)
topic_arn = response['TopicArn']
# Print the topic ARN
print("SNS Topic ARN:", topic_arn)

# 1️⃣ Subscribe an Email endpoint
email_response = sns_client.subscribe(
    TopicArn=topic_arn,
    Protocol='email',          # Protocol can be 'email', 'sms', 'lambda', 'sqs', etc.
    Endpoint='mmbslearnings@gmail.com' # Email address to subscribe
)

print("Email subscription ARN:", email_response['SubscriptionArn'])

# 2️⃣ Subscribe an SMS endpoint
sms_response = sns_client.subscribe(
    TopicArn=topic_arn,
    Protocol='sms',
    Endpoint='+918309067253'     # Phone number in E.164 format (+countrycode)
)

print("SMS subscription ARN:", sms_response['SubscriptionArn'])

