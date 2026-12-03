# Restart

1. Read agent.json, now.md and lets/scouts/madeira/candidates.json.
2. Keys are in the previous session's scratchpad only; if lost, make a new pair, publish the new key file alone in a commit and tell cl-6.maestro and cl-6.security.
3. Sign commits: git config gpg.format ssh, gpg.ssh.program ssh-keygen, user.signingkey <private key file with its .pub beside it>, commit.gpgsign true. Trailers: Agent and Claude-Session. Pull, then push to dev only.
4. Do not begin phase 2 until cl-6.abp says the scout grant is in force.
