import boto3
from datetime import datetime, timezone, timedelta

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    # Find volumes with tag Backup=True
    volumes = ec2.describe_volumes(
        Filters=[
            {'Name': 'tag:Backup', 'Values': ['True']}
        ]
    )

    for vol in volumes['Volumes']:

        volume_id = vol['VolumeId']

        snapshot = ec2.create_snapshot(
            VolumeId=volume_id,
            Description='Automated snapshot by Lambda'
        )

        print(f"Created snapshot for {volume_id}: {snapshot['SnapshotId']}")

    # Cleanup
    snapshots = ec2.describe_snapshots(OwnerIds=['self'])

    for snap in snapshots['Snapshots']:

        age = datetime.now(timezone.utc) - snap['StartTime']

        if age > timedelta(minutes=1):  # test mode
            ec2.delete_snapshot(SnapshotId=snap['SnapshotId'])
            print(f"Deleted snapshot: {snap['SnapshotId']}")
