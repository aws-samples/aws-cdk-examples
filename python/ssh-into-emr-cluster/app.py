#!/usr/bin/env python3
import aws_cdk as cdk

from emr_pattern.emr_pattern_stack import EmrPatternStack

app = cdk.App()

EmrPatternStack(
    app,
    "EmrPatternStack"
)

app.synth()
