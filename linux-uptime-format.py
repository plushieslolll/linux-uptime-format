#!/usr/bin/env python3
"""Format /proc/uptime seconds into days hours minutes and seconds"""
import json
import sys
from decimal import Decimal, InvalidOperation

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-uptime-format.py [--jsonl] [--ms] [SECONDS]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Use a duration in seconds or pipe /proc/uptime on stdin. Ignores idle time. Use --ms to include milliseconds.')
    print('Example: python3 linux-uptime-format.py 90123.45')
    sys.exit(0)

args = sys.argv[1:]
show_ms = args[:1] == ['--ms']
if show_ms:
    args = args[1:]
if len(args) > 1:
    sys.exit('Expected one duration')
fields = args or sys.stdin.read().split()
if not fields:
    sys.exit('Missing uptime in seconds')
try:
    seconds = Decimal(fields[0])
except InvalidOperation:
    sys.exit('Invalid uptime in seconds')
if not seconds.is_finite() or seconds<0:
    sys.exit('Expected nonnegative seconds')
suffix = ''
if show_ms:
    if seconds.adjusted() > 4300:
        sys.exit('Duration too large')
    fraction = format(seconds, 'f').partition('.')[2] if seconds.adjusted() >= -3 else ''
    suffix = '.' + (fraction + '000')[:3]
days, rem = divmod(int(seconds),86400)
hours, rem = divmod(rem,3600)
minutes, seconds = divmod(rem,60)
if jsonl:
    print(json.dumps({
        'days': days,
        'hours': hours,
        'minutes': minutes,
        'seconds': seconds,
        'milliseconds': int(suffix[1:]) if suffix else None,
    }, allow_nan=False))
else:
    print(f'{days}d {hours:02}:{minutes:02}:{seconds:02}{suffix}')
