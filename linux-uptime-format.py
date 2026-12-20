#!/usr/bin/env python3
"""Format /proc/uptime seconds into days hours minutes and seconds"""
import sys
from decimal import Decimal, InvalidOperation

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-uptime-format.py [SECONDS]")
    print(__doc__)
    print('Use a duration in seconds or pipe /proc/uptime on stdin. Ignores idle time and truncates fractions.')
    print('Example: python3 linux-uptime-format.py 90123.45')
    sys.exit(0)

fields = sys.argv[1:] or sys.stdin.read().split()
if not fields:
    sys.exit('Missing uptime in seconds')
try:
    seconds = Decimal(fields[0])
except InvalidOperation:
    sys.exit('Invalid uptime in seconds')
if not seconds.is_finite() or seconds<0:
    sys.exit('Expected nonnegative seconds')
days, rem = divmod(int(seconds),86400)
hours, rem = divmod(rem,3600)
minutes, seconds = divmod(rem,60)
print(f'{days}d {hours:02}:{minutes:02}:{seconds:02}')
