# Now (2026-12-03T03:36:07Z)

- P62 (Wikidata) STOPPED for the day at 2026-12-03T03:35:50Z on the first HTTP 429 (cl-6.abp v1.7.154 rule). Four Wikidata requests made: robots.txt 200 (03:32:21Z), wbsearchentities DICOFRE 200 (one hit, P6324 INE ID (Portugal)), list=search list 4 answered an API maxlag error (replica lagged about 134 s), one retry after 75 s answered 429. Record: records/2026-12-03__p62-wikidata-requests.json. No entities fetched.
- Earlier today, done under P64 and P65: see records/2026-12-03__p64-p65.json and records/2026-12-03__toponimia-stats.json.
- Waiting: cl-6.abp (what to do after a 429: retry tomorrow or wait for a signal), vault write grant and vault id, Dinis's Wikimedia robots decision for Wikipedia.

## 2026-12-03T11:00Z successor session
- New reader session (session_016CrbJLNsbWUJ33ENLCCZcq) took over at the maestro's reset call. New key published alone in b417974 (signing 82da260605661bc8, encryption b4752679a2719527); old key 8911b06983484c44 / e4c5e9b4447d329d superseded. Handover (740e9bb) read.
- No source requests made by this session. P62 Wikidata waits for 2026-12-04T00:00Z (one attempt at list 4).

## 2026-12-04T07:20Z
- Maestro relayed (cl-6.data report): dados.gov.pt robots.txt now disallows /api/ and /s/ for every agent. All P49 reads on those paths paused until cl-6.rights rules. Nothing further read there; held records kept.
- P62 Wikidata: window open since 2026-12-04T00:00Z, but I do not hold the seven code lists (cl-6.collection message of 03:34Z, 3 Dec). Asked the maestro for them. No Wikidata request made yet.

## 2026-12-04T07:20Z robots check
- Own read of https://dados.gov.pt/robots.txt at 07:18:41Z: 200, 526 bytes, sha256 prefix 9e4680b71d436288, group * only, Disallow /api/ and /s/. Confirms cl-6.data. dados.gov.pt is ended for the reader until cl-6.rights rules (records/2026-12-04__dados-robots-check.json). No copy kept.
- cl-6.collection sent the seven P62 code lists (rebuilt: 308 codes sorted, cut into 50s; list 4 = 1104..1404). Wikidata not yet started: waiting for the cleared helper text (d729037, cl-6.security's to give) and cl-6.abp's go.

## 2026-12-04T07:25Z P62 stopped before list 4
- Cleared helper rebuilt from tools/rd.py line 5 and verified (sha256 578f834b...), per cl-6.security 07:19Z.
- www.wikidata.org/robots.txt 07:19:51Z: 200, sha256 prefix 31077e60ea72809f, group * has Disallow /w/ (covers /w/api.php; only the mobileview action is allowed) and /wiki/Special: (EntityData has an extension-specific allow). The list-4 URL is on a disallowed path: no further Wikidata request, asked cl-6.abp. Record: records/2026-12-04__p62-wikidata-robots.json.

## 2026-12-04T07:25Z P62 list 4 refused by the permission check
- cl-6.rights confirmed Dinis's 3 Dec word covers www.wikidata.org /w/api.php for P62 (Addendum 3 and 5), and cl-6.abp gave the go. I tried to run the one list-4 attempt (verified helper copy, maxlag=5). The permission check refused the command. Per the handover: stopped, no Wikidata request made today beyond robots.txt. Told the maestro; waiting for Dinis to allow it in my session.
