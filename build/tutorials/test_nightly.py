# -*- coding: utf-8 -*-
"""python -X utf8 test_nightly.py"""
import datetime

import nightly as n

plan = {'replace': [{'key': 'a', 'old': '1'}, {'key': 'b', 'old': '1'}, {'key': 'c', 'old': '1'}, {'key': 'd', 'old': '1'}],
        'new': ['x', 'y']}
state = {'a': {'videoId': '1', 'oldHidden': True},          # not started; hidden is left from an earlier replacement
         'b': {'videoId': '2', 'oldHidden': True},          # finished: must never be sent again
         'c': {'videoId': '2', 'replaces': '1'},            # stopped half-way
         'd': {'replaces': '1'},                            # upload itself did not finish
         'x': {'videoId': '3', 'caption': True}}            # no playlist entry yet
assert n.replace_left(plan, state) == ['a', 'c', 'd']
assert n.new_left(plan, state) == ['x', 'y']
state['x']['playlist'] = True
assert n.new_left(plan, state) == ['y']
at = datetime.datetime
assert n.seconds_to_start(at(2026, 12, 25, 3, 0)) == 600
assert n.seconds_to_start(at(2026, 12, 25, 3, 20)) == 85800
print('ok')
