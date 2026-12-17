#!/usr/bin/env python3
import aws_cdk as cdk

from emr_pattern.emr_pattern_stack import EmrPatternStack

app = cdk.App()

EmrPatternStack(
    app,
    "EmrPatternStack",
    ssh_origin_ip=app.node.try_get_context("ssh_cidr")  # Required, pass with: cdk deploy -c ssh_cidr=12.34.56.78/32
)

app.synth()
