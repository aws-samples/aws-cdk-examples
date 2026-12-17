# Create EC2 in an existing VPC with AWS CDK Python

This is a project to create a new EC2 in an existing VPC on AWS with the AWS Cloud Development Kit.

This project also demonstrates:
* Using customized user data of EC2 
* Customize multiple EBS volume
* Specify AMI id
* Access with Session Manager: the instance role has `AmazonSSMManagedInstanceCore` and no SSH port is open

## Useful commands

 * `cdk ls`          list all stacks in the app
 * `cdk synth`       emits the synthesized CloudFormation template
 * `cdk deploy`      deploy this stack to your default AWS account/region
 * `cdk diff`        compare deployed stack with current state
 * `cdk docs`        open CDK documentation

## Connecting to the instance

The instance has no inbound ports open. Connect with AWS Systems Manager Session Manager. The instance role has the `AmazonSSMManagedInstanceCore` managed policy.

```bash
aws ssm start-session --target <instance-id>
```

The instance is placed in a public subnet of your VPC, so it reaches Systems Manager over the internet gateway. The AMI you choose must include the SSM agent (Amazon Linux 2023 does). For a private subnet use a NAT gateway or the `ssm`, `ssmmessages` and `ec2messages` VPC endpoints.

This needs the [Session Manager plugin](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-install-plugin.html) for the AWS CLI.
