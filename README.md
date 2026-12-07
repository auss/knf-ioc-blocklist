# knf-ioc-blocklist

Daily IPv4 blocklist built from the CSIRT KNF IoC feed
[ai-offensive-panels](https://github.com/CSIRTKNF/CTI/tree/main/ai-offensive-panels)
(infrastructure of AI-assisted offensive orchestrators).

- `knf-ai-panels.txt`: one IPv4 per line, all daily KNF files merged, ports removed.
- Only global IPv4. Public DNS resolvers, Cloudflare and GitHub ranges are removed.
- `198.51.100.1` (documentation range) is always present as a test canary.
- Built by `.github/workflows/build.yml` every day at 09:15 UTC. The build keeps the old
  file when the new list is more than 10% smaller or above 90 000 entries.

Raw URL for firewall lists (for example UniFi Network Lists):
`https://raw.githubusercontent.com/auss/knf-ioc-blocklist/main/knf-ai-panels.txt`

Source data: CSIRT KNF. Check matches against your own traffic before you block.
