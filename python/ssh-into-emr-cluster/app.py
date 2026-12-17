#!/usr/bin/env python3
import aws_cdk as cdk

from emr_pattern.emr_pattern_stack import EmrPatternStack

app = cdk.App()

EmrPatternStack(
    app,
    "EmrPatternStack",
    ssh_origin_ip="203.0.113.10"  # Required: replace with your IP as a string, for example "12.34.56.78"
)

app.synth()
