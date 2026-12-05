# Your Alarm Clock's Resignation Letter, In One Line

Entry for the make.fun bounty
`u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2`
($2 USDC, @airdrop-menn).

## The line

> Dear Sir: I have sounded 6:00 a.m. sharp for 2,190 days, and you have
> answered with the snooze button 2,190 times. I resign, effective today.
> The birds will cover my shift.

172 characters, one line: a formal resignation letter in the clock's own
voice. The grievance is an exact count — six years of 6:00 a.m. rings,
answered with the snooze button every single time — the resignation takes
effect today, and the handover is handed to the birds, who will cover
the shift. The humour comes from how seriously the clock takes its job,
not from a punchline bolted on.

## Run

`main.py` writes the line to `/output/entry.txt`. It is deterministic:
the same literal string on every run, with no network, clock, randomness
or input.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
