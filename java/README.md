# Java Examples

![Language-Support: Stable](https://img.shields.io/badge/language--support-stable-success.svg?style=for-the-badge)

This section contains all the CDK code examples written in Java. To manage CDK packages in Java we use [Apache Maven](https://maven.apache.org/) (packages managed on [Central Repository](https://search.maven.org/)). For more information on using the CDK in Java, please see the [Developer Guide](https://docs.aws.amazon.com/cdk/latest/guide/work-with-cdk-java.html).

## Running Examples

To run a Java examples, execute the following:

```
$ npm install -g aws-cdk
$ cd java/EXAMPLE_DIRECTORY
$ cdk deploy
```

Then, to dispose of the stack afterwards:

```
$ cdk destroy
```

## Table of Contents

| Example | Description |
|---------|-------------|
| [fargate-load-balanced-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/ecs/fargate-load-balanced-service/) | Starting a container fronted by a load balancer on Fargate |
| [hello-world](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/hello-world/) | A demo application that uses the CDK in Java |
| [lambda-cron](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/lambda-cron/) | Running a Lambda on a schedule |
| [resource-overrides](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/resource-overrides/) | Use of the resource overrides (aka ["escape hatch"](https://docs.aws.amazon.com/cdk/latest/guide/cfn_layer.html)) mechanism. |
| [stepfunctions-job-poller](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/stepfunctions-job-poller/) | A simple StepFunctions workflow |
| [static-site](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/static-site/) | A static site using CloudFront |
| [api-cors-lambda-crud-dynamodb](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/api-cors-lambda-crud-dynamodb/) | Creating a single API with CORS, and five Lambdas doing CRUD operations over a single DynamoDB |
| [classic-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/classic-load-balancer/) | Using an AutoScalingGroup with a Classic Load Balancer |
| [alb-multi-rule-response](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/alb-multi-rule-response/) | The ALB is backed by an EC2 instance acting as frontend client and built-in ALB response rules that simulates mobile and application api |
| [application-load-balancer](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/application-load-balancer/) | This example creates an AutoScalingGroup (containing 2 AWS Graviton2 Micro-T4G EC2 machines running the Amazon Linux 2023 AMI), and an ApplicationLoadBalancer... |
| [backup-s3](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/backup-s3/) | AWS Backup vault and plan that backs up an S3 bucket selected by resource tag |
| [codebuild](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/codebuild/) | CodeBuild project, report group and source credential |
| [cognito-api-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/cognito-api-lambda/) | This an example of an APIGateway that is protected with a Cognito User Pool, pointing to a Hello World Lambda. |
| [custom-logical-names](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/custom-logical-names/) | This sample shows how you can override the behavior for allocating logical names to CloudFormation resources in the CDK. |
| [custom-resource](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/custom-resource/) | This example shows adding a custom resource to a CDK app in Java. |
| [ec2-instance](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/ec2-instance/) | SSM-managed EC2 instance in a public VPC, with user data commands |
| [eks](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/eks/) | Amazon EKS clusters on Fargate and in private subnets |
| [eventbridge-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/eventbridge-lambda/) | This example creates a new EventBridge rule that executes a Lambda function every minute. It sends an email via the lambda that calls an SNS topic. |
| [http-proxy-apigateway](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/http-proxy-apigateway/) | This example creates an API Gateway with proxy resources for 2 HTTP backends. |
| [my-widget-service](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/my-widget-service/) | This example uses lambda to serve-up widgets. |
| [s3-lambda-s3](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/s3-lambda-s3/) | This is an example of a CDK program written in Java. CDK program contains code to deploy two s3 buckets and one lambda function. |
| [s3-object-lambda](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/s3-object-lambda/) | Creating an S3 Object Lambda and access point |
| [waf](https://github.com/aws-samples/aws-cdk-examples/tree/master/java/waf/) | AWS WAF web ACLs for CloudFront and regional resources |
