import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    stop_instances = ec2.describe_instances(
        Filters=[{'Name':'tag:Action','Values':['Auto-Stop']}]
    )

    stop_ids=[]

    for r in stop_instances['Reservations']:
        for i in r['Instances']:
            stop_ids.append(i['InstanceId'])

    if stop_ids:
        ec2.stop_instances(InstanceIds=stop_ids)
        print("Stopped:", stop_ids)

    start_instances = ec2.describe_instances(
        Filters=[{'Name':'tag:Action','Values':['Auto-Start']}]
    )

    start_ids=[]

    for r in start_instances['Reservations']:
        for i in r['Instances']:
            start_ids.append(i['InstanceId'])

    if start_ids:
        ec2.start_instances(InstanceIds=start_ids)
        print("Started:", start_ids)
