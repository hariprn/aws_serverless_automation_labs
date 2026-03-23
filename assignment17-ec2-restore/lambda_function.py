import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    print("Finding latest snapshot...")

    snapshots = ec2.describe_snapshots(
        Filters=[
            {'Name': 'tag:Backup', 'Values': ['True']}
        ],
        OwnerIds=['self']
    )

    if not snapshots['Snapshots']:
        print("No snapshots found")
        return

    # Get latest snapshot
    latest_snapshot = sorted(
        snapshots['Snapshots'],
        key=lambda x: x['StartTime'],
        reverse=True
    )[0]

    snapshot_id = latest_snapshot['SnapshotId']

    print(f"Latest snapshot: {snapshot_id}")

    # Step 2: Create volume from snapshot
    volume = ec2.create_volume(
        SnapshotId=snapshot_id,
        AvailabilityZone='ap-south-1a',
        VolumeType='gp2'
    )

    volume_id = volume['VolumeId']

    print(f"Created volume: {volume_id}")

    # Step 3: Launch EC2 instance
    instance = ec2.run_instances(
        ImageId='ami-0f5ee92e2d63afc18',  # Amazon Linux (Mumbai)
        InstanceType='t2.micro',
        MinCount=1,
        MaxCount=1
    )

    instance_id = instance['Instances'][0]['InstanceId']

    print(f"Launched instance: {instance_id}")
