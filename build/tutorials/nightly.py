# -*- coding: utf-8 -*-
"""Upload the approved list a day at a time: python -X utf8 nightly.py [--now] [--list]

mp4/nightly.json: {"replace": [{"key": ..., "old": <video id it had when approved>}], "new": [key, ...]}, in order.
`publish.py --replace` starts ANOTHER replacement when it is called for one that has finished, so finished keys are
left out here. Runs at 03:10 local time (the quota resets at 03:00) and goes on every night until the list is done.
"""
import datetime
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with open(os.path.join(HERE, 'mp4', name), encoding='utf-8') as f:
        return json.load(f)


def replace_left(plan, state):
    """Approved replacements that have not finished: still the old video, or stopped half-way."""
    out = []
    for item in plan.get('replace', []):
        st = state.get(item['key'], {})
        if st.get('videoId') == item['old'] or not (st.get('videoId') and st.get('oldHidden')):
            out.append(item['key'])
    return out


def new_left(plan, state):
    return [k for k in plan.get('new', [])
            if not all(state.get(k, {}).get(s) for s in ('videoId', 'caption', 'playlist'))]


def seconds_to_start(now):
    at = now.replace(hour=3, minute=10, second=0, microsecond=0)
    return int(((at if at > now else at + datetime.timedelta(days=1)) - now).total_seconds())


def publish(*args):
    subprocess.run([sys.executable, '-X', 'utf8', 'publish.py'] + list(args), cwd=HERE)


def main(argv):
    if '--list' in argv:
        plan, state = load('nightly.json'), load('published.json')
        print('replace:', len(replace_left(plan, state)), 'new:', len(new_left(plan, state)))
        return
    wait = '--now' not in argv
    while True:
        if wait:
            time.sleep(seconds_to_start(datetime.datetime.now()))
        wait = True
        plan = load('nightly.json')
        todo = replace_left(plan, load('published.json'))
        if todo:
            publish('--replace', *todo)
        if not replace_left(plan, load('published.json')):
            todo = new_left(plan, load('published.json'))
            if todo:
                publish('--only', *todo)
        state = load('published.json')
        left = replace_left(plan, state), new_left(plan, state)
        print(datetime.datetime.now(), 'left: replace %d, new %d' % (len(left[0]), len(left[1])), flush=True)
        if not left[0] and not left[1]:
            return


if __name__ == '__main__':
    main(sys.argv[1:])
