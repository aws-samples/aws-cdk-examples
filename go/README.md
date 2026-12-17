# Go Examples

This section contains all the CDK code examples written in Go.

## Table of Contents

| Example | Description |
|---------|-------------|
| [classic-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/classic-load-balancer/) | This example creates an AutoScalingGroup (containing a Micro-T2 EC2 machine running the Amazon Linux AMI), and a ClassicLoadBalancer inside a shared VPC. |
| [codepipeline-build-deploy](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/codepipeline-build-deploy/) | This AWS Cloud Development Kit (CDK) Go example demonstrates how to configure AWS CodePipeline with CodeCommit, CodeBuild, and CodeDeploy to build and deploy a... |
| [cognito-httpapi](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/cognito-httpapi/) | This example deploys a Cognito user pool and an HTTP API secured with a JWT authorizer based on the created Cognito user pool as the related Jwt audience. |
| [ec2-instance](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/ec2-instance/) | EC2 instance in a new VPC with a security group |
| [ecs](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/ecs/) | ECS clusters and Fargate services behind an Application Load Balancer |
| [eks](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/eks/) | Amazon EKS clusters, including a Graviton cluster |
| [eventbridge-sqs](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/eventbridge-sqs/) | This project contains sample AWS CDK code to create an EventBridge Rule, as well as, an SQS Queue. |
| [httpapi-eventbridge](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/httpapi-eventbridge/) | This pattern creates an HTTP API endpoint that directly integrates with Amazon EventBridge |
| [httpapi-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/httpapi-lambda/) | This example creates an http api together with a simple lambda function returning *hello world!* |
| [lambda-container-s3-trigger](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/lambda-container-s3-trigger/) | This example deploys a lambda function from a container image. It also creates an s3 bucket that triggers the lambda whenever an object is uploaded. |
| [lambda-cron](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/lambda-cron/) | This example creates a new lambda function that executes every day at 6pm UTC, as dictated by a cron scheduled event. |
| [lambda-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/lambda-dynamodb/) | This example deploys a Lambda function that makes puts to a DynamoDB table. |
| [rekognition-lambda-s3-trigger](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/rekognition-lambda-s3-trigger/) | Lambda function that labels images uploaded to S3 with Amazon Rekognition |
| [restapi-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/restapi-lambda/) | This example creates a rest api together with a simple lambda function returning *hello world!* |
| [restapi-sqs](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/restapi-sqs/) | This example creates a rest api together with a SQS. By calling the rest api, a message will be forwarded to the SQS. |
| [s3-event-processor](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/s3-event-processor/) | This sample project implements a scalable solution to process S3 events in near real-time using SNS, SQS, and Lambda. |
| [sagemaker](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/sagemaker/) | SageMaker notebook and a JumpStart model endpoint |
| [sqs-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/sqs-lambda/) | The CDK template deploys a Lambda function, an SQS queue and the IAM permissions required to run the application. |
| [static-site](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/static-site/) | This AWS Cloud Development Kit (CDK) Go example demonstrates how to host a static site in an S3 Bucket and serve content using a CloudFront Distribution. |
| [step-functions](https://github.com/aws-samples/aws-cdk-examples/tree/master/go/step-functions/) | This example creates a new step function which calls a series of lambda functions to process an event. |
