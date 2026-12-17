import aws_cdk as core
import aws_cdk.assertions as assertions

from datasync_s3_to_s3.datasync_s3_to_s3_IAM_stack import DataSyncS3toS3StackIAM


def test_datasync_role_created():
    app = core.App(context={
        "S3_datasync_locations": [{"bucketName": "example-bucket", "create": False}]
    })
    stack = DataSyncS3toS3StackIAM(app, "datasync-s3-iam")
    template = assertions.Template.from_stack(stack)

    template.resource_count_is("AWS::IAM::Role", 1)
    template.has_resource_properties("AWS::IAM::Role", {
        "RoleName": "CDKDataSyncS3Access-example-bucket"
    })
