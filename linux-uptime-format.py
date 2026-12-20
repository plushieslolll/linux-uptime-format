#!/usr/bin/env python3
"""Format /proc/uptime seconds into days hours minutes and seconds"""
import sys
from decimal import Decimal, InvalidOperation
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
