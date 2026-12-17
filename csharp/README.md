# .NET Examples

![Language-Support: Stable](https://img.shields.io/badge/language--support-stable-success.svg?style=for-the-badge)

This section contains all the CDK code examples written in .NET. At the moment, the CDK only supports .NET Core projects. For more information on using the CDK in .NET, please see the [Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/work-with-cdk-csharp.html).

## Running Examples

To run a .NET example, execute the following:

```
$ npm install -g aws-cdk
$ cd csharp/EXAMPLE_DIRECTORY
$ cdk deploy
```

Then, to dispose of the stack afterwards:

```
$ cdk destroy
```

## Table of Contents

| Example | Description |
|---------|-------------|
| [api-cors-lambda-crud-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/api-cors-lambda-crud-dynamodb/) | API Gateway integrated Lambdas which perform CRUD operations against a DynamoDB table. |
| [my-widget-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/my-widget-service/) | Use Lambda to serve up widgets |
| [random-writer](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/random-writer/) | This sample application demonstrates some essential mechanisms of the AWS CDK for .NET. It uses AWS Lambda, DynamoDB, CloudWatch. |
| [CloudFront-S3-WAF](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/CloudFront-S3-WAF/) | This example creates S3 bucket, CloudFront distribution to host S3 static Website, and WAF Web ACL to restrict access to CloudFront distribution based on IP... |
| [apigateway-cognito-lambda-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/apigateway-cognito-lambda-dynamodb/) | This C# CDK example creates an Amazon Cognito user pool, Amazon API Gateway API, AWS Lambda function for authentication, Amazon DynamoDB table, and AWS Lambda... |
| [application-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/application-load-balancer/) | This example creates an AutoScalingGroup (containing a Micro-T2 EC2 machine running the Amazon Linux 2023 AMI), and an ApplicationLoadBalancer inside a shared... |
| [appsync-graphql-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/appsync-graphql-dynamodb/) | This an example of an AppSync GraphQL API, pointing to four resolvers doing CRUD operations with a single DynamoDB table. |
| [capitalize-string](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/capitalize-string/) | This package is an example on how to use AWS CDK to deploy a Lambda function handler. |
| [classic-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/classic-load-balancer/) | This example creates an AutoScalingGroup (containing a Micro-T3 EC2 machine running the Amazon Linux 2023 AMI), and a ClassicLoadBalancer inside a shared VPC. |
| [custom-resource-cloudfront-invalidate](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/custom-resource-cloudfront-invalidate/) | This example uses an AwsCustomResource to produce an invalidation on an Amazon CloudFront Distribution. |
| [ec2-instance](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/ec2-instance/) | Create a VPC with two public subnets, a security group and an EC2 instance |
| [ec2-instance-dev-server](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/ec2-instance-dev-server/) | This sample create an EC2 instance that can be used and a backend server for .NET development. |
| [elasticbeanstalk](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/elasticbeanstalk/) | Elastic Beanstalk environment and a Blue/Green pipeline |
| [eventbridge-firehose-s3-cdk](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/eventbridge-firehose-s3-cdk/) | This pattern creates EventBridge, Firehose Delivery Stream, and S3 bucket. |
| [lambda-cron](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/lambda-cron/) | This example creates a new lambda function that executes every day at 6pm UTC, as dictated by a cron scheduled event. |
| [static-site](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/static-site/) | This example creates the infrastructure for a static site, which uses an S3 bucket for storing the content. |
| [stepfunctions-job-poller](https://github.com/aws-samples/aws-cdk-examples/tree/master/csharp/stepfunctions-job-poller/) | This example creates a basic Stepfunction workflow that starts a task and then listens at regular intervals for completion, then reports completion and status. |
