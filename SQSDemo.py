import boto3
import time

# Add AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY in environment variables
# Initialize SQS client
sqs = boto3.client('sqs', region_name='us-east-1')

# Create a new queue
response = sqs.create_queue(
    QueueName='VNRDemoQueue',
    Attributes={
        'DelaySeconds': '0',
        'MessageRetentionPeriod': '86400'  # 1 day
    }
)

queue_url = response['QueueUrl']
print("Queue URL:", queue_url)

# Producer: send a message
def send_message(msg):
    response = sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=msg
    )
    print(f"Sent message ID: {response['MessageId']}")

# Consumer: poll messages in near real-time
def receive_messages():
    response = sqs.receive_message(
        QueueUrl=queue_url,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=20  # long polling
    )
    messages = response.get('Messages', [])
    for m in messages:
        print(f"Received: {m['Body']}")
        # Delete after processing
        # sqs.delete_message(
        #     QueueUrl=queue_url,
        #     ReceiptHandle=m['ReceiptHandle']
        # )
print('Receiving messages : ')
send_message('Hello, This message is sent from code')
time.sleep(5)
receive_messages()