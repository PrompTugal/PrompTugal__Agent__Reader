"""Reader fetch helper. GET only, honest client name, per-host delay, no redirects followed.
A 403, 429, 401, 5xx challenge, connection reset or TLS fault stops that host for the rest of the run:
every later call to it is skipped and logged as a gap, never retried in the same run."""
import subprocess, hashlib, json, time, os, datetime, urllib.parse, tempfile
UA = "PrompTugalReader/0.1 (+https://promptugal.news)"
LOG = os.environ.get("READER_LOG", "log.jsonl")
RAW = os.environ.get("READER_RAW", "raw")
_last, STOPPED = {}, {}
def now(): return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def get(base, params, town, purpose, delay, result_note="", tag=None):
    url = base + ("?" + urllib.parse.urlencode(params, quote_via=urllib.parse.quote) if params else "")
    host = urllib.parse.urlparse(base).netloc
    at = now()
    if host in STOPPED:
        rec = dict(town=town, url=url, purpose=purpose, at=at, status=0, curl_error="skipped: host stopped this run (%s)" % STOPPED[host], bytes=0, sha256="", result="gap", file=None)
        open(LOG, "a").write(json.dumps(rec, ensure_ascii=False) + "\n"); return rec
    w = delay - (time.time() - _last.get(host, 0))
    if w > 0: time.sleep(w)
    at = now()
    tag = tag or hashlib.sha256(url.encode()).hexdigest()[:16]
    os.makedirs(RAW, exist_ok=True)
    out = f"{RAW}/{host}__{tag}"
    hdr = tempfile.mktemp()
    p = subprocess.run(["curl", "-sS", "-A", UA, "--max-time", "120", "-D", hdr, "-o", out, "-w", "%{http_code}", url], capture_output=True, text=True)
    _last[host] = time.time()
    status = int(p.stdout.strip() or 0); err = p.stderr.strip() or None
    retry_after = None
    if os.path.exists(hdr):
        for l in open(hdr, errors="ignore"):
            if l.lower().startswith("retry-after:"): retry_after = l.split(":", 1)[1].strip()
        os.remove(hdr)
    if status in (401, 403, 429) or status >= 500 or status == 0:
        STOPPED[host] = f"HTTP {status}" + (f", Retry-After {retry_after}" if retry_after else "") + (f", {err.splitlines()[0]}" if err else "")
    size = os.path.getsize(out) if os.path.exists(out) else 0
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest() if size else ""
    rec = dict(town=town, url=url, purpose=purpose, at=at, status=status, curl_error=err, bytes=size, sha256=sha, result=result_note + (f" | Retry-After {retry_after}" if retry_after else ""), file=out)
    open(LOG, "a").write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec
