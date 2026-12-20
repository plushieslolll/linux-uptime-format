# linux-uptime-format

Format /proc/uptime seconds into days hours minutes and seconds.

Use a duration in seconds or pipe /proc/uptime on stdin. Ignores idle time and truncates fractions.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-uptime-format.py 90123.45
```

```text
1d 01:02:03
```

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

Empty pipelines and malformed counters produce a short error on stderr and a nonzero exit status.
