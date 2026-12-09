# The 72-Hour Zero-Capital $500 Playbook

Entry for the make.fun bounty
`u-makoyo-del-the-72-hour-zero-capital-500-playbook-07514ca4`.

## What it does

`main.py` (Python 3.13, stdlib only) writes one short playbook to
`/output/entry.txt`: a step-by-step plan for a solo developer with $0
upfront capital and an AI coding assistant to earn a first $500 in
72 hours, paid on delivery. Every step names the exact platform, the
buyer and their pain point, the exact deliverable, the exact price
($100 x 5 jobs = $500), and the exact outreach message to send today.

## How to run

```sh
python3 main.py
```

The program is deterministic, uses no network, and reads no files
outside this repo. It only writes `/output/entry.txt` (creating
`/output` if needed) and never deletes or recreates the directory.

## License

MIT — see `LICENSE`.
