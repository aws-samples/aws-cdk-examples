# EC2 based dev server

This sample create an EC2 instance that can be used and a backend server for .NET development.

Remote development using tools such as [JetBrains Rider](https://www.jetbrains.com/help/rider/Remote_development_overview.html) 
and [VS Code](https://code.visualstudio.com/docs/remote/ssh) where a client machine runs the development environment that connects to a backend server using SSH.

This example will create:
* VPC with one private and one public subnet
* EC2 instance with .NET SDK and Docker installed and configured, placed in a private subnet 
* EC Instance Connect Endpoint for secure connection to the EC2 instance using SSH

![Architectural diagram showing remote ec2 machine with client connecting using EC2 Instance connect](remote-dev-server.png)

## To Build and Deploy

```bash
$ dotnet build
$ cdk bootstrap
$ cdk deploy
```

## To Destroy

```bash
# Destroy all project resources.
$ cdk destroy

## Connecting to the instance

The instance has no inbound ports open. Connect with AWS Systems Manager Session Manager. The instance role has the `AmazonSSMManagedInstanceCore` managed policy.

```bash
aws ssm start-session --target <instance-id>
```

The instance is in a private subnet with NAT egress, so it reaches Systems Manager through the NAT gateway. Ubuntu official AMIs include the SSM agent. SSH is still needed by the remote IDE, so port 22 is open only to the VPC CIDR and used through the EC2 Instance Connect Endpoint, never from the internet.

This needs the [Session Manager plugin](https://docs.aws.amazon.com/systems-manager/latest/userguide/session-manager-working-with-install-plugin.html) for the AWS CLI.
