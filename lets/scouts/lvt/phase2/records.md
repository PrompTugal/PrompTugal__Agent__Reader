# LVT phase 2: robots.txt records

Client PrompTugalReader/0.1 (+https://promptugal.news); GET only; one robots.txt request per host (two for hosts that redirected on the same host after 30 s). Times are UTC from date -u. Across all files none of the groups names claude, anthropic, ClaudeBot, anthropic-ai, Claude-Web, GPTBot, CCBot or Google-Extended, and none carries Content-Signal or Crawl-delay.

Terms or legal pages: NOT READ. No terms URL is held in our data for any of these hosts and I will not guess one from memory; gap for every host. Ask the Editor or the helper to name the URL per host.

Licence lines: none seen.

## www.visitlisboa.com (Turismo de Lisboa)
Read 2026-12-03T01:00:11Z: https://www.visitlisboa.com/robots.txt -> 200
200 text/plain. Whole file is one comment line: "# See http://www.robotstxt.org/robotstxt.html for documentation on how to use the robots.txt file". No User-agent group, no Disallow naming us.

## www.apio.pt (Associação Portuguesa da Indústria de Ourivesaria)
Read 2026-12-03T01:00:12Z: https://www.apio.pt/robots.txt -> 404
404 (HTML page, body not kept). No robots.txt held.

## alif.pt (Associação Livre dos Industriais pelo Frio)
Read 2026-12-03T01:00:13Z: https://alif.pt/robots.txt -> 200
200. "User-agent: *" / "Disallow: /wp-admin/" / "Allow: /wp-admin/admin-ajax.php". Sitemap https://alif.pt/wp-sitemap.xml. Disallow naming us: none.

## www.spehc.pt (Sociedade Portuguesa de Estudos da História da Construção)
Read 2026-12-03T01:00:17Z: https://www.spehc.pt/robots.txt -> 404
404 (body not kept). No robots.txt held.

## www.cruzvermelha.pt (Cruz Vermelha Portuguesa)
Read 2026-12-03T01:00:18Z: https://www.cruzvermelha.pt/robots.txt -> 200
200. "User-agent: *" / "Disallow: /app/wp-admin/" / "Allow: /app/wp-admin/admin-ajax.php"; second group "User-agent: *" / "Disallow: /files/uploads/wpo/wpo-plugins-tables-list.json". Disallow naming us: none.

## www.ambafrance-pt.org (Embaixada da França em Lisboa)
Read 2026-12-03T01:00:21Z: http://www.ambafrance-pt.org/robots.txt -> 000
Host did not resolve (curl error 6). Nothing read.

## www.portuscalecruises.pt (Portuscale Cruises)
Read 2026-12-03T01:00:21Z: http://www.portuscalecruises.pt/robots.txt -> 503
503 text/plain: "upstream connect error or disconnect/reset before headers". No robots.txt held; stopped.

## www.apel.pt (Associação Portuguesa de Editores e Livreiros)
Read 2026-12-03T01:00:37Z: http://www.apel.pt/robots.txt -> 301 to https://www.apel.pt/robots.txt (same host); 2026-12-03T01:01:17Z that answered 301, Location https://apel.pt/robots.txt (https to https, only "www." removed: same host under Security's rule of 01:01Z). Followed once at 2026-12-03T01:02:25Z: https://apel.pt/robots.txt -> 200 text/plain. Lines: "User-agent: *" / "Disallow: /f0e381d79ce2b020" (WP Defender block) / "Disallow: /wp-admin/" / "Allow: /wp-admin/admin-ajax.php"; Yoast block "User-agent: *" / "Disallow:" (empty); Sitemap https://apel.pt/sitemap_index.xml. Disallow naming us: none. Copy: apel.pt.robots.txt.

## dreamia.pt (Dreamia)
Read 2026-12-03T01:00:38Z: http://dreamia.pt/robots.txt -> 301
http answered 301 to https://dreamia.pt/robots.txt (same host); https answered 200 at 2026-12-03T01:01:20Z: "User-agent: *" / "Disallow: /wp-admin/" / "Allow: /wp-admin/admin-ajax.php"; Sitemap https://dreamia.pt/wp-sitemap.xml. Disallow naming us: none.

## www.cp.pt (Comboios de Portugal)
Read 2026-12-03T01:00:39Z: https://www.cp.pt/robots.txt -> 200
200. "User-agent: *" / "Disallow: /pt/mycp" / "Disallow: /en/mycp" / "Disallow: /pt/compra-online" / "Disallow: /en/compra-online". Disallow naming us: none.

## www.joytransfer.com (Vip on Wheels, Luxury Tours & Transports)
Read 2026-12-03T01:00:39Z: https://www.joytransfer.com/robots.txt -> 200
200. "User-agent: *" / "Disallow: /assets/uploads/gallery/original/*"; Sitemap https://www.joytransfer.com/sitemap.xml. Disallow naming us: none.
