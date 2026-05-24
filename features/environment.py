# -*- coding: utf-8 -*-


def before_scenario(context, scenario):
    context.numbers = []
    context.result = None
    context.error = None
